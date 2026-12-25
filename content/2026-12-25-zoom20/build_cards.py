import json, subprocess, os, re, sys

ROOT = __import__("os").environ.get("NEWS_ROOT","/home/user/verbgame/content/2026-11-23-cnn")
OUT = f"{ROOT}/02_bento"
os.makedirs(OUT, exist_ok=True)
EXP = json.load(open(f"{ROOT}/01_news/expressions.json"))

def lum(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    f = lambda c: c/12.92 if c <= 0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la+0.05)/(lb+0.05)

# cell roles: bg, term, mean, sub(example), ko(translation), hl, hlfg, line, chip, chipfg, tag(outline color), border
PAL = {1: {'no': 24, 'name': 'Slate Blue', 'bg': '#27374D', 'head': '#DDE6ED', 'pill': '#DDE6ED', 'pillfg': '#27374D', 'pillshadow': 'rgba(0,0,0,.45)', 'pillhi': 'rgba(255,255,255,.45)', 'pilldark': 'rgba(0,0,0,.28)', 'A': {'bg': '#9DB2BF', 'term': '#16202F', 'mean': '#16202F', 'sub': '#16202F', 'ko': '#16202F', 'hl': '#27374D', 'hlfg': '#FFFFFF', 'line': 'rgba(22,32,47,.35)', 'chip': '#27374D', 'chipfg': '#FFFFFF', 'tag': '#16202F', 'border': 'none'}, 'B': {'bg': '#DDE6ED', 'term': '#1B283A', 'mean': '#3D566B', 'sub': '#1B283A', 'ko': '#1B283A', 'hl': '#3D566B', 'hlfg': '#FFFFFF', 'line': 'rgba(27,40,58,.25)', 'chip': '#3D566B', 'chipfg': '#FFFFFF', 'tag': '#3D566B', 'border': 'none'}, 'C': {'bg': '#4A6275', 'term': '#FFFFFF', 'mean': '#FFFFFF', 'sub': '#FFFFFF', 'ko': '#FFFFFF', 'hl': '#DDE6ED', 'hlfg': '#1B283A', 'line': 'rgba(255,255,255,.35)', 'chip': '#DDE6ED', 'chipfg': '#1B283A', 'tag': '#FFFFFF', 'border': '2px solid #9DB2BF'}}, 2: {'no': 26, 'name': 'Emerald / White / Tangerine', 'bg': '#0F5C45', 'head': '#FFFFFF', 'pill': '#F28C28', 'pillfg': '#121212', 'pillshadow': 'rgba(0,0,0,.45)', 'pillhi': 'rgba(255,255,255,.45)', 'pilldark': 'rgba(0,0,0,.28)', 'A': {'bg': '#F28C28', 'term': '#121212', 'mean': '#121212', 'sub': '#121212', 'ko': '#121212', 'hl': '#121212', 'hlfg': '#FFFFFF', 'line': 'rgba(0,0,0,.3)', 'chip': '#121212', 'chipfg': '#FFFFFF', 'tag': '#121212', 'border': 'none'}, 'B': {'bg': '#FFFFFF', 'term': '#121212', 'mean': '#0F5C45', 'sub': '#121212', 'ko': '#121212', 'hl': '#0F5C45', 'hlfg': '#FFFFFF', 'line': 'rgba(0,0,0,.18)', 'chip': '#0F5C45', 'chipfg': '#FFFFFF', 'tag': '#0F5C45', 'border': 'none'}, 'C': {'bg': '#072E22', 'term': '#FFFFFF', 'mean': '#F28C28', 'sub': '#FFFFFF', 'ko': '#FFFFFF', 'hl': '#F28C28', 'hlfg': '#121212', 'line': 'rgba(255,255,255,.28)', 'chip': '#F28C28', 'chipfg': '#121212', 'tag': '#F28C28', 'border': '2px solid #2C8266'}}, 3: {'no': 38, 'name': 'Raspberry / Pale Pink / Butter Yellow', 'bg': '#BC164D', 'head': '#FFFFFF', 'pill': '#FFE164', 'pillfg': '#3A0618', 'pillshadow': 'rgba(0,0,0,.45)', 'pillhi': 'rgba(255,255,255,.45)', 'pilldark': 'rgba(0,0,0,.28)', 'A': {'bg': '#FFE164', 'term': '#3A0618', 'mean': '#9C0F3F', 'sub': '#3A0618', 'ko': '#3A0618', 'hl': '#9C0F3F', 'hlfg': '#FFFFFF', 'line': 'rgba(58,6,24,.28)', 'chip': '#9C0F3F', 'chipfg': '#FFFFFF', 'tag': '#9C0F3F', 'border': 'none'}, 'B': {'bg': '#FFD0DF', 'term': '#3A0618', 'mean': '#9C0F3F', 'sub': '#3A0618', 'ko': '#3A0618', 'hl': '#9C0F3F', 'hlfg': '#FFFFFF', 'line': 'rgba(58,6,24,.25)', 'chip': '#9C0F3F', 'chipfg': '#FFFFFF', 'tag': '#9C0F3F', 'border': 'none'}, 'C': {'bg': '#4A0820', 'term': '#FFFFFF', 'mean': '#FFE164', 'sub': '#FFFFFF', 'ko': '#FFFFFF', 'hl': '#FFE164', 'hlfg': '#3A0618', 'line': 'rgba(255,255,255,.28)', 'chip': '#FFE164', 'chipfg': '#3A0618', 'tag': '#FFE164', 'border': '2px solid #E35B86'}}, 4: {'no': 40, 'name': 'Obsidian / Ice Grey / Racing Red', 'bg': '#111217', 'head': '#DFE5EB', 'pill': '#C8162E', 'pillfg': '#FFFFFF', 'pillshadow': 'rgba(0,0,0,.45)', 'pillhi': 'rgba(255,255,255,.45)', 'pilldark': 'rgba(0,0,0,.28)', 'A': {'bg': '#C8162E', 'term': '#FFFFFF', 'mean': '#FFFFFF', 'sub': '#FFFFFF', 'ko': '#FFFFFF', 'hl': '#DFE5EB', 'hlfg': '#111217', 'line': 'rgba(255,255,255,.4)', 'chip': '#DFE5EB', 'chipfg': '#111217', 'tag': '#FFFFFF', 'border': 'none'}, 'B': {'bg': '#DFE5EB', 'term': '#111217', 'mean': '#B0122A', 'sub': '#111217', 'ko': '#111217', 'hl': '#B0122A', 'hlfg': '#FFFFFF', 'line': 'rgba(17,18,23,.22)', 'chip': '#B0122A', 'chipfg': '#FFFFFF', 'tag': '#B0122A', 'border': 'none'}, 'C': {'bg': '#252833', 'term': '#FFFFFF', 'mean': '#FF7A88', 'sub': '#FFFFFF', 'ko': '#FFFFFF', 'hl': '#FF7A88', 'hlfg': '#111217', 'line': 'rgba(255,255,255,.28)', 'chip': '#FF7A88', 'chipfg': '#111217', 'tag': '#FF7A88', 'border': '2px solid #4A4F61'}}, 5: {'no': 36, 'name': 'Grey / Deep Violet / Gold', 'bg': '#58457C', 'head': '#FFFFFF', 'pill': '#B9A07A', 'pillfg': '#1C1430', 'pillshadow': 'rgba(0,0,0,.45)', 'pillhi': 'rgba(255,255,255,.45)', 'pilldark': 'rgba(0,0,0,.28)', 'A': {'bg': '#B9A07A', 'term': '#1C1430', 'mean': '#1C1430', 'sub': '#1C1430', 'ko': '#1C1430', 'hl': '#3D2E5C', 'hlfg': '#FFFFFF', 'line': 'rgba(28,20,48,.3)', 'chip': '#3D2E5C', 'chipfg': '#FFFFFF', 'tag': '#1C1430', 'border': 'none'}, 'B': {'bg': '#CDCCCD', 'term': '#1C1430', 'mean': '#4A3870', 'sub': '#1C1430', 'ko': '#1C1430', 'hl': '#4A3870', 'hlfg': '#FFFFFF', 'line': 'rgba(28,20,48,.25)', 'chip': '#4A3870', 'chipfg': '#FFFFFF', 'tag': '#4A3870', 'border': 'none'}, 'C': {'bg': '#2A2040', 'term': '#FFFFFF', 'mean': '#D2BC97', 'sub': '#FFFFFF', 'ko': '#FFFFFF', 'hl': '#D2BC97', 'hlfg': '#1C1430', 'line': 'rgba(255,255,255,.28)', 'chip': '#D2BC97', 'chipfg': '#1C1430', 'tag': '#D2BC97', 'border': '2px solid #8A74B4'}}}
PAL.update({int(k):v for k,v in json.load(open(f"{ROOT}/01_news/palettes_extra.json")).items()})
for p in PAL.values(): p["D"] = p["A"]

