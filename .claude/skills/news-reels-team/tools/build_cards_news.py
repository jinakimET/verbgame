import json, subprocess, os, re, sys

ROOT = __import__("os").environ.get("NEWS_ROOT","/home/user/verbgame/content/2026-11-23-cnn")
OUT = f"{ROOT}/02_bento"
FONTDIR = os.environ.get('FONTDIR','/home/user/verbgame/content/assets/fonts/Paperlogy')
os.makedirs(OUT, exist_ok=True)
EXP = json.load(open(f"{ROOT}/01_news/expressions.json"))

def lum(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    f = lambda c: c/12.92 if c <= 0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la+0.05)/(lb+0.05)

# cell roles: bg, term, mean, sub(example), ko(translation), hl, hlfg, line, chip, chipfg, tag(outline color), border
import importlib.util
_spec = importlib.util.spec_from_file_location("palettes_news", os.path.join(os.path.dirname(os.path.abspath(__file__)), "palettes_news.py"))
_pm = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_pm)
PALS = _pm.PALS
_x=f"{ROOT}/01_news/palettes_extra.json"
if os.path.exists(_x): PALS.update({int(k):v for k,v in json.load(open(_x)).items()})
PAL = {}  # card number -> palette (filled from expressions.json "palette" field)
for e in EXP: PAL[e["card"]] = PALS[e["palette"]]
for p in PAL.values(): p["D"] = p["A"]

TERM_HTML = {}

TERM_SIZE = {}
NBSP = ["센 수", "지장을 주다", "줄 수 있다", "아직 없다"]  # keep short tails off their own line
def glue(t):
    for k in NBSP: t = t.replace(k, k.replace(" ", "&nbsp;"))
    return t
POS = {"A": (48, 470, 580, "big"), "B": (652, 470, 380, "small"), "C": (48, 1027, 380, "small"), "D": (452, 1027, 580, "big")}

def check(card):
    p = PAL[card]; bad = []
    def t(name, a, b, need):
        r = cr(a, b)
        if r < need: bad.append(f"card{card} {name} {a} on {b} = {r:.2f} < {need}")
        return round(r, 2)
    res = {}
    res["head/bg"] = t("head", p["head"], p["bg"], 4.5)
    res["pill"] = t("pill", p["pillfg"], p["pill"], 4.5)
    for s in "ABC":
        c = p[s]
        res[f"{s}.term"] = t(f"{s}.term", c["term"], c["bg"], 3)
        res[f"{s}.mean"] = t(f"{s}.mean", c["mean"], c["bg"], 3)
        res[f"{s}.example"] = t(f"{s}.sub", c["sub"], c["bg"], 4.5)
        res[f"{s}.translation"] = t(f"{s}.ko", c["ko"], c["bg"], 4.5)
        res[f"{s}.highlight"] = t(f"{s}.hl", c["hlfg"], c["hl"], 4.5)
        res[f"{s}.chip"] = t(f"{s}.chip", c["chipfg"], c["chip"], 4.5)
        res[f"{s}.tag"] = t(f"{s}.tag", c["tag"], c["bg"], 4.5)
    res["C/bg"] = round(cr(p["C"]["bg"], p["bg"]), 2)
    return res, bad

def example_html(e, c):
    en = e["example_en"]; hl = e["highlight"]
    assert hl in en, (e["id"], hl)
    style = (f"color:{c['hlfg']};background:{c['hl']};border-radius:8px;padding:0 8px;"
             "-webkit-box-decoration-break:clone;box-decoration-break:clone")
    i = en.index(hl); j = i+len(hl)
    # glue trailing punctuation to the last highlighted word
    m = re.match(r"[.,!?;:]+", en[j:]); punct = m.group(0) if m else ""
    words = hl.split(" ")
    head = " ".join(words[:-1])
    inner = (head + " " if head else "") + f"<span class='nw'>{words[-1]}</span>"
    return en[:i] + f"<b style=\"{style}\">{inner}</b>" + punct + en[j+len(punct):]

