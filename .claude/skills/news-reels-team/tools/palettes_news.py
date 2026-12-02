# news-bento-card 팔레트 라이브러리 번호 -> 카드 색 (뉴스에서 듣는 영어 시리즈). 역할: bg / A·D 강조 / B 종이 / C 어두운 칸
def _p(no, name, bg, head, pill, pillfg, shadow, hi, dark, A, B, C):
    return dict(no=no, name=name, bg=bg, head=head, pill=pill, pillfg=pillfg, pillshadow=shadow, pillhi=hi, pilldark=dark, A=A, B=B, C=C)
def _c(bg, term, mean, sub, ko, hl, hlfg, line, chip, chipfg, tag, border="none"):
    return dict(bg=bg, term=term, mean=mean, sub=sub, ko=ko, hl=hl, hlfg=hlfg, line=line, chip=chip, chipfg=chipfg, tag=tag, border=border)

PALS = {
 7: _p(7, "Charcoal / Warm White / Performance Orange", "#121212", "#FDF9EA", "#FE5105", "#121212",
       "rgba(0,0,0,.70)", "rgba(255,255,255,.40)", "rgba(120,30,0,.50)",
       _c("#FE5105", "#121212", "#121212", "#121212", "#121212", "#121212", "#FDF9EA", "rgba(18,18,18,.35)", "#121212", "#FDF9EA", "#121212"),
       _c("#FDF9EA", "#121212", "#B93700", "#121212", "#33302A", "#B93700", "#FFFFFF", "rgba(18,18,18,.22)", "#B93700", "#FFFFFF", "#B93700"),
       _c("#222222", "#FDF9EA", "#FE5105", "#FDF9EA", "#D6D2C4", "#FE5105", "#121212", "rgba(253,249,234,.28)", "#FE5105", "#121212", "#FE5105", "2px solid #454545")),
 8: _p(8, "Spruce Green / Tennis Yellow / Court Green", "#17411B", "#F6FAE8", "#ECF665", "#0B2A10",
       "rgba(0,0,0,.55)", "rgba(255,255,255,.55)", "rgba(90,100,0,.45)",
       _c("#ECF665", "#0B2A10", "#17411B", "#0B2A10", "#0B2A10", "#17411B", "#ECF665", "rgba(11,42,16,.32)", "#17411B", "#ECF665", "#17411B"),
       _c("#F6FAE8", "#0B2A10", "#0B7A30", "#0B2A10", "#2E4A33", "#0B7A30", "#FFFFFF", "rgba(11,42,16,.22)", "#0B7A30", "#FFFFFF", "#0B7A30"),
       _c("#0B2A10", "#F6FAE8", "#2BC25E", "#F6FAE8", "#C9DCC3", "#2BC25E", "#0B2A10", "rgba(246,250,232,.28)", "#2BC25E", "#0B2A10", "#2BC25E", "2px solid #1E5A26")),
 9: _p(9, "Midnight Navy / Soft Blue / Coral Orange", "#002941", "#B6DFED", "#FD6E6E", "#002941",
       "rgba(0,10,25,.60)", "rgba(255,255,255,.50)", "rgba(140,30,30,.45)",
       _c("#FD6E6E", "#002941", "#002941", "#002941", "#002941", "#002941", "#FFFFFF", "rgba(0,41,65,.32)", "#002941", "#FFFFFF", "#002941"),
       _c("#B6DFED", "#002941", "#A82F2F", "#002941", "#1F4663", "#A82F2F", "#FFFFFF", "rgba(0,41,65,.24)", "#A82F2F", "#FFFFFF", "#A82F2F"),
       _c("#0A3D5E", "#FFFFFF", "#FF8585", "#F2F8FB", "#BFD9E6", "#FF8585", "#002941", "rgba(242,248,251,.28)", "#FF8585", "#002941", "#FF8585", "2px solid #1D5A82")),
}