TERM_HTML = {"2D": "be<br>thwarted by"}
TERM_SIZE = {}
NBSP = []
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
    inner = f"<span class='nw'>{hl}</span>" if len(hl) <= 24 else (head + " " if head else "") + f"<span class='nw'>{words[-1]}</span>"
    return en[:i] + f"<b style=\"{style}\">{inner}</b>" + punct + en[j+len(punct):]

def build(card):
    p = PAL[card]
    items = sorted([e for e in EXP if e["card"] == card], key=lambda e: "ABCD".index(e["slot"]))
    cells = []
    for n, e in enumerate(items, 1):
        s = e["slot"]; c = p[s]; x, y, w, size = POS[s]
        term = TERM_HTML.get(e["id"], e["term"])
        cls = "big" if size == "big" else ("long" if len(e["term"]) >= 9 else "small")
        term = term.replace("~", "<span class='tilde'>~</span>")
        cells.append(f"""
<div class="cell" id="cell{s}" style="left:{x}px;top:{y}px;width:{w}px;background:{c['bg']};border:{c['border']};{'box-sizing:border-box;' if True else ''}">
  <div class="top"><span class="chip" style="background:{c['chip']};color:{c['chipfg']}">{n:02d}</span>
  <span class="tag" style="color:{c['tag']};border-color:{c['tag']}">{e['type']}</span></div>
  <div class="term {cls}" style="color:{c['term']};{TERM_SIZE.get(e['id'],'')}">{term}</div>
  <div class="mean" style="color:{c['mean']}">{glue(e['meaning_ko'])}</div>
  <div class="line" style="background:{c['line']}"></div>
  <div class="en" style="color:{c['sub']}">{example_html(e, c)}</div>
  <div class="ko" style="color:{c['ko']}">{glue(e['example_ko'])}</div>
</div>""")
    html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>card {card:02d}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{background:{p['bg']};font-family:'Noto Sans CJK KR','Noto Sans KR',sans-serif;position:relative}}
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
.handle{{position:absolute;left:0;right:0;top:1588px;text-align:center;font-size:30px;font-weight:800;color:{p['head']};white-space:pre}}
</style></head><body>
<div class="pillwrap"><span class="pill">NEWS ENGLISH</span></div>
<div class="title">뉴스로 배우는 영어 4가지.</div>
{''.join(cells)}
<div class="handle">지나쌤영어  @jina.ssam_english</div>
<script>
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
</script>
</body></html>"""
    path = f"{OUT}/card_{card:02d}.html"
    open(path, "w").write(html)
    return path, items

def chrome(args):
    return subprocess.run(["/opt/pw-browsers/chromium", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                           "--force-device-scale-factor=1", "--window-size=1080,1920"] + args,
                          capture_output=True, text=True, timeout=120)

cards_json = []
allbad = []
for card in [int(x) for x in os.environ.get('CARDS', ','.join(map(str,range(1,21)))).split(',')]:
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
        slots={e["slot"]: e["id"] for e in items},
        html=f"card_{card:02d}.html", png=f"card_{card:02d}.png"))
json.dump(cards_json, open(f"{OUT}/cards.json", "w"), ensure_ascii=False, indent=1)
print("FAILS:", allbad)