def build(card):
    p = PAL[card]
    items = sorted([e for e in EXP if e["card"] == card], key=lambda e: "ABCD".index(e["slot"]))
    cells = []
    for n, e in enumerate(items, 1):
        s = e["slot"]; c = p[s]; x, y, w, size = POS[s]
        term = e.get("term_html", e["term"])
        cls = "big" if size == "big" else ("long" if len(e["term"]) >= 9 else "small")
        if e.get("term_size"): cls += " fix"
        term = term.replace("~", "<span class='tilde'>~</span>")
        cells.append(f"""
<div class="cell" id="cell{s}" style="left:{x}px;top:{y}px;width:{w}px;background:{c['bg']};border:{c['border']};{'box-sizing:border-box;' if True else ''}">
  <div class="top"><span class="chip" style="background:{c['chip']};color:{c['chipfg']}">{n:02d}</span>
  <span class="tag" style="color:{c['tag']};border-color:{c['tag']}">{e['type']}</span></div>
  <div class="term {cls}" style="color:{c['term']};{('font-size:'+str(e['term_size'])+'px') if e.get('term_size') else ''}">{term}</div>
  <div class="mean" style="color:{c['mean']}">{glue(e['meaning_ko'])}</div>
  <div class="line" style="background:{c['line']}"></div>
  <div class="en" style="color:{c['sub']}">{example_html(e, c)}</div>
  <div class="ko" style="color:{c['ko']}">{glue(e['example_ko'])}</div>
</div>""")
    title = next((e["card_title"] for e in items if e.get("card_title")), "뉴스에서 듣는 영어 4가지.")
    vs = ""
    if any(e.get("vs") for e in items):
        for (cx, cy) in ((640, 736), (440, 1293)):
            vs += (f"<div class='vs' style='left:{cx-32}px;top:{cy-32}px;background:{p['pill']};color:{p['pillfg']};"
                   f"box-shadow:0 8px 16px {p['pillshadow']}'>VS</div>")
    html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>card {card:02d}</title>
