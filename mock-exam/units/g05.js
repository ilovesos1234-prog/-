/* 예비초5 → 초5-1 (2022 개정) */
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
  const N = (q, ans, cands, unit = '', e = '') => { const fmt = v => comma(v) + unit; return { q, a: fmt(ans), n: ans, fmt, d: dn(ans, cands).map(fmt), e }; };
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
  // 팁(t)을 생성 함수에 붙이기
  const TP = (t, g) => (typeof g === 'function' ? (R, L) => ({ t, ...g(R, L) }) : { ...g, f: (R, L) => ({ t, ...g.f(R, L) }) });
  const withTips = (gens, tips) => { if (gens.length !== tips.length) throw new Error('팁 개수 불일치'); return gens.map((g, i) => TP(tips[i], g)); };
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
  function rectFig(w, h, u = 'cm') {
    const s = sc(w, h), W = w * s, H = h * s, x0 = 20, y0 = 10;
    return CM.svg(W + 80, H + 34, PG([[x0, y0], [x0 + W, y0], [x0 + W, y0 + H], [x0, y0 + H]]) + T(x0 + W / 2, y0 + H + 16, `${w} ${u}`) + T(x0 + W + 6, y0 + H / 2 + 4, `${h} ${u}`, 'start'));
  }
  function paraFig(b, h, side) {
    const o = side ? Math.sqrt(side * side - h * h) : h * 0.6;
    const s = sc(b + o, h), B = b * s, H = h * s, O = o * s, x0 = 20, y0 = 10;
    let g = PG([[x0, y0 + H], [x0 + B, y0 + H], [x0 + B + O, y0], [x0 + O, y0]]) + DL(x0 + O, y0, x0 + O, y0 + H) + RA(x0 + O, y0 + H, 1, -1);
    g += T(x0 + B / 2, y0 + H + 16, `${b} cm`) + T(x0 + O + 4, y0 + H / 2 + 4, `${h} cm`, 'start');
    if (side) g += T(x0 + B + O / 2 + 6, y0 + H / 2 + 4, `${side} cm`, 'start');
    return CM.svg(B + O + 90, H + 34, g);
  }
  function triFig(b, h, sides) {
    const t = 0.35, s = sc(b, h), B = b * s, H = h * s, x0 = 50, y0 = 10, ax = x0 + B * t;
    let g = PG([[x0, y0 + H], [x0 + B, y0 + H], [ax, y0]]) + DL(ax, y0, ax, y0 + H) + RA(ax, y0 + H, 1, -1);
    g += T(x0 + B / 2, y0 + H + 16, `${b} cm`) + T(ax + 4, y0 + H * 0.78, `${h} cm`, 'start');
    if (sides) g += T((x0 + ax) / 2 - 6, y0 + H / 2, `${sides[0]} cm`, 'end') + T((ax + x0 + B) / 2 + 8, y0 + H / 2, `${sides[1]} cm`, 'start');
    return CM.svg(B + 110, H + 34, g);
  }
  function rightTriFig(a, b, c) { // 밑변 a, 높이 b, 빗변 c
    const s = sc(a, b), A = a * s, B = b * s, x0 = 40, y0 = 10;
    let g = PG([[x0, y0], [x0, y0 + B], [x0 + A, y0 + B]]) + RA(x0, y0 + B, 1, -1);
    g += T(x0 + A / 2, y0 + B + 16, `${a} cm`) + T(x0 - 4, y0 + B / 2 + 4, `${b} cm`, 'end') + T(x0 + A / 2 + 6, y0 + B / 2 - 4, `${c} cm`, 'start');
    return CM.svg(A + 110, B + 34, g);
  }
  function trapFig(a, b, h) { // 윗변 a, 아랫변 b
    const o = (b - a) * 0.3, s = sc(b, h), A = a * s, B = b * s, H = h * s, O = o * s, x0 = 20, y0 = 18;
    let g = PG([[x0, y0 + H], [x0 + B, y0 + H], [x0 + O + A, y0], [x0 + O, y0]]) + DL(x0 + O, y0, x0 + O, y0 + H) + RA(x0 + O, y0 + H, 1, -1);
    g += T(x0 + O + A / 2, y0 - 5, `${a} cm`) + T(x0 + B / 2, y0 + H + 16, `${b} cm`) + T(x0 + O + 4, y0 + H / 2 + 4, `${h} cm`, 'start');
    return CM.svg(B + 50, H + 42, g);
  }
  function rhombFig(d1, d2) { // 가로 대각선 d1, 세로 대각선 d2
    const s = sc(d1, d2), A = d1 * s, B = d2 * s, x0 = 20, y0 = 10, cx = x0 + A / 2, cy = y0 + B / 2;
    let g = PG([[x0, cy], [cx, y0], [x0 + A, cy], [cx, y0 + B]]) + DL(x0, cy, x0 + A, cy) + DL(cx, y0, cx, y0 + B);
    g += T(cx - A / 4, cy + 14, `${d1} cm`) + T(cx + 4, cy - B / 4, `${d2} cm`, 'start');
    return CM.svg(A + 60, B + 22, g);
  }
  function rhombInRect(w, h) {
    const s = sc(w, h), W = w * s, H = h * s, x0 = 20, y0 = 10;
    let g = `<rect x="${x0}" y="${y0}" width="${W.toFixed(1)}" height="${H.toFixed(1)}" fill="#fff" stroke="#333" stroke-width="1.5"/>` + PG([[x0 + W / 2, y0], [x0 + W, y0 + H / 2], [x0 + W / 2, y0 + H], [x0, y0 + H / 2]]);
    g += T(x0 + W / 2, y0 + H + 16, `${w} cm`) + T(x0 + W + 6, y0 + H / 2 + 4, `${h} cm`, 'start');
    return CM.svg(W + 80, H + 34, g);
  }
  function lFig(W, H, w, h) { // 큰 직사각형 W×H 에서 오른쪽 위 w×h 를 잘라냄
    const s = sc(W, H), x0 = 40, y0 = 18, X = v => x0 + v * s, Y = v => y0 + v * s;
    let g = PG([[X(0), Y(0)], [X(W - w), Y(0)], [X(W - w), Y(h)], [X(W), Y(h)], [X(W), Y(H)], [X(0), Y(H)]]);
    g += T(X(W / 2), Y(H) + 16, `${W} cm`) + T(X(0) - 4, Y(H / 2) + 4, `${H} cm`, 'end') + T(X((W - w) / 2), Y(0) - 5, `${W - w} cm`) + T(X(W) + 4, Y((h + H) / 2) + 4, `${H - h} cm`, 'start');
    return CM.svg(W * s + 100, H * s + 42, g);
  }
  function regFig(n, a) {
    const r = 36, cx = 60, cy = 48; const P = [];
    for (let i = 0; i < n; i++) { const t = Math.PI / 2 + Math.PI / n + (2 * Math.PI * i) / n; P.push([cx + r * Math.cos(t), cy + r * Math.sin(t)]); }
    const [p, q] = [P[0], P[n - 1]];
    return CM.svg(130, 100, PG(P) + T((p[0] + q[0]) / 2, Math.max(p[1], q[1]) + 15, `${a} cm`));
  }

  /* ===== 1. 자연수의 혼합 계산 ===== */
  const calc = e => `다음을 계산하면?<br>${e}`;
  const U1 = [
    // 덧셈·뺄셈 (괄호)
    { min: 1, max: 3, f: (R, L) => {
      if (L === 1) { const a = R.int(20, 60), b = R.int(10, 40), c = R.int(5, a + b - 5); const v = a + b - c; return N(calc(`${a} + ${b} − ${c}`), v, [a + b + c, a - b + c, v + 10, v - 10, v + 1], '', `${a} + ${b} = ${a + b}<br>${a + b} − ${c} = ${v}`); }
      if (L === 2) { const a = R.int(60, 99), b = R.int(10, 30), c = R.int(5, 25); const v = a - (b + c); return N(calc(`${a} − (${b} + ${c})`), v, [a - b + c, a + b + c, v + 10, v - 1, v + 2], '', `${b} + ${c} = ${b + c}<br>${a} − ${b + c} = ${v}`); }
      const a = R.int(60, 150), b = R.int(25, 50), c = R.int(5, 20), d = R.int(10, 40); const v = a - (b - c) + d;
      return N(calc(`${a} − (${b} − ${c}) + ${d}`), v, [a - b - c + d, a - (b - c) - d, a - (b - c + d), v + 10, v - 10], '', `${b} − ${c} = ${b - c}<br>${a} − ${b - c} + ${d} = ${v}`);
    } },
    // 곱셈·나눗셈
    { min: 1, max: 4, f: (R, L) => {
      if (L === 1) { const c = R.int(2, 5), k = R.int(2, 4), b = R.int(2, 9), a = c * k; const v = k * b; return N(calc(`${a} × ${b} ÷ ${c}`), v, [a * b, a * b * c, v + b, v - b, v * 2], '', `${a} × ${b} = ${a * b}<br>${a * b} ÷ ${c} = ${v}`); }
      if (L === 2) { const b = R.int(2, 9), k = R.int(3, 12), c = R.int(2, 9), a = b * k; const v = k * c; return N(calc(`${a} ÷ ${b} × ${c}`), v, [a / (b * c), k + c, a * c, v + c, v - c], '', `${a} ÷ ${b} = ${k}<br>${k} × ${c} = ${v}`); }
      if (L === 3) { const b = R.int(2, 6), c = R.int(2, 5), k = R.int(2, 9), a = b * c * k; return N(calc(`${a} ÷ (${b} × ${c})`), k, [a / b * c, a / b, a / c, k * b, k + 2], '', `${b} × ${c} = ${b * c}<br>${a} ÷ ${b * c} = ${k}`); }
      const b = R.int(2, 9), k = R.int(3, 12), d = R.int(2, 6), m = R.int(2, 5), a = b * k, c = d * m; const v = k * m;
      return N(calc(`${a} ÷ ${b} × ${c} ÷ ${d}`), v, [k * c * d, a / (b * c) * d, k * c, v + k, v * 2], '', `${a} ÷ ${b} = ${k}, ${k} × ${c} = ${k * c}<br>${k * c} ÷ ${d} = ${v}`);
    } },
    // 덧셈·뺄셈·곱셈·나눗셈 (괄호 없음)
    { min: 2, max: 5, f: (R, L) => {
      if (L === 2) { const a = R.int(10, 50), b = R.int(2, 9), c = R.int(2, 9); const v = a + b * c; return N(calc(`${a} + ${b} × ${c}`), v, [(a + b) * c, a + b + c, v + c, v - b, v + 10], '', `${b} × ${c} = ${b * c}<br>${a} + ${b * c} = ${v}`); }
      if (L === 3) { const a = R.int(10, 40), b = R.int(2, 9), c = R.int(2, 9), e = R.int(2, 6), k = R.int(2, 8), d = e * k; const v = a + b * c - k; return N(calc(`${a} + ${b} × ${c} − ${d} ÷ ${e}`), v, [(a + b) * c - k, a + b * c - d, (a + b * c - d) / e, v + 2 * k, v - 10], '', `${b} × ${c} = ${b * c}, ${d} ÷ ${e} = ${k}<br>${a} + ${b * c} − ${k} = ${v}`); }
      if (L === 4) { const d = R.int(2, 6), m = R.int(2, 6), c = R.int(2, 9), b = d * m, e = R.int(5, 30), a = R.int(m * c + 5, m * c + 60); const v = a - m * c + e; return N(calc(`${a} − ${b} × ${c} ÷ ${d} + ${e}`), v, [a - (m * c + e), (a - b) * c / d + e, a - b * c + e, v + d, v - 10], '', `${b} × ${c} = ${b * c}, ${b * c} ÷ ${d} = ${m * c}<br>${a} − ${m * c} + ${e} = ${v}`); }
      const a = R.int(6, 15), b = R.int(4, 12), d = R.int(2, 6), k = R.int(2, 6), c = d * k, e = R.int(2, 5), f = R.int(10, 50); const v = a * b - k * e + f;
      return N(calc(`${a} × ${b} − ${c} ÷ ${d} × ${e} + ${f}`), v, [a * b - k * e - f, a * b - c / (d * e) + f, a * (b - k) * e + f, v + e, v - 10, a * b - k + f], '', `${a} × ${b} = ${a * b}, ${c} ÷ ${d} × ${e} = ${k * e}<br>${a * b} − ${k * e} + ${f} = ${v}`);
    } },
    // 괄호가 있는 혼합 계산
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const a = R.int(5, 20), b = R.int(3, 15), c = R.int(2, 6), d = R.int(5, 30); const v = (a + b) * c - d; return N(calc(`(${a} + ${b}) × ${c} − ${d}`), v, [a + b * c - d, (a + b) * (c - d), (a + b) * c + d, v + c, v - 10], '', `${a} + ${b} = ${a + b}<br>${a + b} × ${c} − ${d} = ${v}`); }
      if (L === 4) { const d = R.int(2, 6), m = R.int(2, 8), a = d * m, c = R.int(2, 9), b = c + R.int(2, 9), e = R.int(5, 30); const v = m * (b - c) + e; return N(calc(`${a} × (${b} − ${c}) ÷ ${d} + ${e}`), v, [(a * b - c) / d + e, m * (b - c + e), a * (b - c) / (d + e), v + d, v - 10], '', `${b} − ${c} = ${b - c}, ${a} × ${b - c} = ${a * (b - c)}<br>${a * (b - c)} ÷ ${d} + ${e} = ${v}`); }
      const c = R.int(2, 6), d = R.int(2, 9), e = R.int(3, 9); let t = Math.ceil((c * d + 1) / e) + R.int(0, 4); const b = e * t - c * d; const f = R.int(5, 30), a = t + R.int(10, 60); const v = a - t + f;
      return N(calc(`${a} − (${b} + ${c} × ${d}) ÷ ${e} + ${f}`), v, [a - (b + c) * d / e + f, a - t - f, a - (b + c * d) / (e + f), v + e, v - 10, a - b - c * d / e + f], '', `${c} × ${d} = ${c * d}, ${b} + ${c * d} = ${b + c * d}<br>${b + c * d} ÷ ${e} = ${t}<br>${a} − ${t} + ${f} = ${v}`);
    } },
    // 가장 먼저 계산할 부분
    { min: 1, max: 3, f: (R, L) => {
      const ns = [R.int(10, 60), ...R.sample([2, 3, 4, 5, 6, 7, 8, 9], 3)];
      const md = R.pick(['×', '÷']), as = R.pick(['+', '−']);
      let ops; do { ops = [0, 1, 2].map(() => R.pick(['+', '−', '×', '÷'])); } while (!ops.some(o => o === '×' || o === '÷') || !ops.some(o => o === '+' || o === '−'));
      if (L === 1) ops[R.int(1, 2)] = md, ops[0] = as;
      const par = L >= 2 && R.chance(0.6) ? R.int(0, 2) : -1;
      if (par >= 0 && (ops[par] === '×' || ops[par] === '÷')) ops[par] = R.pick(['+', '−']);
      ops.forEach((o, i) => { if (o === '÷' && ns[i] % ns[i + 1]) ops[i] = '×'; });
      if (!ops.some(o => o === '×' || o === '÷') && par < 0) ops[2] = '×';
      let ansI = par >= 0 ? par : ops.findIndex(o => o === '×' || o === '÷');
      let e = ''; for (let i = 0; i < 4; i++) { if (i === par) e += '('; e += ns[i]; if (i === par + 1 && par >= 0) e += ')'; if (i < 3) e += ` ${ops[i]} `; }
      const pair = i => `${ns[i]} ${ops[i]} ${ns[i + 1]}`;
      const ch = [pair(0), pair(1), pair(2), `${ns[0]} ${ops[0]} ${ns[1]} ${ops[1]} ${ns[2]}`, `${ns[1]} ${ops[1]} ${ns[2]} ${ops[2]} ${ns[3]}`];
      return { q: `다음 식에서 가장 먼저 계산해야 하는 부분은?<br>${e}`, a: pair(ansI), d: ch.filter((_, i) => i !== ansI), order: false , e: `${par >= 0 ? '괄호 안을 가장 먼저' : '×, ÷를 +, −보다 먼저 (앞에서부터)'}<br>→ ${pair(ansI)}` };
    } },
    // 문장을 식으로 계산
    (R, L) => {
      if (L === 1) { const a = R.int(20, 50), b = R.int(5, 15), c = R.int(5, 20); const v = a - b + c; return N(`사탕이 ${a}개 있었다. 그중 ${b}개를 먹고, ${c}개를 더 받았다. 지금 사탕은 몇 개인가?`, v, [a - b - c, a + b + c, a + b - c, v + 10, v - 10], '개', `${a} − ${b} + ${c} = ${v} (개)`); }
      if (L === 2) { const b = R.int(4, 12), c = R.int(3, 9), d = R.int(3, b * c - 5); const v = b * c - d; return N(`한 봉지에 ${b}개씩 들어 있는 사탕이 ${c}봉지 있다. 그중 ${d}개를 친구에게 주었다. 남은 사탕은 몇 개인가?`, v, [b * c + d, b * (c - d), b + c - d, v + b, v - b], '개', `${b} × ${c} − ${d} = ${b * c} − ${d}<br>= ${v} (개)`); }
      if (L === 3) { const a = R.pick([5000, 10000]), b = R.int(3, 12) * 100, c = R.int(2, 5); const v = a - b * c; return N(`${comma(a)}원을 내고 한 권에 ${comma(b)}원인 공책 ${c}권을 샀다. 거스름돈은 얼마인가?`, v, [(a - b) * c, a - b, v + b, v - b, v + 100], '원', `${comma(a)} − ${comma(b)} × ${c} = ${comma(a)} − ${comma(b * c)}<br>= ${comma(v)} (원)`); }
      if (L === 4) { const b = R.int(5, 15) * 100, c = R.int(2, 4), e = R.int(3, 9) * 100, f = R.int(2, 5), a = 10000; const v = a - (b * c + e * f); return N(`한 권에 ${comma(b)}원인 공책 ${c}권과 한 자루에 ${comma(e)}원인 연필 ${f}자루를 사고 ${comma(a)}원을 냈다. 거스름돈은 얼마인가?`, v, [a - b * c + e * f, a - (b + e) * (c + f), a - b * c, v + e, v - b], '원', `${comma(b)} × ${c} + ${comma(e)} × ${f} = ${comma(b * c + e * f)}<br>${comma(a)} − ${comma(b * c + e * f)} = ${comma(v)} (원)`); }
      let a, b, c, k; do { a = R.pick([10, 12, 15, 16, 18, 20, 24]); b = R.int(2, 6); c = R.int(3, 9); } while ((a * b) % c !== 0 || a * b / c < 6); k = a * b / c; const d = R.int(2, k - 2); const v = k - d;
      return N(`한 상자에 ${a}개씩 들어 있는 귤 ${b}상자를 ${c}명이 똑같이 나누어 가졌다. 한 명이 ${d}개씩 먹었다면, 한 명에게 남은 귤은 몇 개인가?`, v, [a * b - d, k, k + d, (a * b - d) / c, v + 1, v - 1], '개', `${a} × ${b} ÷ ${c} = ${k}<br>${k} − ${d} = ${v} (개)`);
    },
    // 괄호가 있을 때와 없을 때의 차
    { min: 3, max: 5, f: (R, L) => {
      let e1, e2, v1, v2;
      if (L === 3) { const a = R.int(3, 9), b = R.int(2, 9), c = R.int(2, 9); e1 = `${a} × ${b} + ${c}`; e2 = `${a} × (${b} + ${c})`; v1 = a * b + c; v2 = a * (b + c); }
      else if (L === 4) { const a = R.int(5, 20), b = R.int(2, 9), c = R.int(3, 9); e1 = `${a} + ${b} × ${c}`; e2 = `(${a} + ${b}) × ${c}`; v1 = a + b * c; v2 = (a + b) * c; }
      else { const d = R.int(2, 4), k = R.int(2, 5), m = R.int(2, 5), c = d * k, a = d * m, b = c + R.int(2, 8); e1 = `${a} × ${b} − ${c} ÷ ${d}`; e2 = `${a} × (${b} − ${c}) ÷ ${d}`; v1 = a * b - k; v2 = m * (b - c); }
      const df = Math.abs(v1 - v2);
      return N(`두 식의 계산 결과의 차는?<br>㉠ ${e1}<br>㉡ ${e2}`, df, [v1, v2, v1 + v2, df + 10, df - 2, df * 2], '', `㉠ = ${v1}, ㉡ = ${v2}<br>${Math.max(v1, v2)} − ${Math.min(v1, v2)} = ${df}`);
    } },
    // □ 안에 알맞은 수
    { min: 4, max: 5, f: (R, L) => {
      if (L === 4) { const x = R.int(3, 15), b = R.int(2, 9), a = R.int(5, 40); const c = a + x * b; return N(`□ 안에 알맞은 수는?<br>${a} + □ × ${b} = ${c}`, x, [c - a, c / b - a, (c - a) * b, x + 1, x * b, c - a - b], '', `□ × ${b} = ${c} − ${a} = ${c - a}<br>□ = ${c - a} ÷ ${b} = ${x}`); }
      const b = R.int(2, 6), c = R.int(2, 6), s = R.int(1, 4), a = R.int(3, 20); const x = a + c * s, d = s * b;
      return N(`□ 안에 알맞은 수는?<br>(□ − ${a}) × ${b} ÷ ${c} = ${d}`, x, [c * s, a + d, d * c / b - a, x + c, a + s, d * c * b + a], '', `(□ − ${a}) × ${b} = ${d} × ${c} = ${d * c}<br>□ − ${a} = ${d * c} ÷ ${b} = ${c * s}<br>□ = ${x}`);
    } },
  ];

  /* ===== 2. 약수와 배수 ===== */
  const U2 = [
    // 약수가 아닌 것
    { min: 1, max: 3, f: (R, L) => {
      const n = R.pick(R.lv(L, [[6, 8, 10, 12, 15, 16, 18, 20], [12, 18, 20, 24, 28, 30, 32, 36], [36, 40, 42, 45, 48, 54, 56, 60]]));
      const ds = divisors(n); const non = []; for (let i = 2; i < n; i++) if (n % i) non.push(i);
      const ans = R.pick(non.filter(v => v <= Math.max(10, n / 2)));
      return { q: `${n}의 약수가 <u>아닌</u> 것은?`, a: String(ans), d: R.sample(ds, 4).map(String), e: `${n}의 약수: ${ds.join(', ')}<br>→ ${ans} (약수 아님)` };
    } },
    // 약수의 개수 / 합
    { min: 2, max: 5, f: (R, L) => {
      const n = R.int(...R.lv(L, [[10, 30], [10, 40], [40, 80], [60, 120], [20, 60]]));
      const ds = divisors(n);
      if (L === 5) { const s = ds.reduce((a, b) => a + b, 0); return N(`${n}의 약수를 모두 더하면?`, s, [s - n, s - 1, s + n, s - 2, s + 2, s - n - 1], '', `약수: ${ds.join(', ')}<br>합 = ${s}`); }
      const c = ds.length; return N(`${n}의 약수는 모두 몇 개인가?`, c, [c + 1, c - 1, c + 2, c - 2, Math.floor(n / 2)], '개', `약수: ${ds.join(', ')}<br>→ ${c}개`);
    } },
    // 배수가 아닌 것
    { min: 1, max: 3, f: (R, L) => {
      const k = R.pick(R.lv(L, [[2, 3, 5], [4, 6, 7, 8, 9], [11, 12, 13, 15, 18]]));
      const ms = R.sample([2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 4).map(m => k * m);
      const a = k * R.int(2, 11) + R.int(1, k - 1);
      return { q: `${k}의 배수가 <u>아닌</u> 것은?`, a: String(a), d: ms.map(String) , e: `${a} ÷ ${k} = ${Math.floor(a / k)} … ${a % k}<br>→ ${a} (배수 아님)` };
    } },
    // 최대공약수
    (R, L) => {
      const g = R.int(...R.lv(L, [[2, 5], [2, 8], [4, 12], [6, 15], [6, 15]]));
      const [p, q] = copPair(R, 1, R.lv(L, [5, 6, 7, 9, 9]));
      const a = g * Math.min(p, q), b = g * Math.max(p, q);
      if (L === 5) { const c = divisors(g).length; return N(`두 수 ${a}, ${b}의 공약수는 모두 몇 개인가?`, c, [c + 1, c - 1, g, c + 2, divisors(a).length], '개', `최대공약수 ${g}<br>${g}의 약수: ${divisors(g).join(', ')} → ${c}개`); }
      return N(`두 수 ${a}, ${b}의 최대공약수는?`, g, [g * 2, g / 2, a * b / g, p * q, g + 1, g * 3], '', `${a} = ${g} × ${a / g}, ${b} = ${g} × ${b / g}<br>최대공약수: ${g}`);
    },
    // 최소공배수
    (R, L) => {
      if (L === 5) { const g = R.pick([2, 3, 4]); const [p, q] = copPair(R, 2, 5); const r = R.pick([2, 3, 5, 7].filter(v => gcd(v, p * q * g) === 1)); const a = g * p, b = g * q, c = r * g; const l = CM.lcm(CM.lcm(a, b), c);
        return N(`세 수 ${a}, ${b}, ${c}의 최소공배수는?`, l, [a * b * c, CM.lcm(a, b), l * 2, l / 2, l + g], '', `${a} = ${g} × ${p}, ${b} = ${g} × ${q}, ${c} = ${g} × ${r}<br>${g} × ${p} × ${q} × ${r} = ${l}`); }
      const g = R.int(...R.lv(L, [[1, 3], [2, 5], [2, 8], [4, 12]]));
      const [p, q] = copPair(R, g === 1 ? 2 : 1, R.lv(L, [5, 6, 7, 9]));
      const a = g * Math.min(p, q), b = g * Math.max(p, q), l = g * p * q;
      return N(`두 수 ${a}, ${b}의 최소공배수는?`, l, [a * b, g, l * 2, l / 2, a + b, l + g], '', `${a} = ${g} × ${a / g}, ${b} = ${g} × ${b / g}<br>${g} × ${a / g} × ${b / g} = ${l}`);
    },
    // 약수와 배수의 관계
    { min: 1, max: 3, f: (R, L) => {
      const hi = R.lv(L, [30, 60, 100]); const a = R.int(2, R.lv(L, [6, 9, 15])), k = R.int(2, Math.max(2, Math.floor(hi / a)));
      const ds = new Set();
      while (ds.size < 6) { const x = R.int(2, 15), y = R.int(x + 1, hi); if (y % x && x % y) ds.add(`(${x}, ${y})`); }
      return { q: '두 수가 약수와 배수의 관계인 것은?', a: `(${a}, ${a * k})`, d: [...ds], order: false , e: `${a * k} ÷ ${a} = ${k} (나누어떨어짐)<br>→ (${a}, ${a * k})` };
    } },
    // 최대공약수 활용
    { min: 3, max: 5, f: (R, L) => {
      const g = R.int(...R.lv(L, [1, 1, [4, 9], [6, 15], [6, 15]])); const [p, q] = copPair(R, 2, 7); const a = g * p, b = g * q;
      if (L === 5) return N(`사과 ${a}개와 배 ${b}개를 최대한 많은 사람에게 남김없이 똑같이 나누어 주려고 한다. 한 사람이 받는 사과와 배는 모두 몇 개인가?`, p + q, [g, p * q, a + b, p + q + 1, g + p + q], '개', `최대공약수 ${g} → ${g}명<br>사과 ${a} ÷ ${g} = ${p}, 배 ${b} ÷ ${g} = ${q}<br>${p} + ${q} = ${p + q} (개)`);
      return N(`사과 ${a}개와 배 ${b}개를 최대한 많은 사람에게 남김없이 똑같이 나누어 주려고 한다. 몇 명에게 나누어 줄 수 있는가?`, g, [g / 2, g * 2, p + q, a + b, g + 1, g - 1], '명', `${a}, ${b}의 최대공약수<br>= ${g} (명)`);
    } },
    // 최소공배수 활용
    { min: 3, max: 5, f: (R, L) => {
      let g, p, q; do { g = R.int(2, 6); [p, q] = copPair(R, 2, 5); } while (g * p * q > 120);
      const a = g * Math.min(p, q), b = g * Math.max(p, q), l = g * p * q;
      const head = `두 버스가 각각 ${a}분, ${b}분 간격으로 출발한다. 두 버스가 오전 9시에 동시에 출발했다면,`;
      if (L === 3) return N(`${head} 바로 다음에 동시에 출발하는 것은 몇 분 후인가?`, l, [a * b, a + b, g, l * 2, l - g], '분 후', `${a}, ${b}의 최소공배수<br>= ${l} (분 후)`);
      const st = L === 4 ? 540 : 510;
      const tm = m => { const t = st + m, h = Math.floor(t / 60), mi = t % 60; return `${h < 12 ? '오전' : '오후'} ${h > 12 ? h - 12 : h}시${mi ? ' ' + mi + '분' : ''}`; };
      const q2 = L === 4 ? `${head} 바로 다음에 동시에 출발하는 시각은?` : `두 버스가 각각 ${a}분, ${b}분 간격으로 출발한다. 두 버스가 오전 8시 30분에 동시에 출발했다면, 그 다음 두 번째로 동시에 출발하는 시각은?`;
      const m = L === 4 ? l : 2 * l;
      const ds = dn(m, L === 4 ? [a * b, a + b, l * 2, l - g, l + 10] : [l, a * b, 3 * l, 2 * l + g, 2 * l - 10], { max: 300 });
      return { q: q2, a: tm(m), d: ds.map(tm), order: false , e: `${a}, ${b}의 최소공배수 = ${l}${L === 5 ? `<br>${l} × 2 = ${m}분 후` : '분 후'}<br>→ ${tm(m)}` };
    } },
    // 범위 안 배수의 개수
    { min: 2, max: 5, f: (R, L) => {
      if (L === 2) { const N0 = R.int(30, 60), k = R.int(3, 9), c = Math.floor(N0 / k); return N(`1부터 ${N0}까지의 자연수 중에서 ${k}의 배수는 모두 몇 개인가?`, c, [c + 1, c - 1, c + 2, k], '개', `${N0} ÷ ${k} = ${c} … ${N0 % k}<br>→ ${c}개`); }
      if (L === 3) { const M = R.int(20, 40), N0 = R.int(80, 120), k = R.int(4, 9); const c = Math.floor(N0 / k) - Math.floor((M - 1) / k); return N(`${M}부터 ${N0}까지의 자연수 중에서 ${k}의 배수는 모두 몇 개인가?`, c, [Math.floor(N0 / k), c + 1, c - 1, c + 2], '개', `1~${N0}: ${Math.floor(N0 / k)}개, 1~${M - 1}: ${Math.floor((M - 1) / k)}개<br>${Math.floor(N0 / k)} − ${Math.floor((M - 1) / k)} = ${c} (개)`); }
      const [p, q] = copPair(R, 2, 5), g = R.int(1, 3), a = g * p, b = g * q, l = g * p * q;
      if (L === 4) { const N0 = R.int(80, 200), c = Math.floor(N0 / l); return N(`1부터 ${N0}까지의 자연수 중에서 ${a}${jo(a, "과", "와")} ${b}의 공배수는 모두 몇 개인가?`, c, [Math.floor(N0 / (a * b)), Math.floor(N0 / a), c + 1, c - 1, c + 2], '개', `공배수 = ${l}의 배수<br>${N0} ÷ ${l} = ${c} … ${N0 % l} → ${c}개`); }
      const c = Math.floor(99 / l) - Math.floor(9 / l);
      return N(`두 자리 수 중에서 ${a}${jo(a, "과", "와")} ${b}의 공배수는 모두 몇 개인가?`, c, [Math.floor(99 / l), Math.floor(99 / (a * b)), c + 1, c - 1, c + 2], '개', `공배수 = ${l}의 배수<br>${l} × ${Math.floor(9 / l) + 1} ~ ${l} × ${Math.floor(99 / l)} → ${c}개`);
    } },
    // 최대공약수와 공약수
    { min: 2, max: 4, f: (R) => {
      const g = R.pick([12, 16, 18, 20, 24, 28, 30, 36]); const ds = divisors(g);
      const non = []; for (let i = 3; i < g; i++) if (g % i) non.push(i);
      const ans = R.pick(non);
      return { q: `어떤 두 수의 최대공약수가 ${g}일 때, 두 수의 공약수가 <u>아닌</u> 것은?`, a: String(ans), d: R.sample(ds, 4).map(String), e: `공약수 = ${g}의 약수<br>${ds.join(', ')} → ${ans} (아님)` };
    } },
  ];

  /* ===== 3. 규칙과 대응 ===== */
  const cell = 'border:1px solid #999;padding:2px 10px;text-align:center';
  const tbl = (h1, r1, h2, r2) => `<table style="border-collapse:collapse;margin:4px 0"><tr><th style="${cell};background:#f3f3f3">${h1}</th>${r1.map(v => `<td style="${cell}">${v}</td>`).join('')}</tr><tr><th style="${cell};background:#f3f3f3">${h2}</th>${r2.map(v => `<td style="${cell}">${v}</td>`).join('')}</tr></table>`;
  const sqFig = () => { // 성냥개비 정사각형 1~3번째
    let g = '', x = 10; const s = 16;
    for (let n = 1; n <= 3; n++) { for (let i = 0; i < n; i++) g += `<rect x="${x + i * s}" y="10" width="${s}" height="${s}" fill="none" stroke="#5E7D1B" stroke-width="2.5"/>`; g += T(x + n * s / 2, 44, `${n}번째`); x += n * s + 28; }
    return CM.svg(x, 52, g);
  };
  const triRowFig = () => { // 성냥개비 삼각형 1~3번째 (n개 → 2n+1개)
    let g = '', x = 10; const s = 18, h = 15.6;
    const ln = (p, q) => `<line x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke="#5E7D1B" stroke-width="2.5"/>`;
    for (let n = 1; n <= 3; n++) {
      const P = []; for (let i = 0; i <= n + 1; i++) P.push([x + i * s / 2, i % 2 ? 10 : 10 + h]);
      for (let i = 0; i <= n; i++) g += ln(P[i], P[i + 1]);
      for (let i = 0; i < n; i++) g += ln(P[i], P[i + 2]);
      const wd = (n + 1) * s / 2; g += T(x + wd / 2, 44, `${n}번째`); x += wd + 26;
    }
    return CM.svg(x, 52, g);
  };
  const U3 = [
    // 표의 빈칸
    (R, L) => {
      const k = R.int(2, R.lv(L, [9, 6, 9, 9, 5]));
      const typ = L === 1 ? '+' : L === 2 ? '×' : R.pick(['+', '×', '−']);
      const st = typ === '−' ? k + R.int(1, 4) : L >= 3 ? R.int(2, 6) : 1;
      const c = L === 5 && typ === '×' ? R.int(1, 5) : 0;
      const f = x => (typ === '+' ? x + k : typ === '−' ? x - k : x * k) + c;
      const xs = [0, 1, 2, 3, 4].map(i => st + i);
      const rule = `○ = △ ${typ} ${k}${c ? ' + ' + c : ''}`, calc1 = x => `${x} ${typ} ${k}${c ? ' + ' + c : ''}`;
      if (L <= 3) {
        const hole = R.int(2, 4), ys = xs.map(f); const v = ys[hole];
        return N(`△와 ○ 사이의 대응 관계를 나타낸 표이다. □ 안에 알맞은 수는?<br>${tbl('△', xs, '○', ys.map((y, i) => (i === hole ? '□' : y)))}`, v, [v + 1, v - 1, ys[hole - 1] + 1, v + k, xs[hole]], '', `${rule}<br>□ = ${calc1(xs[hole])} = ${v}`);
      }
      const ys = xs.slice(0, 4).map(f), X = R.int(12, 30), Y = f(X);
      if (L === 5 && R.chance(0.5)) return N(`△와 ○ 사이의 대응 관계를 나타낸 표이다. ○가 ${Y}일 때 △는?<br>${tbl('△', xs.slice(0, 4), '○', ys)}`, X, [X + 1, X - 1, Y - c, Math.round(Y / k), X + k], '', `${rule}<br>${calc1('□')} = ${Y}<br>□ = ${X}`);
      return N(`△와 ○ 사이의 대응 관계를 나타낸 표이다. △가 ${X}일 때 ○는?<br>${tbl('△', xs.slice(0, 4), '○', ys)}`, Y, [Y + k, Y - k, Y + 1, X + k, X * k, Y + c + 1], '', `${rule}<br>${calc1(X)} = ${Y}`);
    },
    // 대응 관계를 식으로
    (R, L) => {
      const k = R.int(2, R.lv(L, [6, 7, 9, 9, 6])); const c = L === 5 ? R.int(1, 5) : 0;
      const ops = L === 1 ? ['+', '×'] : L === 2 ? ['+', '×', '−'] : ['+', '×', '−', '÷'];
      const op = L === 5 ? '×' : R.pick(ops);
      let xs = [1, 2, 3, 4].map(i => (op === '÷' ? i * k : op === '−' ? i + k : i + (L >= 3 ? R.int(0, 0) + 1 : 0)));
      const ap = (o, x, m) => (o === '+' ? x + m : o === '−' ? x - m : o === '×' ? x * m : x / m);
      const ys = xs.map(x => ap(op, x, k) + c);
      const show = (o, m, cc) => `○ = △ ${o} ${m}` + (cc ? ` + ${cc}` : '');
      const ans = show(op, k, c);
      const cands = [];
      [['+', k], ['−', k], ['×', k], ['÷', k], ['+', k + 1], ['×', k + 1], ['+', ys[0] - xs[0] + 1], ['×', k - 1], ['−', k + 1]].forEach(([o, m]) => cands.push([o, m, 0]));
      if (c) cands.push(['×', c, k], ['×', k, c + 1], ['+', k, c], ['×', k + 1, c - 1 > 0 ? c - 1 : 0]);
      const d = [];
      cands.forEach(([o, m, cc]) => { if (m < 1) return; const fits = xs.every((x, i) => ap(o, x, m) + cc === ys[i]); const s = show(o, m, cc); if (!fits && s !== ans && !d.includes(s)) d.push(s); });
      return { q: `△와 ○ 사이의 대응 관계를 식으로 바르게 나타낸 것은?<br>${tbl('△', xs, '○', ys)}`, a: ans, d: R.shuffle(d), order: false , e: `${xs[0]} → ${ys[0]}, ${xs[1]} → ${ys[1]}, ${xs[2]} → ${ys[2]}<br>→ ${ans}` };
    },
    // 모양 규칙 (성냥개비, 탁자)
    { min: 2, max: 5, f: (R, L) => {
      const t = R.int(0, 2);
      const info = [
        { fig: sqFig(), f: n => 3 * n + 1, fs: n => `3 × ${n} + 1`, txt: '그림과 같이 성냥개비로 정사각형을 이어 붙여 만들고 있다.', ask: n => `${n}번째 모양을 만드는 데 필요한 성냥개비는 몇 개인가?`, inv: m => `성냥개비 ${m}개로 만든 모양은 몇 번째 모양인가?`, u: '개' },
        { fig: triRowFig(), f: n => 2 * n + 1, fs: n => `2 × ${n} + 1`, txt: '그림과 같이 성냥개비로 삼각형을 이어 붙여 만들고 있다.', ask: n => `${n}번째 모양을 만드는 데 필요한 성냥개비는 몇 개인가?`, inv: m => `성냥개비 ${m}개로 만든 모양은 몇 번째 모양인가?`, u: '개' },
        { fig: '', f: n => 2 * n + 2, fs: n => `2 × ${n} + 2`, txt: '사각형 탁자 한 개에 의자를 4개 놓을 수 있다. 탁자를 한 줄로 길게 이어 붙이면 의자를 놓을 수 있는 자리가 탁자 2개일 때 6개, 3개일 때 8개이다.', ask: n => `탁자 ${n}개를 이어 붙이면 의자는 몇 개 놓을 수 있는가?`, inv: m => `의자 ${m}개를 놓으려면 탁자 몇 개를 이어 붙여야 하는가?`, u: '개' },
      ][t];
      const n = R.int(...R.lv(L, [1, [5, 8], [9, 15], [20, 40], [20, 50]]));
      const pre = info.txt + (info.fig ? '<br>' + info.fig + '<br>' : ' ');
      if (L === 5) { const m = info.f(n); return N(pre + info.inv(m), n, [n + 1, n - 1, Math.round(m / 3), Math.round(m / 2), n + 2], t === 2 ? '개' : '번째', `${info.fs('□')} = ${m}<br>□ = ${n} (${t === 2 ? '개' : '번째'})`); }
      const v = info.f(n); return N(pre + info.ask(n), v, [4 * n, 3 * n, v + 1, v - 1, v + 2, 2 * n], info.u, `규칙: ${info.fs('□')}<br>${info.fs(n)} = ${v} (개)`);
    } },
    // 나이
    { min: 1, max: 3, f: (R, L) => {
      const n = R.int(5, 11), k = R.int(2, 6);
      if (L <= 2) { const m = n + R.int(L, 4 + L * 2); return N(`내가 ${n}살일 때 형은 ${n + k}살이다. 내가 ${m}살이 되면 형은 몇 살인가?`, m + k, [m, m - k, m + k + 1, n + k, m + 2 * k], '살', `형 = 나 + ${k}<br>${m} + ${k} = ${m + k} (살)`); }
      const y = n + k + R.int(5, 20); return N(`내가 ${n}살일 때 형은 ${n + k}살이다. 형이 ${y}살이 되면 나는 몇 살인가?`, y - k, [y + k, y, y - k - 1, y - n, n + k], '살', `나 = 형 − ${k}<br>${y} − ${k} = ${y - k} (살)`);
    } },
    // 시각의 대응
    { min: 2, max: 4, f: (R, L) => {
      const cs = [['방콕', 2, '은', '이'], ['베이징', 1, '은', '이'], ['하노이', 2, '는', '가']]; const [cn, d, eun, ga] = R.pick(cs);
      const s0 = R.int(3, 6); const xs = [s0, s0 + 1, s0 + 2];
      const tb = tbl('서울', xs.map(x => `오후 ${x}시`), cn, xs.map(x => `오후 ${x - d}시`));
      const fmt = v => `오후 ${v}시`;
      if (L <= 3) { const m = R.int(s0 + 3, 11), v = m - d; return { q: `서울의 시각과 ${cn}의 시각 사이의 대응 관계를 나타낸 표이다. 서울이 오후 ${m}시일 때 ${cn}${eun} 몇 시인가?<br>${tb}`, a: fmt(v), d: dn(v, [m + d, m, v - 1, v + 1, m - d - 1], { max: 11 }).map(fmt), order: false , e: `${cn} = 서울 − ${d}시간<br>${m} − ${d} = ${v} → 오후 ${v}시` }; }
      const h = R.int(s0 + 2, 11 - d), v = h + d; return { q: `서울의 시각과 ${cn}의 시각 사이의 대응 관계를 나타낸 표이다. ${cn}${ga} 오후 ${h}시일 때 서울은 몇 시인가?<br>${tb}`, a: fmt(v), d: dn(v, [h - d, h, v + 1, v - 1, h + 2 * d], { max: 11 }).map(fmt), order: false , e: `서울 = ${cn} + ${d}시간<br>${h} + ${d} = ${v} → 오후 ${v}시` };
    } },
    // 대응 관계 활용
    { min: 4, max: 5, f: (R, L) => {
      const [thing, k, unit, part] = R.pick([['세발자전거', 3, '대', '바퀴'], ['거미', 8, '마리', '다리'], ['오징어', 10, '마리', '다리'], ['꽃 한 송이에 꽃잎이 5장인 꽃', 5, '송이', '꽃잎']]);
      const n = R.int(12, 30), m = n * k;
      const pu = part === '꽃잎' ? '장' : part === '바퀴' || part === '다리' ? '개' : '개';
      if (L === 4 || R.chance(0.4)) return N(`${thing}의 수를 △, ${part}의 수를 ○라 할 때, △와 ○ 사이의 대응 관계를 생각하여 ${thing} ${n}${unit}의 ${part}는 모두 몇 ${pu}인지 구하면?`, m, [m + k, m - k, n + k, m + n, (n + 1) * k + 1], pu, `○ = △ × ${k}<br>${n} × ${k} = ${m} (${pu})`);
      return N(`${thing}의 수를 △, ${part}의 수를 ○라 할 때, ○가 ${m}이면 △는 얼마인가?`, n, [n + 1, n - 1, m - k, n * 2, n + k], '', `△ = ○ ÷ ${k}<br>${m} ÷ ${k} = ${n}`);
    } },
    // 자르기·나무 심기
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const n = R.int(5, 20); return N(`긴 끈을 한 줄로 놓고 ${n}번 자르면 끈은 몇 도막이 되는가?`, n + 1, [n, n - 1, n + 2, 2 * n], '도막', `도막 수 = 자른 횟수 + 1<br>${n} + 1 = ${n + 1} (도막)`); }
      if (L === 4) { const n = R.int(5, 15), t = R.int(2, 6); const v = (n - 1) * t; return N(`통나무 한 개를 ${n}도막으로 자르려고 한다. 한 번 자르는 데 ${t}분이 걸린다면, 모두 몇 분이 걸리는가?`, v, [n * t, (n + 1) * t, v - 1, v + t, n + t], '분', `자르는 횟수 = ${n} − 1 = ${n - 1}<br>${n - 1} × ${t} = ${v} (분)`); }
      const g = R.pick([5, 10, 20]), k = R.int(6, 20), len = g * k; const both = R.chance(0.5); const v = (k + 1) * (both ? 2 : 1);
      return N(`길이가 ${len} m인 길의 ${both ? '양쪽' : '한쪽'}에 처음부터 끝까지 ${g} m 간격으로 나무를 심으려고 한다. 나무는 모두 몇 그루 필요한가?`, v, both ? [2 * k, k + 1, 2 * k + 1, v + 2] : [k, k - 1, 2 * (k + 1), k + 2], '그루', `한쪽: ${len} ÷ ${g} + 1 = ${k + 1}${both ? `<br>양쪽: ${k + 1} × 2 = ${v}` : ''} (그루)`);
    } },
    // 몇 배·몇 큰가
    { min: 1, max: 3, f: (R, L) => {
      const k = R.int(2, R.lv(L, [5, 9, 12])); const st = L === 3 ? R.int(2, 5) : 1; const xs = [0, 1, 2, 3].map(i => st + i);
      if (R.chance(0.5)) return N(`표를 보고 ○는 △의 몇 배인지 구하면?<br>${tbl('△', xs, '○', xs.map(x => x * k))}`, k, [k + 1, k - 1, k + 2, xs[0] * k + 1, xs[1] * k], '배', `${xs[0] * k} ÷ ${xs[0]} = ${k}<br>→ ${k}배`);
      return N(`표를 보고 ○는 △보다 얼마만큼 더 큰지 구하면?<br>${tbl('△', xs, '○', xs.map(x => x + k))}`, k, [k + 1, k - 1, k + 2, xs[0] + k, k * 2], '', `${xs[0] + k} − ${xs[0]} = ${k}`);
    } },
  ];

  /* ===== 4. 약분과 통분 ===== */
  const U4 = [
    // 크기가 같은 분수
    { min: 1, max: 3, f: (R, L) => {
      const [n, d] = propFrac(R, R.lv(L, [[2, 3, 4, 5], [3, 4, 5, 6, 7], [5, 6, 7, 8, 9]])); const k = R.int(2, R.lv(L, [3, 4, 5]));
      const ds = [[n + k, d + k], [n * k, d + k], [n + k, d * k], [n * k, d * k - 1], [n * k + 1, d * k], [n * (k + 1), d * k], [n, d * k]]
        .filter(([a, b]) => a > 0 && b > 0 && a * d !== b * n).map(([a, b]) => fu(a, b));
      return { q: `${frac(n, d)}${jo(n, '과', '와')} 크기가 같은 분수는?`, a: fu(n * k, d * k), d: ds, order: false , e: `${fr(`${n}×${k}`, `${d}×${k}`)} = ${fu(n * k, d * k)}` };
    } },
    // 기약분수로
    (R, L) => {
      const [p, q] = propFrac(R, R.lv(L, [[3, 4, 5, 7], [3, 4, 5, 6, 7, 8, 9], [5, 6, 7, 8, 9, 11], [7, 8, 9, 11, 12, 13], [9, 11, 12, 13, 14, 15]]));
      const g = R.pick(R.lv(L, [[2, 3], [2, 3, 4, 5], [4, 6, 8], [6, 8, 9, 12], [12, 14, 15, 16, 18]]));
      const h = divisors(g).filter(v => v > 1 && v < g);
      const ds = [];
      if (h.length) ds.push(fu(p * g / h[h.length - 1], q * g / h[h.length - 1]));
      [[p + 1, q], [p, q + 1], [p, q - 1], [p + 1, q + 1], [q, p], [p * 2 + 1, q * 2]].forEach(([a, b]) => { if (a > 0 && b > 1 && a * q !== b * p) ds.push(frac(a, b)); });
      return { q: `${fu(p * g, q * g)}${jo(p * g, '을', '를')} 기약분수로 나타내면?`, a: frac(p, q), d: ds, order: false , e: `최대공약수 ${g}<br>${fr(`${p * g}÷${g}`, `${q * g}÷${g}`)} = ${frac(p, q)}` };
    },
    // 통분
    { min: 2, max: 5, f: (R, L) => {
      let a, b, c, d, l;
      do { [a, b] = propFrac(R, R.lv(L, [1, [2, 3, 4, 5, 6], [4, 6, 8, 9, 10, 12], [6, 8, 9, 10, 12, 14, 15], [8, 10, 12, 14, 15, 16, 18]])); [c, d] = propFrac(R, R.lv(L, [1, [2, 3, 4, 5, 6], [4, 6, 8, 9, 10, 12], [6, 8, 9, 10, 12, 14, 15], [8, 10, 12, 14, 15, 16, 18]])); l = CM.lcm(b, d); } while (b === d || (L >= 3 && l === b * d));
      const pr = (x, y, D) => `(${fu(x, D)}, ${fu(y, D)})`;
      const x = a * l / b, y = c * l / d;
      const ds = [pr(a * d, c * b, b * d), pr(a, c, l), pr(y, x, l), pr(x + 1, y, l), pr(x, y + 1, l), pr(a * (l / d), c * (l / b), l), pr(x, y, l * 2)];
      return { q: `${frac(a, b)}${jo(a, '과', '와')} ${frac(c, d)}${jo(c, '을', '를')} 가장 작은 공통분모로 통분하면?`, a: pr(x, y, l), d: ds, order: false , e: `${b}, ${d}의 최소공배수 ${l}<br>${fr(`${a}×${l / b}`, `${b}×${l / b}`)}, ${fr(`${c}×${l / d}`, `${d}×${l / d}`)} → ${pr(x, y, l)}` };
    } },
    // 가장 큰(작은) 분수
    (R, L) => {
      const big = L <= 2 || R.chance(0.6);
      const S = new Map(); let tries = 0;
      const sameD = L === 1 ? R.int(7, 12) : 0, sameN = L === 2 ? R.int(2, 5) : 0;
      while (S.size < 5 && tries++ < 200) {
        let n, d;
        if (sameD) { d = sameD; n = R.int(1, d - 1); }
        else if (sameN) { n = sameN; d = R.int(n + 1, n + 10); }
        else { d = R.pick(R.lv(L, [1, 1, [3, 4, 5, 6, 8, 10, 12], [5, 6, 7, 8, 9, 10, 12, 15], [7, 8, 9, 12, 15, 16, 18, 20]])); n = R.int(1, d - 1); }
        const key = reduce(n, d).join('/'); if (![...S.values()].some(v => v[0] * d === v[1] * n) && !S.has(key)) S.set(key, [n, d]);
      }
      const arr = [...S.values()].sort((p, q) => fv(p) - fv(q)); const ans = big ? arr[4] : arr[0];
      const show = ([n, d]) => (sameD || sameN ? frac(n, d, { reduce: false }) : frac(n, d));
      const Lc = arr.reduce((m, v) => CM.lcm(m, v[1]), 1);
      const ex = sameD ? '분모가 같으면 분자를 비교' : sameN ? '분자가 같으면 분모가 작을수록 큼' : `분모 ${Lc}로 통분: 분자 ${arr.map(v => v[0] * Lc / v[1]).join(' &lt; ')}`;
      return { q: `다음 중 가장 ${big ? '큰' : '작은'} 분수는?`, a: show(ans), d: arr.filter(v => v !== ans).map(show), order: false , e: `${ex}<br>→ ${show(ans)}` };
    },
    // 분수와 소수의 크기 비교
    { min: 3, max: 5, f: (R, L) => {
      const big = R.chance(0.6); const items = []; const vals = new Set(); let tries = 0;
      while (items.length < 5 && tries++ < 300) {
        let v, s;
        if (items.length % 2 === 0) { const d = R.pick([2, 4, 5, 8, 10, 20, 25]); const n = R.int(1, d - 1); const w = L === 5 ? R.int(0, 1) : 0; v = w + n / d; s = w ? mixed(w * d + n, d) : frac(n, d); }
        else { const w = L === 5 ? R.int(0, 1) : 0; const k = R.int(1, 99); v = w + k / 100; s = num(v); }
        const key = CM.round(v, 6); if (!vals.has(key) && s !== '1' && s !== '0') { vals.add(key); items.push([v, s]); }
      }
      items.sort((p, q) => p[0] - q[0]); const ans = big ? items[4] : items[0];
      return { q: `다음 중 가장 ${big ? '큰' : '작은'} 수는?`, a: ans[1], d: items.filter(v => v !== ans).map(v => v[1]), order: false , e: `소수로: ${items.map(v => num(CM.round(v[0], 3))).join(' &lt; ')}<br>→ ${ans[1]}` };
    } },
    // 기약분수의 개수
    { min: 4, max: 5, f: (R, L) => {
      const d = R.pick(R.lv(L, [1, 1, 1, [8, 9, 10, 12, 14, 15, 16, 18], [20, 21, 24, 25, 26, 27, 28, 30]]));
      const ok = []; for (let i = 1; i < d; i++) if (gcd(i, d) === 1) ok.push(i); const c = ok.length;
      return N(`분모가 ${d}인 진분수 중에서 기약분수는 모두 몇 개인가?`, c, [d - 1, c + 1, c - 1, Math.floor(d / 2), c + 2, divisors(d).length], '개', `분자와 ${d}의 공약수가 1뿐인 분자<br>${ok.join(', ')} → ${c}개`);
    } },
    // 분모와 분자를 나눌 수 없는 수
    { min: 1, max: 3, f: (R, L) => {
      const g = R.pick(L === 1 ? [12, 18, 20] : [12, 18, 20, 24, 30]); const [p, q] = copPair(R, 1, 5); const n = g * Math.min(p, q), d = g * Math.max(p, q);
      const com = divisors(g).filter(v => v > 1);
      const non = [5, 7, 8, 9, 10, 11, 14, 15, 16].filter(v => !(n % v === 0 && d % v === 0));
      const ans = R.pick(non);
      return { q: `분수 ${fu(n, d)}의 분모와 분자를 공통으로 나눌 수 <u>없는</u> 수는?`, a: String(ans), d: R.sample(com, 4).map(String), e: `${n}, ${d}의 공약수: ${divisors(g).join(', ')}<br>→ ${ans} (공약수 아님)` };
    } },
    // 크기가 같은 분수에서 □
    { min: 2, max: 4, f: (R, L) => {
      const [n, d] = propFrac(R, [3, 4, 5, 6, 7, 8, 9]); const k = R.int(2, L === 2 ? 4 : 7);
      if (L === 2 || (L === 3 && R.chance(0.5))) { const v = n * k; return N(`□ 안에 알맞은 수는?<br>${frac(n, d)} = ${fr('□', d * k)}`, v, [n + k, n * k + 1, d * k - n, d * k, v - 1], '', `${d} × ${k} = ${d * k}<br>□ = ${n} × ${k} = ${v}`); }
      if (L === 3) { const v = d * k; return N(`□ 안에 알맞은 수는?<br>${frac(n, d)} = ${fr(n * k, '□')}`, v, [d + k, n * k + d, v + 1, v - 1, d * (k + 1)], '', `${n} × ${k} = ${n * k}<br>□ = ${d} × ${k} = ${v}`); }
      const h = R.int(2, 4), g = h * R.int(2, 4); const v = d * h;
      return N(`□ 안에 알맞은 수는?<br>${fu(n * g, d * g)} = ${fr(n * h, '□')}`, v, [d * g, d * g / h, v + 1, d + h, n * h + d], '', `${fu(n * g, d * g)} = ${frac(n, d)} = ${fr(`${n}×${h}`, `${d}×${h}`)}<br>□ = ${v}`);
    } },
    // 합 조건으로 분수 찾기
    { min: 4, max: 5, f: (R, L) => {
      const [a, b] = propFrac(R, [3, 4, 5, 7, 8]); const k = R.int(2, L === 4 ? 6 : 12); const S = (a + b) * k; const x = a * k;
      const ds = []; for (const t of [1, -1, 2, -2, 3, -3, 4]) { const y = x + t; if (y > 0 && y < S - y && y * b !== (S - y) * a) ds.push(fu(y, S - y)); }
      ds.push(fu(a + k, b + k));
      return { q: `분모와 분자의 합이 ${S}이고, 기약분수로 나타내면 ${frac(a, b)} 인 분수는?`, a: fu(x, S - x), d: ds, order: false , e: `${S} ÷ (${a} + ${b}) = ${k}<br>${fr(`${a}×${k}`, `${b}×${k}`)} = ${fu(x, S - x)}` };
    } },
  ];

  /* ===== 5. 분수의 덧셈과 뺄셈 ===== */
  const addF = (p, q) => reduce(p[0] * q[1] + q[0] * p[1], p[1] * q[1]);
  const subF = (p, q) => reduce(p[0] * q[1] - q[0] * p[1], p[1] * q[1]);
  const dens = L => R => {
    if (L === 1) { const b = R.pick([2, 3, 4, 5]); const d = b * R.pick([2, 3]); return R.shuffle([b, d]); }
    if (L === 2) { const [b, d] = copPair(R, 2, 7); return [b, d]; }
    let b, d; const pool = L === 3 ? [4, 6, 8, 9, 10, 12] : L === 4 ? [6, 8, 9, 10, 12, 14, 15] : [8, 9, 10, 12, 14, 15, 16, 18, 20];
    do { b = R.pick(pool); d = R.pick(pool); } while (b === d || gcd(b, d) === 1 || CM.lcm(b, d) === Math.max(b, d));
    return [b, d];
  };
  const pf = (R, d) => { let n; do { n = R.int(1, d - 1); } while (gcd(n, d) !== 1); return [n, d]; };
  const mixS = ([n, d]) => mixed(n, d);
  const U5 = [
    // 진분수의 덧셈
    (R, L) => {
      const [b, d] = dens(L)(R); let p, q, tries = 0;
      do { p = pf(R, b); q = pf(R, d); tries++; } while (tries < 50 && ((L <= 2 && fv(p) + fv(q) >= 1) || (L >= 4 && fv(p) + fv(q) <= 1)));
      const s = addF(p, q), l = CM.lcm(b, d), sn = s[0] * l / s[1];
      return FA(calc(`${frac(...p)} + ${frac(...q)}`), s, [[p[0] + q[0], b + d], [p[0] + q[0], l], [sn + 1, l], [sn - 1, l], [p[0] * q[0], b * d], [sn, l * 2]], '', `${fe([p, q], ['+'], s)}`);
    },
    // 진분수의 뺄셈
    (R, L) => {
      const [b, d] = dens(L)(R); let p, q;
      do { p = pf(R, b); q = pf(R, d); } while (fv(p) === fv(q));
      if (fv(p) < fv(q)) [p, q] = [q, p];
      const s = subF(p, q), l = CM.lcm(p[1], q[1]), sn = s[0] * l / s[1];
      return FA(calc(`${frac(...p)} − ${frac(...q)}`), s, [[Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1])], [Math.abs(p[0] - q[0]), l], [sn + 1, l], [sn - 1, l], ...[addF(p, q)], [sn, l * 2]], '', `${fe([p, q], ['−'], s)}`);
    },
    // 대분수의 덧셈
    { min: 2, max: 5, f: (R, L) => {
      const [b, d] = dens(L)(R); let p, q, tries = 0;
      do { p = pf(R, b); q = pf(R, d); tries++; } while (tries < 50 && ((L <= 3 && fv(p) + fv(q) >= 1) || (L >= 4 && fv(p) + fv(q) <= 1)));
      const w1 = R.int(1, L * 2), w2 = R.int(1, L * 2); const P = [w1 * b + p[0], b], Q = [w2 * d + q[0], d];
      const s = addF(P, Q), l = CM.lcm(b, d), sn = s[0] * l / s[1];
      return FA(calc(`${mixed(...P)} + ${mixed(...Q)}`), s, [[(w1 + w2) * (b + d) + p[0] + q[0], b + d], [sn - l, l], [sn + l, l], [sn + 1, l], [sn - 1, l]], '', `${fe([P, Q], ['+'], s)}`);
    } },
    // 대분수의 뺄셈
    { min: 3, max: 5, f: (R, L) => {
      const [b, d] = dens(L)(R); let p, q, tries = 0;
      do { p = pf(R, b); q = pf(R, d); tries++; } while (tries < 80 && (fv(p) === fv(q) || (L === 3 && fv(p) < fv(q)) || (L >= 4 && fv(p) > fv(q))));
      const w2 = R.int(1, 4), w1 = w2 + R.int(1, 4); const P = [w1 * b + p[0], b], Q = [w2 * d + q[0], d];
      const s = subF(P, Q), l = CM.lcm(b, d), sn = s[0] * l / s[1];
      const wrong = (() => { const f = subF(fv(p) > fv(q) ? p : q, fv(p) > fv(q) ? q : p); return [(w1 - w2) * f[1] + f[0], f[1]]; })();
      return FA(calc(`${mixed(...P)} − ${mixed(...Q)}`), s, [wrong, [sn + l, l], [sn - l, l], [sn + 1, l], [sn - 1, l]], '', `${fe([P, Q], ['−'], s)}`);
    } },
    // 세 분수의 계산
    { min: 4, max: 5, f: (R, L) => {
      const pool = L === 4 ? [2, 3, 4, 6, 8, 12] : [3, 4, 5, 6, 9, 10, 12, 15];
      let p, q, r, s; do { p = pf(R, R.pick(pool)); q = pf(R, R.pick(pool)); r = pf(R, R.pick(pool)); s = subF(addF(p, q), r); } while (s[0] <= 0 || p[1] === q[1] || q[1] === r[1]);
      const l = CM.lcm(CM.lcm(p[1], q[1]), r[1]), sn = s[0] * l / s[1];
      return FA(calc(`${frac(...p)} + ${frac(...q)} − ${frac(...r)}`), s, [addF(addF(p, q), r), [p[0] + q[0] - r[0], p[1] + q[1] - r[1]], [sn + 1, l], [sn - 1, l], subF(p, subF(q, r))], '', `${fe([p, q, r], ['+', '−'], s)}`);
    } },
    // 문장제
    (R, L) => {
      const ctx = R.pick([
        { t: 'sub', s: (A, B) => `길이가 ${A} m인 리본 중에서 ${B} m를 사용했다. 남은 리본은 몇 m인가?`, u: ' m' },
        { t: 'add', s: (A, B) => `우유를 어제는 ${A} L, 오늘은 ${B} L 마셨다. 이틀 동안 마신 우유는 모두 몇 L인가?`, u: ' L' },
        { t: 'sub', s: (A, B) => `밀가루 ${A} kg 중에서 ${B} kg을 빵을 만드는 데 사용했다. 남은 밀가루는 몇 kg인가?`, u: ' kg' },
        { t: 'add', s: (A, B) => `집에서 문구점까지는 ${A} km이고, 문구점에서 학교까지는 ${B} km이다. 집에서 문구점을 지나 학교까지 가는 거리는 몇 km인가?`, u: ' km' },
      ]);
      const [b, d] = dens(Math.min(L, 4))(R); let p = pf(R, b), q = pf(R, d);
      if (fv(p) === fv(q)) q = pf(R, d);
      if (L >= 3) { const w1 = R.int(2, 5), w2 = R.int(1, w1 - 1); p = [w1 * b + p[0], b]; q = [w2 * d + q[0], d]; }
      if (ctx.t === 'sub' && fv(p) < fv(q)) [p, q] = [q, p];
      if (fv(p) === fv(q)) return U5[0](R, L);
      if (L === 5) {
        const r = pf(R, R.pick([2, 3, 4, 6])); const s = addF(subF(p, q), r); const l = CM.lcm(CM.lcm(p[1], q[1]), r[1]), sn = s[0] * l / s[1];
        return FA(`물통에 물이 ${mixed(...p)} L 들어 있었다. 그중 ${mixed(...q)} L를 사용하고, ${frac(...r)} L를 다시 부었다. 지금 물통에 들어 있는 물은 몇 L인가?`, s, [subF(subF(p, q), r), addF(addF(p, q), r), [sn + 1, l], [sn - 1, l], subF(p, q)], ' L', `${fe([p, q, r], ['−', '+'], s, ' (L)')}`);
      }
      const s = ctx.t === 'add' ? addF(p, q) : subF(p, q); const l = CM.lcm(p[1], q[1]), sn = s[0] * l / s[1];
      return FA(ctx.s(mixed(...p), mixed(...q)), s, [ctx.t === 'add' ? subF(p, q) : addF(p, q), [Math.abs(p[0] - q[0]) || 1, p[1] + q[1]], [sn + 1, l], [sn - 1, l], [sn, l * 2]], ctx.u, `${fe([p, q], [ctx.t === 'add' ? '+' : '−'], s, ` (${ctx.u.trim()})`)}`);
    },
    // □ 구하기 / 잘못 계산
    { min: 3, max: 5, f: (R, L) => {
      const [b, d] = dens(L)(R); const p = pf(R, b), q = pf(R, d); const l = CM.lcm(b, d);
      if (L === 3) { const s = addF(p, q), sn = s[0] * l / s[1]; return FA(`□ 안에 알맞은 수는?<br>□ − ${frac(...p)} = ${frac(...q)}`, s, [subF(q, p)[0] > 0 ? subF(q, p) : subF(p, q), [p[0] + q[0], b + d], [sn + 1, l], [sn - 1, l]], '', `□ = ${frac(...q)} + ${frac(...p)}<br>${fe([q, p], ['+'], s)}`); }
      if (L === 4) { const w = R.int(2, 5); const C = [w * d + q[0], d]; const s = subF(C, p), sn = s[0] * l / s[1]; return FA(`□ 안에 알맞은 수는?<br>${frac(...p)} + □ = ${mixed(...C)}`, s, [addF(C, p), [sn + l, l], [sn - l, l], [sn + 1, l], [sn - 1, l]], '', `□ = ${mixed(...C)} − ${frac(...p)}<br>${fe([C, p], ['−'], s)}`); }
      const w = R.int(1, 3); const C = [w * d + q[0], d]; const x = addF(C, p), s = addF(x, p), sn = s[0] * l / s[1];
      return FA(`어떤 수에 ${frac(...p)}${jo(p[0], '을', '를')} 더해야 할 것을 잘못하여 뺐더니 ${mixed(...C)}${jo(reduce(...C)[0] % reduce(...C)[1], '이', '가')} 되었다. 바르게 계산한 값은?`, s, [x, C, addF(C, p), [sn + 1, l], [sn - 1, l], subF(s, [1, 1])], '', `어떤 수 = ${mixed(...C)} + ${frac(...p)} = ${mixed(...x)}<br>${mixed(...x)} + ${frac(...p)} = ${mixed(...s)}`);
    } },
    // 기초: 분모가 같은 분수, 1에서 빼기
    { min: 1, max: 2, f: (R, L) => {
      const t = R.int(0, 2), d = R.int(5, 12);
      if (t === 2) { const p = pf(R, d); const s = subF([1, 1], p); return FA(calc(`1 − ${frac(...p)}`), s, [[p[0], d], [d - p[0] + 1, d], [d - p[0] - 1, d], [1, d], [d - p[0], d + 1]], '', `1 = ${fu(d, d)}<br>${fu(d, d)} − ${fu(p[0], d)} = ${mixed(...s)}`); }
      let a = R.int(1, d - 2), b = R.int(1, d - 1 - a);
      if (t === 0) { const s = [a + b, d]; return FA(calc(`${fu(a, d)} + ${fu(b, d)}`), s, [[a + b, d * 2], [a + b + 1, d], [a + b - 1, d], [a * b, d], [Math.abs(a - b) || 2, d]], '', `${fr(`${a} + ${b}`, d)} = ${mixed(a + b, d)}`); }
      if (a < b) [a, b] = [b, a]; if (a === b) a = b + 1;
      const s = [a - b, d]; return FA(calc(`${fu(a, d)} − ${fu(b, d)}`), s, [[a - b, 0], [a + b, d], [a - b + 1, d], [a - b + 1 < d ? a - b + 2 : 1, d], [a - b, d * 2]], '', `${fr(`${a} − ${b}`, d)} = ${mixed(a - b, d)}`);
    } },
  ];

  /* ===== 6. 다각형의 둘레와 넓이 ===== */
  const NAME = { 3: '정삼각형', 4: '정사각형', 5: '정오각형', 6: '정육각형', 8: '정팔각형' };
  const U6 = [
    // 정다각형의 둘레
    { min: 1, max: 3, f: (R, L) => {
      const n = R.pick(L === 1 ? [3, 4, 5, 6] : [5, 6, 8]), a = R.int(2, L === 1 ? 9 : 15);
      if (L === 3) { const P = n * a; return N(`둘레가 ${P} cm인 ${NAME[n]}의 한 변의 길이는?`, a, [P / 4 === a ? a + 1 : P / 4, P - n, a + 1, a - 1, P / (n - 1)], ' cm', `${P} ÷ ${n} = ${a} (cm)`); }
      const P = n * a; return N(`다음 ${NAME[n]}의 둘레는?<br>${regFig(n, a)}`, P, [a * (n - 1), a * (n + 1), a + n, a * 4, P + 1], ' cm', `${a} × ${n} = ${P} (cm)`);
    } },
    // 직사각형의 둘레
    { min: 1, max: 4, f: (R, L) => {
      let w = R.int(3, R.lv(L, [9, 15, 25, 30])), h = R.int(2, R.lv(L, [8, 12, 20, 25])); if (w === h) w++;
      if (L === 4) { const P = 2 * (w + h); return N(`둘레가 ${P} cm이고 가로가 ${w} cm인 직사각형의 세로는?`, h, [P - w, P / 2 + w, P / 2, h + 1, P - 2 * w], ' cm', `가로 + 세로 = ${P} ÷ 2 = ${P / 2}<br>${P / 2} − ${w} = ${h} (cm)`); }
      if (L === 3 && R.chance(0.5)) { const a = w; return N(`한 변이 ${a} cm인 정사각형의 둘레는?`, 4 * a, [a * a, 2 * a, 3 * a, 4 * a + 4], ' cm', `${a} × 4 = ${4 * a} (cm)`); }
      const P = 2 * (w + h); return N(`다음 직사각형의 둘레는?<br>${rectFig(w, h)}`, P, [w + h, w * h, 2 * w + h, P + 2, P - 2], ' cm', `(${w} + ${h}) × 2 = ${P} (cm)`);
    } },
    // 직사각형·정사각형의 넓이
    (R, L) => {
      let w = R.int(3, R.lv(L, [9, 12, 20, 20, 20])), h = R.int(2, R.lv(L, [7, 12, 15, 15, 15])); if (w === h) w++;
      if (L === 2 && R.chance(0.5)) return N(`한 변이 ${w} cm인 정사각형의 넓이는?`, w * w, [4 * w, 2 * w, w * w + w, w * w - w], ' ' + cm2, `${w} × ${w} = ${w * w} (${cm2})`);
      if (L === 4) { const A = w * h; return N(`넓이가 ${A} ${cm2}이고 가로가 ${w} cm인 직사각형의 세로는?`, h, [A - w, h + 1, h - 1, w, A / 2 - w], ' cm', `${A} ÷ ${w} = ${h} (cm)`); }
      if (L === 5) { const P = 2 * (w + h), A = w * h; return N(`둘레가 ${P} cm이고 가로가 ${w} cm인 직사각형의 넓이는?`, A, [w * (P - w), w * (P / 2), P * w / 2 - w, A + w, A - h], ' ' + cm2, `세로 = ${P} ÷ 2 − ${w} = ${h}<br>${w} × ${h} = ${A} (${cm2})`); }
      return N(`다음 직사각형의 넓이는?<br>${rectFig(w, h)}`, w * h, [2 * (w + h), w + h, w * h + w, w * h - h], ' ' + cm2, `${w} × ${h} = ${w * h} (${cm2})`);
    },
    // 평행사변형의 넓이
    (R, L) => {
      const b = R.int(4, R.lv(L, [9, 12, 16, 16, 16])), h = R.int(3, R.lv(L, [7, 9, 12, 12, 12]));
      if (L === 4) { const A = b * h; return N(`넓이가 ${A} ${cm2}이고 밑변의 길이가 ${b} cm인 평행사변형의 높이는?`, h, [A - b, h + 1, h - 1, A / 2 / b, b], ' cm', `${A} ÷ ${b} = ${h} (cm)`); }
      if (L === 5) { const A = b * h; const b2 = R.pick(divisors(A).filter(v => v !== b && v >= 3 && v <= 30 && A / v >= 3)); if (!b2) return U6[3](R, 4); const h2 = A / b2;
        return N(`다음 평행사변형과 넓이가 같고 밑변의 길이가 ${b2} cm인 평행사변형의 높이는?<br>${paraFig(b, h)}`, h2, [A - b2, h2 + 1, h2 - 1, A / 2 / b2, b2 * h / b, h], ' cm', `넓이: ${b} × ${h} = ${A}<br>${A} ÷ ${b2} = ${h2} (cm)`); }
      const side = L >= 2 ? h + R.int(1, 3) : 0;
      return N(`다음 평행사변형의 넓이는?<br>${paraFig(b, h, side)}`, b * h, [b * h / 2, side ? b * side : b * h + b, 2 * (b + h), b + h, b * h + h], ' ' + cm2, `밑변 × 높이<br>${b} × ${h} = ${b * h} (${cm2})`);
    },
    // 삼각형의 넓이
    (R, L) => {
      let b = R.int(4, R.lv(L, [10, 14, 20, 20, 20])), h = R.int(3, R.lv(L, [8, 10, 14, 14, 14])); if (b < h) [b, h] = [h, b]; if ((b * h) % 2) b++;
      if (L === 4) { const A = b * h / 2; return N(`넓이가 ${A} ${cm2}이고 밑변의 길이가 ${b} cm인 삼각형의 높이는?`, h, [A / b, A - b, h + 1, h / 2, h * 2], ' cm', `${b} × □ ÷ 2 = ${A}<br>□ = ${A} × 2 ÷ ${b} = ${h} (cm)`); }
      if (L === 5) {
        const k = R.int(1, 3);
        if (R.chance(0.5)) { const A = 6 * k * k; return N(`다음 직각삼각형의 넓이는?<br>${rightTriFig(4 * k, 3 * k, 5 * k)}`, A, [12 * k * k, 10 * k * k, 7.5 * k * k, 20 * k * k / 2 + 1, 15 * k * k], ' ' + cm2, `${4 * k} × ${3 * k} ÷ 2 = ${A} (${cm2})`); }
        const m = R.int(1, 2), hh = 12 * m;
        return N(`다음 직각삼각형에서 가장 긴 변을 밑변으로 할 때의 높이는?<br>${rightTriFig(20 * m, 15 * m, 25 * m)}`, hh, [15 * m, 20 * m, 25 * m / 2, hh + 1, hh - 2, 10 * m], ' cm', `넓이: ${20 * m} × ${15 * m} ÷ 2 = ${150 * m * m}<br>${25 * m} × □ ÷ 2 = ${150 * m * m}<br>□ = ${hh} (cm)`);
      }
      const sides = L >= 2 ? [h + R.int(1, 3), h + R.int(2, 5)] : null;
      return N(`다음 삼각형의 넓이는?<br>${triFig(b, h, sides)}`, b * h / 2, [b * h, b + h, sides ? b * sides[0] / 2 : b * h / 2 + b, b * h / 2 + h, b * h / 2 - 2], ' ' + cm2, `${b} × ${h} ÷ 2 = ${b * h / 2} (${cm2})`);
    },
    // 사다리꼴의 넓이
    { min: 2, max: 5, f: (R, L) => {
      let a = R.int(3, R.lv(L, [1, 8, 12, 14, 14])), b = a + R.int(2, 8), h = R.int(3, R.lv(L, [1, 8, 12, 12, 12])); if (((a + b) * h) % 2) h++;
      const A = (a + b) * h / 2;
      if (L === 4) return N(`넓이가 ${A} ${cm2}이고 윗변이 ${a} cm, 아랫변이 ${b} cm인 사다리꼴의 높이는?`, h, [A / (a + b), A - a - b, h + 1, h - 1, h * 2], ' cm', `(${a} + ${b}) × □ ÷ 2 = ${A}<br>□ = ${A} × 2 ÷ ${a + b} = ${h} (cm)`);
      if (L === 5) return N(`넓이가 ${A} ${cm2}이고 아랫변이 ${b} cm, 높이가 ${h} cm인 사다리꼴의 윗변은?`, a, [A * 2 / h, A / h - b, a + 1, a - 1, b - a], ' cm', `(□ + ${b}) × ${h} ÷ 2 = ${A}<br>□ + ${b} = ${A * 2 / h}, □ = ${a} (cm)`);
      return N(`다음 사다리꼴의 넓이는?<br>${trapFig(a, b, h)}`, A, [(a + b) * h, a * b / 2 * 1, b * h, A + h, A - a], ' ' + cm2, `(${a} + ${b}) × ${h} ÷ 2 = ${A} (${cm2})`);
    } },
    // 마름모의 넓이
    { min: 2, max: 5, f: (R, L) => {
      let d1 = R.int(4, R.lv(L, [1, 10, 16, 16, 16])), d2 = R.int(4, R.lv(L, [1, 10, 14, 14, 14])); if ((d1 * d2) % 2) d1++;
      if (d1 === d2) d1 += 2;
      if (d1 > 2 * d2) d2 = Math.ceil(d1 / 2) + 1; if (d2 > 2 * d1) d1 += 2 * Math.ceil((d2 / 2 - d1) / 2) + 2; if ((d1 * d2) % 2) d2++;
      const A = d1 * d2 / 2;
      if (L === 4) return N(`넓이가 ${A} ${cm2}이고 한 대각선의 길이가 ${d1} cm인 마름모의 다른 대각선의 길이는?`, d2, [A / d1, A - d1, d2 + 1, d2 - 1, d2 * 2], ' cm', `${d1} × □ ÷ 2 = ${A}<br>□ = ${A} × 2 ÷ ${d1} = ${d2} (cm)`);
      if (L === 5) { const w = d1, hh = d2; return N(`직사각형의 각 변의 가운데 점을 이어 마름모를 그렸다. 색칠한 마름모의 넓이는?<br>${rhombInRect(w, hh)}`, A, [w * hh, A / 2, 2 * (w + hh), A + w, A - hh], ' ' + cm2, `마름모 = 직사각형의 절반<br>${w} × ${hh} ÷ 2 = ${A} (${cm2})`); }
      return N(`다음 마름모의 넓이는?<br>${rhombFig(d1, d2)}`, A, [d1 * d2, d1 + d2, 2 * (d1 + d2), A + d1, A - 2], ' ' + cm2, `${d1} × ${d2} ÷ 2 = ${A} (${cm2})`);
    } },
    // 넓이의 단위
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const a = R.int(2, 9); const v = a * 10000; return { q: `□ 안에 알맞은 수는?<br>${a} ${m2} = □ ${cm2}`, a: comma(v), d: [a * 100, a * 1000, a * 100000, a * 1000000].map(comma) , e: `1 ${m2} = 10,000 ${cm2}<br>${a} × 10,000 = ${comma(v)}` }; }
      if (L === 4) {
        if (R.chance(0.5)) { const a = R.int(2, 9); const v = a * 1000000; return { q: `□ 안에 알맞은 수는?<br>${a} ${km2} = □ ${m2}`, a: comma(v), d: [a * 1000, a * 10000, a * 100000, a * 10000000].map(comma) , e: `1 ${km2} = 1,000,000 ${m2}<br>${a} × 1,000,000 = ${comma(v)}` }; }
        const a = R.int(2, 9); return { q: `□ 안에 알맞은 수는?<br>${comma(a * 10000)} ${cm2} = □ ${m2}`, a: String(a), d: [a * 10, a * 100, a * 1000, a / 10].map(comma) , e: `10,000 ${cm2} = 1 ${m2}<br>${comma(a * 10000)} ÷ 10,000 = ${a}` };
      }
      const a = R.int(2, 6), b = R.int(20, 90); const v = a * 100 * b;
      return N(`가로가 ${a} m, 세로가 ${b} cm인 직사각형의 넓이는 몇 ${cm2}인가?`, v, [a * b, a * 10 * b, a * 1000 * b, a * 10000 * b, 2 * (a * 100 + b)], ' ' + cm2, `${a} m = ${a * 100} cm<br>${a * 100} × ${b} = ${comma(v)} (${cm2})`);
    } },
    // 여러 도형이 합쳐진 넓이·둘레
    { min: 4, max: 5, f: (R, L) => {
      const W = R.int(9, 16), H = R.int(8, 14), w = R.int(3, W - 4), h = R.int(3, H - 4);
      const fig = lFig(W, H, w, h);
      if (L === 5 && R.chance(0.5)) { const P = 2 * (W + H); return N(`다음 도형의 둘레는?<br>${fig}`, P, [P - w - h, P - 2 * w, W * H - w * h, P + 2 * h, W + H + (W - w) + (H - h)], ' cm', `둘레 = 큰 직사각형의 둘레<br>(${W} + ${H}) × 2 = ${P} (cm)`); }
      const A = W * H - w * h;
      return N(`다음 도형의 넓이는?<br>${fig}`, A, [W * H, W * H - (W - w) * (H - h), A + w, A - h, (W - w) * H + w * (H - h) + w], ' ' + cm2, `잘린 부분: ${w} × ${h} = ${w * h}<br>${W} × ${H} − ${w * h} = ${A} (${cm2})`);
    } },
  ];

  CM.register('g05', { name: '초5', label: '예비초5 (5-1 예습)', units: [
    { name: '자연수의 혼합 계산', gens: withTips(U1, ["괄호 안 → 앞에서부터 차례로 계산", "×, ÷만 있으면 앞에서부터 차례로 (괄호 먼저)", "×, ÷를 +, −보다 먼저 계산", "( ) → ×, ÷ → +, − 순서로 계산", "계산 순서: ( ) → ×, ÷ → +, − (같으면 앞에서부터)", "문장을 하나의 식으로 세운 뒤 계산 순서대로", "괄호의 위치에 따라 계산 결과가 달라짐", "거꾸로 풀기: + ↔ −, × ↔ ÷"]) },
    { name: '약수와 배수', gens: withTips(U2, ["(약수) = 그 수를 나누어떨어지게 하는 수", "약수는 짝으로 찾기: 1 × n, 2 × □, …", "(배수) = 어떤 수를 1배, 2배, 3배, … 한 수", "최대공약수: 공약수로 계속 나누어 왼쪽 수들을 곱함", "(최소공배수) = (공약수들) × (남은 몫들)", "큰 수 ÷ 작은 수가 나누어떨어지면 약수와 배수의 관계", "남김없이 최대한 많이 똑같이 나누기 → 최대공약수", "동시에 다시 만나는 때 → 최소공배수", "1~N 중 k의 배수의 개수 = N ÷ k의 몫", "(두 수의 공약수) = (최대공약수의 약수)"]) },
    { name: '규칙과 대응', gens: withTips(U3, ["△가 1씩 커질 때 ○가 어떻게 변하는지 보기", "대응 관계 식은 표의 여러 칸에 넣어 확인", "규칙을 찾아 (순서)를 넣는 식으로 나타내기", "두 사람의 나이 차는 항상 같다", "두 도시의 시각 차는 항상 같다", "○ = △ × (하나에 들어 있는 수)", "(도막 수) = (자른 횟수) + 1, (나무 수) = (간격 수) + 1", "○ ÷ △ 또는 ○ − △ 가 일정한지 보기"]) },
    { name: '약분과 통분', gens: withTips(U4, ["분모와 분자에 같은 수를 곱하거나 나누면 크기가 같다", "기약분수: 분모와 분자를 최대공약수로 나누기", "통분: 두 분모의 최소공배수를 공통분모로", "분모가 다르면 통분하여 분자를 비교", "분수를 소수로 바꾸어 비교 (분자 ÷ 분모)", "분모와 공약수가 1뿐인 분자를 세기", "분모와 분자의 공약수 = 최대공약수의 약수", "분모에 곱한(나눈) 수만큼 분자에도 곱한다(나눈다)", "(분모 + 분자) ÷ (기약분수의 분모 + 분자) = 곱한 수"]) },
    { name: '분수의 덧셈과 뺄셈', gens: withTips(U5, ["통분한 뒤 분자끼리 더하기", "통분한 뒤 분자끼리 빼기", "자연수끼리, 분수끼리 더하기 (가분수면 받아올림)", "분수끼리 뺄 수 없으면 자연수에서 1을 받아내림", "세 분모의 최소공배수로 한꺼번에 통분", "모두·합 → 덧셈, 남은 양·차 → 뺄셈", "거꾸로 풀기: 잘못 계산한 식으로 어떤 수부터 구하기", "분모가 같으면 분자끼리 계산, 1 = (분모)/(분모)"]) },
    { name: '다각형의 둘레와 넓이', gens: withTips(U6, ["(정다각형의 둘레) = (한 변) × (변의 수)", "(직사각형의 둘레) = ((가로) + (세로)) × 2", "(직사각형의 넓이) = (가로) × (세로)", "(평행사변형의 넓이) = (밑변) × (높이)", "(삼각형의 넓이) = (밑변) × (높이) ÷ 2", "(사다리꼴의 넓이) = ((윗변) + (아랫변)) × (높이) ÷ 2", "(마름모의 넓이) = (한 대각선) × (다른 대각선) ÷ 2", "1 m<sup>2</sup> = 10,000 cm<sup>2</sup>, 1 km<sup>2</sup> = 1,000,000 m<sup>2</sup>", "큰 직사각형에서 잘린 부분 빼기 / 둘레는 큰 직사각형과 같음"]) },
  ] });
})();
