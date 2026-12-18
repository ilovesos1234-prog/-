/* 예비초2 → 초2-1 (2022 개정) : 그림 많이, 문장은 짧게 */
(function () {
  const { svg } = CM;

  /* ---------- 공통 도구 ---------- */
  const hasB = n => { n = Math.abs(n); if (n % 10) return [1, 3, 6, 7, 8].includes(n % 10); return true; };
  const jo = (n, a, b) => `${n}${hasB(n) ? a : b}`;
  const pp = (w, a, b) => w + ((w.charCodeAt(w.length - 1) - 0xAC00) % 28 ? a : b);
  // 숫자 정답 + 오답. opt: lo, hi, fmt(보기 모양), order, e(풀이)
  const N = (q, ans, cands, opt = {}) => {
    const lo = opt.lo ?? 0, hi = opt.hi ?? 9999; const f = opt.fmt || (v => String(v));
    const d = [...new Set(cands.filter(v => Number.isInteger(v) && v >= lo && v <= hi && v !== ans))];
    for (let k = 1; d.length < 6 && k < 60; k++) { if (ans + k <= hi && !d.includes(ans + k)) d.push(ans + k); if (d.length < 6 && ans - k >= lo && !d.includes(ans - k)) d.push(ans - k); }
    const o = { q, a: f(ans), d: d.map(f), e: opt.e || `답: ${f(ans)}` };
    if (opt.fmt) o.order = false; else o.n = ans;
    if (opt.order === false) o.order = false;
    return o;
  };
  const T = (q, a, d, e) => ({ q, a, d: [...new Set(d.filter(x => x !== a))], order: false, e: e || `답: ${a}` });
  const NAMES = ['지아', '민수', '하준', '서연', '도윤', '수아', '예준', '지호'];
  const cmF = v => `${v} cm`;

  /* ===== 1. 세 자리 수 ===== */
  const blocks = (h, t, o) => {
    let s = '', x = 4;
    for (let i = 0; i < h; i++) { s += `<rect x="${x}" y="4" width="50" height="50" fill="#f8d9a6" stroke="#8a5a14"/>`; for (let k = 1; k < 10; k++) s += `<line x1="${x + k * 5}" y1="4" x2="${x + k * 5}" y2="54" stroke="#c9a46b" stroke-width="0.5"/><line x1="${x}" y1="${4 + k * 5}" x2="${x + 50}" y2="${4 + k * 5}" stroke="#c9a46b" stroke-width="0.5"/>`; x += 56; }
    if (h) x += 6;
    for (let i = 0; i < t; i++) { s += `<rect x="${x}" y="4" width="8" height="50" fill="#c4e0f5" stroke="#357"/>`; for (let k = 1; k < 10; k++) s += `<line x1="${x}" y1="${4 + k * 5}" x2="${x + 8}" y2="${4 + k * 5}" stroke="#357" stroke-width="0.4"/>`; x += 11; }
    if (t) x += 6;
    for (let i = 0; i < o; i++) s += `<rect x="${x + (i % 3) * 11}" y="${4 + Math.floor(i / 3) * 11}" width="8" height="8" fill="#f29a8a" stroke="#933"/>`;
    if (o) x += 36;
    return svg(x + 4, 58, s);
  };
  const coins = (list) => { // [[값, 개수], ...]
    let s = '', x = 4;
    list.forEach(([v, c]) => { for (let i = 0; i < c; i++) { const r = v >= 500 ? 17 : v >= 100 ? 15 : v >= 50 ? 14 : 12; const col = v === 10 ? '#e0a96d' : '#d6d8dc'; s += `<circle cx="${x + r}" cy="22" r="${r}" fill="${col}" stroke="#666"/><text x="${x + r}" y="26" font-size="${v >= 100 ? 10 : 11}" text-anchor="middle">${v}</text>`; x += r * 2 + 4; } x += 8; });
    return svg(x, 44, s);
  };
  const cards = (arr) => { let s = ''; arr.forEach((v, i) => { const x = 4 + i * 40; s += `<rect x="${x}" y="4" width="32" height="42" rx="4" fill="#fdfaf0" stroke="#5E7D1B" stroke-width="1.5"/><text x="${x + 16}" y="32" font-size="19" text-anchor="middle">${v}</text>`; }); return svg(arr.length * 40 + 4, 50, s); };
  const seq = (arr) => { let s = ''; arr.forEach((v, i) => { const x = 4 + i * 56; s += `<rect x="${x}" y="4" width="46" height="30" rx="5" fill="${v === '?' ? '#fff8d6' : '#fff'}" stroke="#555"/><text x="${x + 23}" y="24" font-size="15" text-anchor="middle">${v}</text>`; if (i) s += `<text x="${x - 5}" y="23" font-size="12" text-anchor="middle" fill="#888">→</text>`; }); return svg(arr.length * 56, 38, s); };
  const HAN = ['', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'];
  const readNum = n => { const h = Math.floor(n / 100), t = Math.floor(n / 10) % 10, o = n % 10; return (h ? (h > 1 ? HAN[h] : '') + '백' : '') + (t ? (t > 1 ? HAN[t] : '') + '십' : '') + (o ? HAN[o] : ''); };
  const U1 = [
    // 100과 몇백
    (R, L) => {
      const t = R.int(0, R.lv(L, [1, 2, 4, 4, 4]));
      if (t === 0) { const v = R.pick([[`10이 10개이면?`, 100, '10이 10개 → 100'], [`99보다 1 큰 수는?`, 100, '99 + 1 = 100'], [`90보다 10 큰 수는?`, 100, '90 + 10 = 100']]); return N(v[0], v[1], [10, 1000, 99, 101, 110, 91], { e: v[2] }); }
      if (t === 1) { const n = R.int(2, 9); return N(`100이 ${n}개이면?`, n * 100, [n * 10, n * 1000, n + 100, (n + 1) * 100, (n - 1) * 100], { e: `100이 ${n}개 → ${n}00` }); }
      if (t === 2) { const k = R.int(1, 9) * 10; return N(`100은 ${k}보다 몇 큰 수인가요?`, 100 - k, [k, 100 - k + 10, 100 - k - 10, 100 + k, 10], { e: `100 − ${k} = ${100 - k}` }); }
      if (t === 3) { const n = R.int(2, 9); return N(`10이 ${n * 10}개이면?`, n * 100, [n * 10, n * 1000, n * 10 + 10, (n + 1) * 100, n * 100 + 10], { e: `10이 10개 → 100<br>10이 ${n * 10}개 → 100이 ${n}개 → ${n * 100}` }); }
      const n = R.int(2, 8); return N(`${n}00보다 100 큰 수는?`, n * 100 + 100, [n * 100 + 10, n * 100 - 100, n * 100 + 1, n * 100 + 200, n * 1000], { e: `${n}00 + 100 = ${n * 100 + 100}` });
    },
    // 자릿값
    (R, L) => {
      const n = R.int(102, 999); const ds = String(n).split('').map(Number);
      if (L === 1) { const p = R.int(0, 2); const nm = ['백', '십', '일'][p]; return N(`${n}에서 <b>${nm}의 자리 숫자</b>는?`, ds[p], [...ds, ds[p] + 1, ds[p] - 1], { e: `${n} → 백 ${ds[0]}, 십 ${ds[1]}, 일 ${ds[2]}<br>${nm}의 자리 숫자: ${ds[p]}` }); }
      if (L <= 3) { const okP = [0, 1, 2].filter(i => ds[i] !== 0 && ds.filter(v => v === ds[i]).length === 1); if (!okP.length) return U1[1](R, L); const p = R.pick(okP); const val = ds[p] * 10 ** (2 - p); return N(`${n}에서 숫자 <b>${ds[p]}</b>${hasB(ds[p]) ? '이' : '가'} 나타내는 값은?`, val, [ds[p], ds[p] * 10, ds[p] * 100, ds[p] * 1000].filter(v => v !== val).concat([n]), { e: `${n} = ${[ds[0] * 100, ds[1] * 10, ds[2]].filter(v => v).join(' + ')}<br>${jo(ds[p], '은', '는')} ${['백', '십', '일'][p]}의 자리 → ${val}` }); }
      if (L === 4) {
        const dg = R.int(1, 9); const mk = p => { let v; do { const a = [R.int(1, 9), R.int(0, 9), R.int(0, 9)]; a[p] = dg; for (let i = 0; i < 3; i++) if (i !== p && a[i] === dg) a[i] = (dg + 1 + i) % 10 || 1; v = a[0] * 100 + a[1] * 10 + a[2]; } while (String(v).split('').filter(c => +c === dg).length !== 1); return v; };
        const ans = mk(0); const d = [mk(1), mk(1), mk(2), mk(2), mk(1)];
        return N(`숫자 ${dg}${hasB(dg) ? '이' : '가'} 나타내는 값이 가장 큰 수는?`, ans, d, { order: false, e: `${jo(dg, '이', '가')} 백의 자리에 있는 수 → ${dg}00<br>답: ${ans}` });
      }
      const h = R.int(1, 9), k = R.int(1, 6); const big = R.chance(.5);
      const t = big ? 9 : k, o = big ? 9 - k : 0; const ans = h * 100 + t * 10 + o;
      return N(`백의 자리 숫자는 ${h}이고, 십의 자리 숫자는 일의 자리 숫자보다 ${k} 큰 세 자리 수 중에서 가장 ${big ? '큰' : '작은'} 수는?`, ans, big ? [h * 100 + 90 + k, h * 100 + (9 - k) * 10 + 9, ans - 11, h * 100 + 99, ans - 1] : [h * 100 + k, h * 100 + (k + 1) * 10 + 1, h * 100 + 10 + k + 1, ans + 11, ans + 1],
        { e: big ? `십의 자리를 가장 크게: 9<br>일의 자리 = 9 − ${k} = ${o} → ${ans}` : `일의 자리를 가장 작게: 0<br>십의 자리 = 0 + ${k} = ${k} → ${ans}` });
    },
    // 수 모형
    (R, L) => {
      if (L <= 3) { const h = R.int(1, 3), t = R.int(L === 1 ? 1 : 0, L === 1 ? 4 : 6), o = R.int(L === 1 ? 1 : 0, L === 1 ? 5 : 9); const n = h * 100 + t * 10 + o; return N(`수 모형이 나타내는 수는?<br>${blocks(h, t, o)}`, n, [h * 100 + o * 10 + t, h + t * 10 + o * 100, n + 10, n - 10, n + 100, h * 100 + t + o], { lo: 1, e: `백 모형 ${h}개, 십 모형 ${t}개, 일 모형 ${o}개<br>${h * 100} + ${t * 10} + ${o} = ${n}` }); }
      const h = R.int(1, 6), t = R.int(10, 19), o = R.int(L === 5 ? 10 : 1, L === 5 ? 15 : 9); const n = h * 100 + t * 10 + o;
      return N(`100이 ${h}개, 10이 ${t}개, 1이 ${o}개인 수는?`, n, [h * 100 + (t % 10) * 10 + o, h * 100 + t * 10 + (o % 10), n - 100, n + 10, n - 10, h * 100 + t + o], { lo: 1, e: `${h * 100} + ${t * 10} + ${o} = ${n}` });
    },
    // 뛰어 세기
    (R, L) => {
      const step = R.pick(R.lv(L, [[1, 100], [10, 100], [10, 100, 1], [10, 100, 1], [10, 100]])); const down = L >= 4 && R.chance(.6);
      if (L === 5) { const k = R.int(2, 4); const st = (down ? R.int(Math.ceil((k * step + 100) / 10), 90) : R.int(12, 50)) * 10 + R.int(0, 9); const end = st + (down ? -1 : 1) * k * step; return N(`어떤 수에서 ${step}씩 ${k}번 ${down ? '거꾸로 ' : ''}뛰어 세었더니 ${end}${hasB(end) ? '이' : '가'} 되었어요.<br>어떤 수는?`, st, [end, end + (down ? -1 : 1) * step, st + (down ? 1 : -1) * step, st + (down ? -1 : 1) * step, end + (down ? 1 : -1) * step * k * 2], { e: `거꾸로 생각: ${end}에서 ${step}씩 ${k}번 ${down ? '앞으로' : '거꾸로'} 뛰어 세기<br>${end} ${down ? '+' : '−'} ${step * k} = ${st}` }); }
      const n0 = R.int(110, 580); const arr = [0, 1, 2, 3].map(i => n0 + (down ? -1 : 1) * i * step);
      const pos = L <= 2 ? 3 : R.int(1, 3); const ans = arr[pos];
      return N(`${down ? '거꾸로 ' : ''}뛰어 세었어요. ?에 알맞은 수는?<br>${seq(arr.map((v, i) => i === pos ? '?' : v))}`, ans, [ans + 1, ans - 1, ans + 10, ans - 10, ans + 100, ans - 100], { e: `${step}씩 ${down ? '작아져요' : '커져요'}<br>${arr.join(' → ')}` });
    },
    // 크기 비교
    (R, L) => {
      if (L <= 3) {
        const h = R.int(1, 9); const vs = new Set(); while (vs.size < 5) vs.add((L === 1 ? R.int(1, 9) : h) * 100 + R.int(0, 9) * 10 + R.int(0, 9));
        const arr = [...vs]; if (L === 3) { const a = arr[0]; const t = Math.floor(a / 10) % 10, o = a % 10; if (t !== o) arr[1] = Math.floor(a / 100) * 100 + o * 10 + t; if (new Set(arr).size < 5) return U1[4](R, L); }
        const big = R.chance(.5); const ans = big ? Math.max(...arr) : Math.min(...arr);
        return N(`가장 ${big ? '큰' : '작은'} 수는?`, ans, arr, { order: false, e: `백의 자리부터 차례로 비교<br>${arr.slice().sort((p, q) => big ? q - p : p - q).join(big ? ' &gt; ' : ' &lt; ')}` });
      }
      const h = R.int(1, 9), t = R.int(1, 8), o = R.int(0, 9); const m = h * 100 + t * 10 + o; const gt = R.chance(.5);
      const unit = R.pick([10, 1]); const fixed = R.int(0, 9); const ok = [];
      for (let d = 0; d <= 9; d++) { const v = unit === 10 ? h * 100 + d * 10 + fixed : h * 100 + t * 10 + d; if (gt ? v > m : v < m) ok.push(d); }
      const shown = unit === 10 ? `${h}□${fixed}` : `${h}${t}□`; const c = ok.length;
      if (c === 0 || c === 10) return U1[4](R, L);
      return N(`0부터 9까지의 수 중 □ 안에 들어갈 수 있는 수는 모두 몇 개인가요?<br>${shown} ${gt ? '&gt;' : '&lt;'} ${m}`, c, [c + 1, c - 1, 10 - c, c + 2, 9 - c], { hi: 10, e: `□에 들어갈 수: ${ok.join(', ')}<br>→ ${c}개` });
    },
    // 동전
    (R, L) => {
      if (L <= 3) { const a = R.int(1, L === 1 ? 3 : 5), b = R.int(1, L === 1 ? 4 : 9), c = L === 3 ? R.int(1, 2) : 0; const list = [[100, a], [10, b]]; let tot = a * 100 + b * 10; if (c) { list.splice(1, 0, [50, c]); tot += 50 * c; } return N(`동전은 모두 얼마인가요?<br>${coins(list)}`, tot, [a * 100 + b, a * 10 + b * 100, tot + 10, tot - 10, tot + 100, tot + 50], { fmt: v => `${v}원`, e: `${a * 100}${c ? ` + ${50 * c}` : ''} + ${b * 10} = ${tot}(원)` }); }
      const a = R.int(1, 3), b = R.int(10, 16); const tot = a * 100 + b * 10;
      if (L === 4) return N(`100원짜리 동전 ${a}개와 10원짜리 동전 ${b}개는 모두 얼마인가요?`, tot, [a * 100 + (b % 10) * 10, a * 100 + b, tot + 100, tot - 10, tot + 10], { fmt: v => `${v}원`, e: `${a * 100} + ${b * 10} = ${tot}(원)` });
      const t10 = R.int(0, 9); const have = 500 + a * 100 + t10 * 10; const price = R.int(4, 9) * 100 + R.int(1, 9) * 10; if (have >= price) return U1[5](R, L);
      return N(`500원짜리 1개, 100원짜리 ${a}개, 10원짜리 ${t10}개가 있어요. ${price}원짜리 공책을 사려면 얼마가 더 있어야 하나요?`, price - have, [have, price - have + 10, price - have - 10, price - have + 100, price - 500], { fmt: v => `${v}원`, lo: 10, e: `가진 돈: 500 + ${a * 100} + ${t10 * 10} = ${have}(원)<br>${price} − ${have} = ${price - have}(원)` });
    },
    // 수 카드
    { min: 2, max: 5, f: (R, L) => {
      const ds = R.sample(L >= 4 ? [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] : [1, 2, 3, 4, 5, 6, 7, 8, 9], 3); if (L >= 4 && !ds.includes(0) && R.chance(.6)) ds[2] = 0;
      const nums = []; for (const a of ds) for (const b of ds) for (const c of ds) if (a !== b && b !== c && a !== c && a > 0) nums.push(a * 100 + b * 10 + c);
      nums.sort((p, q) => p - q); const big = R.chance(.5); const k = L === 5 ? 1 : 0;
      const ans = big ? nums[nums.length - 1 - k] : nums[k];
      const list = (big ? nums.slice().reverse() : nums).slice(0, k + 2);
      return N(`수 카드 3장을 한 번씩 써서 세 자리 수를 만들어요. ${k ? '둘째로 ' : '가장 '}${big ? '큰' : '작은'} 수는?<br>${cards(ds)}`, ans, nums.concat([ans + 1, ans - 1]), { e: `${big ? '큰' : '작은'} 수부터: ${list.join(', ')} …<br>답: ${ans}` });
    } },
    // 읽기·쓰기
    (R, L) => {
      const n = R.int(1, 9) * 100 + (L <= 2 ? R.int(1, 9) : R.int(0, 9)) * 10 + R.int(L >= 3 ? 0 : 1, 9); const h = Math.floor(n / 100), t = Math.floor(n / 10) % 10, o = n % 10;
      const e = `${readNum(n)} = ${h * 100}${t ? ' + ' + t * 10 : ''}${o ? ' + ' + o : ''} = ${n}`;
      if (R.chance(.5)) return N(`다음을 수로 쓰면?<br><b>${readNum(n)}</b>`, n, [h * 1000 + t * 10 + o, h * 100 + o * 10 + t, h * 10 + o, n + 10, n - 10, h * 1000 + o].filter(v => v !== n), { e });
      const ws = [n + 10, n - 10, h * 100 + o * 10 + t, n + 100, n - 1, n + 1].filter(v => v !== n && v >= 100 && v <= 999).map(readNum);
      return T(`다음 수를 바르게 읽은 것은?<br><b style="font-size:1.2em">${n}</b>`, readNum(n), ws, `${n} → ${readNum(n)}`);
    },
  ];

  /* ===== 2. 여러 가지 도형 ===== */
  const SHN = { 3: '삼각형', 4: '사각형', 5: '오각형', 6: '육각형', 0: '원' };
  const polyPts = (R, n, cx, cy, r, irregular) => { const pts = []; const rot = R.next() * Math.PI * 2; for (let i = 0; i < n; i++) { const t = rot + i * 2 * Math.PI / n + (irregular ? (R.next() - 0.5) * (Math.PI / n) * 0.8 : 0); const rr = r * (irregular ? 0.75 + R.next() * 0.25 : 1); pts.push(`${(cx + rr * Math.cos(t)).toFixed(1)},${(cy + rr * Math.sin(t)).toFixed(1)}`); } return pts.join(' '); };
  const shapeAt = (R, n, cx, cy, r, col, irr) => n === 0 ? `<circle cx="${cx}" cy="${cy}" r="${r * 0.85}" fill="${col}" stroke="#333"/>` : `<polygon points="${polyPts(R, n, cx, cy, r, irr)}" fill="${col}" stroke="#333"/>`;
  const COLS = ['#f4a259', '#8cc0e8', '#a7d48c', '#f29ac0', '#f5d76e', '#c9b3e6'];
  const cubes = (hs) => { // 한 줄로 쌓은 쌓기나무
    const s0 = 24, d = 10; const H = Math.max(...hs); let s = '';
    hs.forEach((h, i) => { for (let k = 0; k < h; k++) { const x = 6 + i * s0, y = 6 + d + (H - 1 - k) * s0; s += `<path d="M${x} ${y} h${s0} v${s0} h${-s0} z" fill="#f4c27a" stroke="#6b4a12"/><path d="M${x} ${y} l${d} ${-d} h${s0} l${-d} ${d} z" fill="#f8d9a6" stroke="#6b4a12"/><path d="M${x + s0} ${y} l${d} ${-d} v${s0} l${-d} ${d} z" fill="#d9a35a" stroke="#6b4a12"/>`; } });
    return svg(hs.length * s0 + d + 14, H * s0 + d + 12, s);
  };
  const TF = {
    t: ['삼각형은 변이 3개입니다.', '사각형은 꼭짓점이 4개입니다.', '원은 꼭짓점이 없습니다.', '원은 곧은 선이 없습니다.', '오각형은 변이 5개입니다.', '육각형은 꼭짓점이 6개입니다.', '원은 어느 쪽에서 보아도 똑같이 동그란 모양입니다.', '삼각형은 곧은 선 3개로 둘러싸여 있습니다.'],
    f: ['삼각형은 꼭짓점이 4개입니다.', '원은 변이 1개입니다.', '사각형은 변이 3개입니다.', '오각형은 꼭짓점이 6개입니다.', '육각형은 변이 5개입니다.', '원에는 뾰족한 부분이 있습니다.', '사각형은 굽은 선으로 둘러싸여 있습니다.', '삼각형의 변은 4개입니다.'],
  };
  const FIX = { '삼각형은 꼭짓점이 4개입니다.': '삼각형의 꼭짓점은 3개', '원은 변이 1개입니다.': '원은 변이 없어요', '사각형은 변이 3개입니다.': '사각형의 변은 4개', '오각형은 꼭짓점이 6개입니다.': '오각형의 꼭짓점은 5개', '육각형은 변이 5개입니다.': '육각형의 변은 6개', '원에는 뾰족한 부분이 있습니다.': '원은 뾰족한 부분이 없어요', '사각형은 굽은 선으로 둘러싸여 있습니다.': '사각형은 곧은 선 4개로 둘러싸여 있어요', '삼각형의 변은 4개입니다.': '삼각형의 변은 3개' };
  const U2 = [
    // 도형 이름
    (R, L) => {
      const n = R.pick([3, 4, 5, 6, 0].slice(0, R.lv(L, [3, 5, 5, 5, 5]))); const irr = L >= 3;
      const pic = svg(90, 80, shapeAt(R, n, 45, 40, 34, R.pick(COLS), irr));
      return T(`이 도형의 이름은?<br>${pic}`, SHN[n], Object.values(SHN), n ? `변 ${n}개, 꼭짓점 ${n}개 → ${SHN[n]}` : '곧은 선·꼭짓점이 없고 동그란 모양 → 원');
    },
    // 변·꼭짓점 수
    (R, L) => {
      if (L <= 2) { const n = R.pick(L === 1 ? [3, 4] : [3, 4, 5, 6]); const what = R.pick(['변', '꼭짓점']); return N(`${SHN[n]}의 ${what}은 몇 개인가요?`, n, [n + 1, n - 1, n + 2, 0, n * 2], { e: `${SHN[n]}: 변 ${n}개, 꼭짓점 ${n}개` }); }
      if (L === 3) { const n = R.pick([3, 4, 5, 6]); return N(`${SHN[n]}의 변과 꼭짓점은 모두 몇 개인가요?`, 2 * n, [n, 2 * n + 1, 2 * n - 1, 2 * n + 2, n + 1], { e: `변 ${n}개 + 꼭짓점 ${n}개<br>${n} + ${n} = ${2 * n}` }); }
      if (L === 4) { const [a, b] = R.sample([3, 4, 5, 6], 2); return N(`${pp(SHN[a], '과', '와')} ${SHN[b]}의 꼭짓점은 모두 몇 개인가요?`, a + b, [a + b + 1, a + b - 1, a * b, Math.abs(a - b), a + b + 2], { e: `${a} + ${b} = ${a + b}` }); }
      const [a, b] = R.sample([3, 4, 5, 6], 2); const p = R.int(2, 3), q = R.int(1, 3);
      const ans = a * p + b * q;
      return N(`${SHN[a]} ${p}개와 ${SHN[b]} ${q}개가 있어요. 변은 모두 몇 개인가요?`, ans, [a + b, a * p + b, a + b * q, ans + 1, ans - 1, (a + b) * (p + q)], { e: `${SHN[a]}: ${Array(p).fill(a).join(' + ')} = ${a * p}<br>${SHN[b]}: ${Array(q).fill(b).join(' + ')} = ${b * q}<br>${a * p} + ${b * q} = ${ans}` });
    },
    // 그림에서 도형 세기
    (R, L) => {
      const k = R.lv(L, [5, 6, 8, 10, 10]); const kinds = R.lv(L, [[3, 4, 0], [3, 4, 0], [3, 4, 5, 0], [3, 4, 5, 6, 0], [3, 4, 5, 6, 0]]);
      const list = []; for (let i = 0; i < k; i++) list.push(R.pick(kinds));
      const cnt = n => list.filter(v => v === n).length;
      let s = ''; list.forEach((n, i) => s += shapeAt(R, n, 24 + (i % 5) * 50, 24 + Math.floor(i / 5) * 48, 21, R.pick(COLS), false));
      const pic = svg(5 * 50 + 4, Math.ceil(k / 5) * 48 + 4, s);
      if (L <= 4) { const n = R.pick(kinds.filter(v => cnt(v) > 0)); return N(`<b>${SHN[n]}</b>은 몇 개인가요?<br>${pic}`, cnt(n), [cnt(n) + 1, cnt(n) - 1, k - cnt(n), cnt(n) + 2], { lo: 1, e: `${n ? `변이 ${n}개인 도형` : '동그란 도형'}을 세면 ${cnt(n)}개` }); }
      const ans = list.reduce((a, n) => a + n, 0); const parts = [3, 4, 5, 6].filter(n => cnt(n)).map(n => `${n}×${cnt(n)}`);
      return N(`도형들의 꼭짓점은 모두 몇 개인가요?<br>${pic}`, ans, [ans + 1, ans - 1, ans + 3, ans - 3, ans + 4], { e: `${[3, 4, 5, 6].filter(n => cnt(n)).map(n => `${SHN[n]} ${cnt(n)}개: ${n * cnt(n)}`).join(', ')}${cnt(0) ? ', 원: 0' : ''}<br>합: ${ans}개` });
    },
    // 쌓기나무
    (R, L) => {
      const len = R.lv(L, [2, 3, 3, 4, 4]); const hs = []; for (let i = 0; i < len; i++) hs.push(R.int(1, R.lv(L, [2, 3, 3, 3, 4])));
      const tot = hs.reduce((a, b) => a + b, 0);
      if (L <= 3) return N(`쌓기나무는 모두 몇 개인가요?<br>${cubes(hs)}`, tot, [tot + 1, tot - 1, len, Math.max(...hs), tot + 2], { lo: 1, e: `${hs.join(' + ')} = ${tot}(개)` });
      if (L === 4) { const fl = R.int(2, 3); const c = hs.filter(h => h >= fl).length; if (!c) return U2[3](R, L); return N(`${fl}층에 있는 쌓기나무는 몇 개인가요?<br>${cubes(hs)}`, c, [tot, c + 1, c - 1, hs.filter(h => h >= fl - 1).length, len], { e: `높이가 ${fl}층 이상인 칸: ${c}칸<br>→ ${c}개` }); }
      const mx = Math.max(...hs); const need = mx * len - tot; if (need === 0) return U2[3](R, L);
      return N(`모든 칸을 ${mx}층으로 똑같이 쌓으려면 쌓기나무가 몇 개 더 필요한가요?<br>${cubes(hs)}`, need, [tot, mx * len, need + 1, need - 1, need + 2], { lo: 1, e: `칸마다 더 필요한 수: ${hs.map(h => mx - h).join(' + ')} = ${need}(개)` });
    },
    // 옳은 것 / 옳지 않은 것
    { min: 2, max: 5, f: (R, L) => {
      if (L <= 3 || R.chance(.5)) { const a = R.pick(TF.t); return T('다음 중 <u>옳은</u> 것은?', a, R.sample(TF.f, 4), `옳은 문장: ${a}`); }
      const a = R.pick(TF.f); return T('다음 중 <u>옳지 않은</u> 것은?', a, R.sample(TF.t, 4), `바르게 고치면: ${FIX[a]}<br>답: ${a}`);
    } },
    // 설명으로 도형 찾기
    (R, L) => {
      const n = R.pick([3, 4, 5, 6]);
      const q = L <= 2 ? `변이 ${n}개인 도형은?` : L === 3 ? `꼭짓점이 ${n}개인 도형은?` : `변과 꼭짓점이 모두 ${2 * n}개인 도형은?`;
      return T(q, SHN[n], Object.values(SHN), L >= 4 ? `변 ${n}개 + 꼭짓점 ${n}개 = ${2 * n}개<br>→ ${SHN[n]}` : `${n}개 → ${SHN[n]}`);
    },
    // 막대로 도형 만들기
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const n = R.pick([3, 4]); const k = R.int(2, 4); return N(`막대로 겹치지 않게 ${SHN[n]} ${k}개를 만들려면 막대가 몇 개 필요한가요?`, n * k, [n + k, n * k + 1, n * k - 1, n * (k + 1), n * k + n], { e: `${SHN[n]} 1개에 막대 ${n}개<br>${Array(k).fill(n).join(' + ')} = ${n * k}(개)` }); }
      if (L === 4) { const m = R.int(10, 20); const n = R.pick([3, 4]); const ans = Math.floor(m / n); return N(`막대 ${m}개로 겹치지 않게 ${pp(SHN[n], '을', '를')} 만들어요. ${pp(SHN[n], '은', '는')} 최대 몇 개 만들 수 있나요?`, ans, [ans + 1, ans - 1, m % n, ans + 2], { e: `${SHN[n]} 1개에 ${n}개씩<br>${n}씩 ${ans}번 = ${n * ans}, 남는 막대 ${m - n * ans}개 → ${ans}개` }); }
      const a = R.int(1, 3), b = R.int(1, 3); const used = 3 * a + 4 * b; const m = used + R.int(1, 6);
      return N(`막대 ${m}개가 있어요. 삼각형 ${a}개와 사각형 ${b}개를 겹치지 않게 만들었어요. 남은 막대는 몇 개인가요?`, m - used, [m - 3 - 4, m - used + 1, m - used - 1, used, m - a - b], { e: `쓴 막대: ${3 * a} + ${4 * b} = ${used}<br>${m} − ${used} = ${m - used}(개)` });
    } },
  ];

  /* ===== 3. 덧셈과 뺄셈 ===== */
  const addPair = (R, L) => { // 받아올림 있는 덧셈
    if (L === 1) { let a, b; do { a = R.int(11, 89); b = R.int(2, 9); } while (a % 10 + b < 10); return [a, b]; }
    let a, b; do { a = R.int(15, 89); b = R.int(12, 89); } while (a % 10 + b % 10 < 10 || (L <= 2 && a + b >= 100) || (L >= 3 && a + b < 100 && R.chance(.6))); return [a, b];
  };
  const subPair = (R, L) => { // 받아내림 있는 뺄셈
    if (L === 1) { let a, b; do { a = R.int(21, 90); b = R.int(2, 9); } while (a % 10 >= b); return [a, b]; }
    let a, b; do { a = R.int(31, 99); b = R.int(12, a - 5); } while (a % 10 >= b % 10); return [a, b];
  };
  const addE = (a, b) => { const o = a % 10 + b % 10; const t = Math.floor(a / 10) + Math.floor(b / 10) + 1; return `일의 자리: ${a % 10} + ${b % 10} = ${o} → ${o % 10}, 10을 올림<br>십의 자리: ${Math.floor(a / 10)}${b >= 10 ? ' + ' + Math.floor(b / 10) : ''} + 1 = ${t}<br>${a} + ${b} = ${a + b}`; };
  const subE = (a, b) => `일의 자리: 10 + ${a % 10} − ${b % 10} = ${10 + a % 10 - b % 10} (10을 받아내림)<br>십의 자리: ${Math.floor(a / 10)} − 1${b >= 10 ? ' − ' + Math.floor(b / 10) : ''} = ${Math.floor(a / 10) - 1 - Math.floor(b / 10)}<br>${a} − ${b} = ${a - b}`;
  const U3 = [
    // 덧셈
    (R, L) => { const [a, b] = addPair(R, L); const s = a + b; return N(`${a} + ${b} = ?`, s, [s - 10, s + 10, s - 1, s + 1, s + 20], { e: addE(a, b) }); },
    // 뺄셈
    (R, L) => { const [a, b] = subPair(R, L); const d = a - b; const noBorrow = (Math.floor(a / 10) - Math.floor(b / 10)) * 10 + (b % 10 - a % 10); return N(`${a} − ${b} = ?`, d, [d + 10, d - 10, noBorrow, d + 1, d - 1, a + b], { e: subE(a, b) }); },
    // 세 수의 계산
    { min: 3, max: 5, f: (R, L) => {
      const a = R.int(15, 60), b = R.int(12, 39), c = R.int(8, Math.min(39, a + b - 5)); const t = R.int(0, L >= 4 ? 2 : 1);
      if (t === 0) { const v = a + b - c; return N(`${a} + ${b} − ${c} = ?`, v, [a + b + c, a - b + c, v + 10, v - 10, v + 1], { e: `앞에서부터 차례로<br>${a} + ${b} = ${a + b}<br>${a + b} − ${c} = ${v}` }); }
      if (t === 1) { if (a - b < 1) return U3[2].f(R, L); const v = a - b + c; return N(`${a} − ${b} + ${c} = ?`, v, [a - b - c, a + b + c, a - (b + c), v + 10, v - 10], { e: `앞에서부터 차례로<br>${a} − ${b} = ${a - b}<br>${a - b} + ${c} = ${v}` }); }
      const cc = R.int(5, Math.max(6, a - b - 2)); if (a - b - cc < 1) return U3[2].f(R, L); const v = a - b - cc; return N(`${a} − ${b} − ${cc} = ?`, v, [a - b + cc, a - (b - cc), v + 10, v - 10, v + 1], { e: `앞에서부터 차례로<br>${a} − ${b} = ${a - b}<br>${a - b} − ${cc} = ${v}` });
    } },
    // □ 구하기
    { min: 2, max: 5, f: (R, L) => {
      const [a, b] = addPair(R, Math.min(L, 2)); const s = a + b; const t = R.int(0, L >= 4 ? 2 : 1);
      if (t === 0) return N(`□ + ${b} = ${s}<br>□에 알맞은 수는?`, a, [s + b, a + 10, a - 10, a + 1, a - 1], { e: `□ = ${s} − ${b}<br>□ = ${a}` });
      if (t === 1) return N(`${s} − □ = ${a}<br>□에 알맞은 수는?`, b, [s + a, b + 10, b - 10, b + 1, b - 1], { e: `□ = ${s} − ${a}<br>□ = ${b}` });
      return N(`□ − ${b} = ${a}<br>□에 알맞은 수는?`, s, [a - b, s - 10, s + 10, s + 1, s - 1], { e: `□ = ${a} + ${b}<br>□ = ${s}` });
    } },
    // 덧셈식 ↔ 뺄셈식
    { min: 2, max: 5, f: (R) => {
      const [a, b] = addPair(R, 2); const s = a + b;
      if (R.chance(.5)) return T(`덧셈식 <b>${a} + ${b} = ${s}</b>를 뺄셈식으로 바르게 나타낸 것은?`, R.pick([`${s} − ${a} = ${b}`, `${s} − ${b} = ${a}`]), [`${a} − ${b} = ${s}`, `${b} − ${a} = ${s}`, `${s} − ${a} = ${a}`, `${s} − ${b} = ${b}`, `${a} − ${s} = ${b}`, `${s} − ${a} = ${s}`], `${s} − ${a} = ${b}<br>${s} − ${b} = ${a}`);
      return T(`뺄셈식 <b>${s} − ${a} = ${b}</b>를 덧셈식으로 바르게 나타낸 것은?`, R.pick([`${a} + ${b} = ${s}`, `${b} + ${a} = ${s}`]), [`${s} + ${a} = ${b}`, `${s} + ${b} = ${a}`, `${a} + ${s} = ${b}`, `${b} + ${s} = ${a}`, `${a} + ${a} = ${s}`], `${a} + ${b} = ${s}<br>${b} + ${a} = ${s}`);
    } },
    // 문장제
    (R, L) => {
      const nm = R.pick(NAMES);
      if (L <= 2) {
        if (R.chance(.5)) { const [a, b] = addPair(R, L); return N(`색종이가 ${a}장 있어요. ${b}장을 더 샀어요.<br>색종이는 모두 몇 장인가요?`, a + b, [a + b - 10, a + b + 10, a - b, a + b + 1], { e: `${a} + ${b} = ${a + b}(장)` }); }
        const [a, b] = subPair(R, L); return N(`귤이 ${a}개 있어요. ${b}개를 먹었어요.<br>남은 귤은 몇 개인가요?`, a - b, [a + b, a - b + 10, a - b - 10, a - b + 1], { e: `${a} − ${b} = ${a - b}(개)` });
      }
      if (L === 3) { const [a, b] = subPair(R, 2); return N(`${pp(nm, '은', '는')} 줄넘기를 ${a}번, 동생은 ${b}번 했어요.<br>${pp(nm, '은', '는')} 동생보다 몇 번 더 했나요?`, a - b, [a + b, a - b + 10, a - b - 10, a - b + 1, a - b - 1], { e: `${a} − ${b} = ${a - b}(번)` }); }
      if (L === 4) { const a = R.int(25, 60), b = R.int(8, 19), c = R.int(12, 30); const v = a - b + c; return N(`버스에 ${a}명이 타고 있었어요. 정류장에서 ${b}명이 내리고 ${c}명이 탔어요.<br>지금 버스에 탄 사람은 몇 명인가요?`, v, [a + b + c, a - b - c, v + 10, v - 10, v + 1], { e: `${a} − ${b} = ${a - b}<br>${a - b} + ${c} = ${v}(명)` }); }
      const x = R.int(25, 70), k = R.int(12, 29); const wrong = x - k; const right = x + k;
      return N(`어떤 수에 ${k}${hasB(k) ? '을' : '를'} 더해야 할 것을 잘못하여 뺐더니 ${wrong}${hasB(wrong) ? '이' : '가'} 되었어요.<br>바르게 계산하면 얼마인가요?`, right, [x, wrong - k, right + 10, right - 10, wrong + 2 * k + 10], { e: `어떤 수: ${wrong} + ${k} = ${x}<br>바른 계산: ${x} + ${k} = ${right}` });
    },
    // 계산 결과 비교
    { min: 1, max: 4, f: (R, L) => {
      const big = R.chance(.5); const items = []; const used = new Set();
      while (items.length < 5) { const plus = R.chance(.5); const [a, b] = plus ? addPair(R, Math.min(L, 2)) : subPair(R, Math.min(L, 2)); const v = plus ? a + b : a - b; if (used.has(v)) continue; used.add(v); items.push([`${a} ${plus ? '+' : '−'} ${b}`, v]); }
      const ex = items.reduce((p, c) => (big ? c[1] > p[1] : c[1] < p[1]) ? c : p);
      return T(`계산 결과가 가장 ${big ? '큰' : '작은'} 것은?`, ex[0], items.filter(i => i !== ex).map(i => i[0]), items.map(i => `${i[0]} = ${i[1]}`).join(', ') + `<br>가장 ${big ? '큰' : '작은'} 것: ${ex[0]}`);
    } },
    // 수 카드로 두 자리 수 만들기
    { min: 4, max: 5, f: (R, L) => {
      const ds = R.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 4); const s = ds.slice().sort((a, b) => b - a);
      if (L === 4) { const x1 = s[0] * 10 + s[2], x2 = s[1] * 10 + s[3]; const ans = x1 + x2; return N(`수 카드 4장을 한 번씩 써서 두 자리 수 2개를 만들어요. 두 수의 합이 가장 클 때, 그 합은?<br>${cards(ds)}`, ans, [s[0] * 10 + s[1] + s[2] * 10 + s[3] + 9, ans + 1, ans - 1, ans + 10, ans - 10, s[0] * 10 + s[1]], { e: `큰 수 ${s[0]}, ${jo(s[1], '을', '를')} 십의 자리에<br>${x1} + ${x2} = ${ans}` }); }
      const big = s[0] * 10 + s[1], small = s[3] * 10 + s[2]; const ans = big - small;
      return N(`수 카드 4장 중 2장으로 만들 수 있는 가장 큰 두 자리 수와 가장 작은 두 자리 수의 차는?<br>${cards(ds)}`, ans, [big + small, big - (s[2] * 10 + s[3]), ans + 10, ans - 10, ans + 1], { e: `가장 큰 수 ${big}, 가장 작은 수 ${small}<br>${big} − ${small} = ${ans}` });
    } },
  ];

  /* ===== 4. 길이 재기 ===== */
  const ruler = (max, start, len, col = '#f4a259') => {
    const u = 26, W = max * u + 30; let s = `<rect x="${12 + start * u}" y="6" width="${len * u}" height="14" rx="4" fill="${col}" stroke="#555"/>`;
    s += `<rect x="4" y="26" width="${W - 8}" height="34" fill="#fffbe8" stroke="#888"/>`;
    for (let i = 0; i <= max; i++) { const x = 12 + i * u; s += `<line x1="${x}" y1="26" x2="${x}" y2="38" stroke="#333"/><text x="${x}" y="54" font-size="11" text-anchor="middle">${i}</text>`; if (i < max) s += `<line x1="${x + u / 2}" y1="26" x2="${x + u / 2}" y2="32" stroke="#333" stroke-width="0.7"/>`; }
    s += `<line x1="${12 + start * u}" y1="20" x2="${12 + start * u}" y2="26" stroke="#555" stroke-dasharray="2"/><line x1="${12 + (start + len) * u}" y1="20" x2="${12 + (start + len) * u}" y2="26" stroke="#555" stroke-dasharray="2"/>`;
    return svg(W, 64, s);
  };
  const OBJ = ['연필', '크레파스', '나뭇잎', '리본', '색 테이프', '못', '머리핀', '빨대'];
  const U4 = [
    // 자로 재기
    (R, L) => {
      const nm = R.pick(OBJ); const len = R.int(2, 8); const start = L <= 2 ? 0 : R.int(1, Math.min(5, 10 - len));
      const max = Math.max(10, start + len + 1);
      return N(`${nm}의 길이는 몇 cm인가요?<br>${ruler(max, start, len)}`, len, [start + len, len + 1, len - 1, start, len + 2], { lo: 1, fmt: cmF, e: start ? `${start}부터 ${start + len}까지 1 cm가 ${len}번<br>${start + len} − ${start} = ${len}(cm)` : `0부터 ${len}까지 → ${len} cm` });
    },
    // 약 몇 cm
    { min: 3, max: 5, f: (R, L) => {
      const nm = R.pick(OBJ); const whole = R.int(3, 7); const up = R.chance(.5); const len = whole + (up ? 0.7 : 0.3); const start = L === 3 ? 0 : R.int(1, 2);
      const ans = up ? whole + 1 : whole;
      return N(`${nm}의 길이는 약 몇 cm인가요?<br>${ruler(10, start, len)}`, ans, [up ? whole : whole + 1, ans + start, ans + 1, ans - 1], { lo: 1, fmt: v => `약 ${v} cm`, e: `${start ? `${start}부터 재면 ` : ''}${whole} cm와 ${whole + 1} cm 사이<br>${ans} cm에 더 가까워요 → 약 ${ans} cm` });
    } },
    // 1 cm 개념
    { min: 1, max: 3, f: (R, L) => {
      const n = R.int(2, 9);
      if (L <= 2) return N(`1 cm가 ${n}번이면 몇 cm인가요?`, n, [n + 1, n - 1, 1, n * 10, n + 2], { lo: 1, fmt: cmF, e: `1 cm가 ${n}번 → ${n} cm` });
      const k = R.int(2, 4), m = R.int(2, 4);
      return N(`길이가 ${k} cm인 막대 ${m}개를 겹치지 않게 이어 놓았어요. 모두 몇 cm인가요?`, k * m, [k + m, k * m + k, k * m - k, k * m + 1], { lo: 1, fmt: cmF, e: `${Array(m).fill(k).join(' + ')} = ${k * m}(cm)` });
    } },
    // 단위길이로 재기 (그림)
    (R, L) => {
      const u = R.pick([['클립', 2], ['지우개', 3], ['풀', 4]]); const n = R.int(L <= 2 ? 2 : 3, L <= 2 ? 5 : 6);
      const W = n * u[1] * 14; let s = `<rect x="6" y="6" width="${W}" height="12" rx="3" fill="#8cc0e8" stroke="#357"/>`;
      for (let i = 0; i < n; i++) s += `<rect x="${6 + i * u[1] * 14 + 1}" y="26" width="${u[1] * 14 - 2}" height="12" rx="3" fill="#f5d76e" stroke="#8a6d00"/><text x="${6 + i * u[1] * 14 + u[1] * 7}" y="36" font-size="9" text-anchor="middle">${u[0]}</text>`;
      const pic = svg(W + 12, 44, s);
      if (L <= 2) return N(`막대의 길이는 ${pp(u[0], '으로', '로')} 몇 번인가요?<br>${pic}`, n, [n + 1, n - 1, n + 2, n * 2, n - 2], { lo: 1, fmt: v => `${v}번`, e: `${pp(u[0], '을', '를')} 세면 ${n}번` });
      const ans = n * u[1];
      return N(`${u[0]} 한 개의 길이는 ${u[1]} cm예요. 막대의 길이는 몇 cm인가요?<br>${pic}`, ans, [n, n + u[1], ans + u[1], ans - u[1], ans + 1], { lo: 1, fmt: cmF, e: `${u[0]} ${n}번<br>${Array(n).fill(u[1]).join(' + ')} = ${ans}(cm)` });
    },
    // 길이 어림 (상식)
    { min: 1, max: 3, f: (R) => {
      const C = [['엄지손가락의 너비', 1], ['클립의 길이', 3], ['지우개의 길이', 5], ['연필의 길이', 15]];
      const [nm, v] = R.pick(C); const opts = [1, 3, 5, 15, 100, 200, 50];
      const ds = opts.filter(o => o !== v && (o > v * 2.5 || o * 2.5 < v));
      return N(`${pp(nm, '은', '는')} 약 몇 cm일까요?`, v, ds, { fmt: v2 => `약 ${v2} cm`, e: `1 cm 크기를 생각해 어림하기<br>${nm}: 약 ${v} cm` });
    } },
    // 길이의 합·차 문장제
    { min: 2, max: 5, f: (R, L) => {
      const a = R.int(L <= 3 ? 8 : 25, L <= 3 ? 30 : 60), b = R.int(5, a - 3);
      if (L === 2) return N(`빨간 끈은 ${a} cm, 파란 끈은 ${b} cm예요.<br>빨간 끈은 파란 끈보다 몇 cm 더 긴가요?`, a - b, [a + b, a - b + 1, a - b - 1, a - b + 10], { lo: 1, fmt: cmF, e: `${a} − ${b} = ${a - b}(cm)` });
      if (L === 3) return N(`색 테이프 ${a} cm와 ${b} cm를 겹치지 않게 이어 붙였어요. 모두 몇 cm인가요?`, a + b, [a - b, a + b + 1, a + b - 1, a + b + 10, a + b - 10], { lo: 1, fmt: cmF, e: `${a} + ${b} = ${a + b}(cm)` });
      const o = R.int(2, Math.min(9, b - 1)); const v = a + b - o;
      return N(`색 테이프 ${a} cm와 ${b} cm를 ${o} cm만큼 겹쳐서 이어 붙였어요. 이어 붙인 색 테이프의 전체 길이는 몇 cm인가요?`, v, [a + b, a + b + o, a - b + o, v + 1, v - 10], { lo: 1, fmt: cmF, e: `${a} + ${b} = ${a + b}<br>겹친 만큼 빼기: ${a + b} − ${o} = ${v}(cm)` });
    } },
    // 모눈 위의 선 길이
    { min: 2, max: 5, f: (R, L) => {
      const segs = R.lv(L, [1, 2, 3, 4, 5]); let x = 0, y = 0, dir = 0; const pts = [[0, 0]]; const ls = [];
      for (let i = 0; i < segs; i++) { const l = R.int(1, 3); if (dir === 0) x += l; else y += l; ls.push(l); pts.push([x, y]); dir = 1 - dir; }
      const tot = ls.reduce((a, b) => a + b, 0);
      const u = 22; const W = (x + 1) * u + 10, H = (y + 1) * u + 10; let s = '';
      for (let i = 0; i <= x + 1; i++) s += `<line x1="${5 + i * u}" y1="5" x2="${5 + i * u}" y2="${H - 5}" stroke="#ddd"/>`; for (let j = 0; j <= y + 1; j++) s += `<line x1="5" y1="${5 + j * u}" x2="${W - 5}" y2="${5 + j * u}" stroke="#ddd"/>`;
      s += `<polyline points="${pts.map(([a, b]) => `${5 + a * u},${5 + b * u}`).join(' ')}" fill="none" stroke="#d0453a" stroke-width="3"/>`;
      return N(`모눈 한 칸의 길이는 1 cm예요. 빨간 선의 길이는 몇 cm인가요?<br>${svg(W, H, s)}`, tot, [tot + 1, tot - 1, tot + 2, segs], { lo: 1, fmt: cmF, e: segs > 1 ? `${ls.join(' + ')} = ${tot}(cm)` : `${tot}칸 → ${tot} cm` });
    } },
    // 가장 가깝게 어림한 사람
    { min: 3, max: 5, f: (R) => {
      const real = R.int(10, 40); const ppl = R.sample(NAMES, 5); const offs = R.shuffle([1, -2, 3, -4, 5, 2, -3, 4]).slice(0, 5);
      const best = offs.reduce((p, c) => Math.abs(c) < Math.abs(p) ? c : p); if (offs.filter(o => Math.abs(o) === Math.abs(best)).length > 1) return U4[7].f(R);
      const guesses = offs.map(o => real + o); const ans = ppl[offs.indexOf(best)];
      return T(`실제 길이가 ${real} cm인 끈을 어림했어요.<br>${ppl.map((p, i) => `${p}: ${guesses[i]} cm`).join(', ')}<br>가장 가깝게 어림한 사람은?`, ans, ppl.filter(p => p !== ans), `실제 길이와의 차: ${ppl.map((p, i) => `${p} ${Math.abs(offs[i])}`).join(', ')}<br>차가 가장 작은 사람: ${ans}`);
    } },
  ];

  /* ===== 5. 분류하기 ===== */
  const CLR = [['빨간색', '#e45545'], ['파란색', '#4a86d9'], ['노란색', '#f5c518']];
  const SHP = [['원', 0], ['삼각형', 3], ['사각형', 4]];
  const itemsPic = (R, list) => { let s = ''; list.forEach(([c, sh, big], i) => { s += shapeAt(R, sh, 26 + (i % 6) * 46, 26 + Math.floor(i / 6) * 46, big ? 17 : 13, CLR[c][1], false); }); return svg(6 * 46 + 8, Math.ceil(list.length / 6) * 46 + 6, s); };
  const table = (head, rows) => `<table style="border-collapse:collapse;margin:4px 0;font-size:0.95em">${[head, rows].map((r, i) => `<tr>${r.map(c => `<td style="border:1px solid #888;padding:3px 8px;text-align:center;${i === 0 ? 'background:#eef4e0' : ''}">${c}</td>`).join('')}</tr>`).join('')}</table>`;
  const GOOD = ['색깔', '모양', '다리의 수', '바퀴의 수', '구멍의 수', '날 수 있는 것과 날 수 없는 것', '물에 사는 것과 땅에 사는 것'];
  const BAD = ['예쁜 것과 예쁘지 않은 것', '좋아하는 것과 싫어하는 것', '귀여운 것과 귀엽지 않은 것', '멋있는 것과 멋없는 것', '맛있는 것과 맛없는 것', '재미있는 것과 재미없는 것'];
  const FRUIT = ['사과', '포도', '딸기', '바나나', '귤', '수박'];
  const ANIM = [['닭', 2], ['오리', 2], ['참새', 2], ['개', 4], ['고양이', 4], ['토끼', 4], ['소', 4], ['뱀', 0], ['물고기', 0]];
  const U5 = [
    // 분류 기준
    (R, L) => {
      if (R.chance(L <= 2 ? 1 : .5)) return T('분류 기준으로 알맞은 것은?', ...(() => { const a = R.pick(GOOD); return [a, R.sample(BAD, 5), `누가 분류해도 결과가 같은 기준<br>→ ${a}`]; })());
      const a = R.pick(BAD); return T('분류 기준으로 알맞지 <u>않은</u> 것은?', a, R.sample(GOOD, 5), `‘${a}’은 사람마다 생각이 달라<br>분명한 기준이 아니에요. → ${a}`);
    },
    // 그림에서 세기
    (R, L) => {
      const k = R.lv(L, [6, 8, 10, 12, 12]); const list = []; for (let i = 0; i < k; i++) list.push([R.int(0, 2), R.pick([0, 3, 4]), false]);
      const pic = itemsPic(R, list); const cc = c => list.filter(v => v[0] === c).length; const cs = s => list.filter(v => v[1] === s).length;
      if (L <= 2) {
        if (R.chance(.5)) { const c = R.int(0, 2); return N(`<b>${CLR[c][0]}</b>은 몇 개인가요?<br>${pic}`, cc(c), [cc(c) + 1, cc(c) - 1, k - cc(c), cc(c) + 2], { e: `${CLR[c][0]}만 세면 ${cc(c)}개` }); }
        const [nm, s] = R.pick(SHP); return N(`<b>${nm}</b>${pp(nm, '은', '는').slice(nm.length)} 몇 개인가요?<br>${pic}`, cs(s), [cs(s) + 1, cs(s) - 1, k - cs(s), cs(s) + 2], { e: `${nm}만 세면 ${cs(s)}개` });
      }
      if (L <= 4) { const [c, s] = R.pick(list); const nm = SHP.find(v => v[1] === s)[0]; const ans = list.filter(v => v[0] === c && v[1] === s).length; return N(`<b>${CLR[c][0]} ${nm}</b>${pp(nm, '은', '는').slice(nm.length)} 몇 개인가요?<br>${pic}`, ans, [cc(c), cs(s), ans + 1, ans - 1, ans + 2], { e: `${CLR[c][0]} ${cc(c)}개 중 ${nm}: ${ans}개` }); }
      const cnt = [0, 1, 2].map(cc); if (new Set(cnt).size < 3) return U5[1](R, L); const ans = Math.max(...cnt) - Math.min(...cnt);
      return N(`색깔에 따라 분류했을 때, 가장 많은 색은 가장 적은 색보다 몇 개 더 많은가요?<br>${pic}`, ans, [Math.max(...cnt), Math.min(...cnt), ans + 1, ans - 1, ans + 2], { lo: 1, e: `${CLR.map((c, i) => `${c[0]} ${cnt[i]}`).join(', ')}<br>${Math.max(...cnt)} − ${Math.min(...cnt)} = ${ans}(개)` });
    },
    // 분류한 표 읽기
    (R, L) => {
      const fr = R.sample(FRUIT, 4); let cnt; do { cnt = fr.map(() => R.int(2, 9)); } while (new Set(cnt).size < 4);
      const tb = table(['과일', ...fr], ['학생 수(명)', ...cnt]);
      if (L <= 2) { const big = R.chance(.5); const i = cnt.indexOf(big ? Math.max(...cnt) : Math.min(...cnt)); return T(`좋아하는 과일을 조사한 표예요. 가장 ${big ? '많은' : '적은'} 학생이 좋아하는 과일은?<br>${tb}`, fr[i], [...fr.filter((_, j) => j !== i), R.pick(FRUIT.filter(f => !fr.includes(f)))], `가장 ${big ? '큰' : '작은'} 수: ${cnt[i]}명 → ${fr[i]}`); }
      const tot = cnt.reduce((a, b) => a + b, 0);
      if (L === 3) return N(`좋아하는 과일을 조사한 표예요. 조사한 학생은 모두 몇 명인가요?<br>${tb}`, tot, [tot + 1, tot - 1, tot + 10, Math.max(...cnt), tot - 2], { e: `${cnt.join(' + ')} = ${tot}(명)` });
      if (L === 4) { const [i, j] = R.sample([0, 1, 2, 3], 2); const hi = cnt[i] > cnt[j] ? i : j, lo = hi === i ? j : i; const ans = cnt[hi] - cnt[lo]; return N(`좋아하는 과일을 조사한 표예요. ${pp(fr[hi], '을', '를')} 좋아하는 학생은 ${pp(fr[lo], '을', '를')} 좋아하는 학생보다 몇 명 더 많은가요?<br>${tb}`, ans, [cnt[hi], cnt[lo], cnt[hi] + cnt[lo], ans + 1, ans - 1], { lo: 1, e: `${cnt[hi]} − ${cnt[lo]} = ${ans}(명)` }); }
      const m = R.int(0, 3); const tb2 = table(['과일', ...fr, '합계'], ['학생 수(명)', ...cnt.map((c, i) => i === m ? '?' : c), tot]);
      const rest = cnt.filter((_, i) => i !== m);
      return N(`좋아하는 과일을 조사한 표예요. ?에 알맞은 수는?<br>${tb2}`, cnt[m], [tot - cnt[m] + 1, cnt[m] + 1, cnt[m] - 1, cnt[m] + 2, tot], { lo: 1, e: `${rest.join(' + ')} = ${tot - cnt[m]}<br>${tot} − ${tot - cnt[m]} = ${cnt[m]}` });
    },
    // 글로 된 자료 세기
    { min: 2, max: 5, f: (R, L) => {
      const k = R.lv(L, [8, 8, 10, 12, 14]); const kinds = R.sample(['빨강', '파랑', '노랑', '초록'], L <= 3 ? 3 : 4); const list = []; for (let i = 0; i < k; i++) list.push(R.pick(kinds));
      const c = w => list.filter(v => v === w).length;
      if (L <= 4) { const w = R.pick(kinds.filter(v => c(v) > 0)); return N(`친구들이 좋아하는 색이에요.<br>${list.join(', ')}<br><b>${w}</b>${pp(w, '을', '를').slice(w.length)} 좋아하는 친구는 몇 명인가요?`, c(w), [c(w) + 1, c(w) - 1, k - c(w), c(w) + 2], { e: `${w}에 표시하며 세면 ${c(w)}명` }); }
      const cs = kinds.map(c); const mx = Math.max(...cs); if (cs.filter(v => v === mx).length > 1) return U5[3].f(R, L);
      const w = kinds[cs.indexOf(mx)];
      return T(`친구들이 좋아하는 색이에요.<br>${list.join(', ')}<br>가장 많은 친구가 좋아하는 색은?`, w, [...kinds.filter(v => v !== w), '보라', '분홍'], `${kinds.map((v, i) => `${v} ${cs[i]}`).join(', ')}<br>가장 많은 색: ${w}`);
    } },
    // 분류 기준 찾기
    { min: 3, max: 5, f: (R) => {
      const crit = R.int(0, 2); // 0 색, 1 모양, 2 크기
      const mk = (g) => { const it = []; for (let i = 0; i < 4; i++) it.push([crit === 0 ? [0, R.pick([1, 2])][g] : R.int(0, 2), crit === 1 ? [0, 3][g] : R.pick([0, 3, 4]), crit === 2 ? g === 1 : R.chance(.5)]); return it; };
      let A, B; do { A = mk(0); B = mk(1); } while (
        (crit !== 0 && (new Set(A.map(v => v[0])).size < 2 || new Set(B.map(v => v[0])).size < 2)) ||
        (crit !== 1 && (new Set(A.map(v => v[1])).size < 2 || new Set(B.map(v => v[1])).size < 2)) ||
        (crit !== 2 && (new Set(A.map(v => v[2])).size < 2 || new Set(B.map(v => v[2])).size < 2)));
      const draw = (list, ox) => list.map(([c, sh, big], i) => shapeAt(R, sh, ox + 22 + (i % 2) * 44, 24 + Math.floor(i / 2) * 44, big ? 17 : 10, CLR[c][1], false)).join('');
      const pic = svg(230, 100, `<rect x="2" y="2" width="100" height="94" rx="8" fill="none" stroke="#888" stroke-dasharray="4"/><rect x="124" y="2" width="100" height="94" rx="8" fill="none" stroke="#888" stroke-dasharray="4"/>` + draw(A, 8) + draw(B, 130));
      const nm = ['색깔', '모양', '크기'][crit];
      const why = ['왼쪽은 모두 빨간색, 오른쪽은 빨간색이 없어요.', '왼쪽은 모두 원, 오른쪽은 모두 삼각형이에요.', '왼쪽은 모두 작고, 오른쪽은 모두 커요.'][crit];
      return T(`무엇에 따라 분류한 것인가요?<br>${pic}`, nm, ['색깔', '모양', '크기', '무게', '냄새'].filter(v => v !== nm), `${why}<br>→ ${nm}`);
    } },
    // 다리 수로 분류
    { min: 1, max: 5, f: (R, L) => {
      const list = R.sample(ANIM, R.lv(L, [5, 5, 6, 7, 8])); const legs = [...new Set(list.map(a => a[1]))];
      const g = R.pick(legs); const sel = list.filter(a => a[1] === g); const c = sel.length;
      if (L <= 4) return N(`동물을 다리의 수에 따라 분류했어요.<br>${list.map(a => a[0]).join(', ')}<br>${g ? `다리가 ${g}개인` : '다리가 없는'} 동물은 몇 마리인가요?`, c, [c + 1, c - 1, list.length - c, c + 2], { e: `${sel.map(a => a[0]).join(', ')}<br>→ ${c}마리` });
      const tot = list.reduce((a, b) => a + b[1], 0); const nz = list.filter(a => a[1]);
      return N(`동물이 한 마리씩 있어요.<br>${list.map(a => a[0]).join(', ')}<br>동물들의 다리는 모두 몇 개인가요?`, tot, [tot + 2, tot - 2, tot + 4, tot - 4, list.length * 2], { e: `${nz.map(a => `${a[0]} ${a[1]}`).join(', ')}<br>${nz.map(a => a[1]).join(' + ')} = ${tot}(개)` });
    } },
  ];

  /* ===== 6. 곱셈 ===== */
  const groups = (g, k, col = '#e45545') => { // g묶음, 묶음마다 k개
    const per = k <= 4 ? 2 : 3; const rows = Math.ceil(k / per); const bw = per * 14 + 10, bh = rows * 14 + 10; let s = '';
    for (let i = 0; i < g; i++) { const ox = 4 + (i % 6) * (bw + 8), oy = 4 + Math.floor(i / 6) * (bh + 8); s += `<rect x="${ox}" y="${oy}" width="${bw}" height="${bh}" rx="8" fill="none" stroke="#5E7D1B"/>`; for (let j = 0; j < k; j++) s += `<circle cx="${ox + 12 + (j % per) * 14}" cy="${oy + 12 + Math.floor(j / per) * 14}" r="5" fill="${col}"/>`; }
    return svg(Math.min(g, 6) * (bw + 8) + 4, Math.ceil(g / 6) * (bh + 8) + 4, s);
  };
  const jumps = (k, n) => { const u = Math.max(8, Math.floor(260 / (k * n + 2))); const W = (k * n + 2) * u + 20; let s = `<line x1="10" y1="40" x2="${W - 6}" y2="40" stroke="#333"/>`; for (let i = 0; i <= k * n + 1; i++) { s += `<line x1="${10 + i * u}" y1="36" x2="${10 + i * u}" y2="44" stroke="#333"/>`; if (i === 0 || i === k) s += `<text x="${10 + i * u}" y="58" font-size="10" text-anchor="middle">${i}</text>`; } for (let j = 0; j < n; j++) { const x1 = 10 + j * k * u, x2 = 10 + (j + 1) * k * u; s += `<path d="M${x1} 38 Q${(x1 + x2) / 2} 8 ${x2} 38" fill="none" stroke="#d0453a" stroke-width="1.5"/>`; } return svg(W, 62, s); };
  const add = (k, g) => Array(g).fill(k).join(' + ');
  const U6 = [
    // 묶어 세기
    (R, L) => {
      const k = R.pick(R.lv(L, [[2, 5], [2, 3, 4, 5], [3, 4, 6], [4, 6, 7, 8], [6, 7, 8, 9]])); const g = R.int(2, R.lv(L, [4, 5, 5, 6, 6]));
      return N(`모두 몇 개인가요?<br>${groups(g, k)}`, g * k, [g + k, g * k + k, g * k - k, g * k + 1, (g + 1) * (k - 1)], { lo: 1, e: `${k}씩 ${g}묶음<br>${add(k, g)} = ${k * g}` });
    },
    // 몇의 몇 배
    (R, L) => {
      const k = R.int(2, R.lv(L, [5, 5, 9, 9, 9])), g = R.int(2, R.lv(L, [4, 5, 6, 9, 9]));
      if (L <= 2) return N(`${k}씩 ${g}묶음은 ${k}의 몇 배인가요?<br>${groups(g, k, '#4a86d9')}`, g, [k, g + 1, g - 1, g * k, g + 2], { lo: 1, fmt: v => `${v}배`, e: `${k}씩 ${g}묶음 = ${k}의 ${g}배` });
      if (L === 3) return N(`${k}의 ${g}배는 얼마인가요?`, k * g, [k + g, k * g + k, k * g - k, k * g + 1, k * 10 + g], { e: `${k} × ${g} = ${add(k, g)} = ${k * g}` });
      const m = R.int(2, 4); const a = m * k;
      return N(`${jo(a, '은', '는')} ${k}의 몇 배인가요?`, m, [m + 1, m - 1, a - k, k, m + 2], { lo: 1, fmt: v => `${v}배`, e: `${add(k, m)} = ${a}<br>${k}씩 ${m}묶음 → ${m}배` });
    },
    // 곱셈식으로 나타내기
    (R, L) => {
      const k = R.int(2, 9), g = R.int(3, R.lv(L, [4, 5, 6, 7, 7])); if (k === g) return U6[2](R, L);
      if (L <= 3) return T(`덧셈식을 곱셈식으로 바르게 나타낸 것은?<br><b>${add(k, g)}</b>`, `${k} × ${g}`, [`${k} × ${g + 1}`, `${k} × ${g - 1}`, `${k} + ${g}`, `${g} + ${k}`, `${k} × ${k}`], `${k}를 ${g}번 더함 → ${k} × ${g}`.replace(`${k}를`, `${k}${hasB(k) ? '을' : '를'}`));
      return T(`${k} × ${jo(g, '과', '와')} 계산 결과가 같은 것은?`, add(k, g), [add(k, g + 1), add(k, g - 1), `${k} + ${g}`, add(k, k), `${k * g} + ${g}`], `${k} × ${g} = ${k * g}<br>${add(k, g)} = ${k * g}`);
    },
    // 수직선 뛰어 세기
    { min: 1, max: 4, f: (R, L) => {
      const k = R.int(2, R.lv(L, [3, 4, 5, 5])), n = R.int(2, R.lv(L, [3, 4, 5, 6])); const ans = k * n;
      return N(`${k}씩 ${n}번 뛰어 세었어요. 도착한 수는?<br>${jumps(k, n)}`, ans, [k + n, ans + k, ans - k, ans + 1, ans - 1], { lo: 1, e: `${[...Array(n + 1).keys()].map(i => i * k).join(' → ')}<br>${k} × ${n} = ${ans}` });
    } },
    // 몇 배 문장제
    { min: 2, max: 5, f: (R, L) => {
      const nm = R.pick(NAMES); const a = R.int(2, 9), m = R.int(2, R.lv(L, [3, 3, 5, 5, 5]));
      if (L <= 3) return N(`${pp(nm, '은', '는')} 사탕을 ${a}개 가지고 있어요. 언니는 ${nm}의 ${m}배만큼 가지고 있어요.<br>언니가 가진 사탕은 몇 개인가요?`, a * m, [a + m, a * m + a, a * m - a, a * m + 1, a * m + m], { e: `${a}의 ${m}배<br>${a} × ${m} = ${a * m}(개)` });
      if (L === 4) { const p = R.int(1, 5); return N(`${pp(nm, '은', '는')} 구슬을 ${a}개 가지고 있어요. 형은 ${nm}의 ${m}배보다 ${p}개 더 많이 가지고 있어요.<br>형이 가진 구슬은 몇 개인가요?`, a * m + p, [a * m, a * m - p, a + m + p, a * (m + p), a * m + p + a], { e: `${a} × ${m} = ${a * m}<br>${a * m} + ${p} = ${a * m + p}(개)` }); }
      const ans = a * m + a;
      return N(`${pp(nm, '은', '는')} 딱지를 ${a}장, 형은 ${nm}의 ${m}배만큼 가지고 있어요.<br>두 사람의 딱지는 모두 몇 장인가요?`, ans, [a * m, a + m, ans + a, ans - 1, ans + 1, a * (m + 2)], { e: `형: ${a} × ${m} = ${a * m}<br>${a} + ${a * m} = ${ans}(장)` });
    } },
    // 묶음 수 구하기
    { min: 2, max: 5, f: (R, L) => {
      const k = R.int(2, R.lv(L, [5, 5, 6, 8, 9])), g = R.int(2, R.lv(L, [4, 5, 6, 7, 9])); const tot = k * g;
      if (L <= 3) return N(`${tot}개를 ${k}개씩 묶으면 몇 묶음이 되나요?`, g, [g + 1, g - 1, k, tot - k, g + 2], { lo: 1, fmt: v => `${v}묶음`, e: `${add(k, g)} = ${tot}<br>→ ${g}묶음` });
      return N(`${k}씩 □묶음은 ${tot}입니다. □에 알맞은 수는?`, g, [g + 1, g - 1, k, tot - k, g + 2], { lo: 1, e: `${k} × □ = ${tot}<br>${k} × ${g} = ${tot} → □ = ${g}` });
    } },
    // 다리 수 / 바퀴 수
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const [nm, v, u, cu] = R.pick([['두발자전거', 2, '바퀴', '대'], ['세발자전거', 3, '바퀴', '대'], ['자동차', 4, '바퀴', '대'], ['오리', 2, '다리', '마리'], ['강아지', 4, '다리', '마리']]); const n = R.int(3, 6); return N(`${nm} ${n}${cu}의 ${u}는 모두 몇 개인가요?`, v * n, [v + n, v * n + v, v * n - v, v * (n + 1) + 1, n], { e: `${v}씩 ${n}묶음<br>${v} × ${n} = ${v * n}(개)` }); }
      const a = R.int(2, 5), b = R.int(2, 5); const ans = 2 * a + 4 * b;
      if (L === 4) return N(`닭 ${a}마리와 강아지 ${b}마리가 있어요. 다리는 모두 몇 개인가요?`, ans, [2 * a + 2 * b, 4 * a + 4 * b, 4 * a + 2 * b, ans + 2, ans - 2, a + b], { e: `닭: 2 × ${a} = ${2 * a}, 강아지: 4 × ${b} = ${4 * b}<br>${2 * a} + ${4 * b} = ${ans}(개)` });
      const c = R.int(1, 4); const ans2 = 2 * a + 3 * c + 4 * b;
      return N(`두발자전거 ${a}대, 세발자전거 ${c}대, 자동차 ${b}대가 있어요. 바퀴는 모두 몇 개인가요?`, ans2, [2 * a + 3 * c + 2 * b, ans2 + 2, ans2 - 3, 2 * (a + b + c), ans2 + 4, a + b + c], { e: `2 × ${a} = ${2 * a}, 3 × ${c} = ${3 * c}, 4 × ${b} = ${4 * b}<br>${2 * a} + ${3 * c} + ${4 * b} = ${ans2}(개)` });
    } },
    // 곱 비교
    { min: 3, max: 5, f: (R) => {
      const big = R.chance(.5); const items = []; const used = new Set();
      while (items.length < 5) { const k = R.int(2, 9), g = R.int(2, 6); if (used.has(k * g)) continue; used.add(k * g); items.push([`${k}의 ${g}배`, k * g]); }
      const ex = items.reduce((p, c) => (big ? c[1] > p[1] : c[1] < p[1]) ? c : p);
      return T(`나타내는 수가 가장 ${big ? '큰' : '작은'} 것은?`, ex[0], items.filter(i => i !== ex).map(i => i[0]), items.map(i => `${i[0]}: ${i[1]}`).join(', ') + `<br>→ ${ex[0]}`);
    } },
  ];

  /* ---------- 팁·공식 (t) 붙이기 ---------- */
  const has = (it, w) => String(it.q).replace(/<svg.*?<\/svg>/g, '').includes(w);
  const withTip = (gens, tips) => gens.map((g, i) => { const tf = tips[i]; const wrap = f => (R, L) => { const it = f(R, L); if (!it.t) it.t = typeof tf === 'function' ? tf(it, L) : tf; return it; }; return typeof g === 'function' ? wrap(g) : { ...g, f: wrap(g.f) }; });
  const T1 = [
    it => has(it, '몇 큰') ? '100 = 90 + 10 = 99 + 1, 100까지 남은 수는 빼기' : has(it, '10이') ? '10이 10개 = 100, 10이 ■0개 = ■00' : '100이 ■개 = ■00',
    it => has(it, '가장 큰 수는?') && has(it, '나타내는') ? '같은 숫자라도 백의 자리에 있을 때 나타내는 값이 가장 커요' : has(it, '십의 자리 숫자는 일의') ? '가장 큰 수: 십의 자리를 9로 / 가장 작은 수: 일의 자리를 0으로' : '세 자리 수 = 백의 자리 × 100 + 십의 자리 × 10 + 일의 자리',
    it => has(it, '10이 1') ? '10이 10개 넘으면 100으로, 1이 10개 넘으면 10으로 바꾸기' : '백 모형 100, 십 모형 10, 일 모형 1',
    it => has(it, '어떤 수') ? '거꾸로 생각하기: 뛰어 센 반대 방향으로 같은 만큼 세기' : '뛰어 세기: 어느 자리 숫자가 몇씩 변하는지 찾기',
    it => has(it, '□') ? '높은 자리부터 비교하고, □에 0~9를 하나씩 넣어 확인하기' : '세 자리 수의 크기: 백 → 십 → 일의 자리 순서로 비교',
    it => has(it, '더 있어야') ? '모자란 돈 = 물건값 − 가진 돈' : '같은 동전끼리 먼저 세고 더하기 (100원·50원·10원)',
    it => has(it, '둘째로') ? '가장 큰(작은) 수를 만든 뒤 일·십의 자리를 바꿔 다음 수 찾기' : '큰 수: 큰 숫자부터 / 작은 수: 0이 아닌 작은 숫자를 백의 자리에',
    '읽지 않는 자리는 0으로 쓰기 (칠백오 → 705)',
  ];
  const T2 = [
    '삼각형 3, 사각형 4, 오각형 5, 육각형 6 (변·꼭짓점의 수) / 원은 0',
    it => has(it, '변과 꼭짓점') ? '다각형은 변의 수 = 꼭짓점의 수' : '■각형의 변의 수 = 꼭짓점의 수 = ■',
    it => has(it, '꼭짓점은 모두') ? '도형별 꼭짓점 수 × 개수를 모두 더하기 (원은 0)' : '세는 도형에 ✓ 표시하며 빠짐없이 세기',
    it => has(it, '더 필요') ? '더 필요한 수 = 칸마다 (목표 층 − 지금 층)의 합' : has(it, '층에') ? '■층에 있는 쌓기나무 = 높이가 ■층 이상인 칸의 수' : '쌓기나무 수 = 칸마다 쌓은 층의 수를 모두 더하기',
    '변·꼭짓점의 수, 곧은 선·굽은 선을 하나씩 확인하기',
    it => has(it, '모두') ? '다각형: 변 + 꼭짓점 = 변의 수 × 2' : '변(꼭짓점)이 ■개 → ■각형',
    it => has(it, '남은') ? '남은 막대 = 전체 − (삼각형 × 3 + 사각형 × 4)' : has(it, '최대') ? '만들 수 있는 수 = 막대 수 ÷ 한 도형의 변의 수 (나머지는 남음)' : '필요한 막대 = 변의 수 × 도형의 수',
  ];
  const T3 = [
    '받아올림: 일의 자리 합이 10 이상이면 십의 자리에 1 올리기',
    '받아내림: 일의 자리끼리 뺄 수 없으면 십의 자리에서 10 빌려오기',
    '세 수의 계산은 앞에서부터 차례로',
    it => has(it, '□ −') ? '□ − ㉮ = ㉯ → □ = ㉯ + ㉮' : has(it, '− □') ? '㉮ − □ = ㉯ → □ = ㉮ − ㉯' : '□ + ㉮ = ㉯ → □ = ㉯ − ㉮',
    '㉮ + ㉯ = ㉰ ↔ ㉰ − ㉮ = ㉯, ㉰ − ㉯ = ㉮ (전체에서 한 부분을 빼기)',
    it => has(it, '잘못') ? '거꾸로 생각: 잘못한 계산을 되돌려 어떤 수를 먼저 구하기' : has(it, '내리고') ? '내리면 빼고(−), 타면 더하기(+)' : has(it, '더 했나요') ? '몇 번 더 했는지 = 큰 수 − 작은 수' : has(it, '먹었') ? '남은 수 = 처음 수 − 먹은 수' : '모두 = 처음 수 + 더한 수',
    '식을 하나씩 계산해 결과를 써 놓고 비교하기',
    it => has(it, '차는') ? '가장 큰 수: 큰 숫자를 십의 자리에 / 가장 작은 수: 작은 숫자를 십의 자리에' : '합이 크려면 큰 두 숫자를 십의 자리에 놓기',
  ];
  const T4 = [
    '길이 = 끝 눈금 − 시작 눈금 (0부터면 끝 눈금이 길이)',
    '끝이 눈금 사이에 있으면 더 가까운 눈금을 읽고 “약”을 붙여요',
    it => has(it, '이어') ? '이어 놓은 길이 = 막대 길이를 모두 더하기' : '1 cm가 ■번 → ■ cm',
    it => has(it, 'cm예요') ? '전체 길이 = 단위 하나의 길이를 잰 횟수만큼 더하기' : '단위 길이로 몇 번인지 빠짐없이 세기',
    '1 cm ≈ 엄지손가락 너비, 30 cm 자를 떠올려 어림하기',
    it => has(it, '겹쳐서') ? '겹쳐 이은 길이 = 두 길이의 합 − 겹친 길이' : has(it, '더 긴') ? '길이의 차 = 긴 길이 − 짧은 길이' : '이어 붙인 길이 = 두 길이의 합',
    '선을 마디마다 나누어 칸 수를 세고 모두 더하기',
    '실제 길이와의 차가 가장 작은 사람이 가장 가깝게 어림한 사람',
  ];
  const T5 = [
    '분류 기준은 누가 해도 결과가 같아야 해요 (예쁜 것 ✗, 색깔 ○)',
    it => has(it, '가장 많은') ? '기준에 따라 세어 표로 정리한 뒤 차 구하기' : '세는 것에 ✓ 표시하며 빠짐없이 세기',
    it => has(it, '?') ? '모르는 수 = 합계 − 나머지 수들의 합' : has(it, '모두') ? '조사한 전체 = 표의 수를 모두 더하기' : has(it, '더 많은') ? '몇 명 더 많은지 = 큰 수 − 작은 수' : '표에서 가장 큰(작은) 수를 찾기',
    '종류마다 바를 정(正)이나 ✓로 표시하며 세기',
    '두 묶음에서 서로 다른 점 하나를 찾기 (색깔·모양·크기)',
    it => has(it, '모두 몇 개') ? '다리 수 = 동물마다 다리 수를 모두 더하기' : '동물마다 다리 수를 적고 같은 것끼리 세기',
  ];
  const T6 = [
    '■씩 ▲묶음 = ■ × ▲ = ■를 ▲번 더한 수',
    it => has(it, '몇 배') ? '■씩 ▲묶음은 ■의 ▲배' : '■의 ▲배 = ■ × ▲',
    '■를 ▲번 더하기 = ■ × ▲',
    '■씩 ▲번 뛰어 세기 = ■ × ▲',
    it => has(it, '모두') ? '두 사람의 합 = 내 수 + (내 수 × 배)' : has(it, '보다') ? '먼저 몇 배를 구하고 더 많은 만큼 더하기' : '■의 ▲배 = ■ × ▲',
    it => has(it, '□') ? '■ × □ = ▲ → ■씩 몇 번 더하면 ▲가 되는지 세기' : '■씩 묶으면 몇 묶음? → ■를 몇 번 더해야 전체가 되는지 세기',
    it => has(it, '두발자전거') ? '바퀴 수 = 2 × (두발) + 3 × (세발) + 4 × (자동차)' : has(it, '닭') ? '다리 수 = 2 × (닭 수) + 4 × (강아지 수)' : '전체 = 한 대(마리)의 수 × 대(마리) 수',
    '■의 ▲배를 곱셈으로 계산해 비교하기 (■ × ▲)',
  ];

  CM.register('g02', { name: '초2', label: '예비초2 (2-1 예습)', units: [
    { name: '세 자리 수', gens: withTip(U1, T1) },
    { name: '여러 가지 도형', gens: withTip(U2, T2) },
    { name: '덧셈과 뺄셈', gens: withTip(U3, T3) },
    { name: '길이 재기', gens: withTip(U4, T4) },
    { name: '분류하기', gens: withTip(U5, T5) },
    { name: '곱셈', gens: withTip(U6, T6) },
  ] });
})();
