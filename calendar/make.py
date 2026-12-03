import calendar
Y=2027
H={(2026,12,25):"성탄절",(1,1):"신정",(2,6):"설 연휴",(2,7):"설날",(2,8):"설 연휴",(2,9):"대체공휴일",
(3,1):"삼일절",(5,5):"어린이날",(5,13):"부처님오신날",(6,6):"현충일",
(8,15):"광복절",(8,16):"대체공휴일",(9,14):"추석 연휴",(9,15):"추석",(9,16):"추석 연휴",
(10,3):"개천절",(10,4):"대체공휴일",(10,9):"한글날",(10,11):"대체공휴일",
(12,25):"성탄절",(12,27):"대체공휴일"}
EN=["","JANUARY","FEBRUARY","MARCH","APRIL","MAY","JUNE","JULY","AUGUST","SEPTEMBER","OCTOBER","NOVEMBER","DECEMBER"]
cal=calendar.Calendar(firstweekday=6)
def mini(y,m):
    if m<1:y,m=y-1,12
    if m>12:y,m=y+1,1
    rows="".join("<tr>"+"".join(f"<td class='{['s','','','','','','t'][i]}'>{d or ''}</td>" for i,d in enumerate(w))+"</tr>" for w in cal.monthdayscalendar(y,m))
    return f"<div class='mini'><b>{y}. {m}</b><table><tr><th class=s>일</th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th class=t>토</th></tr>{rows}</table></div>"
pages=[]
pages.append(f"""<section class='cover'><div class='tiles'><i style='background:#028AB9'>×</i><i style='background:#B34888'>+</i><i style='background:#6B4C93'>=</i><i style='background:#84AC26'>√</i></div>
<div class='slogan'>가능성이 열리는 시간</div><div class='year'>2027</div><div class='ctitle'>채수학 탁상 달력</div>
<div class='cfoot'>채수학교습소 · 010-8677-2263 · 대구 수성구 범어동 261-33 4층 (수성구청역 2번 출구)<br>"수학하는 방법을 가르칩니다"</div></section>""")
for Y,m in [(2026,12)]+[(2027,k) for k in range(1,13)]:
    weeks=cal.monthdatescalendar(Y,m)
    cells=""
    for w in weeks:
        for i,d in enumerate(w):
            if d.month!=m: cells+="<div class='c out'></div>";continue
            hn=H.get((Y,m,d.day),"") if Y==2026 else H.get((m,d.day),"")
            cls="s" if (i==0 or hn) else ("t" if i==6 else "")
            cells+=f"<div class='c'><span class='n {cls}'>{d.day}</span><span class='hn'>{hn}</span></div>"
    pages.append(f"""<section class='pg'><header><div class='mon'>{m}</div><div class='mt'><div class='yr'>{Y}</div><div class='en'>{EN[m]}</div></div>
<div class='minis'>{mini(Y,m-1)}{mini(Y,m+1)}</div><div class='logo'><span>채수학</span><div class='tiles sm'><i style='background:#028AB9'>×</i><i style='background:#B34888'>+</i><i style='background:#6B4C93'>=</i><i style='background:#84AC26'>√</i></div></div></header>
<div class='dow'><div class='s'>일</div><div>월</div><div>화</div><div>수</div><div>목</div><div>금</div><div class='t'>토</div></div>
<div class='grid' style='grid-template-rows:repeat({len(weeks)},1fr)'>{cells}</div>
<footer>채수학교습소 | 010-8677-2263 | "수학하는 방법을 가르칩니다"</footer></section>""")
css="""@page{size:257mm 182mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans KR',sans-serif;color:#222;background:#fff}
section{width:257mm;height:182mm;page-break-after:always;overflow:hidden;position:relative}
.pg{padding:8mm 10mm 6mm;display:flex;flex-direction:column}
header{display:flex;align-items:center;gap:5mm;border-bottom:1.2mm solid #84AC26;padding-bottom:2.5mm}
.mon{font-size:58pt;font-weight:900;color:#5E7D1B;line-height:.9}
.mt .yr{font-size:15pt;font-weight:700;color:#555252}.mt .en{font-size:12pt;font-weight:700;letter-spacing:2px;color:#84AC26}
.minis{margin-left:auto;display:flex;gap:4mm}
.mini b{font-size:7pt;color:#555252}.mini table{border-collapse:collapse;font-size:6pt}
.mini td,.mini th{width:4.2mm;text-align:center;line-height:1.25;color:#555}
.mini .s{color:#E72827}.mini .t{color:#028AB9}
.logo{display:flex;align-items:center;gap:1.5mm;border:.6mm solid #555252;padding:1mm 2mm;margin-left:3mm}
.logo span{font-weight:900;font-size:13pt;color:#555252}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:1px}
.tiles i{font-style:normal;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.tiles.sm i{width:3.6mm;height:3.6mm;font-size:6.5pt}
.dow{display:grid;grid-template-columns:repeat(7,1fr);text-align:center;font-weight:700;font-size:12pt;padding:1.5mm 0;background:#F1F6E4;margin-top:2mm;color:#555252}
.s{color:#E72827!important}.t{color:#028AB9!important}
.grid{flex:1;display:grid;grid-template-columns:repeat(7,1fr);border-left:.3mm solid #ccd5b8;border-top:.3mm solid #ccd5b8}
.c{border-right:.3mm solid #ccd5b8;border-bottom:.3mm solid #ccd5b8;padding:1mm 2mm;display:flex;flex-direction:column}
.c.out{background:#fafafa}
.n{font-size:28pt;font-weight:700;line-height:1;color:#222}
.hn{font-size:8pt;color:#E72827;font-weight:700;margin-top:.5mm}
footer{text-align:right;font-size:7pt;color:#888;padding-top:1.5mm}
.cover{display:flex;flex-direction:column;align-items:center;justify-content:center;background:#F1F6E4;border:3mm solid #84AC26}
.cover .tiles i{width:13mm;height:13mm;font-size:22pt}
.slogan{color:#E72827;font-weight:700;font-size:14pt;margin-top:6mm}
.year{font-size:110pt;font-weight:900;color:#5E7D1B;line-height:1}
.ctitle{font-size:22pt;font-weight:900;color:#555252}
.cfoot{position:absolute;bottom:8mm;text-align:center;font-size:8.5pt;color:#555252;line-height:1.6}"""
open("calendar.html","w").write(f"""<!doctype html><html><head><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&display=block" rel=stylesheet><style>{css}</style></head><body>{''.join(pages)}</body></html>""")