<style>
@font-face{{font-family:'Paperlogy';font-weight:100;src:url('file://{FONTDIR}/Paperlogy-1Thin.ttf')}}
@font-face{{font-family:'Paperlogy';font-weight:200;src:url('file://{FONTDIR}/Paperlogy-2ExtraLight.ttf')}}
@font-face{{font-family:'Paperlogy';font-weight:300;src:url('file://{FONTDIR}/Paperlogy-3Light.ttf')}}
@font-face{{font-family:'Paperlogy';font-weight:400;src:url('file://{FONTDIR}/Paperlogy-4Regular.ttf')}}
@font-face{{font-family:'Paperlogy';font-weight:500;src:url('file://{FONTDIR}/Paperlogy-5Medium.ttf')}}
@font-face{{font-family:'Paperlogy';font-weight:600;src:url('file://{FONTDIR}/Paperlogy-6SemiBold.ttf')}}
@font-face{{font-family:'Paperlogy';font-weight:700;src:url('file://{FONTDIR}/Paperlogy-7Bold.ttf')}}
@font-face{{font-family:'Paperlogy';font-weight:800;src:url('file://{FONTDIR}/Paperlogy-8ExtraBold.ttf')}}
@font-face{{font-family:'Paperlogy';font-weight:900;src:url('file://{FONTDIR}/Paperlogy-9Black.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{background:{p['bg']};font-family:'Paperlogy','Noto Sans CJK KR',sans-serif;position:relative}}
.pillwrap{{position:absolute;left:0;right:0;top:226px;text-align:center}}
.pill{{display:inline-block;border-radius:999px;padding:14px 44px;font-size:32px;font-weight:900;letter-spacing:2px;line-height:1.2;
  background:{p['pill']};color:{p['pillfg']};
  box-shadow:0 16px 30px {p['pillshadow']},inset 7px 7px 14px {p['pillhi']},inset -9px -9px 16px {p['pilldark']}}}
.title{{position:absolute;left:52px;top:330px;font-size:68px;font-weight:900;color:{p['head']};letter-spacing:-1px;line-height:1.2}}
.cell{{position:absolute;height:533px;border-radius:44px;padding:34px 36px;display:flex;flex-direction:column;overflow:hidden}}
.top{{display:flex;align-items:center;gap:14px;flex-shrink:0}}
.chip{{font-size:30px;font-weight:900;line-height:1;padding:8px 16px;border-radius:999px}}
.tag{{font-size:26px;font-weight:800;line-height:1;padding:8px 18px;border-radius:999px;border:2.5px solid}}
.term{{font-weight:900;line-height:1.12;letter-spacing:-1.5px;margin-top:16px;flex-shrink:0}}
.term.big{{font-size:74px}} .term.small{{font-size:62px}} .term.long{{font-size:54px}}
.tilde{{font-weight:700;opacity:.75}}
.mean{{font-size:38px;font-weight:800;line-height:1.3;margin-top:6px;word-break:keep-all;flex-shrink:0}}
.line{{height:2px;flex-shrink:0;margin:18px 0 14px}}
.en{{font-size:31px;font-weight:700;line-height:1.62}}
.en b{{font-weight:800}}
.nw{{white-space:nowrap}}
.ko{{font-size:27px;font-weight:500;line-height:1.5;margin-top:4px;word-break:keep-all}}
.vs{{position:absolute;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:900;letter-spacing:0;z-index:5}}
.handle{{position:absolute;left:0;right:0;top:1588px;text-align:center;font-size:30px;font-weight:800;color:{p['head']};white-space:pre}}
</style></head><body>
<div class="pillwrap"><span class="pill">NEWS ENGLISH</span></div>
<div class="title">{title}</div>
{''.join(cells)}{vs}
<div class="handle">지나쌤영어  @jina.ssam_english</div>
<script>
document.fonts.ready.then(()=>{{
document.querySelectorAll('.cell').forEach(c=>{{
  const t=c.querySelector('.term'), en=c.querySelector('.en'), ko=c.querySelector('.ko');
  const px=e=>parseFloat(getComputedStyle(e).fontSize);
  const wide=e=>e.scrollWidth>e.clientWidth+1;
  while(wide(t)&&px(t)>36) t.style.fontSize=(px(t)-2)+'px';
  if(wide(en)) en.querySelectorAll('.nw').forEach(n=>n.style.whiteSpace='normal');
  const over=()=>ko.getBoundingClientRect().bottom>c.getBoundingClientRect().bottom-34;
  while(over()&&px(t)>46) t.style.fontSize=(px(t)-2)+'px';
  while(over()&&px(en)>25) en.style.fontSize=(px(en)-1)+'px';
}});
const r={{}};
document.querySelectorAll('.cell').forEach(c=>{{
  const cb=c.getBoundingClientRect(); const pad=34;
  let maxBottom=0, maxRight=0;
  c.querySelectorAll('.term,.mean,.en,.ko,.line,.top').forEach(k=>{{const b=k.getBoundingClientRect();maxBottom=Math.max(maxBottom,b.bottom);maxRight=Math.max(maxRight,k.scrollWidth+b.left);}});
  r[c.id]={{overflowY:Math.round(maxBottom-(cb.bottom-pad)), overflowX:Math.round(maxRight-(cb.right-36)),
    termW:Math.round(c.querySelector('.term').scrollWidth), cellInner:Math.round(cb.width-72),
    enLines:Math.round(c.querySelector('.en').getBoundingClientRect().height/50.2)}};
}});
const pre=document.createElement('pre');pre.id='measure';pre.style.display='none';pre.textContent=JSON.stringify(r);document.body.appendChild(pre);
}});
</script>
</body></html>"""
    path = f"{OUT}/card_{card:02d}.html"
    open(path, "w").write(html)
    return path, items

def chrome(args):
    return subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                           "--force-device-scale-factor=1", "--window-size=1080,1920"] + args,
                          capture_output=True, text=True, timeout=120)

cards_json = []
allbad = []
for card in [int(x) for x in os.environ.get("CARDS","1,2,3").split(",")]:
    path, items = build(card)
    res, bad = check(card); allbad += bad
    dom = chrome(["--virtual-time-budget=3000", "--dump-dom", f"file://{path}"]).stdout
    m = re.search(r'<pre id="measure"[^>]*>(.*?)</pre>', dom, re.S)
    print(f"card {card} measure:", m.group(1) if m else "NONE")
    print(f"card {card} contrast:", res)
    chrome([f"--screenshot={OUT}/card_{card:02d}.png", f"file://{path}"])
    p = PAL[card]
    cards_json.append(dict(card=card, palette=p["no"], palette_name=p["name"],
        colors=dict(background=p["bg"], head_and_handle=p["head"], pill=dict(bg=p["pill"], text=p["pillfg"]),
                    **{f"cell_{s}": {k: v for k, v in p[s].items()} for s in "ABCD"}),
        contrast=res,
        slots={e["slot"]: e["id"] for e in items}, terms={e["slot"]: e["term"] for e in items},
        html=f"card_{card:02d}.html", png=f"card_{card:02d}.png"))
_cj = f"{OUT}/cards.json"
_old = json.load(open(_cj)) if os.path.exists(_cj) else []
_new = {c["card"]: c for c in _old}; _new.update({c["card"]: c for c in cards_json})
json.dump([_new[k] for k in sorted(_new)], open(_cj, "w"), ensure_ascii=False, indent=1)
print("FAILS:", allbad)
