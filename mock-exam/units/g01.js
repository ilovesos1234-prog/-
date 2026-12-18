/* 예비초1 → 초1-1 (2022 개정) : 그림 많이, 문장은 아주 짧게 */
(function () {
  const { svg } = CM;

  /* ---------- 공통 도구 ---------- */
  // 받침 여부(숫자 읽기 기준: 일·삼·육·칠·팔·영·십·백·천 은 받침 있음)
  const hasB = n => { n = Math.abs(n); if (n % 10) return [1, 3, 6, 7, 8].includes(n % 10); return true; };
  const jo = (n, a, b) => `${n}${hasB(n) ? a : b}`;
  // 숫자 정답 + 오답(0 이상, 정답과 다른 값)
  const N = (q, ans, cands, opt = {}) => {
    const lo = opt.lo ?? 0, hi = opt.hi ?? 999;
    const d = [...new Set(cands.filter(v => Number.isInteger(v) && v >= lo && v <= hi && v !== ans))];
    for (let k = 1; d.length < 6; k++) { if (ans + k <= hi && !d.includes(ans + k)) d.push(ans + k); if (d.length < 6 && ans - k >= lo && !d.includes(ans - k)) d.push(ans - k); if (k > 50) break; }
    return { q, a: String(ans), n: ans, d: d.map(String), e: opt.e || `답: ${ans}`, ...(opt.order === false ? { order: false } : {}) };
  };
  // 글자 정답 + 오답
  const T = (q, a, d, e) => ({ q, a, d: d.filter(x => x !== a), order: false, e: e || `답: ${a}` });
  const LAB = ['가', '나', '다', '라', '마'];
  // 낱말 받침에 따른 조사: pp('사과','은','는') → '사과는'
  const pp = (w, a, b) => w + ((w.charCodeAt(w.length - 1) - 0xAC00) % 28 ? a : b);
  const ordD = (ans, prio) => { const out = []; [...prio, ans - 1, ans + 1, ans - 2, ans + 2, ans - 3, ans + 3, ans + 4, ans - 4].forEach(v => { if (v >= 1 && v <= 9 && v !== ans && !out.includes(v)) out.push(v); }); return out.slice(0, 6).map(v => ORD[v]); };

  /* ---------- 그림 ---------- */
  const drawObj = (k, x, y, col) => {
    if (k === 'apple') return `<circle cx="${x}" cy="${y + 2}" r="9" fill="${col || '#e45545'}" stroke="#a33" stroke-width="0.8"/><path d="M${x} ${y - 6} q2 -6 7 -5" stroke="#5E7D1B" stroke-width="2" fill="none"/>`;
    if (k === 'star') { let p = ''; for (let i = 0; i < 10; i++) { const r = i % 2 ? 4.2 : 10, t = -Math.PI / 2 + i * Math.PI / 5; p += `${(x + r * Math.cos(t)).toFixed(1)},${(y + 1 + r * Math.sin(t)).toFixed(1)} `; } return `<polygon points="${p}" fill="${col || '#f5c518'}" stroke="#b8860b" stroke-width="0.8"/>`; }
    if (k === 'ball') return `<circle cx="${x}" cy="${y + 1}" r="9" fill="${col || '#4a86d9'}" stroke="#235" stroke-width="0.8"/><path d="M${x - 9} ${y + 1} q9 -6 18 0" stroke="#fff" stroke-width="1.5" fill="none"/>`;
    if (k === 'flower') { let s = ''; for (let i = 0; i < 5; i++) { const t = i * 2 * Math.PI / 5; s += `<circle cx="${(x + 5.5 * Math.cos(t)).toFixed(1)}" cy="${(y + 1 + 5.5 * Math.sin(t)).toFixed(1)}" r="4" fill="${col || '#f29ac0'}"/>`; } return s + `<circle cx="${x}" cy="${y + 1}" r="3" fill="#f5a623"/>`; }
    if (k === 'man') return `<circle cx="${x}" cy="${y - 6}" r="5" fill="${col || '#888'}"/><path d="M${x - 7} ${y + 11} q0 -12 7 -12 q7 0 7 12 z" fill="${col || '#888'}"/>`;
    return `<circle cx="${x}" cy="${y}" r="7" fill="#333"/>`;
  };
  // 물건 늘어놓기: list = [[kind, color], ...]  5개마다 살짝 띄움
  const objs = (list, per = 10) => {
    const rows = Math.ceil(list.length / per); const cols = Math.min(per, list.length);
    const W = cols * 26 + (cols > 5 ? 8 : 0) + 6, H = rows * 28 + 6;
    let s = '';
    list.forEach((o, i) => { const c = i % per, r = Math.floor(i / per); const k = Array.isArray(o) ? o[0] : o, col = Array.isArray(o) ? o[1] : null; s += drawObj(k, 16 + c * 26 + (c >= 5 ? 8 : 0), 17 + r * 28, col); });
    return svg(W, H, s);
  };
  const KINDS = [['apple', '사과', '사과는'], ['star', '별', '별은'], ['ball', '공', '공은'], ['flower', '꽃', '꽃은']];
  const ORD = ['', '첫째', '둘째', '셋째', '넷째', '다섯째', '여섯째', '일곱째', '여덟째', '아홉째'];
  const NAT = ['', '하나', '둘', '셋', '넷', '다섯', '여섯', '일곱', '여덟', '아홉'];
  const NATC = ['', '한', '두', '세', '네', '다섯', '여섯', '일곱', '여덟', '아홉'];
  const SINO = ['영', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'];
  // 수 칸 늘어놓기 (빈칸은 '□')
  const boxes = (arr) => { let s = ''; arr.forEach((v, i) => { const x = 4 + i * 44; s += `<rect x="${x}" y="4" width="36" height="32" rx="5" fill="${v === '□' ? '#fff8d6' : '#fff'}" stroke="#555"/><text x="${x + 18}" y="26" font-size="17" text-anchor="middle">${v === '□' ? '?' : v}</text>`; if (i) s += `<text x="${x - 4}" y="25" font-size="11" text-anchor="middle" fill="#999">-</text>`; }); return svg(arr.length * 44 + 4, 40, s); };
  // 수 카드
  const cards = (arr) => { let s = ''; arr.forEach((v, i) => { const x = 4 + i * 40; s += `<rect x="${x}" y="4" width="32" height="42" rx="4" fill="#fdfaf0" stroke="#5E7D1B" stroke-width="1.5"/><text x="${x + 16}" y="32" font-size="19" text-anchor="middle">${v}</text>`; }); return svg(arr.length * 40 + 4, 50, s); };

  /* ===== 1. 9까지의 수 ===== */
  const U1 = [
    // 세어 보기
    (R, L) => {
      const [k, nm, nmT] = R.pick(KINDS);
      if (L <= 2) { const n = R.int(1, R.lv(L, [5, 9])); return N(`${nmT} 몇 개인가요?<br>${objs(Array(n).fill(k))}`, n, [n - 1, n + 1, n - 2, n + 2, n + 3], { hi: 9, e: `하나, 둘, … 하나씩 세면 ${NAT[n]}<br>→ ${n}개` }); }
      const [k2, nm2] = R.pick(KINDS.filter(t => t[0] !== k));
      let n1 = R.int(2, 7), n2 = R.int(2, 7); if (L === 5 && n1 === n2) n1++;
      if (L === 5 && n1 < n2) [n1, n2] = [n2, n1];
      const list = R.shuffle([...Array(n1).fill(k), ...Array(n2).fill(k2)]);
      if (L === 5) return N(`${pp(nm, '과', '와')} ${pp(nm2, '을', '를')} 하나씩 짝 지으면, ${pp(nm, '이', '가')} 몇 개 남나요?<br>${objs(list)}`, n1 - n2, [n1, n2, n1 - n2 + 1, n1 - n2 - 1, n1 - n2 + 2], { e: `${nm} ${n1}개, ${nm2} ${n2}개<br>짝 짓고 남은 ${nm}: ${n1 - n2}개` });
      return N(`${nmT} 몇 개인가요?<br>${objs(list)}`, n1, [n2, n1 + n2, n1 - 1, n1 + 1, n1 + 2], { hi: 9, e: `${nm}만 하나씩 세면 ${n1}개` });
    },
    // 수 읽기·쓰기
    (R, L) => {
      const n = R.int(1, 9); const t = R.int(0, L >= 3 ? 2 : 1);
      if (t === 0) return N(`다음을 수로 쓰면?<br><b>${R.chance(.5) ? NAT[n] : SINO[n]}</b>`, n, [n - 1, n + 1, n + 2, n - 2, n + 3], { hi: 9, e: `${n}: ${NAT[n]}, ${SINO[n]}` });
      if (t === 1) {
        const pool = []; for (let m = 1; m <= 9; m++) if (m !== n) pool.push(NAT[m], SINO[m]);
        return T(`다음 수를 바르게 읽은 것은?<br><b style="font-size:1.3em">${n}</b>`, R.pick([NAT[n], SINO[n]]), R.sample(pool.filter(w => Math.abs(NAT.indexOf(w) - n) <= 2 || Math.abs(SINO.indexOf(w) - n) <= 2), 4).concat(R.sample(pool, 4)), `${n}은(는) ${NAT[n]} 또는 ${SINO[n]}`.replace(`${n}은(는)`, jo(n, '은', '는')));
      }
      const [k, nm] = R.pick(KINDS);
      return T(`${nm}의 수를 바르게 읽은 것은?<br>${objs(Array(n).fill(k))}`, `${NATC[n]} 개`, [`${SINO[n]} 개`, `${NATC[n - 1] || '열'} 개`, `${NATC[n + 1] || '열'} 개`, ORD[n], `${SINO[n === 9 ? 8 : n + 1]} 개`], `세어 보면 ${n} → 개수는 ‘${NATC[n]} 개’로 읽어요`);
    },
    // 몇째
    (R, L) => {
      const n = R.lv(L, [5, 7, 8, 9, 9]); const p = R.int(1, n);
      const fromR = L >= 3 && R.chance(L >= 4 ? .7 : .5);
      const list = Array(n).fill(['ball', '#4a86d9']); list[p - 1] = ['ball', '#e45545'];
      let s = ''; list.forEach((o, i) => s += drawObj('ball', 50 + i * 26, 18, o[1]));
      s += `<text x="4" y="22" font-size="11">왼쪽</text><text x="${56 + n * 26}" y="22" font-size="11">오른쪽</text>`;
      const pic = svg(100 + n * 26, 34, s);
      const ans = fromR ? n - p + 1 : p, other = fromR ? p : n - p + 1;
            return T(`<b>${fromR ? '오른쪽' : '왼쪽'}</b>에서부터 세면, <span style="color:#e45545">빨간 공</span>은 몇째인가요?<br>${pic}`, ORD[ans], ordD(ans, [other]), `${fromR ? '오른쪽' : '왼쪽'}부터 첫째, 둘째, … 세기<br>→ ${ORD[ans]}`);
    },
    // 1 큰 수, 1 작은 수
    (R, L) => {
      if (L <= 2) { const n = R.int(L === 1 ? 1 : 0, 8); return N(`${n}보다 1 큰 수는?`, n + 1, [n, n - 1, n + 2, n + 3], { hi: 9, e: `${n} 바로 뒤의 수<br>${n} → ${n + 1}` }); }
      if (L === 3) { const n = R.int(1, 9); return N(`${n}보다 1 작은 수는?`, n - 1, [n, n + 1, n - 2, n + 2], { hi: 9, e: `${n} 바로 앞의 수<br>${n - 1} → ${n}` }); }
      if (L === 4) { const m = R.int(1, 8); const big = R.chance(.5); return N(`□보다 1 ${big ? '큰' : '작은'} 수는 ${m}입니다.<br>□에 알맞은 수는?`, big ? m - 1 : m + 1, [m, big ? m + 1 : m - 1, m + 2, m - 2], { hi: 9, e: big ? `□ 바로 뒤의 수가 ${m}<br>□ = ${m - 1}` : `□ 바로 앞의 수가 ${m}<br>□ = ${m + 1}` }); }
      const m = R.int(2, 7); return N(`어떤 수보다 1 작은 수는 ${m}입니다.<br>어떤 수보다 1 큰 수는?`, m + 2, [m + 1, m, m - 1, m + 3], { hi: 9, e: `어떤 수: ${m}보다 1 큰 수 = ${m + 1}<br>${m + 1}보다 1 큰 수 = ${m + 2}` });
    },
    // 수의 순서 빈칸
    (R, L) => {
      const step = L === 5 ? 2 : 1; const len = 5; const down = L >= 3 && R.chance(.5);
      const maxStart = 9 - step * (len - 1); const st = R.int(L <= 2 ? 1 : 0, maxStart);
      let arr = [...Array(len).keys()].map(i => st + i * step); if (down) arr.reverse();
      const pos = L === 1 ? R.int(1, 3) : R.int(0, 4); const ans = arr[pos];
      const show = arr.map((v, i) => i === pos ? '□' : v);
      if (L === 4) { let p2 = R.int(0, 4); if (p2 === pos) p2 = (pos + 2) % 5; show[p2] = '□'; show[pos] = '?'; }
      const pic = L === 4 ? (() => { let s = ''; show.forEach((v, i) => { const x = 4 + i * 44; s += `<rect x="${x}" y="4" width="36" height="32" rx="5" fill="${v === '?' ? '#fff8d6' : '#fff'}" stroke="#555"/><text x="${x + 18}" y="26" font-size="17" text-anchor="middle">${v === '?' ? '㉠' : v === '□' ? '' : v}</text>`; }); return svg(224, 40, s); })() : boxes(show);
      return N(`${L === 4 ? '수를 순서대로 썼어요. ㉠에 알맞은 수는?' : L === 5 ? '규칙에 따라 수를 늘어놓았어요. ?에 알맞은 수는?' : '수를 순서대로 썼어요. ?에 알맞은 수는?'}<br>${pic}`, ans, [ans + 1, ans - 1, ans + step + 1, ans - step - 1, ans + 2], { hi: 9, e: `${step}씩 ${down ? '작아져요' : '커져요'}<br>${arr.join(', ')}` });
    },
    // 크기 비교
    (R, L) => {
      if (L <= 2) { const vs = R.sample([0, 1, 2, 3, 4, 5, 6, 7, 8, 9].slice(L === 1 ? 1 : 0), 5); const big = R.chance(.5); const ans = big ? Math.max(...vs) : Math.min(...vs); return N(`가장 ${big ? '큰' : '작은'} 수는?`, ans, vs, { order: false, e: `작은 수부터: ${vs.slice().sort((p, q) => p - q).join(', ')}<br>가장 ${big ? '큰' : '작은'} 수: ${ans}` }); }
      if (L === 3) { const t = R.int(1, 5); const big = R.chance(.5); if (!big) { const ans = R.int(0, t - 1); return N(`${t}보다 작은 수는?`, ans, R.sample([t, t + 1, t + 2, t + 3, t + 4].filter(v => v <= 9), 4), { order: false, e: `${t}보다 작은 수: ${[...Array(t).keys()].join(', ')}<br>→ ${ans}` }); } const t2 = R.int(4, 8); const ans = R.int(t2 + 1, 9); return N(`${t2}보다 큰 수는?`, ans, R.sample([t2, t2 - 1, t2 - 2, t2 - 3, t2 - 4].filter(v => v >= 0), 4), { order: false, e: `${t2}보다 큰 수: ${[...Array(9 - t2).keys()].map(i => t2 + 1 + i).join(', ')}<br>→ ${ans}` }); }
      const a = R.int(0, 4), b = R.int(a + 3, 9); const ans = b - a - 1;
      return N(`${a}보다 크고 ${b}보다 작은 수는 모두 몇 개인가요?`, ans, [ans + 1, ans + 2, ans - 1, b - a + 1], { e: `${[...Array(ans).keys()].map(i => a + 1 + i).join(', ')}<br>→ ${ans}개` });
    },
    // 줄 서기
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) {
        const n = R.int(6, 9), p = R.int(2, n - 1); const ans = n - p + 1;
        let s = ''; for (let i = 0; i < n; i++) s += drawObj('man', 40 + i * 24, 20, i === p - 1 ? '#e45545' : '#9aa');
        s += `<text x="2" y="24" font-size="11">앞</text><text x="${44 + n * 24}" y="24" font-size="11">뒤</text>`;
        return T(`${n}명이 한 줄로 섰어요. <span style="color:#e45545">빨간 옷</span>을 입은 친구는 <b>앞</b>에서 ${ORD[p]}예요.<br><b>뒤</b>에서는 몇째인가요?<br>${svg(70 + n * 24, 36, s)}`, ORD[ans], ordD(ans, [p, n - p]), `뒤에서부터 세면 ${ORD[ans]}<br>(${n} − ${p} + 1 = ${ans})`);
      }
      const nm = R.pick(['지아', '민수', '하준', '서연', '도윤']);
      if (L === 4) { const a = R.int(1, 4), b = R.int(1, 4); const ans = a + b + 1; return N(`한 줄로 섰어요. ${nm} 앞에 ${a}명, 뒤에 ${b}명이 있어요.<br>모두 몇 명인가요?`, ans, [a + b, a + b + 2, a + b - 1, ans + 2], { hi: 9, e: `앞 ${a}명 + ${nm} 1명 + 뒤 ${b}명<br>${a} + 1 + ${b} = ${ans}(명)` }); }
      const p = R.int(2, 5), q = R.int(2, 10 - p); const ans = p + q - 1;
      return N(`한 줄로 섰어요. ${pp(nm, '은', '는')} 앞에서 ${ORD[p]}, 뒤에서 ${ORD[q]}예요.<br>모두 몇 명인가요?`, ans, [p + q, p + q - 2, p + q + 1, ans + 2], { hi: 9, e: `${nm}를 두 번 세지 않게<br>${p} + ${q} − 1 = ${ans}(명)`.replace(`${nm}를`, pp(nm, '을', '를')) });
    } },
    // 수 카드
    { min: 2, max: 5, f: (R, L) => {
      const vs = R.sample([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 5); const sorted = vs.slice().sort((a, b) => a - b);
      const k = L <= 3 ? 2 : R.int(2, 3); const big = R.chance(.5);
      const ans = big ? sorted[5 - k] : sorted[k - 1];
      return N(`수 카드를 보고 답하세요. <b>${k === 2 ? '둘' : '셋'}째로 ${big ? '큰' : '작은'} 수</b>는?<br>${cards(vs)}`, ans, vs, { order: false, e: `${big ? '큰' : '작은'} 수부터: ${(big ? sorted.slice().reverse() : sorted).join(', ')}<br>→ ${ans}` });
    } },
  ];

  /* ===== 2. 여러 가지 모양 ===== */
  const box3 = (x, y, s = 26) => { const d = s * 0.35, h = s * 0.75; return `<path d="M${x} ${y + d} h${s} v${h} h${-s} z" fill="#f4c27a" stroke="#333"/><path d="M${x} ${y + d} l${d} ${-d} h${s} l${-d} ${d} z" fill="#f8d9a6" stroke="#333"/><path d="M${x + s} ${y + d} l${d} ${-d} v${h} l${-d} ${d} z" fill="#d9a35a" stroke="#333"/>`; };
  const cyl3 = (x, y, s = 26) => { const rx = s / 2, ry = s * 0.17, t = y + ry, h = s * 0.85; return `<path d="M${x} ${t} v${h} a${rx} ${ry} 0 0 0 ${s} 0 v${-h} z" fill="#8cc0e8" stroke="#333"/><ellipse cx="${x + rx}" cy="${t}" rx="${rx}" ry="${ry}" fill="#c4e0f5" stroke="#333"/>`; };
  const sph3 = (x, y, s = 26) => { const r = s / 2; return `<circle cx="${x + r}" cy="${y + r + 2}" r="${r}" fill="#f29a8a" stroke="#333"/><circle cx="${x + r * 0.65}" cy="${y + r * 0.6 + 2}" r="${r * 0.22}" fill="#fff" opacity="0.7"/>`; };
  const SH = [
    { nm: '상자 모양', icon: box3, obj: ['선물 상자', '주사위', '과자 상자', '벽돌', '두꺼운 책', '휴지 상자'] },
    { nm: '둥근기둥 모양', icon: cyl3, obj: ['음료수 캔', '딱풀', '통조림 통', '두루마리 휴지', '작은 북', '분유 통'] },
    { nm: '공 모양', icon: sph3, obj: ['축구공', '구슬', '농구공', '야구공', '테니스공', '볼링공'] },
  ];
  const icon = (c) => svg(40, 38, SH[c].icon(5, 4, 28));
  const PROP = [
    ['뾰족한 부분이 있어요.', '평평한 부분만 있어요.', '둥근 부분이 없어요.', '어느 쪽으로도 잘 굴러가지 않아요.'],
    ['평평한 부분과 둥근 부분이 모두 있어요.', '눕히면 잘 굴러가고, 세우면 쌓을 수 있어요.'],
    ['둥근 부분만 있어요.', '어느 쪽으로도 잘 굴러가요.', '평평한 부분이 없어요.', '위에 쌓을 수 없어요.'],
  ];
  const othersObj = (R, c, k) => R.sample([0, 1, 2].filter(i => i !== c).flatMap(i => SH[i].obj), k);
  const U2 = [
    // 모양에 맞는 물건
    (R, L) => {
      const c = R.int(0, 2);
      const ans = R.pick(SH[c].obj); return T(`<b>${SH[c].nm}</b>인 물건은?<br>${icon(c)}`, ans, othersObj(R, c, 6), `${ans} → ${SH[c].nm}`);
    },
    // 그림만 보고
    { min: 1, max: 3, f: (R) => {
      const c = R.int(0, 2);
      const ans = R.pick(SH[c].obj); return T(`이 모양과 같은 모양의 물건은?<br>${icon(c)}`, ans, othersObj(R, c, 6), `그림은 ${SH[c].nm}<br>${ans} → ${SH[c].nm}`);
    } },
    // 모양이 다른 하나
    (R, L) => {
      const c = R.int(0, 2); const o = R.pick([0, 1, 2].filter(i => i !== c));
      const same = R.sample(SH[c].obj, 4);
      const ans = R.pick(SH[o].obj); return T('모양이 <u>다른</u> 하나는?', ans, same, `나머지는 ${SH[c].nm}<br>${ans} → ${SH[o].nm}`);
    },
    // 설명에 맞는 물건
    { min: 2, max: 5, f: (R) => {
      const c = R.int(0, 2);
      const ans = R.pick(SH[c].obj); return T(`설명에 맞는 물건은?<br>“${R.pick(PROP[c])}”`, ans, othersObj(R, c, 6), `설명에 맞는 모양: ${SH[c].nm}<br>→ ${ans}`);
    } },
    // 그림에서 세기
    (R, L) => {
      const tot = R.lv(L, [5, 7, 9, 10, 10]);
      let cnt; do { cnt = [R.int(1, 4), R.int(1, 4), R.int(1, 4)]; } while (cnt[0] + cnt[1] + cnt[2] > tot || cnt[0] + cnt[1] + cnt[2] < tot - 3 || (L === 5 && (new Set(cnt).size < 3)));
      const list = R.shuffle([...Array(cnt[0]).fill(0), ...Array(cnt[1]).fill(1), ...Array(cnt[2]).fill(2)]);
      let s = ''; list.forEach((c, i) => s += SH[c].icon(6 + (i % 5) * 42, 6 + Math.floor(i / 5) * 40, 28));
      const pic = svg(5 * 42 + 10, Math.ceil(list.length / 5) * 40 + 8, s);
      if (L <= 3) { const c = R.int(0, 2); return N(`<b>${SH[c].nm}</b>은 몇 개인가요?<br>${pic}`, cnt[c], [...cnt, cnt[c] + 1, cnt[c] - 1, list.length], { lo: 1, e: `${SH[c].nm}만 세면 ${cnt[c]}개` }); }
      if (L === 4) { const [c1, c2] = R.sample([0, 1, 2], 2); const ans = cnt[c1] + cnt[c2]; return N(`<b>${SH[c1].nm}</b>과 <b>${SH[c2].nm}</b>은 모두 몇 개인가요?<br>${pic}`, ans, [cnt[c1], cnt[c2], ans + 1, ans - 1, list.length], { lo: 1, e: `${SH[c1].nm} ${cnt[c1]}개, ${SH[c2].nm} ${cnt[c2]}개<br>${cnt[c1]} + ${cnt[c2]} = ${ans}(개)` }); }
      const mx = Math.max(...cnt), mn = Math.min(...cnt); const ans = mx - mn;
      return N(`가장 많은 모양은 가장 적은 모양보다 몇 개 더 많은가요?<br>${pic}`, ans, [mx, mn, ans + 1, ans + 2, mx + mn], { e: `${SH.map((v, i) => `${v.nm} ${cnt[i]}`).join(', ')}<br>${mx} − ${mn} = ${ans}(개)` });
    },
    // 물건 이름 목록에서 세기
    { min: 3, max: 5, f: (R, L) => {
      const k = R.lv(L, [5, 5, 6, 7, 8]);
      let list, cnt; do { list = []; cnt = [0, 0, 0]; const used = new Set(); while (list.length < k) { const c = R.int(0, 2), o = R.pick(SH[c].obj); if (used.has(o)) continue; used.add(o); list.push(o); cnt[c]++; } } while (cnt.includes(0) || (L === 5 && new Set(cnt).size < 3));
      if (L <= 4) { const c = R.int(0, 2); return N(`다음 물건 중 <b>${SH[c].nm}</b>은 몇 개인가요?<br>${list.join(', ')}`, cnt[c], [...cnt, cnt[c] + 1, cnt[c] - 1], { lo: 1, e: `${SH[c].nm}: ${list.filter(o => SH[c].obj.includes(o)).join(', ')}<br>→ ${cnt[c]}개` }); }
      const mx = Math.max(...cnt); const c = cnt.indexOf(mx);
      return T(`다음 물건을 모양에 따라 나누었을 때, 가장 많은 모양은?<br>${list.join(', ')}`, SH[c].nm, [0, 1, 2].filter(i => i !== c).map(i => SH[i].nm).concat(['모두 같아요', '알 수 없어요']), `${SH.map((v, i) => `${v.nm} ${cnt[i]}개`).join(', ')}<br>→ ${SH[c].nm}`);
    } },
    // 같은 모양끼리 고른 것
    { min: 4, max: 5, f: (R) => {
      const c = R.int(0, 2); const [p1, p2] = R.sample(SH[c].obj, 2);
      const bad = []; for (let i = 0; i < 6; i++) { const o = R.pick(othersObj(R, c, 3)); bad.push(R.chance(.5) ? `${R.pick(SH[c].obj)}, ${o}` : `${o}, ${R.pick(SH[c].obj)}`); }
      return T(`<b>${SH[c].nm}</b>인 물건만 바르게 고른 것은?`, `${p1}, ${p2}`, bad, `${p1}, ${p2} 모두 ${SH[c].nm}`);
    } },
    // 굴러가는/쌓는 성질 + 2가지 조건
    { min: 3, max: 5, f: (R, L) => {
      const Q = [
        ['어느 쪽으로도 잘 굴러가는 물건은?', 2], ['위에 쌓기 어렵고, 잘 굴러가는 물건은?', 2],
        ['평평한 부분이 있고, 잘 굴러가지 않는 물건은?', 0], ['평평한 부분이 있고, 눕히면 잘 굴러가는 물건은?', 1],
        ['뾰족한 부분이 있는 물건은?', 0], ['둥근 부분과 평평한 부분이 모두 있는 물건은?', 1],
      ];
      const [q, c] = R.pick(Q);
      const ans = R.pick(SH[c].obj); return T(q, ans, othersObj(R, c, 6), `조건에 맞는 모양: ${SH[c].nm}<br>→ ${ans}`);
    } },
  ];

  /* ===== 3. 덧셈과 뺄셈 ===== */
  const tree = (top, l, r) => svg(130, 86, `<line x1="65" y1="36" x2="30" y2="54" stroke="#555"/><line x1="65" y1="36" x2="100" y2="54" stroke="#555"/>` +
    [[45, 4, top], [10, 54, l], [80, 54, r]].map(([x, y, v]) => `<rect x="${x}" y="${y}" width="40" height="30" rx="6" fill="${v === '?' ? '#fff8d6' : '#fff'}" stroke="#555"/><text x="${x + 20}" y="${y + 21}" font-size="16" text-anchor="middle">${v}</text>`).join(''));
  const U3 = [
    // 모으기·가르기
    (R, L) => {
      const n = R.int(L <= 2 ? 2 : 3, R.lv(L, [5, 7, 9, 9, 9])); const a = R.int(1, n - 1), b = n - a;
      if (L >= 4) {
        const goods = []; for (let i = 1; i < n; i++) goods.push(`${i}, ${n - i}`);
        const bads = []; for (let i = 1; i < 9; i++) for (let j = 1; j < 9; j++) if (i + j !== n && Math.abs(i + j - n) <= 2 && i + j <= 9) bads.push(`${i}, ${j}`);
        if (goods.length < 4) return U3[0](R, L);
        return T(`두 수를 모으기 하면 ${n}이 되지 <u>않는</u> 것은?`.replace(`${n}이`, jo(n, '이', '가')), ...(() => { const bd = R.pick(bads); const [x, y] = bd.split(', ').map(Number); return [bd, R.sample(goods, 4), `${x} + ${y} = ${x + y} (${n} 아님)<br>답: ${bd}`]; })());
      }
      const t = R.int(0, 2);
      if (t === 0) return N(`모으기를 해요. ?에 알맞은 수는?<br>${tree('?', a, b)}`, n, [n - 1, n + 1, a, b, Math.abs(a - b)], { hi: 10, e: `${jo(a, '과', '와')} ${jo(b, '을', '를')} 모으면 ${n}<br>${a} + ${b} = ${n}` });
      if (t === 1) return N(`가르기를 해요. ?에 알맞은 수는?<br>${tree(n, a, '?')}`, b, [b + 1, b - 1, n, a, n + a], { hi: 10, e: `${n} → ${a}, ${b}<br>${n} − ${a} = ${b}` });
      const [k] = R.pick(KINDS); const list = [...Array(a).fill([k]), ...Array(b).fill([k, k === 'ball' ? '#e45545' : '#4a86d9'])];
      return N(`두 가지 색을 모으면 모두 몇 개인가요?<br>${objs(list)}`, n, [n - 1, n + 1, a, b], { hi: 10, e: `${a} + ${b} = ${n}` });
    },
    // 덧셈
    (R, L) => {
      const s = R.int(L === 1 ? 2 : 3, R.lv(L, [5, 9, 9, 9, 9])); const a = R.int(1, s - 1), b = s - a;
      if (L <= 3) return N(`${a} + ${b} = ?`, s, [s - 1, s + 1, Math.abs(a - b), s + 2, s - 2], { hi: 10, e: `${a}에서 ${b}만큼 이어 세기<br>${a} + ${b} = ${s}` });
      if (L === 4) return N(`□ + ${b} = ${s}<br>□에 알맞은 수는?`, a, [s, s + b, a + 1, a - 1, b], { hi: 18, e: `□ = ${s} − ${b}<br>□ = ${a}` });
      const h = R.int(1, 4); return N(`□ + □ = ${h * 2}<br>□에 같은 수가 들어가요. □에 알맞은 수는?`, h, [h * 2, h + 1, h - 1, h * 2 - 1, h + 2], { e: `${h} + ${h} = ${h * 2}<br>□ = ${h}` });
    },
    // 뺄셈
    (R, L) => {
      const a = R.int(L === 1 ? 2 : 3, R.lv(L, [5, 9, 9, 9, 9])); const b = R.int(1, a - 1), d = a - b;
      if (L <= 3) return N(`${a} − ${b} = ?`, d, [a + b, d + 1, d - 1, b, a], { hi: 18, e: `${a}에서 ${b}만큼 거꾸로 세기<br>${a} − ${b} = ${d}` });
      if (L === 4) return N(`${a} − □ = ${d}<br>□에 알맞은 수는?`, b, [a + d, d, b + 1, b - 1, a], { hi: 18, e: `□ = ${a} − ${d}<br>□ = ${b}` });
      return N(`□ − ${b} = ${d}<br>□에 알맞은 수는?`, a, [a - b - b, d, a + 1, a - 1, b + d + 2].filter(v => v !== a), { hi: 18, e: `□ = ${d} + ${b}<br>□ = ${a}` });
    },
    // 그림 보고 덧셈·뺄셈
    { min: 1, max: 3, f: (R, L) => {
      const [k, nm] = R.pick(KINDS); const a = R.int(3, R.lv(L, [5, 8, 8])); const b = R.int(1, a - 1);
      if (R.chance(.5)) {
        // 지운 것 표시
        let s = ''; for (let i = 0; i < a; i++) { const x = 16 + i * 26; s += drawObj(k, x, 17); if (i >= a - b) s += `<path d="M${x - 9} ${8} l18 18 M${x + 9} ${8} l-18 18" stroke="#333" stroke-width="2"/>`; }
        return N(`${nm} ${a}개 중 ${b}개를 덜어 냈어요(×). 남은 ${pp(nm, '은', '는')} 몇 개인가요?<br>${svg(a * 26 + 8, 34, s)}`, a - b, [a, b, a + b, a - b + 1, a - b - 1], { hi: 18, e: `${a} − ${b} = ${a - b}(개)` });
      }
      const c = R.int(1, Math.min(4, 9 - a)); const tot = a + c;
      return N(`${pp(nm, '이', '가')} 몇 개 있었는데 ${c}개가 더 왔어요. 모두 몇 개인가요?<br>${objs([...Array(a).fill([k]), ...Array(c).fill([k, '#9b59b6'])])}<br>(보라색이 새로 온 것)`, tot, [tot - 1, tot + 1, a, c, a - c], { hi: 18, e: `${a} + ${c} = ${tot}(개)` });
    } },
    // 0의 덧셈·뺄셈
    { min: 1, max: 3, f: (R) => {
      const a = R.int(1, 9); const t = R.int(0, 3);
      const [q, ans] = [[`${a} + 0`, a], [`0 + ${a}`, a], [`${a} − 0`, a], [`${a} − ${a}`, 0]][t];
      return N(`${q} = ?`, ans, [0, a, a + 1, a - 1, 1, 10], { hi: 10, e: t === 3 ? `같은 수를 빼면 0<br>${q} = 0` : `0을 더하거나 빼도 그대로<br>${q} = ${a}` });
    } },
    // 문장제
    { min: 2, max: 5, f: (R, L) => {
      const nm = R.pick(['지아', '민수', '하준', '서연']);
      if (L <= 3) {
        const t = R.int(0, 2); const a = R.int(3, 7), b = R.int(1, Math.min(9 - a, a - 1) || 1);
        if (t === 0) return N(`참새 ${a}마리가 있었어요. ${b}마리가 더 날아왔어요.<br>참새는 모두 몇 마리인가요?`, a + b, [a - b, a + b + 1, a + b - 1, a, b], { e: `${a} + ${b} = ${a + b}(마리)` });
        if (t === 1) return N(`사탕 ${a}개 중에서 ${b}개를 먹었어요.<br>남은 사탕은 몇 개인가요?`, a - b, [a + b, a - b + 1, a - b - 1, b, a], { e: `${a} − ${b} = ${a - b}(개)` });
        return N(`빨간 풍선 ${a}개, 파란 풍선 ${b}개가 있어요.<br>빨간 풍선은 파란 풍선보다 몇 개 더 많은가요?`, a - b, [a + b, a - b + 1, a - b - 1, a, b], { e: `${a} − ${b} = ${a - b}(개)` });
      }
      if (L === 4) { const a = R.int(2, 5), b = R.int(1, 9 - a); return N(`${pp(nm, '은', '는')} 구슬 ${a}개를 가지고 있어요. 동생은 ${nm}보다 ${b}개 더 많이 가지고 있어요.<br>동생의 구슬은 몇 개인가요?`, a + b, [a - b, a + b + 1, a + b - 1, b, a], { e: `${a} + ${b} = ${a + b}(개)` }); }
      if (R.chance(.5)) { const a = R.int(1, 4), b = R.int(1, Math.max(1, Math.floor((9 - 2 * a)))); if (2 * a + b > 9) return U3[5].f(R, L); return N(`${pp(nm, '은', '는')} 딱지 ${a}장을 가지고 있어요. 형은 ${nm}보다 ${b}장 더 많이 가지고 있어요.<br>두 사람의 딱지는 모두 몇 장인가요?`, 2 * a + b, [a + b, a + a, 2 * a + b + 1, 2 * a + b - 1, a + b + 1], { e: `형: ${a} + ${b} = ${a + b}(장)<br>${a} + ${a + b} = ${2 * a + b}(장)` }); }
      const a = R.int(5, 9), b = R.int(1, 3), c = R.int(1, a - b - 1);
      return N(`버스에 ${a}명이 타고 있었어요. 첫째 정류장에서 ${b}명, 둘째 정류장에서 ${c}명이 내렸어요.<br>버스에 남은 사람은 몇 명인가요?`, a - b - c, [a - b, a - c, a - b - c + 1, a - b - c - 1, b + c], { e: `${a} − ${b} = ${a - b}<br>${a - b} − ${c} = ${a - b - c}(명)` });
    } },
    // 계산 결과 비교
    { min: 2, max: 5, f: (R, L) => {
      const big = R.chance(.5); const used = new Set(); const items = [];
      while (items.length < 5) { const plus = R.chance(.5); let a, b, v; if (plus) { a = R.int(1, 8); b = R.int(1, 9 - a); v = a + b; } else { a = R.int(2, 9); b = R.int(1, a - 1); v = a - b; } if (used.has(v)) continue; used.add(v); items.push([`${a} ${plus ? '+' : '−'} ${b}`, v]); }
      const ex = items.reduce((p, c) => (big ? c[1] > p[1] : c[1] < p[1]) ? c : p);
      return T(`계산 결과가 가장 ${big ? '큰' : '작은'} 것은?`, ex[0], items.filter(i => i !== ex).map(i => i[0]), items.map(i => `${i[0]} = ${i[1]}`).join(', ') + `<br>가장 ${big ? '큰' : '작은'} 것: ${ex[0]}`);
    } },
    // 세 수로 식 만들기
    { min: 3, max: 5, f: (R) => {
      const a = R.int(1, 4), b = R.int(a + 1, 9 - a); const c = a + b; const sub = R.chance(.6);
      const pic = cards(R.shuffle([a, b, c]));
      const wrong = sub ? [`${c} − ${a} = ${a}`, `${b} − ${a} = ${c}`, `${c} − ${b} = ${c}`, `${c} − ${a} = ${c}`, `${a} + ${c} = ${b}`, `${c} + ${b} = ${a}`]
        : [`${a} + ${c} = ${b}`, `${c} + ${b} = ${a}`, `${a} + ${a} = ${c}`, `${a} + ${b} = ${c + 1}`, `${b} + ${c} = ${a}`, `${c} − ${a} = ${a}`];
      return T(`세 수 카드로 만들 수 있는 ${sub ? '뺄셈식' : '덧셈식'}은?<br>${pic}`, sub ? R.pick([`${c} − ${a} = ${b}`, `${c} − ${b} = ${a}`]) : R.pick([`${a} + ${b} = ${c}`, `${b} + ${a} = ${c}`]), R.sample(wrong, 5), sub ? `${c} − ${a} = ${b}, ${c} − ${b} = ${a}` : `${a} + ${b} = ${c}, ${b} + ${a} = ${c}`);
    } },
  ];

  /* ===== 4. 비교하기 ===== */
  const bars = (R, lens, offs) => {
    const u = 16; const W = 30 + 13 * u, H = lens.length * 26 + 8; let s = '';
    for (let c = 0; c <= 12; c++) s += `<line x1="${30 + c * u}" y1="4" x2="${30 + c * u}" y2="${H - 4}" stroke="#eee"/>`;
    lens.forEach((l, i) => { const y = 8 + i * 26; s += `<text x="8" y="${y + 13}" font-size="13">${LAB[i]}</text><rect x="${30 + offs[i] * u}" y="${y}" width="${l * u}" height="16" rx="3" fill="${['#f4a259', '#8cc0e8', '#a7d48c', '#f29ac0', '#c9b3e6'][i]}" stroke="#555"/>`; for (let k = 1; k < l; k++) s += `<line x1="${30 + (offs[i] + k) * u}" y1="${y}" x2="${30 + (offs[i] + k) * u}" y2="${y + 16}" stroke="#555" stroke-width="0.5"/>`; });
    return svg(W, H, s);
  };
  const poly = (R, n) => { const cells = [[0, 0]]; const key = c => c.join(','); const set = new Set([key([0, 0])]); while (cells.length < n) { const [x, y] = R.pick(cells); const [dx, dy] = R.pick([[1, 0], [-1, 0], [0, 1], [0, -1]]); const nx = x + dx, ny = y + dy; if (nx < 0 || ny < 0 || nx > 3 || ny > 3 || set.has(key([nx, ny]))) continue; set.add(key([nx, ny])); cells.push([nx, ny]); } return cells; };
  const shapesPic = (list) => { const u = 12; let s = ''; list.forEach((cells, i) => { const ox = 6 + i * 62; s += `<text x="${ox + 22}" y="70" font-size="13" text-anchor="middle">${LAB[i]}</text>`; cells.forEach(([x, y]) => s += `<rect x="${ox + x * u}" y="${4 + y * u}" width="${u}" height="${u}" fill="#a7d48c" stroke="#3b5a12" stroke-width="0.8"/>`); }); return svg(list.length * 62 + 6, 76, s); };
  const COMMON = [
    ['가장 무거운 것은?', ['코끼리', '하마', '트럭'], ['연필', '지우개', '깃털', '공책', '숟가락', '단추', '클립']],
    ['가장 가벼운 것은?', ['깃털', '클립', '단추'], ['수박', '의자', '책상', '강아지', '자전거', '냉장고']],
    ['가장 긴 것은?', ['기차', '버스', '긴 다리'], ['연필', '지우개', '숟가락', '젓가락', '크레파스', '칫솔']],
    ['가장 짧은 것은?', ['지우개', '클립', '단추'], ['기차', '버스', '줄넘기 줄', '우산', '빗자루', '야구 방망이']],
    ['물을 가장 많이 담을 수 있는 것은?', ['욕조', '수영장', '큰 물통'], ['컵', '숟가락', '병뚜껑', '종이컵', '요구르트 병', '작은 그릇']],
    ['가장 넓은 것은?', ['운동장', '교실 바닥', '축구장'], ['손수건', '공책', '우표', '동화책 표지', '휴대 전화 화면', '편지 봉투']],
  ];
  const WORDS = [
    ['코끼리는 고양이보다 더 (    ).', '무겁습니다', ['가볍습니다', '짧습니다', '좁습니다', '적습니다', '얇습니다']],
    ['개미는 강아지보다 더 (    ).', '가볍습니다', ['무겁습니다', '깁니다', '넓습니다', '많습니다', '큽니다']],
    ['운동장은 교실보다 더 (    ).', '넓습니다', ['좁습니다', '가볍습니다', '짧습니다', '적습니다', '얇습니다']],
    ['컵은 물통보다 물을 더 (    ) 담을 수 있습니다.', '적게', ['많이', '길게', '넓게', '무겁게', '높게']],
    ['욕조는 컵보다 물을 더 (    ) 담을 수 있습니다.', '많이', ['적게', '짧게', '좁게', '가볍게', '얇게']],
    ['기차는 자전거보다 더 (    ).', '깁니다', ['짧습니다', '가볍습니다', '좁습니다', '적습니다', '작습니다']],
    ['손수건은 이불보다 더 (    ).', '좁습니다', ['넓습니다', '무겁습니다', '깁니다', '많습니다', '큽니다']],
    ['기린은 토끼보다 키가 더 (    ).', '큽니다', ['작습니다', '가볍습니다', '좁습니다', '적습니다', '얇습니다']],
    ['연필은 우산보다 더 (    ).', '짧습니다', ['깁니다', '무겁습니다', '넓습니다', '많습니다', '큽니다']],
  ];
  const ANI = ['곰', '토끼', '돼지', '여우', '사자', '고양이', '강아지', '다람쥐'];
  const KIDS = ['지아', '민수', '하준', '서연', '도윤', '수아', '예준'];
  const nun = w => pp(w, '은', '는');
  const seesaw = (pairs) => {
    let s = ''; pairs.forEach(([h, l], i) => { const ox = i * 170; s += `<polygon points="${ox + 80},70 ${ox + 70},88 ${ox + 90},88" fill="#999"/><line x1="${ox + 15}" y1="80" x2="${ox + 145}" y2="56" stroke="#8b5a2b" stroke-width="5"/>`; // 왼쪽 아래 = 무거움
      s += `<circle cx="${ox + 25}" cy="60" r="17" fill="#f4c27a" stroke="#555"/><text x="${ox + 25}" y="64" font-size="10" text-anchor="middle">${h}</text><circle cx="${ox + 135}" cy="36" r="17" fill="#c4e0f5" stroke="#555"/><text x="${ox + 135}" y="40" font-size="10" text-anchor="middle">${l}</text>`; });
    return svg(pairs.length * 170, 94, s);
  };
  const U4 = [
    // 막대 길이
    (R, L) => {
      let lens; do { lens = R.sample(L <= 2 ? [2, 4, 6, 8, 10, 12] : [3, 4, 5, 6, 7, 8, 9, 10, 11], 5); } while (false);
      const offs = lens.map(l => (L >= 3 ? R.int(0, Math.min(2, 12 - l)) : 0));
      const pic = bars(R, lens, offs);
      if (L <= 3) { const big = R.chance(.5); const ans = lens.indexOf(big ? Math.max(...lens) : Math.min(...lens)); return { q: `가장 ${big ? '긴' : '짧은'} 막대는?<br>${pic}`, a: LAB[ans], d: LAB.filter((_, i) => i !== ans), order: false, e: `칸 수: ${lens.map((l, i) => `${LAB[i]} ${l}`).join(', ')}<br>가장 ${big ? '긴' : '짧은'} 막대: ${LAB[ans]}` }; }
      const [i, j] = R.sample([0, 1, 2, 3, 4], 2); const hi = lens[i] > lens[j] ? i : j, lo = hi === i ? j : i;
      const ans = lens[hi] - lens[lo];
      return N(`${LAB[hi]} 막대는 ${LAB[lo]} 막대보다 몇 칸 더 긴가요?<br>${pic}`, ans, [lens[hi], lens[lo], ans + 1, ans - 1, lens[hi] + lens[lo]], { lo: 1, e: `${LAB[hi]} ${lens[hi]}칸, ${LAB[lo]} ${lens[lo]}칸<br>${lens[hi]} − ${lens[lo]} = ${ans}(칸)` });
    },
    // 넓이 (칸 수)
    (R, L) => {
      const ns = R.sample(L <= 2 ? [1, 2, 4, 6, 8, 9] : [3, 4, 5, 6, 7, 8, 9], 5);
      const list = ns.map(n => { if (L <= 2) { const w = [1, 2, 4, 6, 8, 9].includes(n) ? ({ 1: [1, 1], 2: [2, 1], 4: [2, 2], 6: [3, 2], 8: [4, 2], 9: [3, 3] })[n] : [n, 1]; const c = []; for (let x = 0; x < w[0]; x++) for (let y = 0; y < w[1]; y++) c.push([x, y]); return c; } return poly(R, n); });
      const pic = shapesPic(list);
      if (L <= 3) { const big = R.chance(.5); const ans = ns.indexOf(big ? Math.max(...ns) : Math.min(...ns)); return { q: `가장 ${big ? '넓은' : '좁은'} 것은? (작은 칸의 크기는 모두 같아요)<br>${pic}`, a: LAB[ans], d: LAB.filter((_, i) => i !== ans), order: false, e: `칸 수: ${ns.map((n, i) => `${LAB[i]} ${n}`).join(', ')}<br>가장 ${big ? '넓은' : '좁은'} 것: ${LAB[ans]}` }; }
      const mx = Math.max(...ns), mn = Math.min(...ns); const ans = mx - mn;
      return N(`가장 넓은 것은 가장 좁은 것보다 몇 칸 더 넓은가요?<br>${pic}`, ans, [mx, mn, ans + 1, ans - 1, mx + mn], { lo: 1, e: `가장 넓은 것 ${mx}칸, 가장 좁은 것 ${mn}칸<br>${mx} − ${mn} = ${ans}(칸)` });
    },
    // 생활 속 비교 (상식)
    { min: 1, max: 3, f: (R) => { const [q, A, D] = R.pick(COMMON); const ans = R.pick(A); return T(q, ans, R.sample(D, 4), `${q.replace('것은?', '것')}: ${ans}`); } },
    // 비교하는 말
    { min: 1, max: 4, f: (R) => { const [q, a, d] = R.pick(WORDS); return T(`(    ) 안에 알맞은 말은?<br>${q}`, a, R.sample(d, 4), q.replace('(    )', a)); } },
    // 그릇
    { min: 1, max: 3, f: (R, L) => {
      const sizes = R.sample([20, 28, 36, 44, 52, 60], 5); const sameW = L <= 2;
      let s = ''; sizes.forEach((v, i) => { const ox = 8 + i * 58; const w = sameW ? 34 : 14 + v * 0.6, h = sameW ? v : 40; s += `<rect x="${ox + (50 - w) / 2}" y="${68 - h}" width="${w}" height="${h}" fill="#e9f4fb" stroke="#357" stroke-width="1.5"/><text x="${ox + 25}" y="84" font-size="13" text-anchor="middle">${LAB[i]}</text>`; });
      const big = R.chance(.5); const ans = sizes.indexOf(big ? Math.max(...sizes) : Math.min(...sizes));
      return { q: `물을 가장 ${big ? '많이' : '적게'} 담을 수 있는 그릇은?${sameW ? ' (그릇의 폭은 모두 같아요)' : ' (그릇의 높이는 모두 같아요)'}<br>${svg(300, 90, s)}`, a: LAB[ans], d: LAB.filter((_, i) => i !== ans), order: false, e: `${sameW ? '폭이 같으면 높을수록' : '높이가 같으면 넓을수록'} 많이 담겨요<br>→ ${LAB[ans]}` };
    } },
    // 시소
    { min: 2, max: 5, f: (R, L) => {
      const k = R.lv(L, [2, 2, 3, 4, 4]); const rank = R.sample(ANI, k); // rank[0] 가장 무거움
      const pairs = []; for (let i = 0; i < k - 1; i++) pairs.push([rank[i], rank[i + 1]]);
      const pic = seesaw(R.shuffle(pairs));
      const heavy = L <= 3 ? true : R.chance(.5); const ans = heavy ? rank[0] : rank[k - 1];
      const extra = R.sample(ANI.filter(a => !rank.includes(a)), 5 - k);
      return T(`시소에서 아래로 내려간 쪽이 더 무거워요.<br>가장 ${heavy ? '무거운' : '가벼운'} 동물은?<br>${pic}`, ans, [...rank.filter(a => a !== ans), ...extra], `무거운 순서: ${rank.join(' → ')}<br>→ ${ans}`);
    } },
    // 키 비교 (말로)
    { min: 3, max: 5, f: (R, L) => {
      const k = R.lv(L, [3, 3, 3, 4, 5]); const rank = R.sample(KIDS, k); // rank[0] 가장 큼
      const sts = []; for (let i = 0; i < k - 1; i++) sts.push(R.chance(.5) ? `${nun(rank[i])} ${rank[i + 1]}보다 키가 큽니다.` : `${nun(rank[i + 1])} ${rank[i]}보다 키가 작습니다.`);
      const tall = R.chance(.5); const ans = tall ? rank[0] : rank[k - 1];
      const extra = R.sample(KIDS.filter(a => !rank.includes(a)), 5 - k);
      return T(`${R.shuffle(sts).join('<br>')}<br>키가 가장 ${tall ? '큰' : '작은'} 사람은?`, ans, [...rank.filter(a => a !== ans), ...extra], `키 큰 순서: ${rank.join(' → ')}<br>→ ${ans}`);
    } },
    // 컵으로 물 붓기
    { min: 4, max: 5, f: (R, L) => {
      const ts = R.sample([2, 3, 4, 5, 6, 7, 8, 9], 5);
      const big = L === 4 ? true : R.chance(.5); const ans = ts.indexOf(big ? Math.min(...ts) : Math.max(...ts));
      return { q: `같은 물통에 물을 가득 채우려고 해요. 컵마다 부어야 하는 횟수예요.<br>${ts.map((t, i) => `${LAB[i]} 컵: ${t}번`).join(', ')}<br>가장 ${big ? '큰' : '작은'} 컵은?`, a: `${LAB[ans]} 컵`, d: LAB.filter((_, i) => i !== ans).map(l => l + ' 컵'), order: false, e: `${big ? '적게' : '많이'} 부을수록 ${big ? '큰' : '작은'} 컵<br>${ts[ans]}번 → ${LAB[ans]} 컵` };
    } },
  ];

  /* ===== 5. 50까지의 수 ===== */
  const tens = (t, o) => {
    let s = ''; for (let i = 0; i < t; i++) { const ox = 6 + i * 22; s += `<rect x="${ox}" y="4" width="16" height="108" rx="6" fill="#fff6dc" stroke="#b8860b"/>`; for (let k = 0; k < 10; k++) s += `<circle cx="${ox + 8}" cy="${10 + k * 10.4}" r="4" fill="#e45545"/>`; }
    const bx = 10 + t * 22; for (let k = 0; k < o; k++) s += `<circle cx="${bx + 8 + (k % 3) * 14}" cy="${14 + Math.floor(k / 3) * 14}" r="5" fill="#e45545"/>`;
    return svg(bx + 50, 116, s);
  };
  const TN = ['', '열', '스물', '서른', '마흔', '쉰'];
  const natRead = n => { const t = Math.floor(n / 10), o = n % 10; return TN[t] + (o ? NAT[o] : ''); };
  const sinoRead = n => { const t = Math.floor(n / 10), o = n % 10; return (t > 1 ? SINO[t] : '') + '십' + (o ? SINO[o] : ''); };
  const U5 = [
    // 그림 세기
    (R, L) => {
      const mx = R.lv(L, [19, 29, 39, 49, 50]); let n = R.int(L === 1 ? 10 : 11, mx); if (n % 10 === 0 && L <= 2) n++;
      const t = Math.floor(n / 10), o = n % 10;
      return N(`모두 몇 개인가요? (한 줄에 10개씩)<br>${tens(t, o)}`, n, [n + 10, n - 10, n + 1, n - 1, o * 10 + t, t + o], { lo: 1, e: `10개씩 ${t}줄, 낱개 ${o}개<br>→ ${n}` });
    },
    // 10개씩 묶음과 낱개
    (R, L) => {
      if (L <= 3) { const t = R.int(1, R.lv(L, [2, 3, 4])), o = R.int(0, 9); const n = 10 * t + o; return N(`10개씩 묶음 ${t}개와 낱개 ${o}개는?`, n, [o * 10 + t, n + 10, n - 10, n + 1, t + o], { lo: 1, e: `10개씩 묶음 ${t}개 → ${10 * t}<br>${10 * t}과 ${o} → ${n}`.replace(`${10 * t}과`, jo(10 * t, '과', '와')) }); }
      if (L === 4) { const t = R.int(1, 3), o = R.int(11, 19); const n = 10 * t + o; if (n > 50) return U5[1](R, L); return N(`10개씩 묶음 ${t}개와 낱개 ${o}개는 모두 몇 개인가요?`, n, [10 * t + o % 10, n + 10, n - 10, t + o, n + 1], { lo: 1, e: `낱개 ${o}개 = 10개씩 묶음 1개와 낱개 ${o - 10}개<br>10개씩 묶음 ${t + 1}개와 낱개 ${o - 10}개 → ${n}` }); }
      const t0 = R.int(2, 4), o0 = R.int(0, 9); const n = 10 * t0 + o0; if (n > 50) return U5[1](R, L); const t = t0 - 1;
      return N(`${n}은(는) 10개씩 묶음 ${t}개와 낱개 몇 개인가요?`.replace(`${n}은(는)`, jo(n, '은', '는')), n - 10 * t, [o0, o0 + 1, n - 10 * t + 1, n - 10 * t - 1, n - 10 * t0 + 20], { e: `10개씩 묶음 ${t}개 = ${10 * t}<br>${n} − ${10 * t} = ${n - 10 * t}` });
    },
    // 읽기·쓰기
    (R, L) => {
      const n = R.int(L <= 2 ? 10 : 11, L <= 2 ? 30 : 50); const t = Math.floor(n / 10), o = n % 10;
      const cand = [n + 10, n - 10, n + 1, n - 1, o * 10 + t].filter(v => v >= 10 && v <= 50 && v !== n);
      if (R.chance(.5)) return N(`다음을 수로 쓰면?<br><b>${R.chance(.5) ? natRead(n) : sinoRead(n)}</b>`, n, cand.concat([n + 2, n - 2]), { lo: 1, e: `${natRead(n)} = ${sinoRead(n)} = ${n}` });
      const pool = [...new Set(cand)].flatMap(v => [natRead(v), sinoRead(v)]);
      return T(`다음 수를 바르게 읽은 것은?<br><b style="font-size:1.3em">${n}</b>`, R.pick([natRead(n), sinoRead(n)]), R.sample(pool, 6), `${n}: ${natRead(n)}, ${sinoRead(n)}`);
    },
    // 수의 순서·수 배열표
    (R, L) => {
      if (L <= 2) { const st = R.int(10, 45), pos = R.int(1, 3); const arr = [0, 1, 2, 3, 4].map(i => st + i).filter(v => v <= 50); if (arr.length < 5) return U5[3](R, L); const ans = arr[pos]; return N(`수를 순서대로 썼어요. ?에 알맞은 수는?<br>${boxes(arr.map((v, i) => i === pos ? '□' : v))}`, ans, [ans + 1, ans - 1, ans + 10, ans - 10, ans + 2], { lo: 1, e: `1씩 커져요<br>${arr.join(', ')}` }); }
      const c = R.int(1, 3) * 10 + R.int(2, 9); // 가운데 수 (12~39, 일의 자리 2~9)
      const pos = L === 3 ? R.pick([[0, -1], [0, 1]]) : R.pick([[-1, -1], [-1, 1], [1, -1], [1, 1], [0, -1], [0, 1]]);
      let s = ''; for (let r = -1; r <= 1; r++) for (let k = -1; k <= 1; k++) { const v = c + r * 10 + k; const x = 4 + (k + 1) * 40, y = 4 + (r + 1) * 30; const isQ = r === pos[0] && k === pos[1]; const show = isQ ? '?' : (L === 5 && !(r === 0 && k === 0) ? '' : v); s += `<rect x="${x}" y="${y}" width="40" height="30" fill="${isQ ? '#fff8d6' : '#fff'}" stroke="#555"/><text x="${x + 20}" y="${y + 20}" font-size="14" text-anchor="middle">${show}</text>`; }
      const ans = c + pos[0] * 10 + pos[1];
      return N(`1부터 50까지의 수를 10개씩 한 줄로 늘어놓은 수 배열표의 일부예요.<br>?에 알맞은 수는?<br>${svg(128, 98, s)}`, ans, [ans + 10, ans - 10, ans + 1, ans - 1, c + pos[0] - pos[1] * 10, ans + 2], { lo: 1, e: `오른쪽으로 1씩, 아래로 10씩 커져요<br>${c}에서 ${pos[0] ? (pos[0] > 0 ? '아래 +10' : '위 −10') : ''}${pos[0] && pos[1] ? ', ' : ''}${pos[1] > 0 ? '오른쪽 +1' : '왼쪽 −1'} → ${ans}` });
    },
    // 크기 비교
    (R, L) => {
      if (L <= 3) { const vs = []; while (vs.length < 5) { const v = R.int(10, 50); if (!vs.includes(v)) vs.push(v); } if (L >= 2) { const t = R.int(1, 4); vs[1] = 10 * t + R.int(0, 9); vs[2] = (vs[1] % 10) * 10 + Math.floor(vs[1] / 10); if (vs[2] > 50 || vs[2] < 10 || new Set(vs).size < 5) return U5[4](R, L); } const big = R.chance(.5); const ans = big ? Math.max(...vs) : Math.min(...vs); return N(`가장 ${big ? '큰' : '작은'} 수는?`, ans, vs, { order: false, e: `작은 수부터: ${vs.slice().sort((p, q) => p - q).join(', ')}<br>가장 ${big ? '큰' : '작은'} 수: ${ans}` }); }
      if (L === 4) { const a = R.int(10, 42), b = a + R.int(3, 8); const ans = b - a - 1; return N(`${a}보다 크고 ${b}보다 작은 수는 모두 몇 개인가요?`, ans, [ans + 1, ans + 2, ans - 1, b - a], { lo: 1, e: `${[...Array(ans).keys()].map(i => a + 1 + i).join(', ')}<br>→ ${ans}개` }); }
      const ds = R.sample([0, 1, 2, 3, 4], 3); const nums = []; ds.forEach(x => ds.forEach(y => { if (x !== y && x > 0) nums.push(10 * x + y); })); nums.sort((p, q) => p - q);
      const big = R.chance(.5); const ans = big ? nums[nums.length - 1] : nums[0];
      return N(`수 카드 2장을 골라 몇십몇을 만들어요. 가장 ${big ? '큰' : '작은'} 수는?<br>${cards(ds)}`, ans, [nums[1], nums[nums.length - 2], ...nums, ans + 1, ans - 1].filter(v => v >= 10), { lo: 1, e: big ? `십의 자리에 가장 큰 수, 일의 자리에 둘째로 큰 수<br>→ ${ans}` : `십의 자리에 0이 아닌 가장 작은 수, 일의 자리에 남은 가장 작은 수<br>→ ${ans}` });
    },
    // 1 큰 수, 사이의 수
    (R, L) => {
      if (L <= 2) { const n = R.int(10, 49); const big = R.chance(.5); const ans = big ? n + 1 : n - 1; return N(`${n}보다 1 ${big ? '큰' : '작은'} 수는?`, ans, [n, big ? n - 1 : n + 1, ans + 10, ans - 10, ans + 2], { lo: 1, e: big ? `${n} 바로 뒤의 수 → ${ans}` : `${n} 바로 앞의 수 → ${ans}` }); }
      if (L === 3) { const n = R.int(11, 48); return N(`${n - 1}과(와) ${n + 1} 사이에 있는 수는?`.replace(`${n - 1}과(와)`, jo(n - 1, '과', '와')), n, [n - 1, n + 1, n + 10, n - 10, n + 2], { lo: 1, e: `${n - 1}, <b>${n}</b>, ${n + 1}` }); }
      const m = R.int(12, 48); const big = R.chance(.5);
      return N(`어떤 수보다 1 ${big ? '큰' : '작은'} 수는 ${m}입니다.<br>어떤 수는?`, big ? m - 1 : m + 1, [m, big ? m + 1 : m - 1, m + 10, m - 10, m + 2, m - 2], { lo: 1, e: big ? `${m}보다 1 작은 수<br>→ ${m - 1}` : `${m}보다 1 큰 수<br>→ ${m + 1}` });
    },
    // 10 모으기·가르기
    { min: 1, max: 3, f: (R, L) => {
      const a = R.int(1, 9), b = 10 - a;
      if (L === 1) return N(`${a}과(와) 몇을 모으면 10이 되나요?`.replace(`${a}과(와)`, jo(a, '과', '와')), b, [a, b + 1, b - 1, 10, b + 2], { hi: 10, e: `${a} + ${b} = 10` });
      return N(`10을 ${a}과(와) □로 가르기 했어요. □에 알맞은 수는?`.replace(`${a}과(와)`, jo(a, '과', '와')), b, [a, b + 1, b - 1, 10 + a, b + 2], { hi: 19, e: `10 − ${a} = ${b}` });
    } },
    // 문장제
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const t = R.int(1, 4), o = R.int(1, 9); const n = 10 * t + o; return N(`구슬이 10개씩 ${t}봉지와 낱개 ${o}개 있어요. 구슬은 모두 몇 개인가요?`, n, [o * 10 + t, n + 10, n - 10, t + o, n + 1], { lo: 1, e: `10개씩 ${t}봉지 → ${10 * t}<br>${10 * t}과 ${o} → ${n}`.replace(`${10 * t}과`, jo(10 * t, '과', '와')) }); }
      if (L === 4) { const n = R.int(21, 49); if (n % 10 === 0) return U5[7].f(R, L); const t = Math.floor(n / 10); const askB = R.chance(.5); return N(`사탕 ${n}개를 한 봉지에 10개씩 담아요. ${askB ? '몇 봉지가 되나요?' : '봉지에 담고 남는 사탕은 몇 개인가요?'}`, askB ? t : n % 10, askB ? [t + 1, t - 1, n % 10, t + 2] : [t, n % 10 + 1, n % 10 - 1, 10 - n % 10], { lo: 0, e: `${n} = 10개씩 묶음 ${t}개와 낱개 ${n % 10}개<br>→ ${askB ? t + '봉지' : (n % 10) + '개'}` }); }
      const t = R.int(1, 3), o = R.int(10, 19); const n = 10 * t + o; if (n >= 50) return U5[7].f(R, L);
      return N(`10개씩 묶음 ${t}개와 낱개 ${o}개인 수보다 1 큰 수는?`, n + 1, [n, 10 * t + o % 10 + 1, n + 10, n - 1, n + 2], { lo: 1, e: `10개씩 묶음 ${t + 1}개와 낱개 ${o - 10}개 = ${n}<br>${n}보다 1 큰 수 → ${n + 1}` });
    } },
  ];

  /* ---------- 팁·공식 (t) 붙이기 ---------- */
  const has = (it, w) => String(it.q).replace(/<svg.*?<\/svg>/g, '').includes(w);
  const withTip = (gens, tips) => gens.map((g, i) => { const tf = tips[i]; const wrap = f => (R, L) => { const it = f(R, L); if (!it.t) it.t = typeof tf === 'function' ? tf(it, L) : tf; return it; }; return typeof g === 'function' ? wrap(g) : { ...g, f: wrap(g.f) }; });
  const T1 = [
    it => has(it, '짝') ? '하나씩 짝 지어 보고 짝이 없는 것을 세기' : '하나씩 손으로 짚으며 세고, 센 것에는 표시하기',
    it => has(it, '개') ? '개수를 셀 때는 한 개, 두 개, 세 개 … 로 읽기' : '수는 두 가지로 읽어요: 하나·둘·셋 … / 일·이·삼 …',
    it => '몇째는 순서! 어느 쪽에서부터 세는지 먼저 확인하기',
    it => has(it, '어떤 수') || has(it, '□') ? '거꾸로 생각하기: 1 큰 수의 반대는 1 작은 수' : '1 큰 수는 바로 뒤의 수, 1 작은 수는 바로 앞의 수',
    it => has(it, '규칙') ? '이웃한 두 수의 차이(규칙)를 먼저 찾기' : '수를 순서대로 쓰면 1씩 커지거나 1씩 작아져요',
    it => has(it, '크고') ? '두 수 사이의 수는 두 수를 빼고 세기' : '수를 순서대로 놓으면 뒤에 있을수록 큰 수',
    it => has(it, '뒤에서는') ? '뒤에서 몇째 = 전체 수 − 앞에서 몇째 + 1' : has(it, '앞에') ? '전체 = 앞 사람 + 나 + 뒤 사람' : '전체 = 앞에서 몇째 + 뒤에서 몇째 − 1 (나를 두 번 세지 않기)',
    it => '수 카드를 작은 수부터 순서대로 늘어놓고 세기',
  ];
  const T2 = [
    '상자 모양: 평평·뾰족 / 둥근기둥 모양: 평평+둥근 / 공 모양: 둥근 부분만',
    '그림의 모양과 평평한 부분·둥근 부분이 같은 물건 찾기',
    '물건마다 상자·둥근기둥·공 모양 중 무엇인지 이름 붙여 보기',
    '굴러가면 둥근 부분이 있고, 쌓을 수 있으면 평평한 부분이 있어요',
    '모양별로 다른 표시(○, △, ✓)를 하며 세기',
    '물건 이름 옆에 모양을 적고, 같은 모양끼리 세기',
    '보기의 두 물건이 모두 같은 모양인지 하나씩 확인하기',
    '잘 굴러감 → 둥근 부분 / 잘 쌓임 → 평평한 부분 / 뾰족함 → 상자 모양',
  ];
  const T3 = [
    it => has(it, '않는') ? '모으기 = 두 수를 더한 수' : has(it, '가르기') ? '가르기: 전체 − 한 수 = 다른 수' : '모으기: 한 수 + 다른 수 = 전체',
    it => has(it, '□ + □') ? '같은 수 두 번을 더하면 그 수의 2배(짝수)' : has(it, '□') ? '□ + ㉮ = ㉯ 이면 □ = ㉯ − ㉮' : '덧셈은 큰 수에서 작은 수만큼 이어 세기',
    it => has(it, '□ −') ? '□ − ㉮ = ㉯ 이면 □ = ㉯ + ㉮' : has(it, '− □') ? '㉮ − □ = ㉯ 이면 □ = ㉮ − ㉯' : '뺄셈은 큰 수에서 작은 수만큼 거꾸로 세기',
    it => has(it, '더 왔') ? '더 오면 더하기(+)' : '덜어 내면 빼기(−)',
    it => has(it, '− ' ) && /(\d) − \1/.test(String(it.q)) ? '같은 수끼리 빼면 0' : '0을 더하거나 빼도 수는 그대로',
    it => has(it, '더 많은가') ? '몇 개 더 많은지 = 많은 수 − 적은 수' : has(it, '내렸') || has(it, '먹었') ? '내리거나 먹으면 빼기(−)' : has(it, '모두') ? '모두 = 더하기(+)' : '더 많이 가지면 더하기(+)',
    '식을 하나씩 계산해서 결과를 옆에 써 놓고 비교하기',
    '세 수 중 가장 큰 수 = 나머지 두 수의 합 → 큰 수 − 한 수 = 다른 수',
  ];
  const T4 = [
    it => has(it, '칸') ? '길이의 차 = 긴 막대 칸 수 − 짧은 막대 칸 수' : '한쪽 끝이 다를 때는 칸 수를 세어 비교하기',
    it => has(it, '몇 칸') ? '넓이의 차 = 넓은 것 칸 수 − 좁은 것 칸 수' : '작은 칸의 크기가 같으면 칸이 많을수록 넓어요',
    '실제 물건의 크기를 떠올려 비교하기',
    '길이: 길다·짧다 / 키: 크다·작다 / 무게: 무겁다·가볍다 / 넓이: 넓다·좁다 / 양: 많다·적다',
    it => has(it, '폭은') ? '폭이 같으면 높은 그릇이 더 많이 담겨요' : '높이가 같으면 넓은 그릇이 더 많이 담겨요',
    '시소는 무거운 쪽이 아래로 내려가요. 순서대로 줄 세우기',
    '두 사람씩 비교한 것을 이어서 키 순서대로 줄 세우기',
    '부은 횟수가 적을수록 큰 컵, 많을수록 작은 컵',
  ];
  const T5 = [
    '10개씩 묶음 ■개와 낱개 ▲개 → ■▲',
    it => has(it, '낱개 몇') ? '낱개 = 전체 − 10개씩 묶음의 수' : has(it, '낱개 1') ? '낱개 10개는 10개씩 묶음 1개로 바꾸기' : '10개씩 묶음 ■개와 낱개 ▲개 → ■▲',
    '10: 십·열 / 20: 이십·스물 / 30: 삼십·서른 / 40: 사십·마흔 / 50: 오십·쉰',
    it => has(it, '배열표') ? '수 배열표: 오른쪽으로 1씩, 아래로 10씩 커져요' : '수를 순서대로 쓰면 1씩 커져요',
    it => has(it, '카드') ? '큰 수 만들기: 십의 자리에 큰 수 / 작은 수: 십의 자리에 0이 아닌 작은 수' : has(it, '크고') ? '두 수 사이의 수는 두 수를 빼고 세기' : '몇십몇의 크기: 십의 자리부터, 같으면 일의 자리 비교',
    it => has(it, '사이') ? '사이의 수는 두 수 사이에 있는 수 (두 수는 빼기)' : '1 큰 수는 바로 뒤의 수, 1 작은 수는 바로 앞의 수',
    '10을 두 수로 가르기: 1과 9, 2와 8, 3과 7, 4와 6, 5와 5',
    it => has(it, '봉지에') ? '몇십몇 = 10개씩 묶음(십의 자리) + 낱개(일의 자리)' : '낱개가 10개 이상이면 10개씩 묶음으로 바꾸기',
  ];

  CM.register('g01', { name: '초1', label: '예비초1 (1-1 예습)', units: [
    { name: '9까지의 수', gens: withTip(U1, T1) },
    { name: '여러 가지 모양', gens: withTip(U2, T2) },
    { name: '덧셈과 뺄셈', gens: withTip(U3, T3) },
    { name: '비교하기', gens: withTip(U4, T4) },
    { name: '50까지의 수', gens: withTip(U5, T5) },
  ] });
})();
