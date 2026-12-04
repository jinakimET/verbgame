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
 11: _p(11, "Jet Black / Hot Pink / Chartreuse", "#0B0B0B", "#F6F6F0", "#FF2DA8", "#0B0B0B",
       "rgba(0,0,0,.70)", "rgba(255,255,255,.45)", "rgba(130,0,70,.50)",
       _c("#FF2DA8", "#0B0B0B", "#0B0B0B", "#0B0B0B", "#0B0B0B", "#0B0B0B", "#FFFFFF", "rgba(11,11,11,.35)", "#0B0B0B", "#FFFFFF", "#0B0B0B"),
       _c("#D4FF3F", "#0B0B0B", "#A8005F", "#0B0B0B", "#2A2A12", "#A8005F", "#FFFFFF", "rgba(11,11,11,.24)", "#A8005F", "#FFFFFF", "#A8005F"),
       _c("#1C1C1C", "#FFFFFF", "#D4FF3F", "#F2F2EA", "#CFCFC0", "#D4FF3F", "#0B0B0B", "rgba(242,242,234,.28)", "#D4FF3F", "#0B0B0B", "#D4FF3F", "2px solid #3A3A3A")),
 12: _p(12, "Lavender / Chartreuse / Tomato Red", "#CBB3E8", "#1E1530", "#CF3626", "#FFFFFF",
       "rgba(40,20,80,.45)", "rgba(255,255,255,.45)", "rgba(100,10,0,.50)",
       _c("#CF3626", "#FFFFFF", "#F6FFB8", "#FFFFFF", "#FFFFFF", "#D4FF3F", "#1E1530", "rgba(255,255,255,.40)", "#D4FF3F", "#1E1530", "#FFFFFF"),
       _c("#D4FF3F", "#1E1530", "#B3281A", "#1E1530", "#3A3A1A", "#B3281A", "#FFFFFF", "rgba(30,21,48,.24)", "#B3281A", "#FFFFFF", "#B3281A"),
       _c("#1E1530", "#FFFFFF", "#D4FF3F", "#F4EEFA", "#CBB3E8", "#D4FF3F", "#1E1530", "rgba(244,238,250,.28)", "#D4FF3F", "#1E1530", "#D4FF3F", "2px solid #4A3A6A")),
 13: _p(13, "Emerald Green / Warm Ivory / Vermilion", "#046A38", "#F9EBD7", "#E34222", "#140804",
       "rgba(0,20,10,.55)", "rgba(255,255,255,.40)", "rgba(120,20,0,.50)",
       _c("#E34222", "#140804", "#140804", "#140804", "#140804", "#140804", "#F9EBD7", "rgba(20,8,4,.35)", "#140804", "#F9EBD7", "#140804"),
       _c("#F9EBD7", "#04331B", "#BE2E0F", "#04331B", "#3A3F2E", "#BE2E0F", "#FFFFFF", "rgba(4,51,27,.24)", "#BE2E0F", "#FFFFFF", "#BE2E0F"),
       _c("#04331B", "#F9EBD7", "#FF8A66", "#F9EBD7", "#D2C6B2", "#FF8A66", "#04331B", "rgba(249,235,215,.28)", "#FF8A66", "#04331B", "#FF8A66", "2px solid #0F5A36")),
}
