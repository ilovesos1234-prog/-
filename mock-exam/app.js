/* 채수학 토요 누적 모의고사 - 화면 (시험지 인쇄 · 자동 채점 · 분석표 · 엑셀) */
(function () {
  const $ = s => document.querySelector(s);
  const main = $('#main');
  /* 주차별 시험 날짜 (2/6 설 연휴 휴강) — 바꾸려면 여기만 고치면 됨 */
  const DATES = ['1/9', '1/16', '1/23', '1/30', '2/13', '2/20', '2/27', '3/6'];
  const STORE = 'chaemath-mock-2027';
  /* 회차별 채쌤 한마디 */
  const SSAM = [
    '첫 모의고사, 점수보다 끝까지 풀어 본 게 더 중요해요. 오늘 시작한 너를 칭찬해!',
    '틀린 문제는 실력이 자라는 자리예요. 다시 풀어 보면 내 것이 됩니다.',
    '지난 단원이 다시 나와도 당황하지 마세요. 반복할수록 손이 먼저 기억해요.',
    '풀이를 차근차근 쓰는 습관이 실수를 줄여요. 답보다 과정을 믿어 보자!',
    '절반을 지나왔어요. 지난주의 나보다 한 문제 더 맞히면 그걸로 충분해요.',
    '어려운 문제 앞에서 멈추지 말고 ☆ 표시하고 넘어가기! 시간 관리도 실력이에요.',
    '총정리는 나를 점검하는 시간이에요. 약한 단원을 찾으면 그게 바로 수확!',
    '8번의 도전을 끝까지 해낸 너, 정말 대단해요. 이제 새 학기도 자신 있게!',
  ];
  const db = { load() { try { return JSON.parse(localStorage.getItem(STORE)) || { recs: [] }; } catch (e) { return { recs: [] }; } }, save(d) { localStorage.setItem(STORE, JSON.stringify(d)); } };
  let data = db.load();
  const grades = () => CM.order.slice().sort();
  const state = { g: grades()[0] || 'g08', w: 1, L: 3, s: 'A' };
  if (CM.grades.g08) state.g = 'g08';

  const opt = (v, t, sel) => `<option value="${v}" ${String(v) === String(sel) ? 'selected' : ''}>${t}</option>`;
  function pickers(id, extra = '') {
    const def = CM.grades[state.g];
    return `<div class="row">
      <label>학년</label><select id="${id}g">${grades().map(k => opt(k, CM.grades[k].label, state.g)).join('')}</select>
      <label>주차</label><select id="${id}w">${[1, 2, 3, 4, 5, 6, 7, 8].map(w => opt(w, `${w}주 (${DATES[w - 1]}) ${CM.weekInfo(def, w).label}`, state.w)).join('')}</select>
      <label>단계</label><select id="${id}L">${[1, 2, 3, 4, 5].map(L => opt(L, `${L}단계 ${CM.LEVELS[L]}`, state.L)).join('')}</select>
      <label>세트</label><select id="${id}s">${CM.SETS.map(s => opt(s, s + '세트', state.s)).join('')}</select>${extra}</div>`;
  }
  function bindPickers(id, cb) {
    ['g', 'w', 'L', 's'].forEach(k => { const el = $('#' + id + k); if (el) el.onchange = () => { state[k] = k === 'g' || k === 's' ? el.value : +el.value; cb(); }; });
  }
  const testOf = () => CM.build(state.g, state.w, state.L, state.s);

  /* ---------------- ① 시험지 ---------------- */
  function headHTML(t, title) {
    return `<div class="ehead"><img src="chaemath-logo.png"><div class="tt"><div class="s">2027 채수학 토요 누적 모의고사 · ${t.week}회차</div><div class="m">${title}</div></div>
      <div class="nm">날짜 : ____월 ____일<br>이름 : ____________<br>점수 : ______ / 100</div></div>
      <div class="einfo"><span>${CM.grades[t.grade].label}</span><span>범위 ${t.range}</span><span>${t.level}단계 (${CM.LEVELS[t.level]})</span><span>${t.set}세트</span><span>25문항 · 50분 · 문항당 4점</span></div>`;
  }
  function examHTML(t, T = false) {
    const qHTML = it => {
      const txt = it.choices.map(c => c.replace(/<[^>]+>/g, ''));
      const maxLen = Math.max(...txt.map(c => c.length)); const tall = it.choices.some(c => /class="fr"|<svg/.test(c));
      const cols = it.choices.some(c => /<svg/.test(c)) ? 2 : maxLen <= 4 ? 5 : maxLen <= 8 ? 3 : maxLen <= 14 ? 2 : 1;
      return `<div class="q5"><div class="qt"><b>${it.no}.</b><div>${it.q}</div></div><div class="ch5" style="grid-template-columns:repeat(${cols},1fr)">${it.choices.map((c, i) => `<div class="${T && i + 1 === it.ans ? 'hit' : ''}">${CM.CIRC[i]} ${c}</div>`).join('')}</div>${T ? `<div class="sol">${it.e}<div class="solA">답 ${CM.CIRC[it.ans - 1]}</div>${it.t ? `<div class="tip">💡 팁 · 공식 &nbsp;${it.t}</div>` : ''}</div>` : ''}</div>`;
    };
    let h = '';
    for (let p = 0; p < 5; p++) {
      const head = p === 0 ? headHTML(t, T ? '교사용 손풀이' : '수학 영역 문제지') : `<div class="ehead small"><span>${CM.grades[t.grade].name} · ${t.week}회차 · ${t.level}단계 ${t.set}세트</span><span>${p * 5 + 1}~${p * 5 + 5}번</span></div>`;
      const five = t.items.slice(p * 5, p * 5 + 5).map(qHTML);
      h += `<div class="page qpage ${T ? 'teacher' : ''}">${head}<div class="q2col"><div class="colL">${five.slice(0, 3).join('')}</div><div class="colR">${five.slice(3).join('')}</div></div><div class="efoot">채수학교습소 · 010-8677-2263 · ${p + 1} / 6</div></div>`;
    }
    const grid = Array.from({ length: 25 }, (_, i) => `<div class="abox"><b>${i + 1}</b><span>${T ? `<em class="hand">${CM.CIRC[t.items[i].ans - 1]}</em>` : ''}</span><i>○ ✕</i></div>`).join('');
    h += `<div class="page qpage ${T ? 'teacher' : ''}"><div class="ehead small"><span>${CM.grades[t.grade].name} · ${t.week}회차 · ${t.level}단계 ${t.set}세트</span><span>활용법 · 답 적는 곳</span></div>
      <h2 class="h6">📌 모의고사 활용법</h2>
      <table class="how"><tr><td><span class="nb">1</span></td><td><b>50분</b> 시간을 재고 혼자 풀어요. 모르는 문제는 <b>☆ 표시</b>하고 넘어가요.</td></tr>
      <tr><td><span class="nb">2</span></td><td>문제지 빈칸에 <b>풀이 과정</b>을 꼭 적어요. 답만 쓰지 않아요.</td></tr>
      <tr><td><span class="nb">3</span></td><td>다 풀면 아래 <b>답 적는 곳</b>에 번호를 옮겨 적고 제출해요.</td></tr>
      <tr><td><span class="nb">4</span></td><td>채점 후 틀린 문제는 <b>풀이를 다시 써서</b> 선생님께 확인받아요.</td></tr>
      <tr><td><span class="nb">5</span></td><td>다음 주 시험에는 <b>지난 단원이 다시</b> 나와요. 틀린 단원을 복습해요.</td></tr>
      <tr><td><span class="nb">6</span></td><td><b>분석표</b>로 단원별 정답률과 점수 변화를 확인해요.</td></tr></table>
      <div class="plan"><div class="pl"><b>A · B · C 세트</b>같은 범위를 숫자만 바꾼 3가지 시험지예요.<br>A로 실전 → B로 다시 풀기 → C로 마무리 점검.</div>
        <div class="pl"><b>1년 5회 반복</b>8회차(1단원 → 누적 → 총정리) 과정을<br><em>1년 동안 5회 반복</em>하여 모의고사를 시행합니다.</div></div>
      <h2 class="h6">✏️ 답 적는 곳</h2>
      <div class="nmrow"><span>날짜 : ___월 ___일</span><span>이름 : ____________</span><span>푼 시간 : _____ 분</span><span>점수 : ______ / 100</span></div>
      <div class="agrid">${grid}</div>
      <p class="hint" style="margin-top:6px">답 칸에는 ①~⑤ 번호를 적어요. ○ ✕ 칸은 채점할 때 표시해요.</p>
      <div class="memo"><b>틀린 문제 다시 풀기 :</b> ____________________ &nbsp; <b>어려웠던 단원 :</b> ____________________</div>
      <div class="ssam"><b>💬 채쌤 한마디</b>${SSAM[(t.week - 1) % SSAM.length]}</div>
      <div class="efoot">채수학교습소 · 010-8677-2263 · 6 / 6</div></div>`;
    return h;
  }
  function sheetHTML(t) {
    const col = s => `<table><tr><th>번호</th><th>답 란</th></tr>${Array.from({ length: 13 }, (_, i) => s + i).filter(n => n <= 25).map(n => `<tr><td><b>${n}</b></td><td>${[1, 2, 3, 4, 5].map(k => `<span class="bub">${k}</span>`).join('')}</td></tr>`).join('')}</table>`;
    return `<div class="page ans-sheet">${headHTML(t, '답안지')}<p class="hint">답은 한 문항에 하나만, 동그라미를 까맣게 칠하세요.</p><div style="display:flex;gap:20px"><div style="flex:1">${col(1)}</div><div style="flex:1">${col(14)}</div></div>
      <p style="margin-top:20px;font-weight:700;color:#5E7D1B">오늘 어려웠던 문제 번호 : ______________________</p><div class="efoot">채수학교습소 · 010-8677-2263</div></div>`;
  }
  function keyHTML(t) {
    return `<div class="page">${headHTML(t, '정답표 (선생님용)')}<table class="t"><tr><th>번호</th><th>정답</th><th>단원</th><th>번호</th><th>정답</th><th>단원</th></tr>
      ${Array.from({ length: 13 }, (_, i) => { const a = t.items[i], b = t.items[i + 13]; return `<tr><td>${a.no}</td><td class="ok">${CM.CIRC[a.ans - 1]}</td><td>${a.unitName}</td>${b ? `<td>${b.no}</td><td class="ok">${CM.CIRC[b.ans - 1]}</td><td>${b.unitName}</td>` : '<td></td><td></td><td></td>'}</tr>`; }).join('')}</table>
      <p class="hint" style="margin-top:12px">빠른 입력용 정답: <b>${t.key.join('')}</b></p><div class="efoot">채수학교습소 · 010-8677-2263</div></div>`;
  }
  function allKeysHTML() {
    const def = CM.grades[state.g];
    let h = `<div class="page"><div class="ehead"><img src="chaemath-logo.png"><div class="tt"><div class="s">2027 채수학 토요 누적 모의고사</div><div class="m">${def.label} 전체 정답표</div></div><div></div></div>`;
    for (let w = 1; w <= 8; w++) {
      h += `<h3 style="color:#5E7D1B;margin:10px 0 4px">${w}주 (${DATES[w - 1]}) · ${CM.weekInfo(def, w).label}</h3><table class="t" style="font-size:12px"><tr><th>단계/세트</th>${Array.from({ length: 25 }, (_, i) => `<th>${i + 1}</th>`).join('')}</tr>`;
      for (let L = 1; L <= 5; L++) for (const s of CM.SETS) { const t = CM.build(state.g, w, L, s); h += `<tr><td>${L}단계 ${s}</td>${t.key.map(k => `<td>${k}</td>`).join('')}</tr>`; }
      h += '</table>'; if (w === 4) h += `<div class="efoot">채수학교습소 · 010-8677-2263</div></div><div class="page">`;
    }
    return h + `<div class="efoot">채수학교습소 · 010-8677-2263</div></div>`;
  }
  function renderExam(mode = 'exam') {
    let body = '', t;
    try { t = testOf(); } catch (e) { body = `<div class="panel">이 학년 문제가 아직 준비 중입니다. (${e.message})</div>`; }
    if (t) body = mode === 'exam' ? examHTML(t) : mode === 'teacher' ? examHTML(t, true) : mode === 'sheet' ? sheetHTML(t) : mode === 'key' ? keyHTML(t) : mode === 'all' ? examHTML(t) + sheetHTML(t) + keyHTML(t) : allKeysHTML();
    main.innerHTML = `<div class="panel noprint">${pickers('e')}
      <div class="row" style="margin-top:10px"><button class="btn ${mode === 'exam' ? '' : 'line'}" data-m="exam">문제지</button><button class="btn ${mode === 'teacher' ? '' : 'line'}" data-m="teacher">교사용 손풀이</button><button class="btn ${mode === 'sheet' ? '' : 'line'}" data-m="sheet">답안지</button><button class="btn ${mode === 'key' ? '' : 'line'}" data-m="key">정답표</button><button class="btn ${mode === 'all' ? '' : 'line'}" data-m="all">문제지+답안지+정답표</button><button class="btn ${mode === 'allkeys' ? '' : 'line'}" data-m="allkeys">이 학년 전체 정답표</button><button class="btn" onclick="print()">🖨 인쇄 / PDF 저장</button></div>
      <p class="hint">같은 학년·주차·단계·세트는 언제 열어도 같은 시험지가 나옵니다. 인쇄 창에서 'PDF로 저장'을 고르면 파일로 저장됩니다.</p></div>${body}`;
    bindPickers('e', () => renderExam(mode));
    main.querySelectorAll('[data-m]').forEach(b => b.onclick = () => renderExam(b.dataset.m));
  }

  /* ---------------- ② 채점 ---------------- */
  let marks = Array(25).fill(0);
  function students(g) { return [...new Set(data.recs.filter(r => r.g === g).map(r => r.name))].sort(); }
  function renderGrade() {
    let t; try { t = testOf(); } catch (e) { main.innerHTML = `<div class="panel">${pickers('c')}<p>이 학년 문제가 아직 준비 중입니다.</p></div>`; bindPickers('c', renderGrade); return; }
    const recs = data.recs.filter(r => r.id === t.id);
    main.innerHTML = `<div class="panel">${pickers('c')}</div>
      <div class="panel"><div class="row"><label>학생 이름</label><input type="text" id="nm" list="nmlist" placeholder="이름"><datalist id="nmlist">${students(state.g).map(n => `<option value="${n}">`).join('')}</datalist>
        <label>답 빠르게 입력</label><input type="text" id="fast" maxlength="25" placeholder="예) 1352413… (25자리)" style="width:260px;letter-spacing:2px"></div>
        <p class="hint">숫자 25개를 이어서 입력하거나, 아래 동그라미를 눌러 고르세요. 빈 문항은 0.</p>
        <div class="omr" id="omr"></div>
        <div class="row" style="margin-top:14px"><div id="live" class="big">0점</div><button class="btn" id="save">저장</button><button class="btn gray" id="clr">지우기</button></div>
        <div id="unitres" style="margin-top:8px"></div></div>
      <div class="panel"><h3 style="margin:0 0 8px;color:#5E7D1B">이 시험 채점 기록 (${recs.length}명)</h3>
        <table class="t"><tr><th>이름</th><th>점수</th><th>맞힌 수</th><th>틀린 문항</th><th>날짜</th><th></th></tr>
        ${recs.map(r => { const gr = CM.grade(t, r.ans); return `<tr><td>${r.name}</td><td><b>${gr.score}</b></td><td>${gr.correct}/25</td><td style="text-align:left">${gr.res.filter(x => !x.ok).map(x => x.no).join(', ')}</td><td>${r.date}</td><td><button class="btn line" data-load="${r.ts}">불러오기</button> <button class="btn red" data-del="${r.ts}">삭제</button></td></tr>`; }).join('')}</table></div>`;
    bindPickers('c', () => { marks = Array(25).fill(0); renderGrade(); });
    const draw = () => {
      const gr = CM.grade(t, marks);
      $('#omr').innerHTML = t.items.map((it, i) => `<div class="r ${marks[i] && !gr.res[i].ok ? 'wrong' : ''}"><b class="${marks[i] ? (gr.res[i].ok ? 'ok' : 'no') : ''}">${i + 1}</b>${[1, 2, 3, 4, 5].map(k => `<span data-i="${i}" data-k="${k}" class="${marks[i] === k ? 'sel' : ''} ${marks[i] && !gr.res[i].ok && k === it.ans ? 'key' : ''}">${k}</span>`).join('')}</div>`).join('');
      $('#live').textContent = gr.score + '점';
      $('#unitres').innerHTML = Object.entries(gr.byUnit).map(([u, v]) => `<span class="hint" style="margin-right:12px">${t.units[u]} <b>${v.ok}/${v.n}</b></span>`).join('');
      $('#omr').querySelectorAll('span').forEach(s => s.onclick = () => { const i = +s.dataset.i, k = +s.dataset.k; marks[i] = marks[i] === k ? 0 : k; $('#fast').value = marks.join('').replace(/0+$/, ''); draw(); });
    };
    $('#fast').oninput = e => { const v = e.target.value.replace(/[^0-5]/g, ''); marks = Array.from({ length: 25 }, (_, i) => +(v[i] || 0)); draw(); };
    $('#clr').onclick = () => { marks = Array(25).fill(0); $('#fast').value = ''; draw(); };
    $('#save').onclick = () => {
      const name = $('#nm').value.trim(); if (!name) return alert('학생 이름을 입력하세요.');
      data.recs = data.recs.filter(r => !(r.id === t.id && r.name === name));
      data.recs.push({ ts: Date.now(), id: t.id, g: t.grade, w: t.week, L: t.level, s: t.set, name, ans: marks.slice(), date: new Date().toLocaleDateString('ko-KR') });
      db.save(data); marks = Array(25).fill(0); renderGrade();
    };
    main.querySelectorAll('[data-del]').forEach(b => b.onclick = () => { if (confirm('삭제할까요?')) { data.recs = data.recs.filter(r => String(r.ts) !== b.dataset.del); db.save(data); renderGrade(); } });
    main.querySelectorAll('[data-load]').forEach(b => b.onclick = () => { const r = data.recs.find(r => String(r.ts) === b.dataset.load); marks = r.ans.slice(); $('#nm').value = r.name; $('#fast').value = marks.join(''); draw(); });
    draw();
  }

  /* ---------------- ③ 분석표 ---------------- */
  const pct = (a, b) => (b ? Math.round(a / b * 100) : 0);
  function lineChart(vals, w = 640, h = 220) {
    const pts = vals.map((v, i) => v == null ? null : [50 + i * (w - 80) / 7, h - 30 - v / 100 * (h - 60)]);
    let s = '';
    for (let v = 0; v <= 100; v += 20) { const y = h - 30 - v / 100 * (h - 60); s += `<line x1="40" y1="${y}" x2="${w - 20}" y2="${y}" stroke="#eee"/><text x="10" y="${y + 4}" font-size="11" fill="#777">${v}</text>`; }
    for (let i = 0; i < 8; i++) s += `<text x="${50 + i * (w - 80) / 7 - 10}" y="${h - 8}" font-size="12">${i + 1}주</text>`;
    const p = pts.filter(Boolean); if (p.length > 1) s += `<polyline points="${p.map(q => q.join(',')).join(' ')}" fill="none" stroke="#84AC26" stroke-width="3"/>`;
    pts.forEach((q, i) => { if (q) s += `<circle cx="${q[0]}" cy="${q[1]}" r="5" fill="#5E7D1B"/><text x="${q[0] - 8}" y="${q[1] - 10}" font-size="13" font-weight="700">${vals[i]}</text>`; });
    return `<svg width="${w}" height="${h}">${s}</svg>`;
  }
  function barChart(rows, w = 640) {
    const cols = ['#028AB9', '#B34888', '#6B4C93', '#84AC26', '#028AB9', '#B34888'];
    let s = '', y = 6;
    rows.forEach((r, i) => { const bw = (w - 260) * r.v / 100; s += `<text x="0" y="${y + 16}" font-size="13">${r.name}</text><rect x="200" y="${y}" width="${w - 260}" height="22" fill="#f1f1f1" rx="4"/><rect x="200" y="${y}" width="${bw}" height="22" fill="${cols[i % 6]}" rx="4"/><text x="${205 + Math.max(bw, 0)}" y="${y + 16}" font-size="13" font-weight="700">${r.v}%</text>`; y += 32; });
    return `<svg width="${w}" height="${y}">${s}</svg>`;
  }
  function renderReport() {
    const g = state.g, def = CM.grades[g]; const recs = data.recs.filter(r => r.g === g);
    const names = students(g); const sel = state.stu && names.includes(state.stu) ? state.stu : names[0];
    const scoreOf = r => CM.grade(CM.build(r.g, r.w, r.L, r.s), r.ans);
    let table = `<table class="t"><tr><th>이름</th>${[1, 2, 3, 4, 5, 6, 7, 8].map(w => `<th>${w}주</th>`).join('')}<th>평균</th></tr>`;
    names.forEach(n => { const sc = [1, 2, 3, 4, 5, 6, 7, 8].map(w => { const r = recs.filter(r => r.name === n && r.w === w).pop(); return r ? scoreOf(r).score : null; }); const v = sc.filter(x => x != null); table += `<tr><td><a href="#" data-stu="${n}">${n}</a></td>${sc.map(x => `<td>${x ?? ''}</td>`).join('')}<td><b>${v.length ? Math.round(v.reduce((a, b) => a + b) / v.length) : ''}</b></td></tr>`; });
    table += '</table>';
    let rep = '<p class="hint">채점 기록이 있으면 학생별 분석표가 나옵니다.</p>';
    if (sel) {
      const mine = recs.filter(r => r.name === sel).sort((a, b) => a.w - b.w);
      const sc = [1, 2, 3, 4, 5, 6, 7, 8].map(w => { const r = mine.filter(r => r.w === w).pop(); return r ? scoreOf(r).score : null; });
      const uu = def.units.map(() => ({ n: 0, ok: 0 }));
      mine.forEach(r => { const gr = scoreOf(r); Object.entries(gr.byUnit).forEach(([u, v]) => { uu[u].n += v.n; uu[u].ok += v.ok; }); });
      const last = mine[mine.length - 1]; const lg = last && scoreOf(last); const lt = last && CM.build(last.g, last.w, last.L, last.s);
      const weak = def.units.map((u, i) => ({ name: u.name, v: pct(uu[i].ok, uu[i].n), n: uu[i].n })).filter(x => x.n).sort((a, b) => a.v - b.v)[0];
      rep = `<div class="page report">${`<div class="ehead"><img src="chaemath-logo.png"><div class="tt"><div class="s">2027 채수학 토요 누적 모의고사</div><div class="m">${sel} 학생 분석표</div></div><div class="nm">${def.label}<br>응시 ${mine.length}회</div></div>`}
        <h2>📈 주차별 점수</h2>${lineChart(sc)}
        <h2>📊 단원별 정답률 (누적)</h2>${barChart(def.units.map((u, i) => ({ name: u.name, v: pct(uu[i].ok, uu[i].n) })).filter((x, i) => uu[i].n))}
        ${lg ? `<h2>📝 최근 시험 (${last.w}주 · ${last.L}단계 ${last.s}세트) : ${lg.score}점</h2>
        <table class="t"><tr><th>틀린 문항</th><th>단원</th><th>학생 답</th><th>정답</th></tr>${lg.res.filter(x => !x.ok).map(x => `<tr><td>${x.no}번</td><td>${lt.items[x.no - 1].unitName}</td><td>${x.mark || '-'}</td><td class="ok">${x.ans}</td></tr>`).join('') || '<tr><td colspan="4">모두 맞혔어요! 👏</td></tr>'}</table>` : ''}
        ${weak ? `<h2>💡 선생님 한마디</h2><p style="font-size:15px;border:2px solid #84AC26;border-radius:10px;padding:10px;min-height:60px" contenteditable="true">가장 보완이 필요한 단원은 <b>${weak.name}</b>(정답률 ${weak.v}%)입니다. 다음 주에는 이 단원을 한 번 더 복습하겠습니다.</p>` : ''}
        <div class="efoot">채수학교습소 | 010-8677-2263 | "수학하는 방법을 가르칩니다"</div></div>`;
    }
    // 문항 분석
    let item = '';
    try {
      const t = testOf(); const rs = data.recs.filter(r => r.id === t.id);
      if (rs.length) {
        const rate = t.items.map((it, i) => pct(rs.filter(r => Number(r.ans[i]) === it.ans).length, rs.length));
        item = `<h3 style="color:#5E7D1B">문항별 정답률 — ${t.week}주 ${t.level}단계 ${t.set}세트 (${rs.length}명)</h3><svg width="1000" height="190">${rate.map((v, i) => `<rect x="${10 + i * 39}" y="${160 - v * 1.4}" width="28" height="${v * 1.4}" fill="${v < 50 ? '#E72827' : '#84AC26'}" rx="3"/><text x="${12 + i * 39}" y="${154 - v * 1.4}" font-size="11">${v}</text><text x="${16 + i * 39}" y="178" font-size="11">${i + 1}</text>`).join('')}</svg><p class="hint">빨간 막대 = 정답률 50% 미만 (다시 설명할 문항)</p>`;
      } else item = '<p class="hint">위에서 고른 시험의 채점 기록이 없습니다.</p>';
    } catch (e) { }
    main.innerHTML = `<div class="panel noprint">${pickers('r')}<div class="row" style="margin-top:8px"><label>학생</label><select id="stu">${names.map(n => opt(n, n, sel)).join('')}</select><button class="btn" onclick="print()">🖨 분석표 인쇄</button></div></div>
      <div class="panel noprint"><h3 style="margin:0 0 8px;color:#5E7D1B">${def.label} 주차별 점수표</h3>${table}${item}</div>${rep}`;
    bindPickers('r', renderReport);
    const st = $('#stu'); if (st) st.onchange = () => { state.stu = st.value; renderReport(); };
    main.querySelectorAll('[data-stu]').forEach(a => a.onclick = e => { e.preventDefault(); state.stu = a.dataset.stu; renderReport(); });
  }

  /* ---------------- ④ 엑셀·백업 ---------------- */
  function download(name, text, type) { const b = new Blob([text], { type }); const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name; a.click(); }
  function renderData() {
    main.innerHTML = `<div class="panel"><h3 style="color:#5E7D1B;margin-top:0">엑셀로 내보내기</h3><p class="hint">모든 채점 기록을 엑셀에서 열 수 있는 파일(.csv)로 저장합니다. 문항별 O/X, 단원별 맞힌 수가 들어갑니다.</p><button class="btn" id="csv">엑셀 파일 저장</button></div>
      <div class="panel"><h3 style="color:#5E7D1B;margin-top:0">백업 / 다른 컴퓨터로 옮기기</h3><p class="hint">채점 기록은 이 브라우저에만 저장됩니다. 주마다 백업 파일을 받아 두세요.</p>
      <div class="row"><button class="btn" id="bk">백업 파일 저장</button><label class="btn line">백업 불러오기<input type="file" id="rs" accept=".json" hidden></label><button class="btn red" id="wipe">기록 모두 지우기</button></div><p class="hint">저장된 기록: ${data.recs.length}건</p></div>`;
    $('#csv').onclick = () => {
      const head = ['이름', '학년', '주차', '날짜', '단계', '세트', '점수', '맞힌수', ...Array.from({ length: 25 }, (_, i) => `${i + 1}번`), '단원별 (맞힌/문항)'];
      const rows = data.recs.slice().sort((a, b) => a.g.localeCompare(b.g) || a.name.localeCompare(b.name) || a.w - b.w).map(r => { const t = CM.build(r.g, r.w, r.L, r.s); const gr = CM.grade(t, r.ans); return [r.name, CM.grades[r.g].name, r.w + '주', r.date, r.L + '단계', r.s, gr.score, gr.correct, ...gr.res.map(x => (x.ok ? 'O' : 'X')), Object.entries(gr.byUnit).map(([u, v]) => `${t.units[u]} ${v.ok}/${v.n}`).join(' · ')]; });
      download('채수학_모의고사_기록.csv', '\ufeff' + [head, ...rows].map(r => r.map(c => `"${String(c).replace(/"/g, '""')}"`).join(',')).join('\r\n'), 'text/csv');
    };
    $('#bk').onclick = () => download(`채수학_모의고사_백업_${new Date().toISOString().slice(0, 10)}.json`, JSON.stringify(data), 'application/json');
    $('#rs').onchange = e => { const f = e.target.files[0]; if (!f) return; f.text().then(t => { const d = JSON.parse(t); if (!d.recs) return alert('백업 파일이 아닙니다.'); const keys = new Set(data.recs.map(r => r.id + r.name)); d.recs.forEach(r => { if (!keys.has(r.id + r.name)) data.recs.push(r); }); db.save(data); alert('불러왔습니다.'); renderData(); }); };
    $('#wipe').onclick = () => { if (confirm('모든 채점 기록을 지울까요? (먼저 백업하세요)')) { data = { recs: [] }; db.save(data); renderData(); } };
  }

  const tabs = { exam: () => renderExam(), grade: renderGrade, report: renderReport, data: renderData };
  document.querySelectorAll('nav button').forEach(b => b.onclick = () => { document.querySelectorAll('nav button').forEach(x => x.classList.toggle('on', x === b)); tabs[b.dataset.tab](); });
  const pm = new URLSearchParams(location.search).get('pdf');
  if (pm) {
    const [g, w, L] = pm.split('-'); document.body.classList.add('pdfmode');
    const tests = CM.SETS.map(s => CM.build(g, +w, +L, s));
    const kind = new URLSearchParams(location.search).get('kind') || 'student';
    main.innerHTML = tests.map(t => examHTML(t, kind === 'teacher')).join('');
    document.title = 'ready';
  } else renderExam();
  function keysABC(tests) {
    const t = tests[0];
    return `<div class="page">${headHTML(t, '정답표 (선생님용) · A·B·C 세트').replace(/<span>A세트<\/span>/, '')}<table class="t"><tr><th>번호</th><th>단원</th>${tests.map(x => `<th>${x.set}세트</th>`).join('')}</tr>
      ${t.items.map((it, i) => `<tr><td>${i + 1}</td><td>${it.unitName}</td>${tests.map(x => `<td class="ok">${CM.CIRC[x.items[i].ans - 1]}</td>`).join('')}</tr>`).join('')}</table>
      <p class="hint" style="margin-top:10px">빠른 입력용 — ${tests.map(x => `${x.set}: <b>${x.key.join('')}</b>`).join(' &nbsp; ')}</p><div class="efoot">채수학교습소 · 010-8677-2263</div></div>`;
  }
})();
