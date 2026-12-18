import datetime as D
start=D.date(2026,12,20); end=D.date(2027,2,28)
hol={D.date(2026,12,25):'성탄절<br>휴강',D.date(2027,1,1):'신정<br>휴강',D.date(2027,2,6):'설 연휴<br>휴강',
     D.date(2027,2,7):'설날<br>휴강',D.date(2027,2,8):'설 연휴<br>휴강',D.date(2027,2,9):'대체공휴일<br>휴강'}
off={D.date(2026,12,26),D.date(2027,1,2)}
def lab(d,first):
    if d.day==1: return f'<span class="mon">{d.month}/1</span>'
    if first: return f'{d.month}/{d.day}'
    return str(d.day)
rows=''
d=start
while d<=end:
    tr='<tr>'
    for i in range(7):
        x=d+D.timedelta(i)
        if x>end: tr+='<td></td>';continue
        if i==0:
            h=hol.get(x)
            tr+=f'<td class="sun{" red" if h else ""}"><div class="dl">{x.month}/{x.day}</div>'+(f'<div class="b hol sm">{h}</div>' if h else '')+'</td>';continue
        cls='';body=''
        if x in hol: cls='red';body=f'<div class="b hol">{hol[x]}</div>'
        elif x in off: cls='gray';body='<div class="b off">보강<br>휴강</div>'
        elif i==6: body='<div class="b bo">보강<br>10:00~2:00</div><div class="b mo">주말 모의고사</div>'
        elif x<D.date(2026,12,28): body='<div class="b reg">정규 수업</div>'
        else: body=f'<div class="b {"sp" if i in(1,3,5) else "te"}">{"특강" if i in(1,3,5) else "테스트"}</div><div class="b reg">정규</div>'
        tr+=f'<td class="{cls}"><div class="d">{lab(x,i==1)}</div>{body}</td>'
    rows+=tr+'</tr>\n'; d+=D.timedelta(7)
html=open('/home/user/-/schedule/tpl.html',encoding='utf-8').read().replace('{{ROWS}}',rows)
open('/home/user/-/schedule/winter-schedule.html','w',encoding='utf-8').write(html)
