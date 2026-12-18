/* 예비초6 → 초6-1 (2022 개정) */
(function () {
  const { num, frac, fr, gcd, reduce, lcm, mixed } = CM;
  const cm2 = 'cm<sup>2</sup>', m2 = 'm<sup>2</sup>', km2 = 'km<sup>2</sup>';

  /* ---------- 공통 도구 ---------- */
  const comma = v => { const s = String(CM.round(v)); const [i, f] = s.split('.'); return i.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (f ? '.' + f : ''); };
  // 숫자 오답 만들기: 범위·정수 조건에 맞는 것만, 모자라면 정답 주변 수로 채움
  function dn(ans, cands, o = {}) {
    const min = o.min ?? 1, max = o.max ?? Infinity, int = o.int ?? Number.isInteger(ans);
    const ok = v => Number.isFinite(v) && v >= min && v <= max && (!int || Number.isInteger(v));
    const seen = new Set([CM.round(ans)]), out = [];
    const add = v => { v = CM.round(v); if (ok(v) && !seen.has(v)) { seen.add(v); out.push(v); } };
    cands.forEach(add);
    const st = o.step ?? (Number.isInteger(ans) ? 1 : 0.1);
    for (let k = 1; out.length < 6 && k < 300; k++) { add(ans + k * st); add(ans - k * st); }
    return out;
  }
  const N = (q, ans, cands, unit = '', e = '', o = {}) => { const fmt = v => comma(v) + unit; return { q, a: fmt(ans), n: ans, fmt, d: dn(ans, cands, { min: Number.isInteger(ans) ? 1 : 0.001, ...o }).map(fmt), e }; };
  // 분수 답(대분수로 표시) + 오답
  function FA(q, v, cands, unit = '', e = '') {
    const [n0, d0] = reduce(v[0], v[1]); const key = (a, b) => reduce(a, b).join('/');
    const seen = new Set([key(n0, d0)]), out = [];
    const add = (a, b) => { if (!Number.isInteger(a) || !Number.isInteger(b) || a <= 0 || b <= 0) return; const k = key(a, b); if (seen.has(k)) return; seen.add(k); out.push(mixed(a, b) + unit); };
    cands.forEach(c => add(c[0], c[1]));
    for (let k = 1; out.length < 7 && k < 60; k++) { add(n0 + k, d0); add(n0 - k, d0); add(n0 * 2 + k, d0 * 2); }
    return { q, a: mixed(n0, d0) + unit, d: out, order: false, e };
  }
  // 받침 있으면 a, 없으면 b (숫자 끝자리 읽기 기준)
  const jo = (n, a, b) => { const d = Math.abs(n) % 10; return d === 0 || [1, 3, 6, 7, 8].includes(d) ? a : b; };
  const fv = ([n, d]) => n / d;
  // 분수 계산 풀이: 통분한 식 → 결과
  function fe(terms, ops, res, unit = '') {
    const l = terms.reduce((m, t) => CM.lcm(m, t[1]), 1);
    let line = fu(terms[0][0] * l / terms[0][1], l), top = terms[0][0] * l / terms[0][1];
    ops.forEach((o, i) => { const t = terms[i + 1], k = t[0] * l / t[1]; line += ` ${o} ${fu(k, l)}`; top += o === '+' ? k : -k; });
    const r = mixed(res[0], res[1]);
    const mid = fu(top, l);
    return `${line}<br>= ${mid}${plainEq(mid, r) ? '' : ' = ' + r}${unit}`;
  }
  const plainEq = (a, b) => String(a).replace(/<[^>]+>/g, '') === String(b).replace(/<[^>]+>/g, '');
  const divisors = n => { const r = []; for (let i = 1; i <= n; i++) if (n % i === 0) r.push(i); return r; };
  const fu = (n, d) => frac(n, d, { reduce: false });
  // 서로소인 두 수
  const copPair = (R, lo, hi) => { let p, q; do { p = R.int(lo, hi); q = R.int(lo, hi); } while (p === q || gcd(p, q) !== 1); return [p, q]; };
  // 진분수 (기약)
  const propFrac = (R, dens) => { const d = R.pick(dens); let n; do { n = R.int(1, d - 1); } while (gcd(n, d) !== 1); return [n, d]; };

  /* ---------- 그림 도구 ---------- */
  const T = (x, y, s, anc = 'middle') => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="12" text-anchor="${anc}">${s}</text>`;
  const PG = pts => `<polygon points="${pts.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}" fill="#eef5e0" stroke="#333" stroke-width="1.5"/>`;
  const DL = (x1, y1, x2, y2) => `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="#555" stroke-dasharray="4 3"/>`;
  const RA = (x, y, dx, dy) => `<polyline points="${x + dx * 8},${y} ${x + dx * 8},${y + dy * 8} ${x},${y + dy * 8}" fill="none" stroke="#555"/>`; // 직각 표시
  const sc = (w, h) => Math.min(150 / w, 90 / h, 14);
  const calc = e => `다음을 계산하면?<br>${e}`;
  const eq2 = (x, y) => (plainEq(x, y) ? x : x + ' = ' + y);
  const dv = x => num(CM.round(x, 6));
  const jd = (x, a, b) => jo(Number(String(CM.round(x, 6)).slice(-1)), a, b);
  // 한글 낱말 받침에 따라 조사 고르기
  const josa = (w, a, b) => { const c = w.charCodeAt(w.length - 1) - 0xac00; return c >= 0 && c < 11172 && c % 28 ? a : b; };
  const nice = x => Math.abs(x * 1000 - Math.round(x * 1000)) < 1e-6;
  const cm3 = 'cm<sup>3</sup>', m3 = 'm<sup>3</sup>';
  const cell = 'border:1px solid #999;padding:2px 6px;text-align:center;white-space:nowrap';
  const tblR = rows => `<table style="border-collapse:collapse;margin:4px 0">${rows.map(r => `<tr>${r.map((v, i) => (i === 0 ? `<th style="${cell};background:#f3f3f3">${v}</th>` : `<td style="${cell}">${v}</td>`)).join('')}</tr>`).join('')}</table>`;
  // 팁(t)을 생성 함수에 붙이기
  const TP = (t, g) => (typeof g === 'function' ? (R, L) => ({ t, ...g(R, L) }) : { ...g, f: (R, L) => ({ t, ...g.f(R, L) }) });
  const withTips = (gens, tips) => { if (gens.length !== tips.length) throw new Error('팁 개수 불일치'); return gens.map((g, i) => TP(tips[i], g)); };
  // 참·거짓 문장 고르기
  function tf(R, topic, Ts, Fs) {
    if (R.chance(0.5)) { const a = R.pick(Ts); return { q: `${topic}에 대한 설명으로 옳은 것은?`, a, d: R.sample(Fs, 4).map(f => f[0]), order: false, e: `나머지는 틀린 설명<br>→ ${a}` }; }
    const f = R.pick(Fs); return { q: `${topic}에 대한 설명으로 옳지 <u>않은</u> 것은?`, a: f[0], d: R.sample(Ts, 4), order: false, e: `바르게: ${f[1]}<br>→ ${f[0]}` };
  }

  /* ===== 1. 분수의 나눗셈 ===== */
  const U1 = [
    // 자연수 ÷ 자연수의 몫을 분수로
    { min: 1, max: 3, f: (R, L) => {
      let a, b;
      if (L === 1) { b = R.int(2, 9); a = R.int(1, b - 1); }
      else if (L === 2) { b = R.int(2, 6); do { a = R.int(b + 1, 3 * b); } while (a % b === 0); }
      else { b = R.int(3, 9); do { a = R.int(10, 40); } while (a % b === 0); }
      return FA(`${a} ÷ ${b}의 몫을 분수로 나타내면?`, [a, b], [[b, a], [a, b * 2], [a + 1, b], [a, b + 1], [1, b], [a % b, b]], '', `${a} ÷ ${b} = ${eq2(fu(a, b), mixed(a, b))}`);
    } },
    // 분수 ÷ 자연수 (분자가 나누어떨어짐)
    { min: 1, max: 3, f: (R, L) => {
      const k = R.int(2, L === 1 ? 3 : 5); let n, d;
      do { n = R.int(1, L === 1 ? 3 : 4); d = R.int(n * k + 1, n * k + (L === 3 ? 12 : 6)); } while (gcd(n * k, d) !== 1);
      return FA(calc(`${frac(n * k, d)} ÷ ${k}`), [n, d], [[n * k * k, d], [n, d * k], [n + 1, d], [n * k, d + k], [n, d - 1]], '', `${fr(`${n * k} ÷ ${k}`, d)} = ${frac(n, d)}`);
    } },
    // 분수 ÷ 자연수
    { min: 2, max: 5, f: (R, L) => {
      let a, b, k;
      if (L <= 3) { [a, b] = propFrac(R, [3, 4, 5, 7, 8, 9]); k = R.int(2, L === 2 ? 4 : 7); }
      else if (L === 4) { do { [a, b] = propFrac(R, [5, 7, 9, 11, 13]); k = R.int(2, 8); } while (gcd(a, k) === 1); }
      else { do { b = R.pick([3, 4, 5, 7, 8]); a = R.int(b + 1, 4 * b); k = R.int(2, 9); } while (gcd(a, b) !== 1 || gcd(a, k) === 1); }
      const r = [a, b * k];
      return FA(calc(`${frac(a, b)} ÷ ${k}`), r, [[a * k, b], [a, b + k], [b, a * k], [a + k, b * k], [a, k]], '', `${frac(a, b)} × ${fr(1, k)}<br>= ${eq2(fu(a, b * k), mixed(...r))}`);
    } },
    // 대분수 ÷ 자연수
    { min: 3, max: 5, f: (R, L) => {
      let w, a, b, k, t = 0;
      do { [a, b] = propFrac(R, [2, 3, 4, 5, 6, 7, 8]); w = R.int(1, L === 3 ? 3 : 5); k = R.int(2, L === 3 ? 5 : 9); t++; } while (t < 60 && L === 3 && (w * b + a) % k !== 0);
      const N1 = w * b + a, r = [N1, b * k];
      return FA(calc(`${mixed(N1, b)} ÷ ${k}`), r, [[w * b * k + a, b * k], [N1 * k, b], [N1, b + k], [w + a * k, b * k], [w * k * b + a, b]], '', `${fu(N1, b)} × ${fr(1, k)}<br>= ${eq2(fu(N1, b * k), mixed(...r))}`);
    } },
    // 문장제
    (R, L) => {
      if (L === 1) { const k = R.int(3, 9), a = R.int(1, k - 1); return FA(`주스 ${a} L를 ${k}명이 똑같이 나누어 마시려고 한다. 한 명이 마시는 주스는 몇 L인가?`, [a, k], [[k, a], [a, k + 1], [1, k], [a + 1, k]], ' L', `${a} ÷ ${k} = ${eq2(fu(a, k), mixed(a, k))} (L)`); }
      if (L === 2) { const [a, b] = propFrac(R, [3, 4, 5, 7, 8]); const k = R.int(2, 6); return FA(`밀가루 ${frac(a, b)} kg을 봉지 ${k}개에 똑같이 나누어 담으면 한 봉지에 담기는 밀가루는 몇 kg인가?`, [a, b * k], [[a * k, b], [a, b + k], [b, a * k], [1, k]], ' kg', `${frac(a, b)} ÷ ${k} = ${frac(a, b)} × ${fr(1, k)}<br>= ${eq2(fu(a, b * k), mixed(a, b * k))} (kg)`); }
      const [a, b] = propFrac(R, [2, 3, 4, 5, 6, 7]); const w = R.int(1, 4), N1 = w * b + a;
      if (L === 3) { const k = R.int(2, 6); return FA(`리본 ${mixed(N1, b)} m를 ${k}명이 똑같이 나누어 가지면 한 명이 가지는 리본은 몇 m인가?`, [N1, b * k], [[N1 * k, b], [w * b * k + a, b * k], [N1, b + k], [w, k]], ' m', `${fu(N1, b)} ÷ ${k} = ${fu(N1, b)} × ${fr(1, k)}<br>= ${eq2(fu(N1, b * k), mixed(N1, b * k))} (m)`); }
      if (L === 4) { const k = R.int(3, 9); return FA(`넓이가 ${mixed(N1, b)} ${cm2}인 직사각형의 가로가 ${k} cm일 때, 세로는 몇 cm인가?`, [N1, b * k], [[N1 * k, b], [w * b * k + a, b * k], [N1, b + k], [N1 * 2, b * k]], ' cm', `세로 = 넓이 ÷ 가로<br>${fu(N1, b)} ÷ ${k} = ${eq2(fu(N1, b * k), mixed(N1, b * k))} (cm)`); }
      const k = R.int(3, 8), m = R.int(2, k - 1);
      return FA(`밀가루 ${mixed(N1, b)} kg을 봉지 ${k}개에 똑같이 나누어 담은 후 ${m}봉지를 사용했다. 사용한 밀가루는 몇 kg인가?`, [N1 * m, b * k], [[N1, b * k], [N1 * (k - m), b * k], [N1 * m * k, b], [N1 + m, b * k]], ' kg', `한 봉지: ${fu(N1, b)} ÷ ${k} = ${mixed(N1, b * k)}<br>${mixed(N1, b * k)} × ${m} = ${mixed(N1 * m, b * k)} (kg)`);
    },
    // 곱셈과 나눗셈 섞인 계산
    { min: 4, max: 5, f: (R, L) => {
      const [a, b] = propFrac(R, [3, 4, 5, 7, 8, 9]); const m = R.int(2, 6), k = R.int(2, 9);
      if (L === 4) return FA(calc(`${frac(a, b)} × ${m} ÷ ${k}`), [a * m, b * k], [[a * m * k, b], [a, b * m * k], [a * k, b * m], [a * m, b + k], [a + m, b * k]], '', `${fr(`${a} × ${m}`, `${b} × ${k}`)} = ${mixed(a * m, b * k)}`);
      const w = R.int(1, 3), N1 = w * b + a;
      return FA(calc(`${mixed(N1, b)} ÷ ${k} × ${m}`), [N1 * m, b * k], [[N1 * k, b * m], [w * b * k + a * m, b * k], [N1, b * m * k], [N1 * m * k, b], [N1 + m, b * k]], '', `${fr(`${N1} × ${m}`, `${b} × ${k}`)} = ${mixed(N1 * m, b * k)}`);
    } },
    // □ 구하기 / 잘못 계산
    { min: 3, max: 5, f: (R, L) => {
      const [a, b] = propFrac(R, [3, 4, 5, 7, 8, 9]); const k = R.int(2, 7);
      if (L === 3) return FA(`□ 안에 알맞은 수는?<br>□ × ${k} = ${frac(a, b)}`, [a, b * k], [[a * k, b], [a, b + k], [b, a * k], [a + k, b]], '', `□ = ${frac(a, b)} ÷ ${k}<br>= ${mixed(a, b * k)}`);
      if (L === 4) { const w = R.int(1, 4), N1 = w * b + a; return FA(`□ 안에 알맞은 수는?<br>${k} × □ = ${mixed(N1, b)}`, [N1, b * k], [[N1 * k, b], [w * b * k + a, b * k], [N1, b + k], [w, k]], '', `□ = ${fu(N1, b)} ÷ ${k}<br>= ${mixed(N1, b * k)}`); }
      return FA(`어떤 수에 ${k}${jo(k, '을', '를')} 곱해야 할 것을 잘못하여 나누었더니 ${frac(a, b)}${jo(a, '이', '가')} 되었다. 바르게 계산한 값은?`, [a * k * k, b], [[a * k, b], [a, b], [a, b * k * k], [a * k * 2, b], [a * k * k + 1, b]], '', `어떤 수 = ${frac(a, b)} × ${k} = ${mixed(a * k, b)}<br>${mixed(a * k, b)} × ${k} = ${mixed(a * k * k, b)}`);
    } },
    // 나눗셈을 곱셈으로
    { min: 1, max: 3, f: (R, L) => {
      const k = R.int(2, 9);
      if (L === 1 || R.chance(0.5)) { const [a, b] = propFrac(R, [3, 4, 5, 7, 8, 9]); return { q: `□ 안에 알맞은 수는?<br>${frac(a, b)} ÷ ${k} = ${frac(a, b)} × □`, a: frac(1, k), d: [String(k), frac(1, k + 1), frac(k, b), frac(b, k), frac(1, b * k), frac(1, b)].filter(x => x !== frac(1, k)), order: false, e: `÷ ${k} → × ${fr(1, k)}<br>□ = ${frac(1, k)}` }; }
      let a; do { a = R.int(2, 15); } while (a % k === 0);
      return { q: `□ 안에 알맞은 수는?<br>${a} ÷ ${k} = ${a} × □`, a: frac(1, k), d: [String(k), frac(1, k + 1), frac(k, a), frac(a, k), frac(1, a)].filter(x => x !== frac(1, k)), order: false, e: `÷ ${k} → × ${fr(1, k)}<br>□ = ${frac(1, k)}` };
    } },
  ];

  /* ===== 2. 각기둥과 각뿔 ===== */
  const PN = { 3: '삼각', 4: '사각', 5: '오각', 6: '육각', 7: '칠각', 8: '팔각', 9: '구각', 10: '십각', 11: '십일각', 12: '십이각', 13: '십삼각', 14: '십사각' };
  const nm = (n, pyr) => PN[n] + (pyr ? '뿔' : '기둥');
  const cnt = (n, pyr) => (pyr ? { V: n + 1, F: n + 1, E: 2 * n } : { V: 2 * n, F: n + 2, E: 3 * n });
  const EL = { V: '꼭짓점', F: '면', E: '모서리' };
  const fx = (n, pyr, el) => (pyr ? { V: `${n} + 1`, F: `${n} + 1`, E: `${n} × 2` } : { V: `${n} × 2`, F: `${n} + 2`, E: `${n} × 3` })[el];
  function solidFig(n, pyr) {
    const cx = 75, cy = 108, rx = 55, ry = 18, H = 78, off = 0.45;
    const P = []; for (let i = 0; i < n; i++) { const t = off + 2 * Math.PI * i / n; P.push([cx + rx * Math.cos(t), cy + ry * Math.sin(t), Math.sin(t)]); }
    const xs = P.map(p => p[0]), mn = Math.min(...xs), mx = Math.max(...xs);
    const hid = p => p[2] < -0.01 && p[0] > mn + 0.5 && p[0] < mx - 0.5;
    const ln = (a, b, d) => `<line x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}" stroke="#333" stroke-width="1.5"${d ? ' stroke-dasharray="4 3"' : ''}/>`;
    let g = '';
    for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; g += ln(a, b, (a[1] + b[1]) / 2 < cy - 0.5); }
    if (pyr) { const A = [cx, cy - H - 8]; P.forEach(p => { g += ln(A, p, hid(p)); }); }
    else { const Q = P.map(p => [p[0], p[1] - H]); for (let i = 0; i < n; i++) { g += ln(Q[i], Q[(i + 1) % n], false); g += ln(P[i], Q[i], hid(P[i])); } }
    return CM.svg(150, 132, g);
  }
  const U2 = [
    // 이름
    { min: 1, max: 3, f: (R, L) => {
      const n = R.int(3, L === 1 ? 6 : 8), pyr = R.chance(0.5);
      const q = L < 3 ? `밑면의 모양이 ${PN[n]}형인 ${pyr ? '각뿔' : '각기둥'}의 이름은?` : pyr ? `옆면이 삼각형 ${n}개로 이루어진 각뿔의 이름은?` : `옆면이 직사각형 ${n}개로 이루어진 각기둥의 이름은?`;
      const ds = [nm(n, !pyr), nm(n + 1, pyr), nm(n + 1, !pyr)]; if (n > 3) ds.push(nm(n - 1, pyr), nm(n - 1, !pyr)); else ds.push(nm(n + 2, pyr));
      return { q, a: nm(n, pyr), d: ds, order: false, e: L < 3 ? `밑면이 ${PN[n]}형<br>→ ${nm(n, pyr)}` : `옆면의 수 = 밑면의 변의 수 = ${n}<br>→ ${nm(n, pyr)}` };
    } },
    // 꼭짓점·면·모서리의 수
    (R, L) => {
      if (L === 5) { const n = R.int(5, 10), m = R.int(4, 9); const a = 2 * n, b = 2 * m, v = a + b;
        return N(`${nm(n, false)}의 꼭짓점의 수와 ${nm(m, true)}의 모서리의 수의 합은?`, v, [3 * n + 2 * m, 2 * n + m + 1, 2 * n + 3 * m, n + 2 * m, v + 2], '개', `${n} × 2 = ${a}, ${m} × 2 = ${b}<br>${a} + ${b} = ${v} (개)`); }
      const n = R.int(...R.lv(L, [[3, 5], [3, 6], [4, 8], [6, 12]])), pyr = R.chance(0.5), el = R.pick(['V', 'F', 'E']);
      const c = cnt(n, pyr), o = cnt(n, !pyr), v = c[el];
      return N(`${nm(n, pyr)}의 ${EL[el]}의 수는?`, v, [c.V, c.F, c.E, o[el], v + 1, v - 1], '개', `${EL[el]}의 수: ${fx(n, pyr, el)}<br>= ${v} (개)`);
    },
    // 옳은 것 / 옳지 않은 것
    (R) => tf(R, '각기둥과 각뿔', ['각기둥의 두 밑면은 서로 평행하고 합동이다.', '각기둥의 옆면은 모두 직사각형이다.', '각뿔의 옆면은 모두 삼각형이다.', '각뿔의 밑면은 1개이다.', '각기둥에서 두 밑면 사이의 거리를 높이라고 한다.', '육각기둥의 모서리는 18개이다.', '사각뿔의 꼭짓점은 5개이다.'],
      [['각기둥의 옆면은 모두 삼각형이다.', '각기둥의 옆면은 직사각형이다.'], ['각뿔의 밑면은 2개이다.', '각뿔의 밑면은 1개이다.'], ['각기둥의 두 밑면은 서로 수직이다.', '두 밑면은 서로 평행하다.'], ['각뿔의 옆면은 모두 직사각형이다.', '각뿔의 옆면은 삼각형이다.'], ['삼각뿔의 면은 3개이다.', '삼각뿔의 면은 4개이다.'], ['사각기둥의 모서리는 8개이다.', '사각기둥의 모서리는 12개이다.'], ['오각뿔의 꼭짓점은 5개이다.', '오각뿔의 꼭짓점은 6개이다.'], ['각뿔의 꼭짓점의 수는 밑면의 변의 수와 같다.', '밑면의 변의 수보다 1 많다.']]),
    // 면·모서리·꼭짓점 수의 합
    { min: 3, max: 5, f: (R, L) => {
      const n = R.int(...R.lv(L, [1, 1, [4, 7], [6, 10], [8, 12]])), pyr = R.chance(0.5); const c = cnt(n, pyr), o = cnt(n, !pyr); const v = c.V + c.F + c.E, w = o.V + o.F + o.E;
      return N(`${nm(n, pyr)}의 면, 모서리, 꼭짓점의 수의 합은?`, v, [w, v + 2, v - 2, v + n, c.E + c.V], '개', `${c.F} + ${c.E} + ${c.V} = ${v} (개)`);
    } },
    // 거꾸로 구하기
    { min: 4, max: 5, f: (R, L) => {
      const t = L === 5 ? R.int(0, 2) : R.int(0, 1); const n = R.int(5, 12);
      if (t === 0) { const E = 3 * n; return N(`모서리가 ${E}개인 각기둥의 면은 몇 개인가?`, n + 2, [n, 2 * n, n + 1, n + 3, E - n], '개', `밑면의 변의 수: ${E} ÷ 3 = ${n}<br>면: ${n} + 2 = ${n + 2} (개)`); }
      if (t === 1) { const V = n + 1; return N(`꼭짓점이 ${V}개인 각뿔의 모서리는 몇 개인가?`, 2 * n, [2 * V, n, 3 * n, 2 * n + 1, V + 1], '개', `밑면의 변의 수: ${V} − 1 = ${n}<br>모서리: ${n} × 2 = ${2 * n} (개)`); }
      const pyr = R.chance(0.5), m = R.int(5, 10), S = pyr ? 4 * m + 2 : 6 * m + 2;
      return { q: `면, 모서리, 꼭짓점의 수의 합이 ${S}개인 ${pyr ? '각뿔' : '각기둥'}의 이름은?`, a: nm(m, pyr), d: [nm(m, !pyr), nm(m + 1, pyr), nm(m - 1, pyr), nm(m + 2, pyr), nm(m + 1, !pyr)], order: false, e: `${pyr ? `${m} × 4 + 2` : `${m} × 6 + 2`} = ${S}<br>→ ${nm(m, pyr)}` };
    } },
    // 그림 보고 이름
    { min: 1, max: 3, f: (R) => {
      const n = R.int(3, 6), pyr = R.chance(0.5);
      const ds = [nm(n, !pyr), nm(n + 1, pyr), n > 3 ? nm(n - 1, pyr) : nm(n + 2, pyr), nm(n + 1, !pyr)];
      return { q: `다음 입체도형의 이름은?<br>${solidFig(n, pyr)}`, a: nm(n, pyr), d: ds, order: false, e: `밑면이 ${PN[n]}형인 ${pyr ? '각뿔' : '각기둥'}<br>→ ${nm(n, pyr)}` };
    } },
    // 모든 모서리의 길이의 합
    { min: 2, max: 5, f: (R, L) => {
      if (L === 3) { const n = R.int(3, 6), a = R.int(2, 9), b = R.int(a + 1, 15); const S = n * a + n * b;
        return N(`밑면이 한 변의 길이가 ${a} cm인 정${PN[n]}형이고, 옆모서리의 길이가 모두 ${b} cm인 ${nm(n, true)}의 모든 모서리의 길이의 합은?`, S, [a + b, 2 * n * a + n * b, n * a + b, S + a, (n + 1) * (a + b)], ' cm', `${a} × ${n} + ${b} × ${n}<br>= ${n * a} + ${n * b} = ${S} (cm)`); }
      const n = L === 2 ? R.int(3, 4) : R.int(5, 8), a = R.int(2, 9), h = R.int(3, 12); const S = 2 * n * a + n * h;
      if (L === 5) return N(`밑면이 정${PN[n]}형인 ${nm(n, false)}의 높이가 ${h} cm이고, 모든 모서리의 길이의 합이 ${S} cm이다. 밑면의 한 변의 길이는?`, a, [(S - n * h) / n, (S - h) / (2 * n), a + 1, a - 1, (S - n * h) / 2], ' cm', `${S} − ${h} × ${n} = ${S - n * h}<br>${S - n * h} ÷ ${2 * n} = ${a} (cm)`);
      return N(`밑면이 한 변의 길이가 ${a} cm인 정${PN[n]}형이고, 높이가 ${h} cm인 ${nm(n, false)}의 모든 모서리의 길이의 합은?`, S, [n * a + n * h, 2 * n * a + h, n * a * h, S + h, 2 * (a + h) * n + a], ' cm', `${a} × ${2 * n} + ${h} × ${n}<br>= ${2 * n * a} + ${n * h} = ${S} (cm)`);
    } },
    // 전개도
    { min: 2, max: 4, f: (R, L) => {
      const n = R.int(3, 9);
      if (L === 4) { const a = R.int(3, 9), h = R.int(4, 12), v = n * a * h; return N(`밑면이 한 변의 길이가 ${a} cm인 정${PN[n]}형이고 높이가 ${h} cm인 ${nm(n, false)}의 전개도에서 옆면 전체의 넓이는?`, v, [a * h, v + a * h, (n + 2) * a * h, 2 * n * a * h, n * (a + h)], ' ' + cm2, `옆면 ${n}개: ${a} × ${h} × ${n}<br>= ${v} (${cm2})`); }
      const t = R.int(0, 2);
      if (t === 0) return N(`${nm(n, false)}의 전개도에서 옆면은 몇 개인가?`, n, [n + 2, 2, 2 * n, n - 1], '개', `옆면의 수 = 밑면의 변의 수<br>= ${n} (개)`);
      if (t === 1) return N(`${nm(n, true)}의 전개도에서 삼각형 모양의 옆면은 몇 개인가?`, n, [n + 1, 1, 2 * n, n - 1], '개', `옆면의 수 = 밑면의 변의 수<br>= ${n} (개)`);
      return N(`${nm(n, false)}의 전개도에서 ${PN[n]}형 모양의 면은 몇 개인가?`, 2, [1, n, n + 2, 3], '개', `${PN[n]}형 모양의 면은 두 밑면<br>= 2 (개)`);
    } },
  ];

  /* ===== 3. 소수의 나눗셈 ===== */
  const U3 = [
    // (소수) ÷ (자연수)
    (R, L) => {
      const [k, t, s] = L === 1 ? [R.int(2, 4), R.int(11, 49), 10] : L === 2 ? [R.int(2, 5), R.int(101, 499), 100] : L === 3 ? [R.int(6, 9), R.int(101, 499), 100] : L === 4 ? [R.int(12, 25), R.int(11, 99), 10] : [R.int(12, 35), R.int(101, 999), 100];
      const ans = t / s, D = t * k / s;
      return N(calc(`${dv(D)} ÷ ${k}`), ans, [ans * 10, ans / 10, ans + 1, ans + 0.1, ans - 0.1, ans * 100], '', `${t * k} ÷ ${k} = ${t}<br>${dv(D)} ÷ ${k} = ${dv(ans)}`);
    },
    // 몫이 1보다 작은 소수
    { min: 2, max: 5, f: (R, L) => {
      const k = R.int(2, L <= 3 ? 9 : 15); let t; do { t = R.int(11, 99); } while (t % 10 === 0); const ans = t / 100, D = t * k / 100;
      return N(calc(`${dv(D)} ÷ ${k}`), ans, [ans * 10, ans / 10, ans + 0.1, ans + 1, ans + 0.01, ans - 0.1], '', `${t * k} ÷ ${k} = ${t}<br>${dv(D)} ÷ ${k} = ${dv(ans)}`);
    } },
    // 몫에 0이 있는 나눗셈
    { min: 3, max: 5, f: (R, L) => {
      const w = R.int(1, L === 5 ? 30 : 9), d = R.int(1, 9), k = L === 5 ? R.int(11, 19) : R.int(2, 9); const t = 100 * w + d, ans = t / 100, D = t * k / 100;
      return N(calc(`${dv(D)} ÷ ${k}`), ans, [w + d / 10, ans * 10, ans / 10, ans + 0.01, ans + 0.1, w + d / 1000], '', `${t * k} ÷ ${k} = ${t}<br>${dv(D)} ÷ ${k} = ${dv(ans)}`);
    } },
    // (자연수) ÷ (자연수)의 몫을 소수로
    { min: 2, max: 5, f: (R, L) => {
      const k = R.pick(R.lv(L, [1, [2, 4, 5], [4, 5, 8], [8, 20, 25], [8, 16, 25, 40]])); let a; do { a = R.int(k + 1, k * 5); } while (a % k === 0);
      const ans = a / k;
      return N(`${a} ÷ ${k}의 몫을 소수로 나타내면?`, ans, [ans * 10, ans / 10, Math.floor(ans) + (a % k) / 10, ans + 0.1, ans - 0.1, ans + 1].filter(nice), '', `${a} ÷ ${k} = ${fu(a, k)}<br>= ${dv(ans)}`);
    } },
    // 자연수의 나눗셈을 이용하기
    { min: 1, max: 3, f: (R, L) => {
      const k = R.int(2, 9); let t; do { t = R.int(11, 99); } while (t % 10 === 0); const A = t * k, s = L === 3 ? 100 : 10;
      return N(`${A} ÷ ${k} = ${t}임을 이용하여 ${dv(A / s)} ÷ ${k}의 몫을 구하면?`, t / s, [t, t / (110 - s), t * 10, t / s + 1, t / s + 0.1], '', `${A} → ${dv(A / s)} (${fr(1, s)}배)<br>몫도 ${fr(1, s)}배: ${dv(t / s)}`);
    } },
    // 문장제
    (R, L) => {
      if (L === 1) { const k = R.int(2, 4), t = R.int(11, 49), D = t * k / 10; return N(`리본 ${dv(D)} m를 ${k}명이 똑같이 나누어 가지면 한 명이 가지는 리본은 몇 m인가?`, t / 10, [t, t / 100, D - k, t / 10 + 1], ' m', `${dv(D)} ÷ ${k} = ${dv(t / 10)} (m)`); }
      if (L === 2) { const k = R.int(3, 8), t = R.int(11, 99), W = t * k / 100; return N(`무게가 같은 공 ${k}개의 무게가 ${dv(W)} kg이다. 공 한 개의 무게는 몇 kg인가?`, t / 100, [t / 10, t / 1000, W * k, t / 100 + 0.1], ' kg', `${dv(W)} ÷ ${k} = ${dv(t / 100)} (kg)`); }
      if (L === 3) { const k = R.int(3, 9), t = R.int(11, 99), A = t * k / 10; return N(`넓이가 ${dv(A)} m<sup>2</sup>인 직사각형의 가로가 ${k} m일 때, 세로는 몇 m인가?`, t / 10, [t / 100, t, A - k, t / 10 + 1, A * k], ' m', `세로 = 넓이 ÷ 가로<br>${dv(A)} ÷ ${k} = ${dv(t / 10)} (m)`); }
      if (L === 4) { const k = R.int(3, 6), t = R.int(300, 900), D = t * k / 10; return N(`자동차가 ${k}시간 동안 ${dv(D)} km를 일정한 빠르기로 달렸다. 한 시간 동안 달린 거리는 몇 km인가?`, t / 10, [t / 100, t, D - k, t / 10 + 1, t / 10 + 10], ' km', `${dv(D)} ÷ ${k} = ${dv(t / 10)} (km)`); }
      const k = R.int(3, 7), m = R.int(2, 9), t = R.int(11, 99), a = t * k / 100, ans = t * m / 100;
      return N(`물 ${dv(a)} L를 ${k}일 동안 똑같이 나누어 마셨다. 같은 양씩 ${m}일 동안 마신다면 모두 몇 L를 마시게 되는가?`, ans, [t / 100, a * m, ans * 10, ans + 0.1, ans + 1], ' L', `하루: ${dv(a)} ÷ ${k} = ${dv(t / 100)}<br>${dv(t / 100)} × ${m} = ${dv(ans)} (L)`);
    },
    // □ 구하기 / 잘못 계산
    { min: 4, max: 5, f: (R, L) => {
      if (L === 4) { const k = R.int(3, 9), t = R.int(101, 999), P = t * k / 100; return N(`□ 안에 알맞은 수는?<br>□ × ${k} = ${dv(P)}`, t / 100, [t / 10, t / 1000, P * k, t / 100 + 0.1, t / 100 + 1], '', `□ = ${dv(P)} ÷ ${k}<br>= ${dv(t / 100)}`); }
      const k = R.pick([2, 4, 5, 7, 8, 9]), t = R.int(11, 99), ans = t / 100, x = ans * k, P = x * k;
      return N(`어떤 수를 ${k}로 나누어야 할 것을 잘못하여 곱했더니 ${dv(P)}${jd(P, '이', '가')} 되었다. 바르게 계산한 몫은?`, ans, [x, P / 2, ans * 10, ans + 0.1, P], '', `어떤 수 = ${dv(P)} ÷ ${k} = ${dv(x)}<br>${dv(x)} ÷ ${k} = ${dv(ans)}`);
    } },
    // 몫이 1보다 작은 나눗셈 찾기
    { min: 1, max: 3, f: (R) => {
      const k = R.int(3, 9); let a; do { a = R.int(11, k * 10 - 1); } while (a % 10 === 0); a /= 10; const ans = `${dv(a)} ÷ ${k}`;
      const ds = new Set(); while (ds.size < 5) { const k2 = R.int(2, 9), a2 = (k2 * 10 + R.pick([1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39])) / 10; const s = `${dv(a2)} ÷ ${k2}`; if (s !== ans) ds.add(s); }
      return { q: '몫이 1보다 작은 나눗셈은?', a: ans, d: [...ds], order: false, e: `${dv(a)} &lt; ${k} 이므로 몫 &lt; 1<br>→ ${ans}` };
    } },
  ];

  /* ===== 4. 비와 비율 ===== */
  const rt = (x, y) => `${x} : ${y}`;
  const U4 = [
    // 비로 나타내기
    { min: 1, max: 3, f: (R, L) => {
      const [A, B, u] = R.pick([['사과', '배', '개'], ['남학생', '여학생', '명'], ['빨간 구슬', '파란 구슬', '개'], ['강아지', '고양이', '마리']]);
      let a = R.int(2, 15), b = R.int(2, 15); if (a === b) b++;
      const t = R.pick(L === 1 ? [0] : L === 2 ? [1, 2] : [1, 2, 3, 4]);
      const T = [[`${A} 수와 ${B} 수의 비는?`, rt(a, b), `${A} : ${B}<br>→ ${a} : ${b}`],
        [`${B} 수에 대한 ${A} 수의 비는?`, rt(a, b), `기준량: ${B} 수 (${b})<br>→ ${a} : ${b}`],
        [`${A} 수에 대한 ${B} 수의 비는?`, rt(b, a), `기준량: ${A} 수 (${a})<br>→ ${b} : ${a}`],
        [`전체 수에 대한 ${A} 수의 비는?`, rt(a, a + b), `전체: ${a} + ${b} = ${a + b}<br>→ ${a} : ${a + b}`],
        [`${B} 수의 ${A} 수에 대한 비는?`, rt(b, a), `기준량: ${A} 수 (${a})<br>→ ${b} : ${a}`]];
      const [qq, ans, e] = T[t];
      const ds = [rt(b, a), rt(a, b), rt(a, a + b), rt(a + b, a), rt(b, a + b), rt(a + b, b)].filter(x => x !== ans);
      return { q: `${A} ${a}${u}${u === '명' ? '과' : '와'} ${B} ${b}${u}${u === '명' ? '이' : '가'} 있다. ${qq}`, a: ans, d: ds, order: false, e };
    } },
    // 기준량과 비교하는 양
    { min: 1, max: 2, f: (R) => {
      let a = R.int(2, 15), b = R.int(2, 15); if (a === b) b += 3;
      if (R.chance(0.5)) return N(`비 ${rt(a, b)}에서 기준량은?`, b, [a, a + b, Math.abs(a - b), a * b, b + 1], '', `기준량은 : 의 오른쪽 수<br>→ ${b}`);
      return N(`비 ${rt(a, b)}에서 비교하는 양은?`, a, [b, a + b, Math.abs(a - b), a * b, a + 1], '', `비교하는 양은 : 의 왼쪽 수<br>→ ${a}`);
    } },
    // 비율 (분수·소수)
    (R, L) => {
      if (L <= 2) { const a = R.int(1, 12), b = R.int(a + 1, 20); const q = L === 1 ? `${rt(a, b)}의 비율을 분수로 나타내면?` : `${b}에 대한 ${a}의 비율을 분수로 나타내면?`;
        return FA(q, [a, b], [[b, a], [a, a + b], [a + 1, b], [a, b + 1], [b - a, b]], '', `${fr('비교하는 양', '기준량')} = ${eq2(fu(a, b), frac(a, b))}`); }
      if (L === 3) { const b = R.pick([2, 4, 5, 10, 20, 25, 50]); const a = R.int(1, b - 1); const v = a / b;
        return N(`${rt(a, b)}의 비율을 소수로 나타내면?`, v, [b / a, v * 10, v / 10, a / (a + b), v + 0.1, v * 100].filter(nice), '', `${a} ÷ ${b} = ${dv(v)}`); }
      if (L === 4) { const b = R.pick([4, 5, 20, 25, 50]); const a = R.int(1, b - 1); const p = a * 100 / b;
        return N(`${b}에 대한 ${a}의 비율을 백분율로 나타내면?`, p, [p / 10, p * 10, b * 100 / a, a, 100 - p].filter(nice), '%', `${fr(a, b)} × 100 = ${p}%`); }
      const Nn = R.pick([20, 25, 40, 50]); const a = R.int(1, Nn - 1); const v = (Nn - a) / Nn;
      return N(`학생 ${Nn}명 중 ${a}명이 안경을 썼다. 전체 학생 수에 대한 안경을 쓰지 않은 학생 수의 비율을 소수로 나타내면?`, v, [a / Nn, v * 10, 1 - v + 0.1, v - 0.1, v / 10].filter(nice), '', `${Nn} − ${a} = ${Nn - a}<br>${Nn - a} ÷ ${Nn} = ${dv(v)}`);
    },
    // 백분율
    { min: 2, max: 5, f: (R, L) => {
      if (L === 2) { const p = R.int(11, 99), x = p / 100; return N(`비율 ${dv(x)}${jd(x, '을', '를')} 백분율로 나타내면?`, p, [p / 10, p * 10, x, 100 - p], '%', `${dv(x)} × 100 = ${p}%`); }
      if (L === 3) { const b = R.pick([4, 5, 20, 25, 50]); let a; do { a = R.int(1, b - 1); } while (gcd(a, b) !== 1); const p = a * 100 / b; return N(`분수 ${frac(a, b)}${jo(a, '을', '를')} 백분율로 나타내면?`, p, [a, p / 10, b * 100 / a, 100 - p, a * 10].filter(nice), '%', `${frac(a, b)} × 100 = ${p}%`); }
      if (L === 4) { let Nn, p; do { Nn = R.pick([20, 25, 40, 50, 200, 400]); p = R.int(1, 19) * 5; } while ((Nn * p) % 100); const M = Nn * p / 100;
        return N(`학생 ${Nn}명 중 ${M}명이 찬성했다. 찬성한 학생은 전체의 몇 %인가?`, p, [M, 100 - p, p / 10, M * 100 / (Nn - M), p + 5].filter(nice), '%', `${M} ÷ ${Nn} × 100<br>= ${p}%`); }
      let Nn, p; do { Nn = R.int(20, 40); p = R.pick([10, 15, 20, 25, 30, 40, 45, 50, 60, 75, 80]); } while ((Nn * p) % 100); const M = Nn * p / 100;
      return N(`어느 반에서 안경을 쓴 학생은 전체의 ${p}%인 ${M}명이다. 이 반의 학생은 모두 몇 명인가?`, Nn, [M * p / 10, Nn + M, 100 - p, Nn - M, Nn + 5], '명', `전체 × ${fr(p, 100)} = ${M}<br>전체 = ${M} × 100 ÷ ${p} = ${Nn} (명)`);
    } },
    // 그림 보고 비
    { min: 1, max: 3, f: (R, L) => {
      const [rr, cc] = R.pick([[2, 5], [3, 4], [2, 6], [3, 5], [4, 5], [2, 4]]); const n = rr * cc; let k = R.int(1, n - 1); if (k * 2 === n) k++;
      const on = new Set(R.sample([...Array(n).keys()], k)); let g = '';
      for (let i = 0; i < n; i++) { const x = 5 + (i % cc) * 20, y = 5 + Math.floor(i / cc) * 20; g += `<rect x="${x}" y="${y}" width="20" height="20" fill="${on.has(i) ? '#9cc46b' : '#fff'}" stroke="#333"/>`; }
      const fig = CM.svg(cc * 20 + 10, rr * 20 + 10, g);
      const ds = [rt(n, k), rt(n - k, k), rt(k, n - k), rt(n - k, n), rt(k, n)];
      if (L === 1) return { q: `전체에 대한 색칠한 부분의 비는?<br>${fig}`, a: rt(k, n), d: ds.filter(x => x !== rt(k, n)), order: false, e: `색칠 ${k}칸, 전체 ${n}칸<br>→ ${rt(k, n)}` };
      if (L === 2) return { q: `색칠하지 않은 부분에 대한 색칠한 부분의 비는?<br>${fig}`, a: rt(k, n - k), d: ds.filter(x => x !== rt(k, n - k)), order: false, e: `색칠 ${k}칸, 색칠 안 함 ${n - k}칸<br>→ ${rt(k, n - k)}` };
      return FA(`전체에 대한 색칠한 부분의 비율을 분수로 나타내면?<br>${fig}`, [k, n], [[n - k, n], [k, n - k], [n, k], [k + 1, n], [n - k, k]], '', `색칠 ${k}칸, 전체 ${n}칸<br>${eq2(fu(k, n), frac(k, n))}`);
    } },
    // 빠르기·인구
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const v = R.int(8, 18) * 5, t = R.int(2, 5), D = v * t; return N(`자동차가 ${D} km를 ${t}시간 동안 일정한 빠르기로 달렸다. 걸린 시간에 대한 간 거리의 비율은?`, v, [D * t, D - t, v + 5, v - 5, t * 10], '', `${D} ÷ ${t} = ${v}`); }
      if (L === 4) { const v = R.int(10, 90) * 10, A = R.int(2, 9), P = v * A; return N(`넓이가 ${A} km<sup>2</sup>인 마을에 ${comma(P)}명이 살고 있다. 이 마을의 넓이에 대한 인구의 비율은?`, v, [P * A, P - A, v + 10, v - 10, v * 10], '', `${comma(P)} ÷ ${A} = ${comma(v)}`); }
      let v1, v2; do { v1 = R.int(8, 18) * 5; v2 = R.int(8, 18) * 5; } while (v1 === v2);
      const t1 = R.int(2, 4), t2 = R.int(2, 5), D1 = v1 * t1, D2 = v2 * t2, df = Math.abs(v1 - v2), fast = v1 > v2 ? 'A' : 'B', slow = fast === 'A' ? 'B' : 'A';
      const s = (c, d) => `${c} 자동차, ${d} km`;
      const ds = [s(slow, df), s(fast, df + 5), s(slow, df + 5), s(fast, df + 10), s(fast, df * 2)];
      return { q: `A 자동차는 ${D1} km를 ${t1}시간 동안, B 자동차는 ${D2} km를 ${t2}시간 동안 일정한 빠르기로 달렸다. 한 시간 동안 달린 거리는 어느 자동차가 몇 km 더 긴가?`, a: s(fast, df), d: ds, order: false, e: `A: ${D1} ÷ ${t1} = ${v1}, B: ${D2} ÷ ${t2} = ${v2}<br>→ ${s(fast, df)}` };
    } },
    // 할인
    { min: 3, max: 5, f: (R, L) => {
      const P = R.int(5, 30) * 1000, p = R.pick([10, 20, 25, 30, 40, 50]), dc = P * p / 100, S = P - dc;
      if (L === 3) return N(`${comma(P)}원짜리 물건을 ${p}% 할인하여 판다고 한다. 판매 가격은 얼마인가?`, S, [dc, P - p * 10, P - p * 100, S + 1000, S - 1000], '원', `할인 금액: ${comma(P)} × ${fr(p, 100)} = ${comma(dc)}<br>${comma(P)} − ${comma(dc)} = ${comma(S)} (원)`);
      if (L === 4) return N(`${comma(P)}원짜리 물건을 ${comma(S)}원에 샀다. 몇 % 할인을 받은 것인가?`, p, [100 - p, p + 5, p / 10, dc / 100, p * 2].filter(x => x < 100 && nice(x)), '%', `할인 금액: ${comma(P)} − ${comma(S)} = ${comma(dc)}<br>${comma(dc)} ÷ ${comma(P)} × 100 = ${p}%`);
      return N(`어떤 물건을 정가의 ${p}%만큼 할인하여 ${comma(S)}원에 샀다. 이 물건의 정가는 얼마인가?`, P, [S + S * p / 100, S + p * 100, S * 2, P + 1000, P - 1000], '원', `정가 × ${fr(100 - p, 100)} = ${comma(S)}<br>정가 = ${comma(S)} × 100 ÷ ${100 - p} = ${comma(P)} (원)`);
    } },
    // 소금물의 진하기
    { min: 4, max: 5, f: (R, L) => {
      let T, p; do { T = R.pick([100, 200, 250, 400, 500]); p = R.int(4, 25); } while ((T * p) % 100); const a = T * p / 100;
      if (L === 4) return N(`소금 ${a} g을 물 ${T - a} g에 녹여 소금물을 만들었다. 이 소금물의 진하기(소금물의 양에 대한 소금의 양의 비율)는 몇 %인가?`, p, [a * 100 / (T - a), p + 5, p * 2, a, p - 1].filter(nice), '%', `소금물: ${a} + ${T - a} = ${T} (g)<br>${a} ÷ ${T} × 100 = ${p}%`);
      return N(`진하기가 ${p}%인 소금물 ${T} g에 들어 있는 소금은 몇 g인가?`, a, [T - a, p, a * 10, a + 5, T * p / 10], ' g', `${T} × ${fr(p, 100)}<br>= ${a} (g)`);
    } },
    // 비율의 크기 비교
    { min: 4, max: 5, f: (R, L) => {
      const ks = R.sample([...Array(19).keys()].map(i => i + 1), 5); const big = L === 4 || R.chance(0.6);
      const form = (k, f) => { if (f === 0) { const b = [4, 5, 10, 20].find(b => (k * b) % 20 === 0); return rt(k * b / 20, b); } if (f === 1) return dv(k / 20); if (f === 2) return `${k * 5}%`; return frac(k, 20); };
      const fs = R.shuffle([0, 1, 2, 3, R.int(0, 3)]); const items = ks.map((k, i) => [k, form(k, fs[i])]);
      const s = items.slice().sort((x, y) => x[0] - y[0]); const ans = big ? s[4] : s[0];
      return { q: `다음 중 비율이 가장 ${big ? '큰' : '작은'} 것은?`, a: ans[1], d: items.filter(x => x !== ans).map(x => x[1]), order: false, e: `소수로: ${items.map(x => dv(x[0] / 20)).join(', ')}<br>→ ${ans[1]}` };
    } },
  ];

  /* ===== 5. 여러 가지 그래프 ===== */
  const COL = ['#cfe3a8', '#f6d7a7', '#bcd9ea', '#f3c1c6', '#d9cdea', '#e8e2b0'];
  const CATS = [['좋아하는 과일', ['사과', '포도', '귤', '딸기', '배']], ['좋아하는 운동', ['축구', '야구', '농구', '수영', '배구']], ['배우고 싶은 악기', ['피아노', '드럼', '리코더', '플루트', '첼로']], ['좋아하는 색깔', ['빨강', '파랑', '노랑', '초록', '보라']]];
  const pct = (R, k, mn = 10) => { let a; do { a = Array(k).fill(mn); let rest = (100 - mn * k) / 5; while (rest-- > 0) a[R.int(0, k - 1)] += 5; } while (new Set(a).size < Math.min(k, 3) || a.filter(v => v === Math.max(...a)).length > 1); return a; };
  const lab = (p, h) => (h ? '□%' : `${p}%`);
  function band(names, ps, hide = -1) {
    let g = '', x = 10;
    ps.forEach((p, i) => { const w = p * 3.2; g += `<rect x="${x}" y="6" width="${w}" height="40" fill="${COL[i]}" stroke="#333"/><text x="${x + w / 2}" y="22" font-size="9" text-anchor="middle">${names[i]}</text><text x="${x + w / 2}" y="38" font-size="10" text-anchor="middle">${lab(p, i === hide)}</text>`; x += w; });
    return CM.svg(340, 52, g);
  }
  function pie(names, ps, hide = -1) {
    const cx = 95, cy = 92, r = 85; let a0 = -Math.PI / 2, g = '';
    ps.forEach((p, i) => { const a1 = a0 + 2 * Math.PI * p / 100, big = p > 50 ? 1 : 0; const P = t => `${(cx + r * Math.cos(t)).toFixed(1)} ${(cy + r * Math.sin(t)).toFixed(1)}`;
      g += `<path d="M${cx} ${cy} L${P(a0)} A${r} ${r} 0 ${big} 1 ${P(a1)} Z" fill="${COL[i]}" stroke="#333"/>`;
      const m = (a0 + a1) / 2, lx = cx + 55 * Math.cos(m), ly = cy + 55 * Math.sin(m);
      g += `<text x="${lx.toFixed(1)}" y="${(ly - 2).toFixed(1)}" font-size="10" text-anchor="middle">${names[i]}</text><text x="${lx.toFixed(1)}" y="${(ly + 10).toFixed(1)}" font-size="10" text-anchor="middle">${lab(p, i === hide)}</text>`; a0 = a1; });
    return CM.svg(190, 184, g);
  }
  const U5 = [
    // 띠그래프 읽기
    (R, L) => {
      const [cat, names] = R.pick(CATS); const ps = pct(R, 5); const fig = `${cat} 조사 결과를 띠그래프로 나타낸 것이다.<br>${band(names, ps)}<br>`;
      const mx = ps.indexOf(Math.max(...ps));
      if (L === 1) return { q: fig + '가장 많은 학생이 고른 것은?', a: names[mx], d: names.filter((_, i) => i !== mx), order: false, e: `가장 긴 부분 (${ps[mx]}%)<br>→ ${names[mx]}` };
      const [i, j] = R.sample([0, 1, 2, 3, 4], 2);
      if (L === 2) {
        for (let x = 0; x < 5; x++) for (let y = 0; y < 5; y++) if (x !== y && ps[x] % ps[y] === 0 && ps[x] / ps[y] >= 2) { const m = ps[x] / ps[y]; return N(fig + `${names[x]}의 비율은 ${names[y]}의 비율의 몇 배인가?`, m, [m + 1, m - 1, ps[x] - ps[y], m * 2], '배', `${ps[x]} ÷ ${ps[y]} = ${m} (배)`); }
      }
      if (L <= 3) { const s = ps[i] + ps[j]; return N(fig + `${names[i]}${josa(names[i], '과', '와')} ${names[j]}의 비율의 합은 몇 %인가?`, s, [s + 5, s - 5, Math.abs(ps[i] - ps[j]), 100 - s, s + 10], '%', `${ps[i]} + ${ps[j]} = ${s} (%)`); }
      const Nn = R.pick([40, 60, 80, 120, 200, 300]);
      if (L === 4) { const c = Nn * ps[i] / 100; return N(fig + `조사한 학생이 ${Nn}명일 때, ${names[i]}${josa(names[i], '을', '를')} 고른 학생은 몇 명인가?`, c, [ps[i], c + 4, c * 2, Nn - c, c - 2], '명', `${Nn} × ${fr(ps[i], 100)}<br>= ${c} (명)`); }
      const [x, y] = ps[i] > ps[j] ? [i, j] : [j, i]; const c = Nn * (ps[x] - ps[y]) / 100;
      if (c === 0) return U5[0](R, 4);
      return N(fig + `조사한 학생이 ${Nn}명일 때, ${names[x]}${josa(names[x], '을', '를')} 고른 학생은 ${names[y]}${josa(names[y], '을', '를')} 고른 학생보다 몇 명 더 많은가?`, c, [ps[x] - ps[y], Nn * ps[x] / 100, c + 4, c * 2, c - 2], '명', `${Nn} × ${fr(ps[x] - ps[y], 100)}<br>= ${c} (명)`);
    },
    // 원그래프에서 □
    (R, L) => {
      const [cat, names] = R.pick(CATS); const k = L <= 2 ? 4 : 5; const ps = pct(R, k); const h = R.int(0, k - 1); const nm2 = names.slice(0, k);
      const others = ps.filter((_, i) => i !== h), so = others.reduce((x, y) => x + y, 0), ph = ps[h];
      const fig = `${cat} 조사 결과를 원그래프로 나타낸 것이다.<br>${pie(nm2, ps, h)}<br>`;
      if (L <= 2) return N(fig + '□ 안에 알맞은 수는?', ph, [ph + 5, ph - 5, so, ph + 10, ph * 2], '', `100 − (${others.join(' + ')})<br>= ${ph}`);
      const Nn = R.pick([40, 60, 80, 200, 400]);
      if (L <= 4) { const c = Nn * ph / 100; return N(fig + `조사한 사람이 ${Nn}명일 때, ${nm2[h]}${josa(nm2[h], '을', '를')} 고른 사람은 몇 명인가?`, c, [ph, c + 4, Nn - c, c * 2, c - 2], '명', `□ = 100 − ${so} = ${ph} (%)<br>${Nn} × ${fr(ph, 100)} = ${c} (명)`); }
      let x = -1; for (let i = 0; i < k; i++) if (i !== h && ps[i] !== ph) { x = i; break; }
      const c = Nn * Math.abs(ph - ps[x]) / 100;
      return N(fig + `조사한 사람이 ${Nn}명일 때, ${nm2[h]}${josa(nm2[h], '을', '를')} 고른 사람과 ${nm2[x]}${josa(nm2[x], '을', '를')} 고른 사람의 차는 몇 명인가?`, c, [Math.abs(ph - ps[x]), Nn * ph / 100, c + 4, c * 2, c + 2], '명', `□ = 100 − ${so} = ${ph} (%)<br>${Nn} × ${fr(Math.abs(ph - ps[x]), 100)} = ${c} (명)`);
    },
    // 비율로 실제 수 구하기
    { min: 2, max: 5, f: (R, L) => {
      if (L <= 3) { let Nn, p; do { Nn = L === 2 ? R.pick([20, 40, 50, 100, 200]) : R.int(3, 8) * 100; p = R.int(1, 19) * 5; } while ((Nn * p) % 100); const c = Nn * p / 100;
        return N(`학생 ${Nn}명 중 ${p}%가 걸어서 학교에 온다. 걸어서 학교에 오는 학생은 몇 명인가?`, c, [p, Nn - c, c * 2, c + 10, c / 2], '명', `${Nn} × ${fr(p, 100)}<br>= ${c} (명)`); }
      if (L === 4) { const Nn = R.int(2, 8) * 100; let p, q; do { p = R.int(2, 12) * 5; q = R.int(2, 12) * 5; } while (p === q || p + q > 100); const c = Nn * Math.abs(p - q) / 100;
        return N(`학생 ${Nn}명 중 ${p}%는 버스로, ${q}%는 자전거로 학교에 온다. 버스로 오는 학생과 자전거로 오는 학생 수의 차는 몇 명인가?`, c, [Math.abs(p - q), Nn * p / 100, Nn * q / 100, c + 10, c * 2], '명', `${Nn} × ${fr(Math.abs(p - q), 100)}<br>= ${c} (명)`); }
      let Nn, p; do { Nn = R.int(4, 20) * 20; p = R.pick([5, 10, 15, 20, 25, 30, 40]); } while ((Nn * p) % 100); const M = Nn * p / 100;
      return N(`도서관 이용 조사에서 만화책을 고른 학생은 ${M}명이고, 이는 전체의 ${p}%이다. 조사한 학생은 모두 몇 명인가?`, Nn, [M * p, M + p, Nn + 20, Nn - 20, Nn * 2], '명', `전체 × ${fr(p, 100)} = ${M}<br>전체 = ${M} × 100 ÷ ${p} = ${Nn} (명)`);
    } },
    // 그림그래프
    { min: 1, max: 3, f: (R, L) => {
      const big = L === 3 ? 100 : 10, sm = big / 10; let vs; do { vs = R.sample([...Array(49).keys()].map(i => i + 11).filter(v => v % 10), 5).map(v => v * sm); } while (vs.filter(v => v === Math.max(...vs)).length > 1);
      const vil = ['가', '나', '다', '라', '마'];
      let g = '';
      vs.forEach((v, i) => { const y = 16 + i * 24; g += `<text x="8" y="${y + 4}" font-size="11">${vil[i]} 마을</text>`; const t = Math.floor(v / big), o = (v % big) / sm; let x = 58; for (let j = 0; j < t; j++) { g += `<circle cx="${x}" cy="${y}" r="8" fill="#e07a5f"/>`; x += 19; } for (let j = 0; j < o; j++) { g += `<circle cx="${x}" cy="${y}" r="4" fill="#e07a5f"/>`; x += 11; } });
      g += `<circle cx="70" cy="140" r="8" fill="#e07a5f"/><text x="82" y="144" font-size="11">${big}상자</text><circle cx="140" cy="140" r="4" fill="#e07a5f"/><text x="148" y="144" font-size="11">${sm}상자</text>`;
      const fig = `마을별 사과 생산량을 그림그래프로 나타낸 것이다.<br>${CM.svg(240, 152, g)}<br>`;
      if (L === 1) { const mx = vs.indexOf(Math.max(...vs)); return { q: fig + '사과 생산량이 가장 많은 마을은?', a: `${vil[mx]} 마을`, d: vil.filter((_, i) => i !== mx).map(v => `${v} 마을`), order: false, e: `생산량이 가장 많음 (${vs[mx]}상자)<br>→ ${vil[mx]} 마을` }; }
      const i = R.int(0, 4), v = vs[i], t = Math.floor(v / big), o = (v % big) / sm;
      if (L === 2) return N(fig + `${vil[i]} 마을의 사과 생산량은 몇 상자인가?`, v, [t + o, o * big + t * sm, v + big, v - sm, v + sm], '상자', `큰 그림 ${t}개, 작은 그림 ${o}개<br>${t * big} + ${o * sm} = ${v} (상자)`);
      const j = (i + R.int(1, 4)) % 5, s = vs[i] + vs[j];
      return N(fig + `${vil[i]} 마을과 ${vil[j]} 마을의 사과 생산량의 합은 몇 상자인가?`, s, [Math.abs(vs[i] - vs[j]), s + big, s - sm, s + sm, s - big], '상자', `${vs[i]} + ${vs[j]} = ${s} (상자)`);
    } },
    // 백분율 구하기 (표)
    (R, L) => {
      const [cat, names] = R.pick(CATS); const ps = pct(R, 4); const Nn = R.pick(R.lv(L, [[100], [20, 40], [40, 60, 80, 200], [300, 400], [500, 600, 800]]));
      const cs = ps.map(p => Nn * p / 100); const i = R.int(0, 3);
      const tb = tblR([['항목', ...names.slice(0, 4), '합계'], ['학생 수(명)', ...cs, Nn]]);
      return N(`${cat} 조사 결과이다. ${names[i]}${josa(names[i], '은', '는')} 전체의 몇 %인가?<br>${tb}`, ps[i], [cs[i], ps[i] + 5, ps[i] - 5, 100 - ps[i], ps[i] * 2].filter(x => x < 100), '%', `${cs[i]} ÷ ${Nn} × 100<br>= ${ps[i]}%`);
    },
    // 몇 배
    { min: 3, max: 5, f: (R, L) => {
      const [cat, names] = R.pick(CATS); let pB, m; do { pB = R.pick([10, 15, 20]); m = R.pick([2, 3]); } while (pB * m + pB > 80);
      const pA = pB * m; const rest = 100 - pA - pB; const a = R.int(2, Math.floor(rest / 5) - 2) * 5; const ps = [pA, pB, a, rest - a];
      const fig = `${cat} 조사 결과를 ${L === 4 ? '띠그래프' : '원그래프'}로 나타낸 것이다.<br>${L === 4 ? band(names.slice(0, 4), ps) : pie(names.slice(0, 4), ps)}<br>`;
      if (L === 5) { const Nn = R.pick([40, 60, 80, 200]); const c = Nn * (pA - pB) / 100;
        return N(fig + `조사한 학생이 ${Nn}명일 때, ${names[0]}${josa(names[0], '을', '를')} 고른 학생은 ${names[1]}${josa(names[1], '을', '를')} 고른 학생보다 몇 명 더 많은가?`, c, [pA - pB, Nn * pA / 100, c * 2, c + 4, c - 2], '명', `${Nn} × ${fr(pA - pB, 100)}<br>= ${c} (명)`); }
      return N(fig + `${names[0]}의 비율은 ${names[1]}의 비율의 몇 배인가?`, m, [m + 1, pA - pB, m * 2, m + 2], '배', `${pA} ÷ ${pB} = ${m} (배)`);
    } },
    // 띠그래프의 길이
    { min: 3, max: 5, f: (R, L) => {
      const Lc = R.pick([10, 20, 30, 40]), p = R.int(1, 15) * 5, x = Lc * p / 100;
      if (L === 5) return N(`전체 길이가 ${Lc} cm인 띠그래프에서 어떤 항목이 ${dv(x)} cm를 차지한다. 이 항목은 전체의 몇 %인가?`, p, [x, p / 10, p * 2, p + 5, 100 - p].filter(v => v < 100 && nice(v)), '%', `${dv(x)} ÷ ${Lc} × 100<br>= ${p}%`);
      return N(`전체 길이가 ${Lc} cm인 띠그래프로 나타낼 때, ${p}%를 차지하는 항목의 길이는 몇 cm인가?`, x, [p, x * 10, x / 10, x + 1, Lc - x].filter(nice), ' cm', `${Lc} × ${fr(p, 100)}<br>= ${dv(x)} (cm)`);
    } },
    // 개념
    { min: 1, max: 3, f: (R) => tf(R, '그래프', ['띠그래프는 전체에 대한 각 부분의 비율을 띠 모양에 나타낸 그래프이다.', '원그래프는 전체에 대한 각 부분의 비율을 원 모양에 나타낸 그래프이다.', '띠그래프에서 각 항목의 백분율을 모두 더하면 100 %이다.', '원그래프에서 비율이 클수록 차지하는 부분이 넓다.', '그림그래프는 큰 그림과 작은 그림으로 수량을 나타낸다.'],
      [['띠그래프에서 각 항목의 백분율의 합은 50 %이다.', '백분율의 합은 100 %이다.'], ['원그래프에서 비율이 클수록 차지하는 부분이 좁다.', '비율이 클수록 넓다.'], ['띠그래프에서 길이가 길수록 비율이 작다.', '길이가 길수록 비율이 크다.'], ['원그래프는 시간에 따른 변화를 나타내기에 가장 알맞다.', '시간에 따른 변화는 꺾은선그래프가 알맞다.'], ['그림그래프에서 작은 그림은 큰 그림보다 큰 수를 나타낸다.', '작은 그림이 더 작은 수를 나타낸다.']]) },
  ];

  /* ===== 6. 직육면체의 부피와 겉넓이 ===== */
  function boxFig(a, b, c, o = {}) { // a 가로, b 세로(깊이), c 높이
    const s = Math.min(120 / (a + b * 0.5), 80 / (c + b * 0.4), 18), W = a * s, H = c * s, dx = b * 0.5 * s, dy = b * 0.4 * s, x0 = 40, y0 = 8 + dy;
    const L = (x1, y1, x2, y2, d) => `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="#333" stroke-width="1"${d ? ' stroke-dasharray="4 3"' : ''}/>`;
    let g = PG([[x0, y0], [x0 + W, y0], [x0 + W, y0 + H], [x0, y0 + H]]) + PG([[x0, y0], [x0 + dx, y0 - dy], [x0 + W + dx, y0 - dy], [x0 + W, y0]]) + PG([[x0 + W, y0], [x0 + W + dx, y0 - dy], [x0 + W + dx, y0 + H - dy], [x0 + W, y0 + H]]);
    if (o.grid) {
      for (let i = 1; i < a; i++) g += L(x0 + i * s, y0 + H, x0 + i * s, y0) + L(x0 + i * s, y0, x0 + i * s + dx, y0 - dy);
      for (let j = 1; j < c; j++) g += L(x0, y0 + j * s, x0 + W, y0 + j * s) + L(x0 + W, y0 + j * s, x0 + W + dx, y0 + j * s - dy);
      for (let k = 1; k < b; k++) { const ex = dx * k / b, ey = dy * k / b; g += L(x0 + ex, y0 - ey, x0 + W + ex, y0 - ey) + L(x0 + W + ex, y0 - ey, x0 + W + ex, y0 + H - ey); }
    } else {
      g += L(x0 + dx, y0 + H - dy, x0, y0 + H, 1) + L(x0 + dx, y0 + H - dy, x0 + dx, y0 - dy, 1) + L(x0 + dx, y0 + H - dy, x0 + W + dx, y0 + H - dy, 1);
    }
    if (o.lab !== false) { const u = o.cube ? [`${a} cm`, '', ''] : [`${a} cm`, `${b} cm`, `${c} cm`]; g += T(x0 + W / 2, y0 + H + 15, u[0]) + T(x0 + W + dx / 2 + 6, y0 + H - dy / 2 + 12, u[1], 'start') + T(x0 - 4, y0 + H / 2 + 4, u[2], 'end'); }
    return CM.svg(x0 + W + dx + 50, y0 + H + 22, g);
  }
  const U6 = [
    // 쌓기나무로 만든 직육면체
    { min: 1, max: 3, f: (R, L) => {
      const hi = R.lv(L, [3, 4, 5]), a = R.int(2, hi), b = R.int(2, hi), c = R.int(2, hi), v = a * b * c;
      return N(`부피가 1 ${cm3}인 쌓기나무로 다음과 같은 직육면체를 만들었다. 이 직육면체의 부피는?<br>${boxFig(a, b, c, { grid: true, lab: false })}`, v, [a * b + c, a + b + c, 2 * (a * b + b * c + c * a), a * b, v + a * b], ' ' + cm3, `가로 ${a}개, 세로 ${b}개, 높이 ${c}층<br>${a} × ${b} × ${c} = ${v} (${cm3})`);
    } },
    // 직육면체의 부피
    (R, L) => {
      const hi = R.lv(L, [6, 9, 12, 20, 20]), a = R.int(2, hi), b = R.int(2, hi), c = R.int(2, hi), v = a * b * c;
      if (L === 5) return N(`부피가 ${comma(v)} ${cm3}인 직육면체의 가로가 ${a} cm, 세로가 ${b} cm일 때, 높이는?`, c, [v / a, v / b, c + 1, c - 1, v - a * b], ' cm', `${a} × ${b} × □ = ${comma(v)}<br>□ = ${comma(v)} ÷ ${a * b} = ${c} (cm)`);
      return N(`다음 직육면체의 부피는?<br>${boxFig(a, b, c)}`, v, [2 * (a * b + b * c + c * a), a * b + b * c + c * a, a + b + c, v + a * b, a * b * 2], ' ' + cm3, `${a} × ${b} × ${c}<br>= ${comma(v)} (${cm3})`);
    },
    // 정육면체의 부피
    (R, L) => {
      const a = R.int(2, R.lv(L, [5, 8, 10, 12, 12])), v = a ** 3;
      if (L === 4) return N(`겉넓이가 ${comma(6 * a * a)} ${cm2}인 정육면체의 부피는?`, v, [6 * a * a, a * a, a * a * 4, v + a, 3 * a], ' ' + cm3, `한 면: ${6 * a * a} ÷ 6 = ${a * a} = ${a} × ${a}<br>${a} × ${a} × ${a} = ${comma(v)} (${cm3})`);
      if (L === 5) return N(`부피가 ${comma(v)} ${cm3}인 정육면체의 겉넓이는?`, 6 * a * a, [a * a, 4 * a * a, 6 * a, 6 * a * a + a, 6 * a * a - a], ' ' + cm2, `${comma(v)} = ${a} × ${a} × ${a}<br>${a} × ${a} × 6 = ${6 * a * a} (${cm2})`);
      return N(`다음 정육면체의 부피는?<br>${boxFig(a, a, a, { cube: true })}`, v, [a * a, a * 3, 6 * a * a, a * a * 4, v + a], ' ' + cm3, `${a} × ${a} × ${a}<br>= ${comma(v)} (${cm3})`);
    },
    // 직육면체의 겉넓이
    { min: 2, max: 5, f: (R, L) => {
      const hi = R.lv(L, [1, 8, 12, 15, 12]); const a = R.int(2, hi), b = R.int(2, hi), c = R.int(2, hi); const S = 2 * (a * b + b * c + c * a);
      if (L === 5) return N(`겉넓이가 ${comma(S)} ${cm2}인 직육면체의 가로가 ${a} cm, 세로가 ${b} cm일 때, 높이는?`, c, [S / 2 - a * b, (S - a * b) / (a + b), c + 1, c - 1, S / (a * b)], ' cm', `${a} × ${b} × 2 + (${a} + ${b}) × 2 × □ = ${S}<br>${2 * (a + b)} × □ = ${S - 2 * a * b}, □ = ${c} (cm)`);
      return N(`다음 직육면체의 겉넓이는?<br>${boxFig(a, b, c)}`, S, [S / 2, a * b * c, 2 * a * b + b * c + c * a, S + 2 * a * b, (a + b + c) * 4], ' ' + cm2, `(${a * b} + ${b * c} + ${c * a}) × 2<br>= ${S} (${cm2})`);
    } },
    // 정육면체의 겉넓이
    (R, L) => {
      const a = R.int(2, R.lv(L, [5, 8, 10, 15, 20])), S = 6 * a * a;
      if (L >= 4 && R.chance(0.5)) return N(`겉넓이가 ${comma(S)} ${cm2}인 정육면체의 한 모서리의 길이는?`, a, [S / 6, a + 1, a - 1, a * 2, S / 4].filter(Number.isInteger), ' cm', `한 면: ${S} ÷ 6 = ${a * a}<br>${a} × ${a} = ${a * a} → ${a} (cm)`);
      const q = L <= 2 ? `다음 정육면체의 겉넓이는?<br>${boxFig(a, a, a, { cube: true })}` : `한 모서리의 길이가 ${a} cm인 정육면체의 겉넓이는?`;
      return N(q, S, [4 * a * a, a * a, a ** 3, 6 * a, S + a * a], ' ' + cm2, `${a} × ${a} × 6<br>= ${S} (${cm2})`);
    },
    // 부피의 단위
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const a = R.int(2, 9); return { q: `□ 안에 알맞은 수는?<br>${a} ${m3} = □ ${cm3}`, a: comma(a * 1000000), d: [a * 1000, a * 10000, a * 100000, a * 10000000].map(comma), e: `1 ${m3} = 1,000,000 ${cm3}<br>${a} × 1,000,000 = ${comma(a * 1000000)}` }; }
      if (L === 4) { const a = R.int(2, 6), b = R.int(2, 6), c = R.pick([20, 40, 50, 60, 80]); const v = a * b * c / 100;
        return N(`가로가 ${a} m, 세로가 ${b} m, 높이가 ${c} cm인 직육면체의 부피는 몇 ${m3}인가?`, v, [a * b * c, v * 10, v / 10, a * b * c / 10, v + 1], ' ' + m3, `${c} cm = ${dv(c / 100)} m<br>${a} × ${b} × ${dv(c / 100)} = ${dv(v)} (${m3})`); }
      const a = R.pick([100, 200, 300]), b = R.pick([50, 100, 150, 200]), c = R.pick([20, 40, 50, 100]); const v = a * b * c / 1000000;
      return N(`가로가 ${a} cm, 세로가 ${b} cm, 높이가 ${c} cm인 직육면체의 부피는 몇 ${m3}인가?`, v, [v * 10, v / 10, v * 100, v + 1, a * b * c / 10000].filter(nice), ' ' + m3, `${dv(a / 100)} × ${dv(b / 100)} × ${dv(c / 100)} (m)<br>= ${dv(v)} (${m3})`);
    } },
    // 높이 구하기
    { min: 3, max: 4, f: (R, L) => {
      const hi = L === 3 ? 10 : 20, a = R.int(2, hi), b = R.int(2, hi), c = R.int(2, hi), v = a * b * c;
      return N(`부피가 ${comma(v)} ${cm3}이고 가로가 ${a} cm, 세로가 ${b} cm인 직육면체의 높이는?`, c, [v / a, v / b, v - a * b, c + 1, c * 2].filter(Number.isInteger), ' cm', `${a} × ${b} × □ = ${comma(v)}<br>□ = ${comma(v)} ÷ ${a * b} = ${c} (cm)`);
    } },
    // 물에 넣은 돌의 부피
    { min: 4, max: 5, f: (R, L) => {
      const a = R.int(10, 30), b = R.int(10, 25), h = R.int(2, 6);
      if (L === 4) { const v = a * b * h; return N(`가로 ${a} cm, 세로 ${b} cm인 직육면체 모양의 물통에 돌을 완전히 잠기게 넣었더니 물의 높이가 ${h} cm 높아졌다. 돌의 부피는?`, v, [a * b, (a + b) * h, 2 * (a * b + b * h + h * a), v + a * b, a * b * (h + 1)], ' ' + cm3, `높아진 물의 부피 = 돌의 부피<br>${a} × ${b} × ${h} = ${comma(v)} (${cm3})`); }
      const h1 = R.int(8, 15), h2 = h1 + h, v = a * b * h;
      return N(`가로 ${a} cm, 세로 ${b} cm인 직육면체 모양의 물통에 물이 ${h1} cm 높이까지 들어 있다. 돌을 완전히 잠기게 넣었더니 물의 높이가 ${h2} cm가 되었다. 돌의 부피는?`, v, [a * b * h2, a * b * h1, a * b, v + a * b, v - a * b], ' ' + cm3, `높아진 높이: ${h2} − ${h1} = ${h}<br>${a} × ${b} × ${h} = ${comma(v)} (${cm3})`);
    } },
  ];

  CM.register('g06', { name: '초6', label: '예비초6 (6-1 예습)', units: [
    { name: '분수의 나눗셈', gens: withTips(U1, ['(자연수) ÷ (자연수)의 몫 = (나뉠 수)/(나누는 수)', '분자가 자연수로 나누어떨어지면 분자만 나누기', '(분수) ÷ (자연수) = (분수) × 1/(자연수)', '대분수는 가분수로 바꾼 뒤 × 1/(자연수)', '똑같이 나누기 → 나눗셈, (세로) = (넓이) ÷ (가로)', '나눗셈을 곱셈으로 바꾸어 한꺼번에 약분', '거꾸로 풀기: □ × k = A → □ = A ÷ k', '÷ k 는 × 1/k 과 같다']) },
    { name: '각기둥과 각뿔', gens: withTips(U2, ['밑면의 모양으로 이름: ○각형 → ○각기둥, ○각뿔', 'n각기둥: 꼭짓점 2n, 면 n+2, 모서리 3n / n각뿔: n+1, n+1, 2n', '각기둥: 밑면 2개·옆면 직사각형 / 각뿔: 밑면 1개·옆면 삼각형', '(합) 각기둥 = 6n + 2, 각뿔 = 4n + 2', '먼저 밑면의 변의 수 n부터 구하기', '밑면의 모양과 옆면의 모양(직사각형·삼각형)을 보기', '각기둥 모서리 합 = (밑면 둘레) × 2 + (높이) × n', '각기둥 전개도: 밑면 2개 + 옆면 n개']) },
    { name: '소수의 나눗셈', gens: withTips(U3, ['자연수처럼 나눈 뒤 나뉠 수의 소수점 위치에 맞춰 몫에 소수점', '몫의 자연수 부분이 없으면 일의 자리에 0', '나눌 수 없는 자리는 몫에 0을 쓰고 다음 자리로', '나누어떨어지지 않으면 0을 내려 계속 나누기', '나뉠 수가 1/10배, 1/100배 → 몫도 1/10배, 1/100배', '똑같이 나누기 → 나눗셈', '거꾸로 풀기: 잘못 계산한 식으로 어떤 수부터', '(나뉠 수) &lt; (나누는 수) 이면 몫 &lt; 1']) },
    { name: '비와 비율', gens: withTips(U4, ['(비교하는 양) : (기준량), "~에 대한"이 기준량', '비 ■ : ▲ 에서 ▲가 기준량, ■가 비교하는 양', '(비율) = (비교하는 양) ÷ (기준량)', '(백분율) = (비율) × 100', '전체에 대한 부분의 비 = (부분) : (전체)', '(빠르기) = (거리) ÷ (시간), (인구 밀도) = (인구) ÷ (넓이)', '(판매 가격) = (정가) − (정가) × (할인율)', '(진하기) = (소금의 양) ÷ (소금물의 양) × 100', '모두 소수로 바꾸어 비교']) },
    { name: '여러 가지 그래프', gens: withTips(U5, ['띠그래프: 길이가 길수록 비율이 크다', '(모든 항목의 백분율의 합) = 100 %', '(항목의 수) = (전체) × (백분율) ÷ 100', '(큰 그림 수) × (큰 단위) + (작은 그림 수) × (작은 단위)', '(백분율) = (항목의 수) ÷ (전체) × 100', '몇 배 → 비율끼리 나누기', '(항목의 길이) = (전체 길이) × (백분율) ÷ 100', '띠·원그래프는 비율, 그림그래프는 수량']) },
    { name: '직육면체의 부피와 겉넓이', gens: withTips(U6, ['(직육면체의 부피) = (가로) × (세로) × (높이)', '(직육면체의 부피) = (가로) × (세로) × (높이)', '(정육면체의 부피) = (한 모서리) × (한 모서리) × (한 모서리)', '(직육면체의 겉넓이) = (세 면의 넓이의 합) × 2', '(정육면체의 겉넓이) = (한 면의 넓이) × 6', '1 m<sup>3</sup> = 1,000,000 cm<sup>3</sup> (1 m = 100 cm)', '(높이) = (부피) ÷ ((가로) × (세로))', '(돌의 부피) = (물통 밑면의 넓이) × (높아진 물의 높이)']) },
  ] });
})();
