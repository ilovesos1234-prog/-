/* 예비고1 → 공통수학1 (2022 개정) 앞부분: 다항식 ~ 이차방정식과 이차함수 */
(function () {
  const { num, frac, fr, poly, polyX, paren, reduce, plane, sup, rootStr, simpSqrt } = CM;
  const x = '<i>x</i>', y = '<i>y</i>', a = '<i>a</i>', b = '<i>b</i>', c = '<i>c</i>', k = '<i>k</i>', I = '<i>i</i>';
  const fx = '<i>f</i>(<i>x</i>)', Px = '<i>P</i>(<i>x</i>)', z = '<i>z</i>', zb = '<span class="ov"><i>z</i></span>';
  const al = 'α', be = 'β';

  /* ---------- 조사 (을/를, 으로/로, 이/가) ---------- */
  const tail = h => { let s = String(h).trim(); if (/<\/sup>$/.test(s)) return '곱'; s = s.replace(/<[^>]+>/g, '').replace(/[\s)]+$/, ''); return s.slice(-1); };
  const bat = ch => {
    if (/[0-9]/.test(ch)) return { b: '013678'.includes(ch), l: '178'.includes(ch) };
    const cc = ch.charCodeAt(0); if (cc >= 0xAC00 && cc <= 0xD7A3) { const t = (cc - 0xAC00) % 28; return { b: t > 0, l: t === 8 }; }
    return { b: /[lmnr]/i.test(ch), l: /[lr]/i.test(ch) };
  };
  const eul = h => h + (bat(tail(h)).b ? '을' : '를');
  const ro = h => { const t = bat(tail(h)); return h + (t.b && !t.l ? '으로' : '로'); };
  const iga = h => h + (bat(tail(h)).b ? '이' : '가');

  /* ---------- 다항식 도구 (계수 배열: 높은 차수부터) ---------- */
  const pad = (A, n) => [...Array(Math.max(0, n - A.length)).fill(0), ...A];
  const padd = (A, B) => { const n = Math.max(A.length, B.length); const p = pad(A, n), q = pad(B, n); return p.map((v, i) => v + q[i]); };
  const psc = (A, t) => A.map(v => v * t);
  const pmul = (A, B) => { const r = Array(A.length + B.length - 1).fill(0); A.forEach((u, i) => B.forEach((v, j) => { r[i + j] += u * v; })); return r; };
  const pev = (A, t) => A.reduce((s, cf) => s * t + cf, 0);
  const trim = A => { let i = 0; while (i < A.length - 1 && Math.abs(A[i]) < 1e-9) i++; return A.slice(i); };
  const peq = (A, B) => { const p = trim(A), q = trim(B); return p.length === q.length && p.every((v, i) => Math.abs(v - q[i]) < 1e-9); };
  const pdiv = (A, D) => { const r = A.slice(); const q = []; const n = D.length - 1; for (let i = 0; i + n < r.length; i++) { const cf = r[i] / D[0]; q.push(cf); for (let j = 0; j <= n; j++) r[i + j] -= cf * D[j]; } return [q, r.slice(r.length - n)]; };
  const divides = (A, D) => pdiv(A, D)[1].every(v => Math.abs(v) < 1e-9);
  const eq0 = C => polyX(C) + ' = 0';
  const lin = r => polyX([1, -r]); // x − r
  /* 인수분해 표기: fs = [계수배열...], kk = 앞의 상수 */
  const fac = (fs, kk = 1) => {
    const keys = [], cnt = {};
    fs.forEach(f => { const s = polyX(f); if (!(s in cnt)) { cnt[s] = 0; keys.push(s); } cnt[s]++; });
    keys.sort((p, q) => (p === x ? -1 : q === x ? 1 : 0));
    const pre = kk === 1 ? '' : kk === -1 ? '−' : num(kk);
    return pre + keys.map(s => (s === x && cnt[s] === 1 ? x : `(${s})` + (cnt[s] > 1 ? `<sup>${cnt[s]}</sup>` : ''))).join('');
  };
  const fexp = (fs, kk = 1) => psc(fs.reduce(pmul, [1]), kk);
  /* 정답과 전개식이 같은 오답은 버림 */
  const facQ = (q, ans, dl, e) => { const E = fexp(...ans); return { q, a: fac(...ans), d: dl.filter(d => !peq(fexp(...d), E)).map(d => fac(...d)), order: false, e: (e ? e + '<br>' : '') + '= ' + fac(...ans) }; };

  /* ---------- 유리수 ---------- */
  const Qr = (n, d = 1) => reduce(n, d);
  const qa = (p, q) => Qr(p[0] * q[1] + q[0] * p[1], p[1] * q[1]);
  const qs = (p, q) => qa(p, [-q[0], q[1]]);
  const qm = (p, q) => Qr(p[0] * q[0], p[1] * q[1]);
  const qd = (p, q) => Qr(p[0] * q[1], p[1] * q[0]);
  const qf = p => frac(p[0], p[1]);
  const qp = p => (p[1] !== 1 || p[0] < 0 ? `(${qf(p)})` : qf(p)); // 괄호 붙인 유리수

  /* ---------- 복소수 ---------- */
  const cx = ([re, im]) => {
    if (im === 0) return num(re);
    const ip = (Math.abs(im) === 1 ? '' : String(Math.abs(im))) + I;
    if (re === 0) return (im < 0 ? '−' : '') + ip;
    return num(re) + (im < 0 ? ' − ' : ' + ') + ip;
  };
  const cmul = ([p, q], [r, s]) => [p * r - q * s, p * s + q * r];
  const cadd = (u, v) => [u[0] + v[0], u[1] + v[1]];
  const cpow = (u, n) => { let r = [1, 0]; for (let i = 0; i < n; i++) r = cmul(r, u); return r; };
  const ipow = n => [[1, 0], [0, 1], [-1, 0], [0, -1]][((n % 4) + 4) % 4];
  const cev = (A, t) => A.reduce((s, cf) => cadd(cmul(s, t), [cf, 0]), [0, 0]);
  const cxD = ([p, q]) => [[p, -q], [-p, q], [q, p], [p + 1, q], [p, q - 1], [-p, -q], [p - 1, q + 1], [q, -p]].map(cx);
  const pt = (p, q) => `(${num(p)}, ${num(q)})`;
  const rt = m => { const [s, t] = simpSqrt(m); return rootStr(s, t); };
  const twoRoots = (r1, r2) => { const [p, q] = [r1, r2].sort((u, v) => u - v); return p === q ? `${x} = ${num(p)} (중근)` : `${x} = ${num(p)} 또는 ${x} = ${num(q)}`; };
  const TF = (R, T, F, neg) => {
    const t = R.pick(T.map((s, i) => i)), f = R.pick(F.map((s, i) => i));
    if (neg) return { q: '다음 중 옳지 <u>않은</u> 것은?', a: F[f][0], d: R.sample(T.map(s => s[0]), 4), order: false, e: F[f][1] };
    return { q: '다음 중 옳은 것은?', a: T[t][0], d: R.sample(F.map(s => s[0]), 4), order: false, e: T[t][1] };
  };
  const cm = t => (t === 1 ? '' : t === -1 ? '−' : paren(t));
  const ka = t => (t === 1 ? a : paren(t) + a);
  const D4 = '<i>D</i>/4', DD = '<i>D</i>';

  /* ===== 1. 다항식의 연산 ===== */
  const U1 = [
    // 다항식의 덧셈과 뺄셈
    (R, L) => {
      const deg = L >= 4 ? 3 : 2;
      const mk = () => { const cf = [R.int(1, L >= 3 ? 3 : 2) * (L >= 2 && R.chance(.3) ? -1 : 1)]; for (let i = 0; i < deg; i++) cf.push(R.nz(-6, 6)); return cf; };
      const A = mk(), B = mk();
      const [p, q] = R.lv(L, [[1, 1], [1, -1], [2, -1], [2, -3], [3, -2]]);
      const res = padd(psc(A, p), psc(B, q));
      if (res[0] === 0) return U1[0](R, L);
      const alt = padd(psc(A, p), psc(B, -q));
      const ds = [polyX(alt)];
      res.forEach((_, i) => { const r = res.slice(); r[i] = alt[i]; ds.push(polyX(r)); });
      ds.push(polyX(padd(psc(A, p), psc(B, Math.sign(q)))), polyX(padd(A, psc(B, q))));
      const ex = `${p === 1 ? '' : p}<i>A</i> ${q < 0 ? '−' : '+'} ${Math.abs(q) === 1 ? '' : Math.abs(q)}<i>B</i>`;
      return { q: `두 다항식 <i>A</i> = ${polyX(A)}, <i>B</i> = ${polyX(B)} 에 대하여 ${ex}를 계산하면?`, a: polyX(res), d: ds, order: false,
        e: `${ex} = (${polyX(psc(A, p))}) ${q < 0 ? '−' : '+'} (${polyX(psc(B, Math.abs(q)))})<br>= ${polyX(res)}` };
    },
    // 곱셈 공식 전개
    (R, L) => {
      let F, ans, ds, hint;
      if (L === 1) { const p = R.nz(-5, 6), q = R.nz(-5, 6); F = `(${polyX([1, p])})(${polyX([1, q])})`; ans = [1, p + q, p * q]; hint = `${sup(x, 2)} + (${num(p)} + ${paren(q)})${x} + ${paren(p)}×${paren(q)}`; ds = [[1, p + q, p + q], [1, p * q, p + q], [1, p + q, -p * q], [1, -(p + q), p * q], [1, p - q, p * q], [1, p + q + 1, p * q]]; }
      else if (L === 2) { const p = R.int(2, 3), q = R.int(1, 3), u = R.nz(-5, 5), v = R.nz(-5, 5); F = `(${polyX([p, u])})(${polyX([q, v])})`; ans = [p * q, p * v + q * u, u * v]; hint = `${p * q}${sup(x, 2)} + (${p}×${paren(v)} + ${paren(u)}×${q})${x} + ${paren(u)}×${paren(v)}`; ds = [[p * q, p * u + q * v, u * v], [p * q, u + v, u * v], [p * q, p * v + q * u, -u * v], [p + q, p * v + q * u, u * v], [p * q, -(p * v + q * u), u * v], [p * q, p * v + q * u + 1, u * v]]; }
      else if (L === 3) { const p = R.int(1, 3), u = R.nz(-6, 6); F = `(${polyX([p, u])})<sup>2</sup>`; ans = [p * p, 2 * p * u, u * u]; hint = `(${p === 1 ? '' : p}${x})<sup>2</sup> + 2×${p === 1 ? '' : p}${x}×${paren(u)} + ${paren(u)}<sup>2</sup>`; ds = [[p * p, p * u, u * u], [p * p, 0, u * u], [p * p, 2 * p * u, -u * u], [p * p, -2 * p * u, u * u], [p, 2 * p * u, u * u], [p * p, 2 * u, u * u], [p * p, 4 * p * u, u * u]]; }
      else if (L === 4) { const u = R.nz(-3, 3); F = `(${polyX([1, u])})<sup>3</sup>`; ans = [1, 3 * u, 3 * u * u, u ** 3]; hint = `${sup(x, 3)} + 3×${paren(u)}×${sup(x, 2)} + 3×${paren(u)}<sup>2</sup>×${x} + ${paren(u)}<sup>3</sup>`; ds = [[1, u, u * u, u ** 3], [1, 0, 0, u ** 3], [1, 3 * u, 3 * u * u, -(u ** 3)], [1, 3 * u, u * u, u ** 3], [1, -3 * u, 3 * u * u, u ** 3], [1, 3 * u * u, 3 * u, u ** 3], [1, 3 * u, 3 * u * u, 3 * u ** 3]]; }
      else { const u = R.nz(-3, 3), v = R.nz(-4, 4); F = `(${polyX([1, u, v])})(${polyX([1, -u, v])})`; ans = [1, 0, 2 * v - u * u, 0, v * v]; hint = `(${polyX([1, 0, v])})<sup>2</sup> − (${polyX([u, 0])})<sup>2</sup>`; ds = [[1, 0, 2 * v + u * u, 0, v * v], [1, 0, 2 * v, 0, v * v], [1, 0, 2 * v - u * u, 0, -v * v], [1, 0, v - u * u, 0, v * v], [1, 0, -u * u, 0, v * v], [1, 2 * u, 2 * v - u * u, 0, v * v]]; }
      return { q: `다음 식을 전개하면?<br>${F}`, a: polyX(ans), d: ds.map(cf => polyX(cf)), order: false, e: `${F}<br>= ${hint}<br>= ${polyX(ans)}` };
    },
    // 전개식에서 계수 구하기
    (R, L) => {
      let A, B;
      if (L === 1) { A = [1, R.nz(-5, 5)]; B = [1, R.nz(-5, 5)]; }
      else if (L === 2) { A = [1, R.nz(-4, 4), R.nz(-5, 5)]; B = [1, R.nz(-4, 4)]; }
      else if (L === 3) { A = [1, R.nz(-4, 4), R.nz(-5, 5)]; B = [R.int(2, 3), R.nz(-4, 4)]; }
      else if (L === 4) { A = [1, R.nz(-4, 4), R.nz(-5, 5)]; B = [1, R.nz(-4, 4), R.nz(-5, 5)]; }
      else { A = [R.int(1, 2), R.nz(-3, 3), R.nz(-4, 4), R.nz(-5, 5)]; B = [1, R.nz(-4, 4), R.nz(-5, 5)]; }
      const P = pmul(A, B), deg = P.length - 1;
      const kk = L === 1 ? 1 : R.int(1, deg - 1);
      const v = P[deg - kk];
      const parts = []; const dA = A.length - 1, dB = B.length - 1;
      A.forEach((ca, i) => B.forEach((cb, j) => { if ((dA - i) + (dB - j) === kk && ca * cb !== 0) parts.push(`${paren(ca)}×${paren(cb)}`); }));
      const ds = P.filter((_, i) => i !== deg - kk).map(num).concat([num(-v), num(v + 2), num(v - 2)]);
      const term = kk === 1 ? x : sup(x, kk);
      return { q: `${eul(`(${polyX(A)})(${polyX(B)})`)} 전개한 식에서 ${term}의 계수는?`, a: num(v), n: v, d: ds, e: `${term}항이 나오는 곱만 계산<br>${parts.join(' + ')} = ${num(v)}` };
    },
    // 곱셈 공식의 변형
    (R, L) => {
      const t = R.lv(L, [0, 1, R.pick([2, 3, 6]), 4, R.pick([5, 4])]);
      const s = R.int(1, 6), p = R.nz(-4, 6), kk = R.int(3, 6);
      const ox = `${x} + ${fr(1, x)}`, ox2 = `${sup(x, 2)} + ${fr(1, sup(x, 2))}`, ox3 = `${sup(x, 3)} + ${fr(1, sup(x, 3))}`;
      const x2y2 = `${sup(x, 2)} + ${sup(y, 2)}`;
      if (t === 0) { const v = s * s - 2 * p; return { q: `${x} + ${y} = ${s}, ${x}${y} = ${num(p)} 일 때, ${x2y2}의 값은?`, a: num(v), n: v, d: [num(s * s + 2 * p), num(s * s - p), num(s * s), num(s * s - 4 * p)], e: `${x2y2} = (${x} + ${y})<sup>2</sup> − 2${x}${y}<br>= ${sup(s, 2)} − 2×${paren(p)} = ${num(v)}` }; }
      if (t === 1) { const v = s * s + 2 * p; return { q: `${x} − ${y} = ${s}, ${x}${y} = ${num(p)} 일 때, ${x2y2}의 값은?`, a: num(v), n: v, d: [num(s * s - 2 * p), num(s * s + p), num(s * s), num(s * s + 4 * p)], e: `${x2y2} = (${x} − ${y})<sup>2</sup> + 2${x}${y}<br>= ${sup(s, 2)} + 2×${paren(p)} = ${num(v)}` }; }
      if (t === 2) { const v = s * s - 4 * p; return { q: `${x} + ${y} = ${s}, ${x}${y} = ${num(p)} 일 때, (${x} − ${y})<sup>2</sup>의 값은?`, a: num(v), n: v, d: [num(s * s - 2 * p), num(s * s + 4 * p), num(s * s), num(s * s - p)], e: `(${x} − ${y})<sup>2</sup> = (${x} + ${y})<sup>2</sup> − 4${x}${y}<br>= ${sup(s, 2)} − 4×${paren(p)} = ${num(v)}` }; }
      if (t === 3) { const v = kk * kk - 2; return { q: `${ox} = ${kk} 일 때, ${ox2}의 값은?`, a: num(v), n: v, d: [num(kk * kk + 2), num(kk * kk), num(kk * kk - 1), num(2 * kk - 2)], e: `${ox2} = (${ox})<sup>2</sup> − 2<br>= ${sup(kk, 2)} − 2 = ${num(v)}` }; }
      if (t === 6) { const v = kk * kk + 2; return { q: `${x} − ${fr(1, x)} = ${kk} 일 때, ${ox2}의 값은?`, a: num(v), n: v, d: [num(kk * kk - 2), num(kk * kk), num(kk * kk + 1), num(2 * kk + 2)], e: `${ox2} = (${x} − ${fr(1, x)})<sup>2</sup> + 2<br>= ${sup(kk, 2)} + 2 = ${num(v)}` }; }
      if (t === 4) { const v = s ** 3 - 3 * p * s; return { q: `${x} + ${y} = ${s}, ${x}${y} = ${num(p)} 일 때, ${sup(x, 3)} + ${sup(y, 3)}의 값은?`, a: num(v), n: v, d: [num(s ** 3 + 3 * p * s), num(s ** 3 - p * s), num(s ** 3 - 3 * p), num(s ** 3)], e: `${sup(x, 3)} + ${sup(y, 3)} = (${x} + ${y})<sup>3</sup> − 3${x}${y}(${x} + ${y})<br>= ${sup(s, 3)} − 3×${paren(p)}×${s} = ${num(v)}` }; }
      const v = kk ** 3 - 3 * kk;
      return { q: `${x}에 대한 이차방정식 ${eq0([1, -kk, 1])} 일 때, ${ox3}의 값은?`, a: num(v), n: v, d: [num(kk ** 3 + 3 * kk), num(kk ** 3), num(kk ** 3 - 3), num(kk ** 3 - kk), num(kk * kk - 2)], e: `양변을 ${x}로 나누면 ${ox} = ${kk}<br>${ox3} = ${sup(kk, 3)} − 3×${kk} = ${num(v)}` };
    },
    // 다항식의 나눗셈 (몫, 나머지)
    (R, L) => {
      const A_ = '<i>A</i>', B_ = '<i>B</i>';
      if (L <= 2) {
        const p = R.nz(-3, 3); const Q = L === 1 ? [1, R.nz(-5, 5)] : [1, R.nz(-4, 4), R.nz(-5, 5)]; const r = R.int(-6, 6);
        const A = padd(pmul([1, -p], Q), [r]); const [Qa, ra] = pdiv(A, [1, p]);
        const head = `두 다항식 ${A_} = ${polyX(A)}, ${B_} = ${polyX([1, -p])} 에 대하여 ${A_}를 ${B_}로 나누었을 때의`;
        const e0 = `${polyX(A)} = (${lin(p)})(${polyX(Q)}) ${r < 0 ? '−' : '+'} ${Math.abs(r)}`;
        if (L === 1 || R.chance(.5)) return { q: `${head} 몫은?`, a: polyX(Q), d: [polyX(Qa), polyX(Q.map((cf, i) => (i ? -cf : cf))), polyX(padd(Q, [1])), polyX(padd(Q, [-1])), polyX(padd(Q, [r || 2])), polyX(padd(Q, [p]))], order: false, e: `${e0}<br>몫: ${polyX(Q)}` };
        return { q: `${head} 나머지는?`, a: num(r), n: r, d: [num(ra[0]), num(-r), num(r + p), num(r - p)], e: `${e0}<br>나머지: ${num(r)}` };
      }
      const D = [1, R.nz(-3, 3), R.nz(-4, 4)];
      const Q = L === 5 ? [1, R.nz(-3, 3), R.nz(-4, 4)] : [L === 4 ? 2 : 1, R.nz(-4, 4)];
      const s = R.nz(-5, 5), t = R.nz(-6, 6); const A = padd(pmul(D, Q), [s, t]);
      const head = `두 다항식 ${A_} = ${polyX(A)}, ${B_} = ${polyX(D)} 에 대하여 ${A_}를 ${B_}로 나누었을 때의`;
      const e0 = `${polyX(A)}<br>= (${polyX(D)})(${polyX(Q)}) + ${polyX([s, t]).startsWith('−') ? '(' + polyX([s, t]) + ')' : polyX([s, t])}`;
      if (L === 3 || (L === 4 && R.chance(.5))) return { q: `${head} 나머지는?`, a: polyX([s, t]), d: [[s, -t], [-s, t], [t, s], [s, t + 1], [s + 1, t], [-s, -t]].map(cf => polyX(cf)), order: false, e: `${e0}<br>나머지: ${polyX([s, t])}` };
      if (L === 4) return { q: `${head} 몫은?`, a: polyX(Q), d: [[Q[0], -Q[1]], [Q[0], Q[1] + 1], [Q[0], Q[1] - 1], [1, Q[1]], [Q[0], Q[1] + D[1]], [Q[0], s]].map(cf => polyX(cf)), order: false, e: `${e0}<br>몫: ${polyX(Q)}` };
      const cc = R.pick([1, -1, 2]); const v = pev(Q, cc) + pev([s, t], cc);
      return { q: `다항식 ${eul(polyX(A))} ${ro(polyX(D))} 나누었을 때의 몫을 <i>Q</i>(<i>x</i>), 나머지를 <i>R</i>(<i>x</i>)라 할 때, <i>Q</i>(${num(cc)}) + <i>R</i>(${num(cc)})의 값은?`, a: num(v), n: v, d: [num(pev(Q, cc) - pev([s, t], cc)), num(pev(Q, cc)), num(pev([s, t], cc)), num(pev(A, cc)), num(-v)], e: `<i>Q</i>(<i>x</i>) = ${polyX(Q)}, <i>R</i>(<i>x</i>) = ${polyX([s, t])}<br>${num(pev(Q, cc))} + ${paren(pev([s, t], cc))} = ${num(v)}` };
    },
    // A = BQ + R 로 다항식 구하기
    { min: 1, max: 3, f: (R, L) => {
      const p = R.nz(-4, 4); const Q = L === 3 ? [1, R.nz(-4, 4), R.nz(-5, 5)] : [L === 1 ? 1 : R.int(1, 3), R.nz(-5, 5)]; const r = R.nz(-6, 6);
      const B = [1, -p]; const A = padd(pmul(B, Q), [r]);
      const ds = [padd(pmul([1, p], Q), [r]), padd(pmul(B, Q), [-r]), pmul(B, Q), padd(Q, [r]), padd(pmul(B, Q), [r + 1]), padd(pmul(B, Q.map((cf, i) => (i ? -cf : cf))), [r])].map(cf => polyX(cf));
      return { q: `다항식 ${Px}를 ${ro(polyX(B))} 나누었을 때의 몫이 ${polyX(Q)}, 나머지가 ${num(r)}일 때, ${Px}는?`, a: polyX(A), d: ds, order: false, e: `${Px} = (${polyX(B)})(${polyX(Q)}) ${r < 0 ? '−' : '+'} ${Math.abs(r)}<br>= ${polyX(pmul(B, Q))} ${r < 0 ? '−' : '+'} ${Math.abs(r)}<br>= ${polyX(A)}` };
    } },
    // 동류항 정리 · 내림차순
    { min: 1, max: 3, f: (R, L) => {
      const deg = L === 3 ? 3 : 2;
      const C = [R.nz(-4, 5)]; for (let i = 0; i < deg; i++) C.push(R.int(-6, 6));
      const terms = [], alt = C.slice(), grp = [];
      C.forEach((cf, i) => {
        const pw = deg - i; const v = pw === 0 ? '' : pw === 1 ? x : sup(x, pw);
        const u = R.nz(-5, 5); const w = cf - u;
        terms.push([u, v]); if (w !== 0) { terms.push([w, v]); alt[i] = u - w; grp.push(`(${num(u)} ${w < 0 ? '−' : '+'} ${Math.abs(w)})${v}`); } else alt[i] = cf + 1;
      });
      let sh = R.shuffle(terms);
      const ds = C.map((_, i) => { const r = C.slice(); r[i] = alt[i]; return polyX(r); });
      ds.push(polyX(C.map(v => -v)), polyX(padd(C, [1])), polyX(C.map((v, i) => (i === 0 ? v + 1 : v))));
      return { q: `다음 식을 간단히 하여 ${x}에 대한 내림차순으로 정리하면?<br>${poly(sh)}`, a: polyX(C), d: ds, order: false, e: `동류항끼리 모으기: ${grp.join(', ')}<br>= ${polyX(C)}` };
    } },
    // (a+b+c)² 의 활용
    { min: 3, max: 5, f: (R, L) => {
      const sq3 = `${sup(a, 2)} + ${sup(b, 2)} + ${sup(c, 2)}`, ab3 = `${a}${b} + ${b}${c} + ${c}${a}`;
      if (L === 3) { const s = R.int(2, 6), t = R.nz(-5, 8); const v = s * s - 2 * t; return { q: `${a} + ${b} + ${c} = ${s}, ${ab3} = ${num(t)} 일 때, ${sq3}의 값은?`, a: num(v), n: v, d: [num(s * s + 2 * t), num(s * s - t), num(s * s), num(s * s - 4 * t)], e: `${sq3} = (${a} + ${b} + ${c})<sup>2</sup> − 2(${ab3})<br>= ${sup(s, 2)} − 2×${paren(t)} = ${num(v)}` }; }
      if (L === 4) { const s = R.int(2, 7), t = R.nz(-5, 8); const w = s * s - 2 * t; return { q: `${a} + ${b} + ${c} = ${s}, ${sq3} = ${w} 일 때, ${ab3}의 값은?`, a: num(t), n: t, d: [num(s * s - w), num(-t), num(2 * t), num(w - s), num(t + s)], e: `${sup(s, 2)} = ${w} + 2(${ab3})<br>${ab3} = (${s * s} − ${paren(w)}) ÷ 2 = ${num(t)}` }; }
      const p = R.int(1, 6), q = R.int(1, 6), r = R.int(1, 6); const s = p + q + r, d = p * p + q * q + r * r; const v = s * s - d;
      return { q: `모든 모서리의 길이의 합이 ${4 * s}이고, 대각선의 길이가 ${rt(d)}인 직육면체의 겉넓이는?`, a: num(v), n: v, d: [num(v / 2), num(s * s + d), num(16 * s * s - d), num(v + s), num(d)], e: `세 모서리 ${a}, ${b}, ${c}: ${a} + ${b} + ${c} = ${s}, ${sq3} = ${d}<br>겉넓이 = 2(${ab3}) = ${sup(s, 2)} − ${d} = ${num(v)}` };
    } },
  ];

  /* ===== 2. 항등식과 나머지정리 ===== */
  const synTable = (p, A, blanks) => {
    const n = A.length - 1; const bot = [A[0]]; const mid = [''];
    for (let i = 1; i <= n; i++) { mid.push(p * bot[i - 1]); bot.push(A[i] + p * bot[i - 1]); }
    const cell = (v, key, st = '') => `<td style="padding:1px 9px;${st}">${key in blanks ? blanks[key] : (v === '' ? '' : num(v))}</td>`;
    let h = '<table style="border-collapse:collapse;text-align:center;margin:4px 0 2px 6px">';
    h += `<tr>${cell(p, 'p', 'border-right:1.2px solid #333')}${A.map((v, i) => cell(v, 't' + i)).join('')}</tr>`;
    h += `<tr><td style="border-right:1.2px solid #333"></td>${mid.map((v, i) => cell(v, 'm' + i, 'border-bottom:1.2px solid #333')).join('')}</tr>`;
    h += `<tr><td style="border-right:1.2px solid #333"></td>${bot.map((v, i) => cell(v, 'b' + i)).join('')}</tr></table>`;
    return { h, mid, bot };
  };
  const U2 = [
    // 항등식의 미정계수
    (R, L) => {
      if (L === 1) { const p = R.nz(-5, 5), q = R.nz(-5, 5); const v = p - q; return { q: `등식 (${poly([[1, a], [-p, '']])})${x} + (${poly([[1, b], [q, '']])}) = 0 이 ${x}에 대한 항등식일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(p + q), num(-v), num(-p - q), num(p * q)], e: `${poly([[1, a], [-p, '']])} = 0, ${poly([[1, b], [q, '']])} = 0<br>${a} = ${num(p)}, ${b} = ${num(-q)} → ${a} + ${b} = ${num(v)}` }; }
      if (L === 2) { const u = R.nz(-5, 5), w = R.nz(-5, 5); const p = u + w, q = w - u; const v = u - w; return { q: `등식 ${a}(${x} − 1) + ${b}(${x} + 1) = ${iga(polyX([p, q]))} ${x}에 대한 항등식일 때, 상수 ${a}, ${b}에 대하여 ${a} − ${b}의 값은?`, a: num(v), n: v, d: [num(-v), num(p), num(q), num(u * w), num(-p)], e: `${x} = 1 대입: 2${b} = ${num(p + q)}, ${b} = ${num(w)}<br>${x} = −1 대입: −2${a} = ${num(q - p)}, ${a} = ${num(u)}<br>${a} − ${b} = ${num(v)}` }; }
      if (L === 3) { const p = R.nz(-4, 4), u = R.nz(-5, 5), w = R.nz(-6, 6); const v = u + w; return { q: `등식 (${polyX([1, p])})(${x} + ${a}) + ${b} = ${iga(polyX([1, p + u, p * u + w]))} ${x}에 대한 항등식일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(u - w), num(p + u + p * u + w), num(p * u + w + u), num(-v), num(u * w)], e: `좌변 = ${poly([[1, sup(x, 2)], [1, `(${a} ${p < 0 ? '−' : '+'} ${Math.abs(p)})${x}`], [p, a], [1, b]])}<br>${a} ${p < 0 ? '−' : '+'} ${Math.abs(p)} = ${num(p + u)} → ${a} = ${num(u)}, ${ka(p)} + ${b} = ${num(p * u + w)} → ${b} = ${num(w)}<br>${a} + ${b} = ${num(v)}` }; }
      if (L === 4) {
        let r1 = R.nz(-3, 3), r2 = R.nz(-3, 3); if (r2 === r1) r2 = -r1;
        const A = R.int(1, 3), B = R.nz(-5, 5), C = R.nz(-6, 6);
        const rhs = padd(padd(psc(pmul([1, -r1], [1, -r2]), A), psc([1, -r1], B)), [C]); const v = A + B + C;
        return { q: `등식 ${a}(${lin(r1)})(${lin(r2)}) + ${b}(${lin(r1)}) + ${c} = ${iga(polyX(rhs))} ${x}에 대한 항등식일 때, 상수 ${a}, ${b}, ${c}에 대하여 ${a} + ${b} + ${c}의 값은?`, a: num(v), n: v, d: [num(A - B + C), num(A + B - C), num(-A + B + C), num(A * B * C), num(rhs.reduce((s, t) => s + t, 0))], e: `${sup(x, 2)}의 계수 비교: ${a} = ${A}<br>${x} = ${num(r1)} 대입: ${c} = ${num(C)}, ${x} = ${num(r2)} 대입: ${b} = ${num(B)}<br>${a} + ${b} + ${c} = ${num(v)}` };
      }
      const xs = R.nz(-5, 5), ys = R.nz(-5, 5); const p = xs - ys, q = xs + ys; const v = xs * ys;
      const rhs = poly([[p, k], [q, '']]);
      return { q: `등식 (${k} + 1)${x} − (${k} − 1)${y} = ${iga(rhs)} ${k}의 값에 관계없이 항상 성립할 때, ${x}${y}의 값은?`, a: num(v), n: v, d: [num(-v), num(p * q), num(xs + ys), num(xs - ys), num(v + 1)], e: `(${poly([[1, x], [-1, y], [-p, '']])})${k} + (${poly([[1, x], [1, y], [-q, '']])}) = 0<br>${x} − ${y} = ${num(p)}, ${x} + ${y} = ${num(q)} → ${x} = ${num(xs)}, ${y} = ${num(ys)}<br>${x}${y} = ${num(v)}` };
    },
    // 나머지정리
    { min: 1, max: 4, f: (R, L) => {
      if (L <= 3) {
        const f = L === 1 ? [1, R.nz(-5, 5), R.nz(-6, 6)] : [L === 3 ? R.int(2, 3) : 1, R.nz(-4, 4), R.nz(-5, 5), R.nz(-6, 6)];
        const p = L === 1 ? R.int(1, 3) : L === 2 ? R.nz(-2, 2) : R.nz(-3, 3); const v = pev(f, p);
        const sub = f.map((cf, i) => { const pw = f.length - 1 - i; return pw === 0 ? paren(cf) : `${paren(cf)}×${paren(p)}${pw > 1 ? '<sup>' + pw + '</sup>' : ''}`; }).join(' + ');
        return { q: `다항식 ${eul(polyX(f))} ${ro(lin(p))} 나누었을 때의 나머지는?`, a: num(v), n: v, d: [num(pev(f, -p)), num(f[f.length - 1]), num(pev(f, 1) === v ? pev(f, 2) : pev(f, 1)), num(-v), num(v + p)], e: `나머지 = <i>f</i>(${num(p)})<br>= ${sub} = ${num(v)}` };
      }
      const m = R.pick([2, 3]), sg = R.sign(); const f = [m * m, R.nz(-4, 4), R.nz(-5, 5), R.nz(-6, 6)];
      const ev = (nn, dd) => Qr(f.reduce((s, cf, i) => s + cf * nn ** (3 - i) * dd ** i, 0), dd ** 3);
      const v = ev(sg, m);
      return { q: `다항식 ${eul(polyX(f))} ${ro(polyX([m, -sg]))} 나누었을 때의 나머지는?`, a: qf(v), d: [qf(ev(-sg, m)), qf(ev(m * sg, 1)), qf(ev(-m * sg, 1)), qf(ev(sg, 1)), qf(Qr(v[0] + 1, v[1]))], order: false, e: `${polyX([m, -sg])} = 0 → ${x} = ${frac(sg, m)}<br>나머지 = <i>f</i>(${frac(sg, m)}) = ${qf(v)}` };
    } },
    // 인수정리
    (R, L) => {
      const p = R.nz(-3, 3);
      if (L === 1) { const q = R.nz(-5, 5); const v = -(p * p + q * p); return { q: `다항식 ${poly([[1, sup(x, 2)], [q, x], [1, a]])}가 ${ro(lin(p))} 나누어떨어질 때, 상수 ${a}의 값은?`, a: num(v), n: v, d: [num(-v), num(p * p - q * q * 0 - q * p), num(-(p * p - q * p)), num(v + p)], e: `<i>f</i>(${num(p)}) = 0<br>${paren(p)}<sup>2</sup> + ${paren(q)}×${paren(p)} + ${a} = 0<br>${a} = ${num(v)}` }; }
      if (L === 2) { const q = R.nz(-3, 3), r = R.nz(-4, 4); const v = -(p ** 3 + q * p * p + r * p); return { q: `다항식 ${poly([[1, sup(x, 3)], [q, sup(x, 2)], [r, x], [1, a]])}가 ${ro(lin(p))} 나누어떨어질 때, 상수 ${a}의 값은?`, a: num(v), n: v, d: [num(-v), num(-(-(p ** 3) + q * p * p - r * p)), num(v + 2), num(p ** 3 + q * p * p - r * p)], e: `<i>f</i>(${num(p)}) = 0<br>${num(p ** 3)} + ${paren(q * p * p)} + ${paren(r * p)} + ${a} = 0<br>${a} = ${num(v)}` }; }
      if (L === 3) { const q = R.nz(-3, 3), ans = R.nz(-6, 6); const cc = -(p ** 3 + q * p * p + ans * p); const f = poly([[1, sup(x, 3)], [q, sup(x, 2)], [1, a + x], [cc, '']]); return { q: `다항식 ${iga(f)} ${ro(lin(p))} 나누어떨어질 때, 상수 ${a}의 값은?`, a: num(ans), n: ans, d: [num(-ans), num(ans + p), num(ans - p), num(cc), num(ans * 2)], e: `<i>f</i>(${num(p)}) = 0<br>${num(p ** 3)} + ${paren(q * p * p)} + ${ka(p)} + ${paren(cc)} = 0<br>${a} = ${num(ans)}` }; }
      let r1 = R.nz(-3, 3), r2 = R.nz(-3, 3), r3 = R.nz(-3, 3); if (r2 === r1) r2 = r1 > 0 ? -r1 : r1 - 1;
      const A = -(r1 + r2 + r3), B = r1 * r2 + r2 * r3 + r3 * r1, C0 = -r1 * r2 * r3;
      const f = poly([[1, sup(x, 3)], [1, a + sup(x, 2)], [1, b + x], [C0, '']]);
      const dv = L === 4 ? `(${lin(r1)})(${lin(r2)})` : polyX([1, -(r1 + r2), r1 * r2]);
      const e0 = `<i>f</i>(${num(r1)}) = 0, <i>f</i>(${num(r2)}) = 0 연립<br>${a} = ${num(A)}, ${b} = ${num(B)}`;
      if (L === 4) { const v = A + B; return { q: `다항식 ${iga(f)} ${ro(dv)} 나누어떨어질 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(A - B), num(B - A), num(-v), num(A * B)], e: `${e0}<br>${a} + ${b} = ${num(v)}` }; }
      const v = A * B; return { q: `다항식 ${iga(f)} ${ro(dv)} 나누어떨어질 때, 상수 ${a}, ${b}에 대하여 ${a}${b}의 값은?`, a: num(v), n: v, d: [num(-v), num(A + B), num(A - B), num(v + A), num(v - B)], e: `${dv} = (${lin(r1)})(${lin(r2)})<br>${e0} → ${a}${b} = ${num(v)}` };
    },
    // 이차식으로 나눈 나머지
    { min: 3, max: 5, f: (R, L) => {
      let p = R.nz(-3, 3), q = R.nz(-3, 3); if (q === p) q = p > 0 ? p - 4 : p + 4;
      const A = R.nz(-4, 4), B = R.int(-6, 6); const r1 = A * p + B, r2 = A * q + B;
      const dv = L === 3 ? `(${lin(p)})(${lin(q)})` : polyX([1, -(p + q), p * q]);
      const head = `다항식 ${fx}를 ${ro(lin(p))} 나누었을 때의 나머지는 ${num(r1)}, ${ro(lin(q))} 나누었을 때의 나머지는 ${num(r2)}이다. ${fx}를 ${ro(dv)} 나누었을 때의 나머지`;
      const e0 = `나머지 ${a}${x} + ${b}: ${ka(p)} + ${b} = ${num(r1)}, ${ka(q)} + ${b} = ${num(r2)}<br>${a} = ${num(A)}, ${b} = ${num(B)}`;
      if (L <= 4) return { q: `${head}는?`, a: polyX([A, B]), d: [[B, A], [A, -B], [-A, B], [A + 1, B], [A, B + 1], [-A, -B], [A, r1]].map(cf => polyX(cf)), order: false, e: `${e0}<br>나머지: ${polyX([A, B])}` };
      const t = R.pick([0, 2, -2, 3]); const v = A * t + B;
      return { q: `${head}를 <i>R</i>(<i>x</i>)라 할 때, <i>R</i>(${num(t)})의 값은?`, a: num(v), n: v, d: [num(B * t + A), num(-v), num(r1 + r2), num(A * t - B), num(r1 - r2)], e: `${e0}<br><i>R</i>(${num(t)}) = ${num(A * t)} + ${paren(B)} = ${num(v)}` };
    } },
    // 조립제법
    (R, L) => {
      const deg = L <= 1 ? 2 : L <= 3 ? 3 : 4; const p = L <= 2 ? R.nz(-2, 3) : R.nz(-3, 3);
      const A = [R.int(1, L >= 4 ? 2 : 1)]; for (let i = 0; i < deg; i++) A.push(i === deg - 1 ? R.nz(-5, 5) : R.int(-5, 5));
      const keys = []; for (let i = 1; i <= deg; i++) keys.push('m' + i, 'b' + i);
      const two = L >= 3; const ks = R.sample(keys, two ? 2 : 1);
      const blanks = {}; blanks[ks[0]] = '(가)'; if (two) blanks[ks[1]] = '(나)';
      const T = synTable(p, A, blanks);
      const val = kk => (kk[0] === 'm' ? T.mid : T.bot)[+kk.slice(1)];
      const how = kk => { const i = +kk.slice(1); return kk[0] === 'm' ? `${num(p)}×${paren(T.bot[i - 1])} = ${num(T.mid[i])}` : `${num(A[i])} + ${paren(T.mid[i])} = ${num(T.bot[i])}`; };
      const v = ks.reduce((s, kk) => s + val(kk), 0);
      const ask = two ? '(가), (나)에 알맞은 두 수의 합은?' : '(가)에 알맞은 수는?';
      const others = keys.filter(kk => !ks.includes(kk)).map(val);
      const e = two ? `(가) ${how(ks[0])}, (나) ${how(ks[1])}<br>합: ${num(val(ks[0]))} + ${paren(val(ks[1]))} = ${num(v)}` : `(가) ${how(ks[0])}`;
      return { q: `다음은 조립제법을 이용하여 다항식 ${eul(polyX(A))} ${ro(lin(p))} 나누는 과정이다. ${ask}${T.h}`, a: num(v), n: v, d: [num(-v), ...others.slice(0, 3).map(t => num(two ? t + val(ks[0]) : t)), num(v + p)], e };
    },
    // 개념
    { min: 1, max: 3, f: (R) => {
      const T = [[`등식 2(${x} + 1) = 2${x} + 2 는 ${x}에 대한 항등식이다.`, '좌변을 전개하면 우변과 같음 → 항등식'], [`다항식 ${fx}를 ${x} − ${a}로 나누었을 때의 나머지는 <i>f</i>(${a})이다.`, '나머지정리'], [`<i>f</i>(${a}) = 0 이면 ${fx}는 ${x} − ${a}로 나누어떨어진다.`, '인수정리'], ['다항식을 일차식으로 나누었을 때의 나머지는 상수이다.', '나머지의 차수 &lt; 나누는 식의 차수(1)'], [`${a}${x} + ${b} = 0 이 ${x}에 대한 항등식이면 ${a} = 0, ${b} = 0 이다.`, '모든 계수가 0'], [`다항식 ${fx}를 ${x} + 2로 나누었을 때의 나머지는 <i>f</i>(−2)이다.`, `${x} + 2 = 0 → ${x} = −2`]];
      const F = [[`등식 ${x} + 1 = 3 은 ${x}에 대한 항등식이다.`, `${x} = 2일 때만 성립 → 방정식`], [`다항식 ${fx}를 ${x} + 2로 나누었을 때의 나머지는 <i>f</i>(2)이다.`, `나머지는 <i>f</i>(−2)`], ['다항식을 이차식으로 나누었을 때의 나머지는 항상 상수이다.', '나머지는 일차 이하의 식'], [`<i>f</i>(1) = 0 이면 ${fx}는 ${x} + 1로 나누어떨어진다.`, `${x} − 1로 나누어떨어짐`], [`등식 (${x} + 1)<sup>2</sup> = ${sup(x, 2)} + 1 은 ${x}에 대한 항등식이다.`, `(${x} + 1)<sup>2</sup> = ${sup(x, 2)} + 2${x} + 1`], [`다항식 ${fx}를 2${x} − 1로 나누었을 때의 나머지는 <i>f</i>(2)이다.`, `나머지는 <i>f</i>(${fr(1, 2)})`]];
      return TF(R, T, F, R.chance(.4));
    } },
    // 나머지정리 응용 (미지수 2개)
    { min: 3, max: 5, f: (R, L) => {
      let p = R.nz(-2, 2), q = R.nz(-3, 3); if (q === p) q = -p;
      if (L <= 4) {
        const A = R.nz(-5, 5); const B = -(p ** 3) - A * p; const r = q ** 3 + A * q + B; const v = A + B;
        return { q: `다항식 ${poly([[1, sup(x, 3)], [1, a + x], [1, b]])}가 ${ro(lin(p))} 나누어떨어지고, ${ro(lin(q))} 나누었을 때의 나머지가 ${num(r)}일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(A - B), num(-v), num(A * B), num(B - A), num(r)], e: `<i>f</i>(${num(p)}) = 0: ${num(p ** 3)} + ${ka(p)} + ${b} = 0<br><i>f</i>(${num(q)}) = ${num(r)}: ${num(q ** 3)} + ${ka(q)} + ${b} = ${num(r)}<br>${a} = ${num(A)}, ${b} = ${num(B)} → ${a} + ${b} = ${num(v)}` };
      }
      const A = R.nz(-4, 4), B = R.nz(-5, 5), C0 = -(p ** 3 + A * p * p + B * p);
      const r = q ** 3 + A * q * q + B * q + C0; const v = A * B;
      return { q: `다항식 ${iga(poly([[1, sup(x, 3)], [1, a + sup(x, 2)], [1, b + x], [C0, '']]))} ${ro(lin(p))} 나누어떨어지고, ${ro(lin(q))} 나누었을 때의 나머지가 ${num(r)}일 때, 상수 ${a}, ${b}에 대하여 ${a}${b}의 값은?`, a: num(v), n: v, d: [num(-v), num(A + B), num(A - B), num(v + 2), num(v - A)], e: `<i>f</i>(${num(p)}) = 0, <i>f</i>(${num(q)}) = ${num(r)} 연립<br>${a} = ${num(A)}, ${b} = ${num(B)} → ${a}${b} = ${num(v)}` };
    } },
    // 나머지정리 응용 (식 바꾸기)
    { min: 4, max: 5, f: (R, L) => {
      const t = L === 4 ? R.pick([0, 1]) : R.pick([1, 2, 2]);
      if (t === 0) {
        const p = R.nz(-3, 3), r = R.nz(-6, 6), cc = R.nz(-4, 4); const v = (p * p + cc) * r;
        return { q: `다항식 ${fx}를 ${ro(lin(p))} 나누었을 때의 나머지가 ${num(r)}일 때, (${polyX([1, 0, cc])})${fx}를 ${ro(lin(p))} 나누었을 때의 나머지는?`, a: num(v), n: v, d: [num(r), num((p + cc) * r), num(p * p + cc + r), num(cc * r), num((p * p - cc) * r)], e: `<i>f</i>(${num(p)}) = ${num(r)}<br>(${paren(p)}<sup>2</sup> ${cc < 0 ? '−' : '+'} ${Math.abs(cc)})×<i>f</i>(${num(p)}) = ${p * p + cc}×${paren(r)} = ${num(v)}` };
      }
      if (t === 1) {
        const m = R.int(2, 3), s = R.nz(-3, 3), tt = R.nz(-2, 2); const p = m * tt + s; const r = R.nz(-7, 7);
        return { q: `다항식 ${fx}를 ${ro(lin(p))} 나누었을 때의 나머지가 ${num(r)}일 때, ${eul(`<i>f</i>(${polyX([m, s])})`)} ${ro(lin(tt))} 나누었을 때의 나머지는?`, a: num(r), n: r, d: [num(m * r), num(r + s), num(-r), num(r * tt), num(m * r + s)], e: `나머지 = <i>f</i>(${m}×${paren(tt)} ${s < 0 ? '−' : '+'} ${Math.abs(s)}) = <i>f</i>(${num(p)})<br>= ${num(r)}` };
      }
      let p = R.nz(-3, 3), q = R.nz(-3, 3); if (q === p) q = -p; const r = R.nz(-6, 6), s = R.nz(-5, 5);
      const ans = [s, r - s * p]; const dv = `(${lin(p)})(${lin(q)})`;
      return { q: `다항식 ${fx}를 ${ro(lin(p))} 나누었을 때의 몫은 <i>Q</i>(<i>x</i>), 나머지는 ${num(r)}이고, <i>Q</i>(<i>x</i>)를 ${ro(lin(q))} 나누었을 때의 나머지는 ${num(s)}이다. ${fx}를 ${ro(dv)} 나누었을 때의 나머지는?`, a: polyX(ans), d: [[s, r + s * p], [s, r - s * q], [r, s - r * p], [s, r], [-s, r + s * p], [s, s - r * p]].map(cf => polyX(cf)), order: false, e: `${fx} = (${lin(p)}){(${lin(q)})<i>Q</i>'(<i>x</i>) ${s < 0 ? '−' : '+'} ${Math.abs(s)}} ${r < 0 ? '−' : '+'} ${Math.abs(r)}<br>나머지 = ${num(s)}(${lin(p)}) ${r < 0 ? '−' : '+'} ${Math.abs(r)} = ${polyX(ans)}` };
    } },
  ];

  /* ===== 3. 인수분해 ===== */
  const U3 = [
    // 기본 공식
    { min: 1, max: 3, f: (R, L) => {
      const Q = '다음 식을 인수분해하면?<br>';
      if (L === 1) {
        const kk = R.int(1, 7);
        if (R.chance(.5)) return facQ(Q + polyX([1, 0, -kk * kk]), [[[1, kk], [1, -kk]]], [[[[1, -kk], [1, -kk]]], [[[1, kk], [1, kk]]], [[[1, kk * kk], [1, -1]]], [[[1, kk], [1, -2 * kk]]], [[[1, -kk]]]], `${sup(x, 2)} − ${sup(kk, 2)}`);
        const s = R.sign() * kk; return facQ(Q + polyX([1, 2 * s, s * s]), [[[1, s], [1, s]]], [[[[1, -s], [1, -s]]], [[[1, s], [1, -s]]], [[[1, 2 * s], [1, s]]], [[[1, s * s], [1, 1]]], [[[1, 2 * s], [1, 2 * s]]]], `${sup(x, 2)} ${s < 0 ? '−' : '+'} 2×${kk}×${x} + ${sup(kk, 2)}`);
      }
      if (L === 2) {
        const p = R.int(2, 3); let q = R.int(1, 5); if (q % p === 0) q++;
        if (R.chance(.5)) return facQ(Q + polyX([p * p, 0, -q * q]), [[[p, q], [p, -q]]], [[[[p, -q], [p, -q]]], [[[p, q], [p, q]]], [[[p * p, q], [1, -q]]], [[[p, q * q], [p, -1]]], [[[q, p], [q, -p]]]], `(${p}${x})<sup>2</sup> − ${sup(q, 2)}`);
        const s = R.sign() * q; return facQ(Q + polyX([p * p, 2 * p * s, s * s]), [[[p, s], [p, s]]], [[[[p, -s], [p, -s]]], [[[p, s], [p, -s]]], [[[p * p, s], [1, s]]], [[[s, p], [s, p]]], [[[p, 2 * s], [p, s]]]], `(${p}${x})<sup>2</sup> ${s < 0 ? '−' : '+'} 2×${p}${x}×${q} + ${sup(q, 2)}`);
      }
      const m = R.int(2, 4), kk = R.int(1, 5);
      if (R.chance(.5)) return facQ(Q + polyX([m, 0, -m * kk * kk]), [[[1, kk], [1, -kk]], m], [[[[1, -kk], [1, -kk]], m], [[[m, kk], [1, -kk]]], [[[1, kk], [m, -kk]]], [[[1, m * kk], [1, -m * kk]]], [[[1, kk], [1, kk]], m]], `= ${m}(${polyX([1, 0, -kk * kk])})`.slice(2));
      const s = R.sign() * kk; return facQ(Q + polyX([m, 2 * m * s, m * s * s]), [[[1, s], [1, s]], m], [[[[1, -s], [1, -s]], m], [[[m, s], [1, s]]], [[[1, s], [1, -s]], m], [[[m, s], [m, s]]], [[[1, 2 * s], [1, s]], m]], `${m}(${polyX([1, 2 * s, s * s])})`);
    } },
    // x² + (a+b)x + ab, (px+a)(qx+b)
    { min: 1, max: 4, f: (R, L) => {
      let p = 1, q = 1, u, v;
      if (L === 1) { u = R.int(1, 6); v = R.int(1, 6); }
      else if (L === 2) { u = R.nz(-7, 7); v = R.nz(-7, 7); if (u === -v) v++; if (v === 0) v = 2; }
      else { p = R.int(2, 3); q = L === 4 ? R.int(2, 3) : 1; do { u = R.nz(-5, 5); } while (CM.gcd(p, u) !== 1); do { v = R.nz(-5, 5); } while (CM.gcd(q, v) !== 1); }
      const E = fexp([[p, u], [q, v]]);
      const hint = p === 1 && q === 1 ? `곱이 ${num(u * v)}, 합이 ${num(u + v)}인 두 수: ${num(u)}, ${num(v)}` : `${p * q}${sup(x, 2)} = ${p}${x}×${q === 1 ? '' : q}${x}, ${num(u * v)} = ${paren(u)}×${paren(v)} 로 엇갈려 곱하기`;
      return facQ(`다음 식을 인수분해하면?<br>${polyX(E)}`, [[[p, u], [q, v]]], [[[[p, -u], [q, -v]]], [[[p, u], [q, -v]]], [[[p, -u], [q, v]]], [[[p, v], [q, u]]], [[[p, -v], [q, -u]]], [[[1, u * v], [1, 1]]], [[[p, u + v], [q, 1]]]], hint);
    } },
    // 세제곱 공식
    { min: 3, max: 5, f: (R, L) => {
      const Q = '다음 식을 인수분해하면?<br>';
      const t = L === 3 ? 0 : L === 4 ? R.pick([0, 1, 2]) : R.pick([1, 2, 3]);
      if (t === 0) { const s = R.sign() * R.int(1, 4); const ans = [[1, s], [1, -s, s * s]]; return facQ(Q + polyX([1, 0, 0, s ** 3]), [ans], [[[[1, s], [1, s, s * s]]], [[[1, -s], [1, s, s * s]]], [[[1, -s], [1, -s, s * s]]], [[[1, s], [1, -2 * s, s * s]]], [[[1, s], [1, -s, -s * s]]]], `${sup(x, 3)} ${s < 0 ? '−' : '+'} ${sup(Math.abs(s), 3)}`); }
      if (t === 1) { const s = R.sign() * R.int(1, 3), p = L === 5 ? R.int(1, 2) : 1; const ans = [[p, s], [p, s], [p, s]]; return facQ(Q + polyX(fexp(ans)), [ans], [[[[p, -s], [p, -s], [p, -s]]], [[[p, s], [p * p, -p * s, s * s]]], [[[p, s], [p, s], [p, -s]]], [[[p, s], [p * p, p * s, s * s]]], [[[p, 3 * s], [p, s], [p, s]]]], `(${p === 1 ? '' : p}${x})<sup>3</sup> ${s < 0 ? '−' : '+'} 3(${p === 1 ? '' : p}${x})<sup>2</sup>×${Math.abs(s)} + 3(${p === 1 ? '' : p}${x})×${sup(Math.abs(s), 2)} ${s < 0 ? '−' : '+'} ${sup(Math.abs(s), 3)}`); }
      if (t === 2) { const p = R.int(2, 3); let s = R.int(1, 5); if (s % p === 0) s++; s *= R.sign(); const ans = [[p, s], [p * p, -p * s, s * s]]; return facQ(Q + polyX(fexp(ans)), [ans], [[[[p, -s], [p * p, p * s, s * s]]], [[[p, s], [p * p, p * s, s * s]]], [[[p, s], [p * p, -2 * p * s, s * s]]], [[[p, s], [p, s], [p, s]]], [[[p, -s], [p * p, -p * s, s * s]]]], `(${p}${x})<sup>3</sup> ${s < 0 ? '−' : '+'} ${sup(Math.abs(s), 3)}`); }
      const s = R.sign() * R.int(1, 3); const ans = [[1, 0], [1, -s], [1, s, s * s]];
      return facQ(Q + polyX(fexp(ans)), [ans], [[[[1, 0], [1, s], [1, -s, s * s]]], [[[1, 0], [1, -s], [1, -s, s * s]]], [[[1, -s], [1, s, s * s]]], [[[1, 0], [1, -s], [1, s], [1, s]]], [[[1, 0], [1, s], [1, s, s * s]]]], `${x}(${polyX([1, 0, 0, -(s ** 3)])})`);
    } },
    // 치환을 이용한 인수분해
    { min: 4, max: 5, f: (R) => {
      const p = R.nz(-4, 4); const r1 = R.int(-4, 4), r2 = -p - r1; let s1 = R.int(-4, 4); if (s1 === r1 || s1 === r2) s1 = s1 + 5 > 6 ? s1 - 5 : s1 + 5; const s2 = -p - s1;
      const u = r1 * r2, v = s1 * s2; const T = `(${polyX([1, p, 0])})`; const X = '<i>X</i>';
      const P = fexp([[1, -r1], [1, -r2], [1, -s1], [1, -s2]]);
      const roots = [r1, r2, s1, s2]; const ans = R.pick(roots);
      const ds = []; for (const t of R.shuffle([-6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6])) if (!roots.includes(t)) ds.push(lin(t));
      const ex = poly([[1, T + '<sup>2</sup>'], [u + v, T], [u * v, '']]);
      if (!divides(P, [1, -ans])) throw new Error('인수 오류');
      return { q: `다음 중 ${ex}의 인수인 것은?`, a: lin(ans), d: ds.slice(0, 6), order: false, e: `${polyX([1, p, 0])} = ${X} → (${polyX([1, u], X)})(${polyX([1, v], X)})<br>= ${fac([[1, -r1], [1, -r2], [1, -s1], [1, -s2]])}<br>인수: ${lin(ans)}` };
    } },
    // 복이차식
    { min: 3, max: 5, f: (R, L) => {
      let P, ans, cand, e;
      if (L <= 4) {
        let m = R.int(1, 4), n = R.int(1, 4); if (n === m) n = m === 4 ? 1 : m + 1;
        if (L === 3 || R.chance(.5)) { P = fexp([[1, 0, -m * m], [1, 0, -n * n]]); ans = lin(R.pick([m, -m, n, -n])); e = `${sup(x, 2)} = <i>X</i> 로 놓기<br>= ${fac([[1, 0, -m * m], [1, 0, -n * n]])}<br>= ${fac([[1, m], [1, -m], [1, n], [1, -n]])}`; }
        else { P = fexp([[1, 0, m * m], [1, 0, -n * n]]); ans = R.chance(.5) ? polyX([1, 0, m * m]) : lin(R.pick([n, -n])); e = `${sup(x, 2)} = <i>X</i> 로 놓기<br>= ${fac([[1, 0, m * m], [1, 0, -n * n]])}<br>= ${fac([[1, 0, m * m], [1, n], [1, -n]])}`; }
        cand = [[1, 0, -m * m], [1, 0, m * m], [1, 0, n * n], [1, 0, -n * n], [1, m + n], [1, -(m + n)], [1, m * n], [1, -m * n], [1, 0, m * n], [1, 0, -m * n], [1, 2], [1, -3]];
      } else {
        let u = R.int(1, 3), v; do { v = R.int(1, 5); } while (u * u >= 4 * v);
        P = fexp([[1, u, v], [1, -u, v]]); ans = polyX([1, R.sign() * u, v]);
        e = `= (${polyX([1, 0, v])})<sup>2</sup> − (${polyX([u, 0])})<sup>2</sup><br>= ${fac([[1, u, v], [1, -u, v]])}`;
        cand = [[1, u, -v], [1, -u, -v], [1, v, u], [1, 2 * u, v], [1, u, 2 * v], [1, 0, v], [1, 0, -v], [1, 1], [1, -1], [1, u], [1, 0, u * u]];
      }
      const ds = R.shuffle(cand).filter(f => !divides(P, f)).map(f => polyX(f));
      return { q: `다음 중 ${polyX(P)}의 인수인 것은?`, a: ans, d: ds.slice(0, 6), order: false, e: `${e}<br>인수: ${ans}` };
    } },
    // 인수정리를 이용한 삼차식의 인수분해
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) {
        const r = R.sample([-3, -2, -1, 1, 2, 3, 4], 3);
        const ans = r.map(t => [1, -t]); const P = fexp(ans); const rest = fexp(ans.slice(1));
        return facQ(`다음 식을 인수분해하면?<br>${polyX(P)}`, [ans], [[r.map(t => [1, t])], [[[1, r[0]], [1, -r[1]], [1, -r[2]]]], [[[1, -r[0]], [1, r[1]], [1, -r[2]]]], [[[1, -r[0]], [1, -r[1]], [1, r[2]]]], [[[1, r[0]], [1, r[1]], [1, -r[2]]]]], `<i>f</i>(${num(r[0])}) = 0 → (${lin(r[0])})(${polyX(rest)})`);
      }
      const r = R.nz(-3, 3); let A, B; do { A = R.int(-3, 3); B = R.int(1, 6); } while (A * A >= 4 * B);
      const P = fexp([[1, -r], [1, A, B]]);
      const e0 = `<i>f</i>(${num(r)}) = 0 → 조립제법으로 나누기<br>= (${lin(r)})(${polyX([1, A, B])})`;
      if (L === 4) { const v = A + B; return { q: `다항식 ${iga(polyX(P))} (${lin(r)})(${poly([[1, sup(x, 2)], [1, a + x], [1, b]])})로 인수분해될 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(B - A), num(-v), num(A * B), num(v + r), num(v - r)], e: `${e0}<br>${a} + ${b} = ${num(A)} + ${paren(B)} = ${num(v)}` }; }
      const v = -r + A + B;
      return { q: `다항식 ${iga(polyX(P))} (${x} + ${a})(${poly([[1, sup(x, 2)], [1, b + x], [1, c]])})로 인수분해될 때, 정수 ${a}, ${b}, ${c}에 대하여 ${a} + ${b} + ${c}의 값은?`, a: num(v), n: v, d: [num(r + A + B), num(-r - A + B), num(-r + A - B), num(-v), num(r * A * B)], e: `${e0}<br>${a} + ${b} + ${c} = ${num(-r)} + ${paren(A)} + ${paren(B)} = ${num(v)}` };
    } },
    // 공통인수 · 식의 값 · 수의 계산
    { min: 1, max: 3, f: (R, L) => {
      if (L === 1) { const m = R.int(2, 5), kk = R.nz(-6, 6); return facQ(`다음 식을 인수분해하면?<br>${polyX([m, m * kk, 0])}`, [[[1, 0], [1, kk]], m], [[[[1, 0], [1, m * kk]], m], [[[1, 0], [m, kk]]], [[[1, 0], [1, -kk]], m], [[[1, 0, kk]], m], [[[1, 0], [1, kk + 1]], m], [[[1, kk]], m]], `공통인수 ${m}${x}로 묶기`); }
      if (L === 2) { const s = R.int(2, 9), d = R.nz(-5, 5); const v = s * d; return { q: `${x} + ${y} = ${s}, ${x} − ${y} = ${num(d)} 일 때, ${sup(x, 2)} − ${sup(y, 2)}의 값은?`, a: num(v), n: v, d: [num(s * s - d * d), num(s + d), num(s * s), num(-v), num(s - d)], e: `${sup(x, 2)} − ${sup(y, 2)} = (${x} + ${y})(${x} − ${y})<br>= ${s}×${paren(d)} = ${num(v)}` }; }
      const base = R.pick([50, 100]), t = R.int(1, 4);
      if (R.chance(.5)) { const A = base + t, B = base - t; const v = A * A - B * B; return { q: `인수분해 공식을 이용하여 ${eul(`${sup(A, 2)} − ${sup(B, 2)}`)} 계산하면?`, a: num(v), n: v, d: [num(v / 2), num(2 * t * 2 * t), num(v + base), num(2 * v), num(4 * t)], e: `(${A} + ${B})(${A} − ${B})<br>= ${A + B}×${A - B} = ${num(v)}` }; }
      const A = base - t; const v = base * base;
      return { q: `인수분해 공식을 이용하여 ${sup(A, 2)} + 2 × ${A} × ${t} + ${sup(t, 2)}의 값을 구하면?`, a: num(v), n: v, d: [num(v - t * t), num(v + t * t), num(A * A + t * t), num(v * 2), num(v - 2 * t)], e: `(${A} + ${t})<sup>2</sup> = ${sup(base, 2)}<br>= ${num(v)}` };
    } },
    // 정수 범위에서 인수분해되는 조건
    { min: 4, max: 5, f: (R, L) => {
      const N = R.pick(L === 4 ? [6, 8, 10, 12, 15, 18, 20] : [12, 18, 20, 24, 30, 36]);
      const ks = new Set(); const prs = [];
      for (let d = 1; d <= N; d++) if (N % d === 0) { if (L === 4) { ks.add(d - N / d); prs.push(`(${d}, −${N / d})`); } else { ks.add(d + N / d); ks.add(-(d + N / d)); } }
      if (L === 4) { const v = ks.size; return { q: `${x}에 대한 이차식 ${iga(poly([[1, sup(x, 2)], [1, k + x], [-N, '']]))} (${x} + ${a})(${x} + ${b}) (${a}, ${b}는 정수) 꼴로 인수분해되도록 하는 정수 ${k}의 개수는?`, a: num(v), n: v, d: [num(v * 2), num(v / 2 | 0 || v + 1), num(v + 1), num(v - 1), num(v + 2)], e: `${a}${b} = −${N}, ${k} = ${a} + ${b}<br>(${a}, ${b}) = ${prs.join(', ')} …<br>${k} = ${[...ks].sort((p, q) => p - q).map(num).join(', ')} → ${v}개` }; }
      const v = N + 1; return { q: `${x}에 대한 이차식 ${iga(poly([[1, sup(x, 2)], [1, k + x], [N, '']]))} (${x} + ${a})(${x} + ${b}) (${a}, ${b}는 정수) 꼴로 인수분해되도록 하는 정수 ${k}의 최댓값은?`, a: num(v), n: v, d: [num(N), num(2 * Math.sqrt(N) | 0), num([...ks].sort((p, q) => q - p)[1]), num(ks.size), num(N + 2)], e: `${a}${b} = ${N}, ${k} = ${a} + ${b}<br>최대: ${a} = 1, ${b} = ${N} → ${k} = ${num(v)}` };
    } },
    // 인수 찾기 (기초)
    { min: 1, max: 2, f: (R, L) => {
      let u = R.int(L === 1 ? 1 : -6, 6), v = R.int(L === 1 ? 1 : -6, 6); if (u === 0) u = -1; if (v === 0) v = 7; if (v === u) v = u === 6 ? 1 : u + 1;
      const P = [1, -(u + v), u * v]; const ans = R.pick([u, v]);
      const ds = [-u, -v, u * v, -(u * v), u + v, -(u + v), 1, -1].filter(t => t !== u && t !== v).map(lin);
      return { q: `다음 중 ${polyX(P)}의 인수인 것은?`, a: lin(ans), d: ds, order: false, e: `${polyX(P)} = (${lin(u)})(${lin(v)})<br>인수: ${lin(ans)}` };
    } },
    // 인수분해 결과로 계수 구하기
    { min: 1, max: 3, f: (R, L) => {
      const m = L === 3 ? R.int(2, 3) : 1; let pp = R.nz(-6, 6), q = R.nz(-6, 6); if (L === 1) { pp = Math.abs(pp); q = Math.abs(q); }
      const C = pp * q, A = m * q + pp; const v = A + q;
      return { q: `${poly([[m, sup(x, 2)], [1, a + x], [C, '']])} = (${polyX([m, pp])})(${x} + ${b}) 일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(A - q), num(C + q), num(-v), num(pp + q + q), num(v + 1)], e: `상수항: ${paren(pp)}×${b} = ${num(C)} → ${b} = ${num(q)}<br>${a} = ${m}×${paren(q)} + ${paren(pp)} = ${num(A)}<br>${a} + ${b} = ${num(v)}` };
    } },
  ];

  /* ===== 4. 복소수 ===== */
  const U4 = [
    // 실수부분 · 허수부분
    { min: 1, max: 2, f: (R, L) => {
      const p = R.nz(-6, 6), q = R.nz(-6, 6); let zz = [p, q], show = cx(zz), pre = '';
      if (L === 2) { if (R.chance(.5)) { zz = [-q, p]; show = `${I}(${cx([p, q])})`; pre = `${show} = ${cx(zz)}<br>`; } else { const kk = R.int(2, 5); zz = [p, R.sign() * kk]; show = `${num(p)} ${zz[1] < 0 ? '−' : '+'} ${CM.sqrt('−' + kk * kk)}`; pre = `${CM.sqrt('−' + kk * kk)} = ${kk}${I} → ${cx(zz)}<br>`; } }
      const im = R.chance(.5);
      const v = im ? zz[1] : zz[0];
      return { q: `복소수 ${show}의 ${im ? '허수부분' : '실수부분'}은?`, a: num(v), d: [num(im ? zz[0] : zz[1]), num(-v), cx([0, zz[1]]), cx([0, -zz[1]]), num(v + 1)], order: false, e: `${pre}${im ? '허수부분' : '실수부분'}: ${num(v)}` };
    } },
    // 사칙연산
    (R, L) => {
      const p = R.nz(-5, 5), q = R.nz(-5, 5), r = R.nz(-4, 4), s = R.nz(-4, 4);
      const P = `(${cx([p, q])})`, Q = `(${cx([r, s])})`;
      if (L <= 2) { const sg = L === 1 ? 1 : -1; const w = [p + sg * r, q + sg * s]; return { q: `${P} ${sg > 0 ? '+' : '−'} ${eul(Q)} 계산하면?`, a: cx(w), d: [cx([p + sg * r, q - sg * s]), cx([p - sg * r, q + sg * s]), cx([w[0], -w[1]]), cx([w[1], w[0]]), cx([w[0] + 1, w[1]])], order: false, e: `실수부분: ${num(p)} ${sg > 0 ? '+' : '−'} ${paren(r)} = ${num(w[0])}<br>허수부분: ${num(q)} ${sg > 0 ? '+' : '−'} ${paren(s)} = ${num(w[1])}<br>= ${cx(w)}` }; }
      if (L === 3) { const w = cmul([p, q], [r, s]); return { q: `${P}${eul(Q)} 계산하면?`, a: cx(w), d: [cx([p * r + q * s, p * s + q * r]), cx([p * r, q * s]), cx([w[0], -w[1]]), cx([p * r + q * s, w[1]]), ...cxD(w)], order: false, e: `${num(p * r)} + ${paren(p * s)}${I} + ${paren(q * r)}${I} + ${paren(q * s)}${sup(I, 2)}<br>(${sup(I, 2)} = −1) = ${cx(w)}` }; }
      const W = [R.nz(-4, 4), R.nz(-4, 4)], Dv = [R.int(1, 3), R.nz(-3, 3)]; const N = cmul(W, Dv); const nn = Dv[0] ** 2 + Dv[1] ** 2;
      const cj = cx([Dv[0], -Dv[1]]); const top = cmul(N, [Dv[0], -Dv[1]]);
      const eDiv = `분모·분자에 (${cj}) 곱하기<br>${fr(cx(top), nn)} = ${cx(W)}`;
      if (L === 4) { return { q: `${fr(cx(N), cx(Dv))}${bat(tail(cx(Dv))).b ? '을' : '를'} 계산하면?`, a: cx(W), d: [cx(cmul(N, [Dv[0], -Dv[1]])), cx([W[0], -W[1]]), ...cxD(W)], order: false, e: eDiv }; }
      const sq = cpow([p, q], 2); const w = cadd(sq, W);
      return { q: `(${cx([p, q])})<sup>2</sup> + ${fr(cx(N), cx(Dv))}의 값은?`, a: cx(w), d: [cx(cadd([p * p + q * q, 2 * p * q], W)), cx(cadd(sq, [W[0], -W[1]])), cx(cadd([p * p - q * q, 0], W)), ...cxD(w)], order: false, e: `(${cx([p, q])})<sup>2</sup> = ${cx(sq)}, ${fr(cx(N), cx(Dv))} = ${cx(W)}<br>합: ${cx(w)}` };
    },
    // i의 거듭제곱
    (R, L) => {
      const pool = [[1, 0], [-1, 0], [0, 1], [0, -1], [0, 0], [1, 1], [1, -1], [-1, 1], [-1, -1], [2, 0], [-2, 0], [0, 2], [0, -2]];
      const out = (w, q, e) => ({ q, a: cx(w), d: R.shuffle(pool).map(cx), order: false, e: `${e}<br>= ${cx(w)}` });
      const red = n => `${sup(I, n)} = ${sup(I, n % 4 || 4)}`;
      if (L <= 2) { const n = L === 1 ? R.int(2, 8) : R.int(10, 60); return out(ipow(n), `${sup(I, n)}의 값은?`, `${n} = 4×${Math.floor(n / 4)} + ${n % 4} → ${red(n)}`); }
      if (L === 3) { const m = R.int(5, 40), n = R.int(5, 40); return out(cadd(ipow(m), ipow(n)), `${sup(I, m)} + ${sup(I, n)}의 값은?`, `${red(m)} = ${cx(ipow(m))}, ${red(n)} = ${cx(ipow(n))}`); }
      if (L === 4) { const n = R.int(5, 30); let w = [0, 0]; for (let t = 1; t <= n; t++) w = cadd(w, ipow(t)); const full = Math.floor(n / 4) * 4; return out(w, `${I} + ${sup(I, 2)} + ${sup(I, 3)} + … + ${sup(I, n)}의 값은?`, `연속한 4개씩의 합은 0 → ${sup(I, full)}까지 합 0${n > full ? `<br>남은 항: ${Array.from({ length: n - full }, (_, j) => sup(I, full + j + 1)).join(' + ')}` : ''}`); }
      if (R.chance(.5)) { const n = R.int(5, 40); return out(cadd(ipow(n), ipow(3 * n)), `${fr('1 + ' + I, '1 − ' + I)} = ${I} 임을 이용하여 (${fr('1 + ' + I, '1 − ' + I)})<sup>${n}</sup> + (${fr('1 − ' + I, '1 + ' + I)})<sup>${n}</sup>의 값을 구하면?`, `${fr('1 − ' + I, '1 + ' + I)} = −${I}<br>${sup(I, n)} + (−${I})<sup>${n}</sup> = ${cx(ipow(n))} + ${paren(0) && ''}(${cx(ipow(3 * n))})`); }
      const kk = R.int(2, 5); const w = cpow([1, 1], 2 * kk); const t = 2 ** kk;
      return { q: `(1 + ${I})<sup>${2 * kk}</sup>의 값은?`, a: cx(w), d: [cx([t, 0]), cx([-t, 0]), cx([0, t]), cx([0, -t]), cx([2 * kk, 0]), cx([0, 2 * kk])].filter(s => s !== cx(w)), order: false, e: `(1 + ${I})<sup>2</sup> = 2${I}<br>(2${I})<sup>${kk}</sup> = ${sup(2, kk)}×${sup(I, kk)} = ${cx(w)}` };
    },
    // 복소수가 서로 같을 조건
    (R, L) => {
      if (L === 1) { const p = R.nz(-4, 4), q = R.nz(-4, 4), cc = R.nz(-5, 5), d = R.nz(-5, 5); const v = cc + p + d - q; return { q: `등식 (${poly([[1, x], [-p, '']])}) + (${poly([[1, y], [q, '']])})${I} = ${cx([cc, d])} 를 만족시키는 실수 ${x}, ${y}에 대하여 ${x} + ${y}의 값은?`, a: num(v), n: v, d: [num(cc + d), num(cc - p + d + q), num(-v), num(cc + p - d + q)], e: `${poly([[1, x], [-p, '']])} = ${num(cc)}, ${poly([[1, y], [q, '']])} = ${num(d)}<br>${x} = ${num(cc + p)}, ${y} = ${num(d - q)} → ${x} + ${y} = ${num(v)}` }; }
      if (L === 2) { const xs = R.nz(-5, 5), ys = R.nz(-5, 5); const v = xs * ys; return { q: `등식 (${x} + ${y}) + (${x} − ${y})${I} = ${cx([xs + ys, xs - ys])} 를 만족시키는 실수 ${x}, ${y}에 대하여 ${x}${y}의 값은?`, a: num(v), n: v, d: [num(-v), num(xs + ys), num(xs - ys), num((xs + ys) * (xs - ys))], e: `${x} + ${y} = ${num(xs + ys)}, ${x} − ${y} = ${num(xs - ys)}<br>${x} = ${num(xs)}, ${y} = ${num(ys)} → ${x}${y} = ${num(v)}` }; }
      if (L === 3) { const xs = R.nz(-4, 4), ys = R.nz(-4, 4); const p = 2 * xs + ys, q = xs - ys; const v = xs + ys; return { q: `등식 (2 + ${I})${x} + (1 − ${I})${y} = ${cx([p, q])} 를 만족시키는 실수 ${x}, ${y}에 대하여 ${x} + ${y}의 값은?`, a: num(v), n: v, d: [num(xs - ys), num(-v), num(p + q), num(xs * ys), num(p)], e: `(2${x} + ${y}) + (${x} − ${y})${I} = ${cx([p, q])}<br>2${x} + ${y} = ${num(p)}, ${x} − ${y} = ${num(q)} → ${x} = ${num(xs)}, ${y} = ${num(ys)}<br>${x} + ${y} = ${num(v)}` }; }
      if (L === 4) { const xs = R.nz(-5, 5); let ys = R.nz(-5, 5); if ((xs + ys) % 2) ys = ys + (ys > 0 ? -1 : 1) || (xs > 0 ? xs + 2 : xs - 2); if ((xs + ys) % 2 || ys === 0) ys = xs + 2; const w = [(xs + ys) / 2, (ys - xs) / 2]; const v = xs * ys; return { q: `등식 ${fr(x, '1 + ' + I)} + ${fr(y, '1 − ' + I)} = ${cx(w)} 를 만족시키는 실수 ${x}, ${y}에 대하여 ${x}${y}의 값은?`, a: num(v), n: v, d: [num(-v), num(xs + ys), num(w[0] * w[1]), num(xs - ys), num(v + 2)], e: `통분: ${fr(`${x}(1 − ${I}) + ${y}(1 + ${I})`, 2)} = ${cx(w)}<br>${x} + ${y} = ${num(xs + ys)}, −${x} + ${y} = ${num(ys - xs)} → ${x} = ${num(xs)}, ${y} = ${num(ys)}<br>${x}${y} = ${num(v)}` }; }
      const kk = R.pick([2, 3]), p = R.nz(-4, 4), q = R.nz(-4, 4); const w = [(1 + kk) * p, (1 - kk) * q];
      return { q: `복소수 ${z}에 대하여 ${z} + ${kk}${zb} = ${cx(w)} 일 때, 복소수 ${z}는? (단, ${zb}는 ${z}의 켤레복소수)`, a: cx([p, q]), d: [cx([p, -q]), cx([-p, q]), cx([w[0], w[1]]), cx([p, (1 + kk) * q]), cx([q, p]), cx([-p, -q])], order: false, e: `${z} = ${a} + ${b}${I}: (${a} + ${b}${I}) + ${kk}(${a} − ${b}${I}) = ${1 + kk}${a} − ${kk - 1 === 1 ? '' : kk - 1}${b}${I}<br>${1 + kk}${a} = ${num(w[0])}, −${kk - 1 === 1 ? '' : kk - 1}${b} = ${num(w[1])} → ${a} = ${num(p)}, ${b} = ${num(q)}<br>${z} = ${cx([p, q])}` };
    },
    // 켤레복소수
    (R, L) => {
      const p = R.nz(-5, 5), q = R.nz(-5, 5); const Z = cx([p, q]);
      if (L === 1) return { q: `복소수 ${Z}의 켤레복소수는?`, a: cx([p, -q]), d: [cx([-p, q]), cx([-p, -q]), cx([q, p]), Z, cx([q, -p])], order: false, e: `허수부분의 부호만 바꾸기<br>${cx([p, -q])}` };
      const ZB = `(단, ${zb}는 ${z}의 켤레복소수)`;
      if (L === 2) { if (R.chance(.5)) return { q: `${z} = ${Z} 일 때, ${z} + ${zb}의 값은? ${ZB}`, a: num(2 * p), n: 2 * p, d: [cx([0, 2 * q]), num(-2 * p), num(2 * q), cx([2 * p, 2 * q]), num(p)], order: false, e: `(${Z}) + (${cx([p, -q])})<br>= ${num(2 * p)}` }; return { q: `${z} = ${Z} 일 때, ${z} − ${zb}의 값은? ${ZB}`, a: cx([0, 2 * q]), d: [cx([0, -2 * q]), num(2 * p), num(2 * q), cx([2 * p, 0]), cx([0, q])], order: false, e: `(${Z}) − (${cx([p, -q])})<br>= ${cx([0, 2 * q])}` }; }
      if (L === 3) { const v = p * p + q * q; return { q: `${z} = ${Z} 일 때, ${z}${zb}의 값은? ${ZB}`, a: num(v), n: v, d: [num(p * p - q * q), num(q * q - p * p), num((p + q) ** 2), num(2 * p * q), num(-v)], e: `(${Z})(${cx([p, -q])})<br>= ${paren(p)}<sup>2</sup> + ${paren(q)}<sup>2</sup> = ${num(v)}` }; }
      if (L === 4) {
        if (R.chance(.5)) { const v = 2 * (p * p - q * q); return { q: `${z} = ${Z} 일 때, ${sup(z, 2)} + ${sup(zb, 2)}의 값은? ${ZB}`, a: num(v), n: v, d: [num(2 * (p * p + q * q)), num(-v), num(p * p - q * q), num(4 * p * q), num(v + 2)], e: `${sup(z, 2)} + ${sup(zb, 2)} = (${z} + ${zb})<sup>2</sup> − 2${z}${zb}<br>= ${paren(2 * p)}<sup>2</sup> − 2×${p * p + q * q} = ${num(v)}` }; }
        const v = (p + 1) ** 2 + q * q; return { q: `${z} = ${Z} 일 때, (${z} + 1)(${zb} + 1)의 값은? ${ZB}`, a: num(v), n: v, d: [num(p * p + q * q + 1), num((p + 1) ** 2 - q * q), num(p * p + q * q), num(v + 2 * p), num(-v)], e: `${z}${zb} + (${z} + ${zb}) + 1<br>= ${p * p + q * q} + ${paren(2 * p)} + 1 = ${num(v)}` };
      }
      const pp = R.nz(-4, 4), qq = R.int(1, 4);
      return { q: `복소수 ${z}에 대하여 ${z} + ${zb} = ${num(2 * pp)}, ${z}${zb} = ${pp * pp + qq * qq} 일 때, 허수부분이 양수인 ${z}는? ${ZB}`, a: cx([pp, qq]), d: [cx([pp, -qq]), cx([-pp, qq]), cx([2 * pp, qq]), cx([qq, pp]), cx([pp, qq * qq]), cx([-pp, -qq])], order: false, e: `${z} = ${a} + ${b}${I}: 2${a} = ${num(2 * pp)}, ${sup(a, 2)} + ${sup(b, 2)} = ${pp * pp + qq * qq}<br>${a} = ${num(pp)}, ${b} = ${qq}<br>${z} = ${cx([pp, qq])}` };
    },
    // 음수의 제곱근
    (R, L) => {
      const S = t => CM.sqrt('−' + t), P = t => CM.sqrt(t);
      if (L === 1) { const kk = R.int(2, 9); return { q: `${eul(S(kk * kk))} ${I}를 사용하여 나타내면?`, a: kk + I, d: ['−' + kk + I, String(kk), '−' + kk, kk * kk + I, P(kk) + I], order: false, e: `${S(kk * kk)} = ${P(kk * kk)}${I}<br>= ${kk}${I}` }; }
      if (L === 2) { const s = R.int(2, 4), t = R.pick([2, 3, 5, 6, 7]); const m = s * s * t; return { q: `${eul(S(m))} ${I}를 사용하여 간단히 나타내면?`, a: rootStr(s, t) + I, d: ['−' + rootStr(s, t) + I, rootStr(s, t), '−' + rootStr(s, t), rootStr(t, s) + I, rootStr(s * s, t) + I, P(t) + I], order: false, e: `${S(m)} = ${P(m)}${I} = ${P(`${s * s}×${t}`)}${I}<br>= ${rootStr(s, t)}${I}` }; }
      if (L === 3) { const t = R.pick([2, 3, 5]), u = R.int(1, 3), v = R.int(2, 4); const A = t * u * u, B = t * v * v; const w = t * u * v; return { q: `${S(A)} × ${S(B)}의 값은?`, a: '−' + w, d: [String(w), w + I, '−' + w + I, String(A * B), '−' + A * B], order: false, e: `${P(A)}${I} × ${P(B)}${I} = ${P(A * B)}×${sup(I, 2)}<br>= ${w}×(−1) = −${w}` }; }
      const t = R.pick([2, 3, 5]), u = R.int(2, 4); const A = t * u * u;
      if (L === 4) { if (R.chance(.5)) return { q: `${fr(P(A), S(t))}의 값은?`, a: '−' + u + I, d: [u + I, String(u), '−' + u, u * u + I, '−' + u * u + I], order: false, e: `${fr(P(A), P(t) + I)} = ${fr(u, I)} = ${fr(u + I, sup(I, 2))}<br>= −${u}${I}` }; return { q: `${fr(S(A), P(t))}의 값은?`, a: u + I, d: ['−' + u + I, String(u), '−' + u, u * u + I, '−' + u * u], order: false, e: `${fr(P(A) + I, P(t))} = ${P(u * u)}${I}<br>= ${u}${I}` }; }
      const t2 = R.pick([2, 3]), v = R.int(1, 3), w = R.int(2, 3); const re = -(t2 * v * w); const im = -u;
      return { q: `${S(t2 * v * v)} × ${S(t2 * w * w)} + ${fr(P(A), S(t))}의 값은?`, a: cx([re, im]), d: [cx([-re, im]), cx([re, -im]), cx([-re, -im]), cx([im, re]), cx([re, 0]), cx([0, im])], order: false, e: `${S(t2 * v * v)} × ${S(t2 * w * w)} = −${P(t2 * t2 * v * v * w * w)} = ${num(re)}<br>${fr(P(A), S(t))} = ${fr(u, I)} = −${u}${I}<br>= ${cx([re, im])}` };
    },
    // 순허수 · 실수가 될 조건
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const p = R.nz(-5, 5); let q = R.nz(-5, 5); if (p + q === 0) q++; if (q === 0) q = 2; return { q: `복소수 (${poly([[1, x], [-p, '']])}) + (${poly([[1, x], [q, '']])})${I}가 순허수가 되도록 하는 실수 ${x}의 값은?`, a: num(p), n: p, d: [num(-p), num(-q), num(q), num(p + q), num(p - q)], e: `실수부분 ${poly([[1, x], [-p, '']])} = 0, 허수부분 ≠ 0<br>${x} = ${num(p)} (이때 허수부분 ${num(p + q)} ≠ 0)` }; }
      const r1 = R.nz(-4, 4); let r2 = R.nz(-4, 4); if (r2 === r1) r2 = -r1; let s = R.nz(-4, 4); if (s === r1 || s === r2) s = 5;
      const Re = polyX([1, -(r1 + r2), r1 * r2]), Im = polyX([1, -(r1 + s), r1 * s]);
      const Z = `(${Re}) + (${Im})${I}`;
      if (L === 4 && R.chance(.5)) { const v = r1 + s; return { q: `복소수 ${Z}가 실수가 되도록 하는 모든 실수 ${x}의 값의 합은?`, a: num(v), n: v, d: [num(r1 + r2), num(-v), num(r1 * s), num(r2 + s)], e: `허수부분 = 0: ${fac([[1, -r1], [1, -s]])} = 0<br>${x} = ${num(r1)} 또는 ${num(s)} → 합 ${num(v)}` }; }
      const e = `실수부분 = 0: ${fac([[1, -r1], [1, -r2]])} = 0 → ${x} = ${num(r1)} 또는 ${num(r2)}<br>허수부분 ${fac([[1, -r1], [1, -s]])} ≠ 0 → ${x} ≠ ${num(r1)}<br>${x} = ${num(r2)}`;
      return { q: L === 5 ? `복소수 ${z} = ${Z}에 대하여 ${sup(z, 2)}이 음의 실수가 되도록 하는 실수 ${x}의 값은?` : `복소수 ${Z}가 순허수가 되도록 하는 실수 ${x}의 값은?`, a: num(r2), n: r2, d: [num(r1), num(s), num(-r2), num(r1 + r2), num(-s)], e: (L === 5 ? `${sup(z, 2)} &lt; 0 ⇔ ${z}는 순허수<br>` : '') + e };
    } },
    // 복소수 대입
    { min: 3, max: 5, f: (R, L) => {
      const p = R.nz(-3, 3), q = R.int(1, 3); const w0 = [p, q];
      if (L === 3) { const A = R.nz(-4, 4), B = R.nz(-5, 5); const w = cev([1, A, B], w0); const sq = cpow(w0, 2); const wc = cev([1, A, B], [p, -q]); return { q: `${x} = ${cx(w0)} 일 때, ${polyX([1, A, B])}의 값은?`, a: cx(w), d: [cx(wc) === cx(w) ? cx([w[0] + 2, w[1]]) : cx(wc), cx(cadd(w, [2 * q * q, 0])), ...cxD(w)], order: false, e: `${sup(x, 2)} = ${cx(sq)}<br>(${cx(sq)}) + ${cm(A)}(${cx(w0)}) + ${paren(B)} = ${cx(w)}` }; }
      if (L === 4) { const C = R.int(-6, 10); const v = C - p * p - q * q; return { q: `${x} = ${cx(w0)} 일 때, ${polyX([1, -2 * p, C])}의 값은?`, a: num(v), n: v, d: [num(C + p * p + q * q), num(C - p * p + q * q), num(-v), cx([v, 2]), num(C)], e: `${lin(p)} = ${cx([0, q])} 양변 제곱: ${polyX([1, -2 * p, p * p + q * q])} = 0<br>${polyX([1, -2 * p, C])} = 0 + ${paren(C - p * p - q * q)} = ${num(v)}` }; }
      const A = R.nz(-3, 3), B = R.nz(-4, 4), C = R.nz(-5, 5); const w = cev([1, A, B, C], w0);
      const sq = cpow(w0, 2), cu = cpow(w0, 3);
      return { q: `${x} = ${cx(w0)} 일 때, ${polyX([1, A, B, C])}의 값은?`, a: cx(w), d: [cx(cev([1, A, B, C], [p, -q])), ...cxD(w)], order: false, e: `${sup(x, 2)} = ${cx(sq)}, ${sup(x, 3)} = ${cx(cu)}<br>(${cx(cu)}) + ${cm(A)}(${cx(sq)}) + ${cm(B)}(${cx(w0)}) + ${paren(C)}<br>= ${cx(w)}` };
    } },
    // 개념
    { min: 1, max: 3, f: (R) => {
      const T = [[`${sup(I, 2)} = −1 이다.`, `${I}의 정의`], ['실수는 복소수이다.', `${a} + 0${I} 꼴`], [`3${I}는 순허수이다.`, `실수부분 0, 허수부분 3`], [`복소수 2 − 3${I}의 켤레복소수는 2 + 3${I}이다.`, '허수부분 부호만 바꿈'], [`${sup(I, 4)} = 1 이다.`, `(${sup(I, 2)})<sup>2</sup> = 1`], [`${CM.sqrt('−4')} = 2${I} 이다.`, `${CM.sqrt(4)}${I} = 2${I}`]];
      const F = [[`${CM.sqrt('−2')} × ${CM.sqrt('−3')} = ${CM.sqrt(6)} 이다.`, `${CM.sqrt(2)}${I}×${CM.sqrt(3)}${I} = −${CM.sqrt(6)}`], ['순허수는 실수이다.', '순허수는 허수'], [`복소수 3 + 2${I}의 허수부분은 2${I}이다.`, '허수부분은 2'], [`${sup(I, 3)} = ${I} 이다.`, `${sup(I, 3)} = −${I}`], ['0은 복소수가 아니다.', `0 = 0 + 0${I} 복소수`], [`2 + ${I} &gt; 1 + ${I} 이다.`, '허수는 대소 비교 불가']];
      return TF(R, T, F, R.chance(.4));
    } },
  ];

  /* ===== 5. 이차방정식 ===== */
  const rootPM = (p, inner, isI) => `${x} = ${p === 0 ? '' : num(p) + ' '}±${p === 0 ? '' : ' '}${inner}${isI ? I : ''}`;
  const U5 = [
    // 인수분해로 풀기
    { min: 1, max: 3, f: (R, L) => {
      let u = R.nz(-6, 6), v = R.nz(-6, 6); if (v === u) v = u === 6 ? -6 : u + 1; if (v === 0) v = 3;
      if (L <= 2) {
        const show = L === 1 ? `(${lin(u)})(${lin(v)}) = 0` : eq0([1, -(u + v), u * v]);
        const ds = [[-u, -v], [u, -v], [-u, v], [u + v, u * v], [u * v, 1]].filter(([p, q]) => twoRoots(p, q) !== twoRoots(u, v)).map(([p, q]) => twoRoots(p, q));
        return { q: `이차방정식 ${show}의 해는?`, a: twoRoots(u, v), d: ds, order: false, e: `(${lin(u)})(${lin(v)}) = 0<br>${twoRoots(u, v)}` };
      }
      const m = R.int(2, 3); let n = R.nz(-5, 5); if (n % m === 0) n += n > 0 ? 1 : -1;
      const E = fexp([[m, -n], [1, -v]]); const fs = (p, q) => { const [A, B] = [p, q].sort((s, t) => s[0] / s[1] - t[0] / t[1]); return `${x} = ${frac(A[0], A[1])} 또는 ${x} = ${frac(B[0], B[1])}`; };
      return { q: `이차방정식 ${eq0(E)}의 해는?`, a: fs([n, m], [v, 1]), d: [fs([-n, m], [-v, 1]), fs([n, m], [-v, 1]), fs([-n, m], [v, 1]), fs([m, n], [v, 1]), fs([n, 1], [v, 1])], order: false, e: `(${polyX([m, -n])})(${lin(v)}) = 0<br>${fs([n, m], [v, 1])}` };
    } },
    // 허근 · 근의 공식
    { min: 2, max: 5, f: (R, L) => {
      if (L === 2) { const kk = R.int(2, 6); return { q: `이차방정식 ${eq0([1, 0, kk * kk])}의 해는?`, a: rootPM(0, kk, true), d: [rootPM(0, kk, false), `${x} = ${kk}${I}`, rootPM(0, kk * kk, true), rootPM(0, CM.sqrt(kk), true), `${x} = ${num(-kk * kk)}`], order: false, e: `${sup(x, 2)} = ${num(-kk * kk)}<br>${x} = ±${CM.sqrt('−' + kk * kk)} = ±${kk}${I}` }; }
      const p = R.nz(-4, 4);
      if (L === 3) { const q = R.int(1, 4); const E = [1, -2 * p, p * p + q * q]; const qs_ = q === 1 ? '' : q; return { q: `이차방정식 ${eq0(E)}의 해는?`, a: rootPM(p, qs_, true), d: [rootPM(-p, qs_, true), rootPM(p, q, false), rootPM(q, Math.abs(p) === 1 ? '' : Math.abs(p), true), rootPM(p, 2 * q, true), rootPM(2 * p, qs_, true)], order: false, e: `${x} = ${num(p)} ± ${CM.sqrt(`${paren(p)}<sup>2</sup> − ${p * p + q * q}`)} = ${num(p)} ± ${CM.sqrt(num(-q * q))}<br>${rootPM(p, qs_, true)}` }; }
      const t = R.pick([2, 3, 5, 6, 7]); const m = L === 5 ? R.int(2, 3) : 1; const E = psc([1, -2 * p, p * p + t], m);
      return { q: `이차방정식 ${eq0(E)}의 해는?`, a: rootPM(p, CM.sqrt(t), true), d: [rootPM(-p, CM.sqrt(t), true), rootPM(p, CM.sqrt(t), false), rootPM(p, t, true), rootPM(2 * p, CM.sqrt(t), true), rootPM(p, CM.sqrt(t + p * p), true)], order: false, e: `${m > 1 ? `양변 ÷ ${m}: ${eq0([1, -2 * p, p * p + t])}<br>` : ''}${x} = ${num(p)} ± ${CM.sqrt(`${p * p} − ${p * p + t}`)} = ${num(p)} ± ${CM.sqrt('−' + t)}<br>${rootPM(p, CM.sqrt(t), true)}` };
    } },
    // 판별식으로 근 판별
    { min: 1, max: 3, f: (R, L) => {
      const mk = tp => {
        const lead = L === 3 ? R.int(1, 3) : 1;
        if (tp === 1) { const r = R.nz(-5, 5); return psc([1, -2 * r, r * r], lead); }
        for (let i = 0; i < 200; i++) { const B = R.int(-8, 8), C = R.nz(-9, 12); const D = B * B - 4 * lead * C; if ((tp === 0 && D > 0) || (tp === 2 && D < 0)) return [lead, B, C]; }
        return tp === 0 ? [1, 0, -4] : [1, 0, 3];
      };
      const tp = R.int(0, 2); const desc = ['서로 다른 두 실근을 갖는', '중근을 갖는', '서로 다른 두 허근을 갖는'][tp];
      const others = [0, 1, 2].filter(t => t !== tp);
      const ds = []; for (let i = 0; i < 6; i++) ds.push(eq0(mk(others[i % 2])));
      const A = mk(tp); const D = A[1] * A[1] - 4 * A[0] * A[2];
      return { q: `다음 이차방정식 중 ${desc} 것은?`, a: eq0(A), d: ds, order: false, e: `${eq0(A)}<br>${DD} = ${paren(A[1])}<sup>2</sup> − 4×${A[0]}×${paren(A[2])} = ${num(D)}<br>${DD} ${D > 0 ? '&gt;' : D === 0 ? '=' : '&lt;'} 0 → ${['서로 다른 두 실근', '중근', '서로 다른 두 허근'][tp]}` };
    } },
    // 판별식과 미지수
    { min: 2, max: 5, f: (R, L) => {
      const p = R.nz(-4, 4);
      if (L === 2) { const v = p * p; return { q: `이차방정식 ${poly([[1, sup(x, 2)], [-2 * p, x], [1, k]])} = 0 이 중근을 가질 때, 상수 ${k}의 값은?`, a: num(v), n: v, d: [num(2 * p), num(-v), num(4 * p * p), num(Math.abs(p)), num(v + 1)], e: `${D4} = ${paren(-p)}<sup>2</sup> − ${k} = 0<br>${k} = ${num(v)}` }; }
      if (L === 3) { const v = p * p; const tp = R.int(0, 1); const E = poly([[1, sup(x, 2)], [2 * p, x], [1, k]]) + ' = 0'; const opts = [`${k} &gt; ${v}`, `${k} &lt; ${v}`, `${k} ≥ ${v}`, `${k} ≤ ${v}`, `${k} &gt; ${num(-v)}`, `${k} &lt; ${num(2 * p)}`, `${k} &gt; ${num(2 * p)}`];
        return { q: `이차방정식 ${E} 이 ${tp ? '서로 다른 두 허근' : '서로 다른 두 실근'}을 갖도록 하는 실수 ${k}의 값의 범위는?`, a: opts[tp ? 0 : 1], d: opts.filter((_, i) => i !== (tp ? 0 : 1)), order: false, e: `${D4} = ${paren(p)}<sup>2</sup> − ${k} ${tp ? '&lt;' : '&gt;'} 0<br>${opts[tp ? 0 : 1]}` }; }
      if (L === 4) { const kk = R.nz(-4, 4); const B = 2 * p * kk + p * p; const cst = B === 0 ? '' : ` ${B < 0 ? '−' : '+'} ${Math.abs(B)}`; return { q: `이차방정식 ${sup(x, 2)} + 2(${k} ${p < 0 ? '−' : '+'} ${Math.abs(p)})${x} + ${sup(k, 2)}${cst} = 0 이 중근을 가질 때, 상수 ${k}의 값은?`, a: num(kk), n: kk, d: [num(-kk), num(kk + p), num(kk - p), num(2 * kk), num(B)], e: `${D4} = (${k} ${p < 0 ? '−' : '+'} ${Math.abs(p)})<sup>2</sup> − (${sup(k, 2)}${cst}) = 0<br>${num(2 * p)}${k} ${p * p - B < 0 ? '−' : '+'} ${Math.abs(p * p - B)} = 0 → ${k} = ${num(kk)}` }; }
      const aa = R.int(1, 4); const B = R.int(-6, 6); const v = Math.floor((aa * aa - B) / (2 * aa)); const cst = B === 0 ? '' : ` ${B < 0 ? '−' : '+'} ${Math.abs(B)}`;
      return { q: `이차방정식 ${sup(x, 2)} + 2(${k} − ${aa})${x} + ${sup(k, 2)}${cst} = 0 이 실근을 갖도록 하는 정수 ${k}의 최댓값은?`, a: num(v), n: v, d: [num(v + 1), num(v - 1), num(-v), num(v + 2), num(v - 2)], e: `${D4} = (${k} − ${aa})<sup>2</sup> − (${sup(k, 2)}${cst}) ≥ 0<br>−${2 * aa}${k} + ${num(aa * aa - B)} ≥ 0 → ${k} ≤ ${frac(aa * aa - B, 2 * aa)}<br>최댓값 ${num(v)}` };
    } },
    // 근과 계수의 관계
    (R, L) => {
      const lead = L === 2 ? R.int(2, 3) : 1; const B = R.nz(-6, 6), C = R.nz(-6, 6);
      const E = eq0([lead, B, C]); const S = Qr(-B, lead), P = Qr(C, lead);
      const head = `이차방정식 ${E}의 두 근을 ${al}, ${be}라 할 때,`;
      const base = `${al} + ${be} = ${qf(S)}, ${al}${be} = ${qf(P)}`;
      const out = (expr, v, ds, how) => ({ q: `${head} ${expr}의 값은?`, a: qf(v), d: ds.map(qf), order: false, n: v[1] === 1 ? v[0] : undefined, e: `${base}${how ? '<br>' + how : ''}<br>${expr} = ${qf(v)}` });
      const S2 = qm(S, S);
      if (L <= 2) return R.chance(.5) ? out(`${al} + ${be}`, S, L === 1 ? [Qr(B), P, Qr(-C), Qr(B + 1), Qr(-B + 1)] : [Qr(B, lead), Qr(-B), Qr(lead, -B), P, Qr(-C, lead)]) : out(`${al}${be}`, P, L === 1 ? [Qr(-C), S, Qr(B), Qr(C + 1), Qr(C - 1)] : [Qr(-C, lead), Qr(C), Qr(lead, C), S, Qr(B, lead)]);
      const t = L === 3 ? 0 : L === 4 ? R.pick([1, 2, 3]) : R.pick([4, 5]);
      if (t === 0) return out(`${sup(al, 2)} + ${sup(be, 2)}`, qs(S2, qm(P, Qr(2))), [qa(S2, qm(P, Qr(2))), qs(S2, P), S2, qs(Qr(0), qa(S2, qm(P, Qr(2)))), qs(S2, qm(P, Qr(4)))], `= (${al} + ${be})<sup>2</sup> − 2${al}${be} = ${qp(S)}<sup>2</sup> − 2×${qp(P)}`);
      if (t === 1) return out(`${fr(1, al)} + ${fr(1, be)}`, qd(S, P), [qd(P, S), qd(qs(Qr(0), S), P), qm(S, P), qd(S, qs(Qr(0), P)), qd(Qr(1), S)], `= ${fr(`${al} + ${be}`, `${al}${be}`)} = ${fr(qf(S), qf(P))}`);
      if (t === 2) return out(`(${al} − ${be})<sup>2</sup>`, qs(S2, qm(P, Qr(4))), [qs(S2, qm(P, Qr(2))), qa(S2, qm(P, Qr(4))), S2, qs(S2, P), qs(qm(P, Qr(4)), S2)], `= (${al} + ${be})<sup>2</sup> − 4${al}${be} = ${qp(S)}<sup>2</sup> − 4×${qp(P)}`);
      if (t === 3) return out(`(${al} + 1)(${be} + 1)`, qa(qa(P, S), Qr(1)), [qa(P, S), qa(qs(P, S), Qr(1)), qa(P, Qr(1)), qa(qa(P, S), Qr(2)), qs(qa(P, Qr(1)), S)], `= ${al}${be} + (${al} + ${be}) + 1 = ${qf(P)} + ${qp(S)} + 1`);
      if (t === 4) { const S3 = qm(S2, S); return out(`${sup(al, 3)} + ${sup(be, 3)}`, qs(S3, qm(Qr(3), qm(P, S))), [qa(S3, qm(Qr(3), qm(P, S))), qs(S3, qm(P, S)), S3, qs(S3, qm(Qr(3), P)), qs(qm(Qr(3), qm(P, S)), S3)], `= (${al} + ${be})<sup>3</sup> − 3${al}${be}(${al} + ${be}) = ${qp(S)}<sup>3</sup> − 3×${qp(P)}×${qp(S)}`); }
      const N = qs(S2, qm(P, Qr(2)));
      return out(`${fr(be, al)} + ${fr(al, be)}`, qd(N, P), [N, qd(qa(S2, qm(P, Qr(2))), P), qd(S2, P), qd(P, N), qd(qs(S2, P), P)], `${sup(al, 2)} + ${sup(be, 2)} = ${qf(N)} → ${fr(`${sup(al, 2)} + ${sup(be, 2)}`, `${al}${be}`)} = ${fr(qf(N), qf(P))}`);
    },
    // 두 수를 근으로 하는 이차방정식
    { min: 2, max: 5, f: (R, L) => {
      const ask = `${sup(x, 2)}의 계수가 1인 이차방정식은?`;
      const ef = (S, P, pre) => `${pre ? pre + '<br>' : ''}두 근의 합 ${num(S)}, 곱 ${num(P)}<br>${eq0([1, -S, P])}`;
      const mkD = (S, P) => [[1, S, P], [1, -S, -P], [1, S, -P], [1, -P, S], [1, -S, P + 1], [1, -S - 1, P]].filter(cf => !(cf[1] === -S && cf[2] === P)).map(eq0);
      if (L === 2) { let u = R.nz(-6, 6), v = R.nz(-6, 6); if (u === v) v = -v; const S = u + v, P = u * v; return { q: `두 수 ${num(u)}, ${eul(num(v))} 근으로 하고 ${ask}`, a: eq0([1, -S, P]), d: mkD(S, P), order: false, e: ef(S, P) }; }
      if (L === 3) { const p = R.nz(-4, 4), q = R.int(1, 4); const S = 2 * p, P = p * p + q * q; const r1 = cx([p, q]), r2 = cx([p, -q]); return { q: `두 수 ${r1}, ${eul(r2)} 근으로 하고 ${ask}`, a: eq0([1, -S, P]), d: [[1, S, P], [1, -S, p * p - q * q], [1, S, p * p - q * q], [1, -p, P], [1, -S, -P]].map(eq0), order: false, e: ef(S, P) }; }
      const B = R.nz(-5, 5), C = R.nz(-6, 6); const S = -B, P = C; const head = `이차방정식 ${eq0([1, B, C])}의 두 근을 ${al}, ${be}라 할 때,`;
      const pre = `${al} + ${be} = ${num(S)}, ${al}${be} = ${num(P)}`;
      if (L === 4) { const kk = R.nz(-3, 3); const S2 = S + 2 * kk, P2 = P + kk * S + kk * kk; const ks = `${num(Math.abs(kk))}`, op = kk < 0 ? '−' : '+'; return { q: `${head} ${al} ${op} ${ks}, ${be} ${op} ${eul(ks)} 두 근으로 하고 ${ask}`, a: eq0([1, -S2, P2]), d: [[1, -(S + kk), P + kk], [1, S2, P2], [1, -S2, P + kk * kk], [1, -S2, -P2], [1, -(S + kk), P2]].map(eq0), order: false, e: ef(S2, P2, `${pre}<br>합 = ${num(S)} + ${paren(2 * kk)}, 곱 = ${num(P)} + ${paren(kk)}×${paren(S)} + ${kk * kk}`) }; }
      if (R.chance(.5)) return { q: `${head} ${al} + ${be}, ${al}${be}를 두 근으로 하고 ${ask}`, a: eq0([1, -(S + P), S * P]), d: [[1, S + P, S * P], [1, -(S + P), -S * P], [1, -(S - P), S * P], [1, -S, P], [1, S - P, -S * P]].map(eq0), order: false, e: ef(S + P, S * P, pre) };
      return { q: `${head} ${sup(al, 2)}, ${sup(be, 2)}을 두 근으로 하고 ${ask}`, a: eq0([1, -(S * S - 2 * P), P * P]), d: [[1, -(S * S), P * P], [1, S * S - 2 * P, P * P], [1, -(S * S + 2 * P), P * P], [1, -(S * S - 2 * P), 2 * P], [1, -S, P]].map(eq0), order: false, e: ef(S * S - 2 * P, P * P, `${pre}<br>${sup(al, 2)} + ${sup(be, 2)} = ${paren(S)}<sup>2</sup> − 2×${paren(P)}, ${sup(al, 2)}${sup(be, 2)} = ${paren(P)}<sup>2</sup>`) };
    } },
    // 한 근이 주어질 때
    (R, L) => {
      if (L <= 2) {
        const r = R.nz(-5, 5); let s = R.nz(-5, 5); if (s === r) s = -s; const C = r * s, A = -(r + s);
        const E = `${poly([[1, sup(x, 2)], [1, a + x], [C, '']])} = 0`;
        if (L === 1) return { q: `이차방정식 ${E}의 한 근이 ${num(r)}일 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(s), num(r), num(C)], e: `${x} = ${num(r)} 대입: ${r * r} + ${ka(r)} + ${paren(C)} = 0<br>${a} = ${num(A)}` };
        return { q: `이차방정식 ${E}의 한 근이 ${num(r)}일 때, 다른 한 근은?`, a: num(s), n: s, d: [num(-s), num(-r), num(A), num(C)], e: `두 근의 곱 = ${num(C)}<br>${num(r)} × (다른 근) = ${num(C)} → ${num(s)}` };
      }
      const p = R.nz(-4, 4), q = R.int(1, 4); const A = -2 * p;
      const E = `${poly([[1, sup(x, 2)], [1, a + x], [1, b]])} = 0`;
      if (L === 3) { const Bv = p * p + q * q; const v = A + Bv; return { q: `이차방정식 ${E}의 한 근이 ${cx([p, q])}일 때, 실수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(-A + Bv), num(A + p * p - q * q), num(-v), num(A * Bv), num(p + q)], e: `다른 근 ${cx([p, -q])}<br>합 ${num(2 * p)} = −${a}, 곱 ${Bv} = ${b}<br>${a} + ${b} = ${num(A)} + ${Bv} = ${num(v)}` }; }
      if (L === 4) { const N = p * p + q * q; const v = A * N; return { q: `이차방정식 ${E}의 한 근이 ${fr(N, cx([p, -q]))}일 때, 실수 ${a}, ${b}에 대하여 ${a}${b}의 값은?`, a: num(v), n: v, d: [num(-v), num(A + N), num(A * (p * p - q * q)), num(2 * v), num(N - A)], e: `${fr(N, cx([p, -q]))} = ${cx([p, q])}, 다른 근 ${cx([p, -q])}<br>${a} = ${num(A)}, ${b} = ${N}<br>${a}${b} = ${num(v)}` }; }
      const pairs = [[2, 3], [3, 8], [4, 15], [5, 24]];
      if (R.chance(.5)) { const [pp, kk] = R.pick(pairs); const sg = R.sign(); const P0 = sg * pp; const Av = -2 * P0, Bv = pp * pp - kk; const v = Av + Bv; const rr = `${num(P0)} + ${rt(kk)}`; return { q: `이차방정식 ${E}의 한 근이 ${fr(1, `${num(P0)} − ${rt(kk)}`)}일 때, 유리수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(-Av + Bv), num(Av - Bv), num(-v), num(Av + pp * pp + kk), num(Av)], e: `유리화: 한 근 ${rr}, 다른 근 ${num(P0)} − ${rt(kk)}<br>${a} = −(${num(2 * P0)}) = ${num(Av)}, ${b} = ${pp * pp} − ${kk} = ${Bv}<br>${a} + ${b} = ${num(v)}` }; }
      const t = R.pick([2, 3, 5, 6, 7]); const Bv = p * p - t; const v = A + Bv;
      return { q: `이차방정식 ${E}의 한 근이 ${num(p)} + ${CM.sqrt(t)}일 때, 유리수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(v), n: v, d: [num(-A + Bv), num(A + p * p + t), num(-v), num(A * Bv), num(A)], e: `다른 근 ${num(p)} − ${CM.sqrt(t)}<br>${a} = −(${num(2 * p)}) = ${num(A)}, ${b} = ${p * p} − ${t} = ${num(Bv)}<br>${a} + ${b} = ${num(v)}` };
    },
    // 두 근의 차 · 비
    { min: 4, max: 5, f: (R, L) => {
      if (L === 4 || R.chance(.4)) { const r = R.int(1, 6), d = R.int(1, 5); const m = r * (r + d), v = 2 * r + d; return { q: `이차방정식 ${poly([[1, sup(x, 2)], [-1, k + x], [m, '']])} = 0 의 두 근의 차가 ${d}일 때, 양수 ${k}의 값은?`, a: num(v), n: v, d: [num(v + 1), num(v - 1), num(m + d), num(2 * r), num(r + d)], e: `두 근 ${al}, ${al} + ${d}: ${al}(${al} + ${d}) = ${m}<br>${al} = ${r} (${k} &gt; 0) → 두 근 ${r}, ${r + d}<br>${k} = ${r} + ${r + d} = ${v}` }; }
      const r = R.int(1, 5), t = R.int(2, 3); const m = t * r * r, v = (t + 1) * r;
      return { q: `이차방정식 ${poly([[1, sup(x, 2)], [-1, k + x], [m, '']])} = 0 의 두 근의 비가 1 : ${t}일 때, 양수 ${k}의 값은?`, a: num(v), n: v, d: [num(t * r), num(v + 1), num(m), num(r * r + t), num(v + r)], e: `두 근 ${al}, ${t}${al}: ${t}${sup(al, 2)} = ${m} → ${al} = ${r} (${k} &gt; 0)<br>${k} = ${r} + ${t * r} = ${v}` };
    } },
    // x² = k 꼴
    { min: 1, max: 2, f: (R, L) => {
      if (L === 1) { const kk = R.int(2, 9); return { q: `이차방정식 ${sup(x, 2)} = ${kk * kk}의 해는?`, a: rootPM(0, kk, false), d: [`${x} = ${kk}`, rootPM(0, kk * kk, false), `${x} = ${num(-kk)}`, rootPM(0, kk, true), `${x} = ${kk * kk}`], order: false, e: `${x} = ±${CM.sqrt(kk * kk)}<br>${rootPM(0, kk, false)}` }; }
      const p = R.nz(-5, 5), t = R.pick([2, 3, 5, 6, 7]);
      return { q: `이차방정식 (${lin(p)})<sup>2</sup> = ${t}의 해는?`, a: rootPM(p, CM.sqrt(t), false), d: [rootPM(-p, CM.sqrt(t), false), rootPM(p, t, false), rootPM(p, CM.sqrt(t), true), `${x} = ${num(p)} + ${CM.sqrt(t)}`, rootPM(t, CM.sqrt(Math.abs(p) === 1 ? 2 : Math.abs(p)), false)], order: false, e: `${lin(p)} = ±${CM.sqrt(t)}<br>${rootPM(p, CM.sqrt(t), false)}` };
    } },
  ];

  /* ===== 6. 이차방정식과 이차함수 ===== */
  const qf_ = cf => `${y} = ${polyX(cf)}`;
  const U6 = [
    // x축과의 교점
    (R, L) => {
      if (L <= 3) {
        let u = R.nz(-5, 5), v = R.nz(-5, 5); if (v === u) v = -u; const F = qf_([1, -(u + v), u * v]); const [p, q] = [u, v].sort((s, t) => s - t);
        const e0 = `${eq0([1, -(u + v), u * v])} → (${lin(p)})(${lin(q)}) = 0`;
        if (L <= 2) { const S = (s, t) => { const [m, n] = [s, t].sort((e, f) => e - f); return `${num(m)}, ${num(n)}`; }; return { q: `이차함수 ${F}의 그래프가 ${x}축과 만나는 두 점의 ${x}좌표는?`, a: S(p, q), d: [S(-p, -q), S(-p, q), S(p, -q), S(p + q, p * q), S(0, p * q)].filter(s => s !== S(p, q)), order: false, e: `${e0}<br>${x} = ${S(p, q)}` }; }
        const v2 = q - p; return { q: `이차함수 ${F}의 그래프가 ${x}축과 만나는 두 점 사이의 거리는?`, a: num(v2), n: v2, d: [num(Math.abs(p + q) === v2 ? v2 + 2 : Math.abs(p + q)), num(Math.abs(p * q)), num(v2 + 1), num(v2 * 2)], e: `${e0}<br>거리 = ${num(q)} − ${paren(p)} = ${v2}` };
      }
      const h = R.nz(-3, 3);
      if (L === 4) { const t = R.int(1, 4); const v = h * h - t * t; return { q: `이차함수 ${y} = ${poly([[1, sup(x, 2)], [-2 * h, x], [1, k]])}의 그래프가 ${x}축과 만나는 두 점 사이의 거리가 ${2 * t}일 때, 상수 ${k}의 값은?`, a: num(v), n: v, d: [num(h * h - 4 * t * t), num(h * h + t * t), num(t * t - h * h), num(v + 1), num(h * h - 2 * t)], e: `축 ${x} = ${num(h)} → 교점 ${x} = ${num(h - t)}, ${num(h + t)}<br>${k} = 두 근의 곱 = ${paren(h - t)}×${paren(h + t)} = ${num(v)}` }; }
      const m = R.pick([2, 3, 5, 6, 7, 8, 12]); const Kc = h * h - m; const [s, t] = simpSqrt(m);
      return { q: `이차함수 ${qf_([1, -2 * h, Kc])}의 그래프가 ${x}축과 만나는 두 점 사이의 거리는?`, a: rootStr(2 * s, t), d: [rootStr(s, t), rootStr(4 * s, t), String(2 * m), rt(2 * m), rootStr(2, m + 1)], order: false, e: `${x} = ${num(h)} ± ${CM.sqrt(m)}<br>거리 = 2${CM.sqrt(m)} = ${rootStr(2 * s, t)}` };
    },
    // 판별식과 위치 관계
    (R, L) => {
      if (L === 1) { const B = R.int(-6, 6), C = R.int(-6, 9); const D = B * B - 4 * C; const v = D > 0 ? 2 : D === 0 ? 1 : 0; return { q: `이차함수 ${qf_([1, B, C])}의 그래프와 ${x}축의 교점의 개수는?`, a: num(v), n: v, d: ['0', '1', '2', '3', '4'], e: `${DD} = ${paren(B)}<sup>2</sup> − 4×1×${paren(C)} = ${num(D)}<br>${DD} ${D > 0 ? '&gt;' : D === 0 ? '=' : '&lt;'} 0 → ${v}개` }; }
      const p = R.nz(-4, 4);
      if (L === 2) { if (R.chance(.5)) { const v = p * p; return { q: `이차함수 ${y} = ${poly([[1, sup(x, 2)], [2 * p, x], [1, k]])}의 그래프가 ${x}축에 접할 때, 상수 ${k}의 값은?`, a: num(v), n: v, d: [num(2 * p), num(-v), num(4 * p * p), num(v + 1)], e: `${D4} = ${paren(p)}<sup>2</sup> − ${k} = 0<br>${k} = ${num(v)}` }; } const m = R.int(1, 5); const v = 2 * m; return { q: `이차함수 ${y} = ${poly([[1, sup(x, 2)], [-1, k + x], [m * m, '']])}의 그래프가 ${x}축에 접할 때, 양수 ${k}의 값은?`, a: num(v), n: v, d: [num(m), num(m * m), num(4 * m), num(v + 1), num(2 * m * m)], e: `${DD} = ${sup(k, 2)} − 4×${m * m} = 0<br>${sup(k, 2)} = ${4 * m * m}, ${k} &gt; 0 → ${k} = ${v}` }; }
      if (L === 3) { const v = p * p; const tp = R.int(0, 1); const opts = [`${k} &lt; ${v}`, `${k} &gt; ${v}`, `${k} ≤ ${v}`, `${k} ≥ ${v}`, `${k} &lt; ${num(-v)}`, `${k} &gt; ${num(2 * p)}`]; return { q: `이차함수 ${y} = ${poly([[1, sup(x, 2)], [2 * p, x], [1, k]])}의 그래프가 ${x}축과 ${tp ? '만나지 않도록' : '서로 다른 두 점에서 만나도록'} 하는 실수 ${k}의 값의 범위는?`, a: opts[tp], d: opts.filter((_, i) => i !== tp), order: false, e: `${D4} = ${paren(p)}<sup>2</sup> − ${k} ${tp ? '&lt;' : '&gt;'} 0<br>${opts[tp]}` }; }
      const P = R.int(-4, 4), Q = R.int(-4, 6), m = R.nz(-3, 3); const e = P - m;
      const e0 = `${sup(x, 2)} ${e < 0 ? '−' : '+'} ${Math.abs(e) === 1 ? '' : Math.abs(e)}${x} + ${paren(Q)} − ${k} = 0`.replace(/ \+ 0?<i>x<\/i>/, '');
      if (L === 4) { if (e % 2) return U6[1](R, L); const v = Q - e * e / 4; const opts = [`${k} &lt; ${num(v)}`, `${k} &gt; ${num(v)}`, `${k} ≤ ${num(v)}`, `${k} &lt; ${num(Q)}`, `${k} &gt; ${num(Q)}`, `${k} &lt; ${num(v - 1)}`, `${k} &gt; ${num(-v)}`]; return { q: `이차함수 ${qf_([1, P, Q])}의 그래프와 직선 ${y} = ${poly([[m, x], [1, k]])}가 만나지 않도록 하는 실수 ${k}의 값의 범위는?`, a: opts[0], d: opts.slice(1).filter(s => s !== opts[0]), order: false, e: `${e0}<br>${DD} = ${paren(e)}<sup>2</sup> − 4(${num(Q)} − ${k}) &lt; 0<br>${opts[0]}` }; }
      if (e % 2 === 0) return U6[1](R, L); const bd = Qr(4 * Q - e * e, 4); const v = Math.ceil(bd[0] / bd[1]);
      return { q: `이차함수 ${qf_([1, P, Q])}의 그래프와 직선 ${y} = ${poly([[m, x], [1, k]])}가 만나도록 하는 정수 ${k}의 최솟값은?`, a: num(v), n: v, d: [num(v - 1), num(v + 1), num(Q), num(-v), num(v + 2)], e: `${e0}<br>${DD} = ${paren(e)}<sup>2</sup> − 4(${num(Q)} − ${k}) ≥ 0 → ${k} ≥ ${qf(bd)}<br>최솟값 ${num(v)}` };
    },
    // 교점의 x좌표와 계수
    { min: 2, max: 5, f: (R, L) => {
      let u = R.nz(-4, 4), v = R.nz(-4, 4); if (v === u) v = -u;
      const F = `${y} = ${poly([[1, sup(x, 2)], [1, a + x], [1, b]])}`;
      if (L === 2) { const A = -(u + v), B = u * v; const w = A + B; return { q: `이차함수 ${F}의 그래프가 ${x}축과 두 점 (${num(u)}, 0), (${num(v)}, 0)에서 만날 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(w), n: w, d: [num(u + v + B), num(-w), num(A - B), num(u + v - B)], e: `${poly([[1, sup(x, 2)], [1, a + x], [1, b]])} = (${lin(u)})(${lin(v)}) = ${polyX([1, A, B])}<br>${a} = ${num(A)}, ${b} = ${num(B)} → ${a} + ${b} = ${num(w)}` }; }
      const m = R.nz(-3, 3), n = R.int(-5, 5); const line = `${y} = ${polyX([m, n])}`;
      if (L === 3) { const A = m - (u + v), B = n + u * v; const w = A + B; return { q: `이차함수 ${F}의 그래프와 직선 ${line}의 두 교점의 ${x}좌표가 ${num(Math.min(u, v))}, ${num(Math.max(u, v))}일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(w), n: w, d: [num(-(u + v) + u * v), num(m + (u + v) + n + u * v), num(-w), num(A - B), num(w + m)], e: `${sup(x, 2)} + (${a} − ${paren(m)})${x} + ${b} − ${paren(n)} = (${lin(u)})(${lin(v)})<br>${a} − ${paren(m)} = ${num(-(u + v))}, ${b} − ${paren(n)} = ${num(u * v)} → ${a} = ${num(A)}, ${b} = ${num(B)}<br>${a} + ${b} = ${num(w)}` }; }
      if (L === 4) { let P, Q; do { P = R.int(-5, 5); Q = R.int(-6, 6); } while ((P - m) ** 2 - 4 * (Q - n) <= 0 || P === m); const sum = m - P, prod = Q - n; const tp = R.chance(.5); const w = tp ? sum : prod; return { q: `이차함수 ${qf_([1, P, Q])}의 그래프와 직선 ${line}의 두 교점의 ${x}좌표를 각각 ${al}, ${be}라 할 때, ${tp ? `${al} + ${be}` : `${al}${be}`}의 값은?`, a: num(w), n: w, d: tp ? [num(-sum), num(-P), num(P), num(prod)] : [num(-prod), num(Q), num(Q + n), num(sum)], e: `${polyX([1, P, Q])} = ${polyX([m, n])} → ${eq0([1, P - m, Q - n])}<br>${tp ? `${al} + ${be} = ${num(w)}` : `${al}${be} = ${num(w)}`}` }; }
      const p0 = R.nz(-3, 3), t = R.pick([2, 3, 5, 7]); const A = m - 2 * p0, B = n + p0 * p0 - t; const w = A + B;
      return { q: `이차함수 ${F}의 그래프와 직선 ${line}의 한 교점의 ${x}좌표가 ${num(p0)} + ${CM.sqrt(t)}일 때, 유리수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, a: num(w), n: w, d: [num(m + 2 * p0 + B), num(A + n + p0 * p0 + t), num(-w), num(-2 * p0 + p0 * p0 - t), num(w + n)], e: `${sup(x, 2)} + (${a} − ${paren(m)})${x} + ${b} − ${paren(n)} = 0 의 두 근 ${num(p0)} ± ${CM.sqrt(t)}<br>${a} − ${paren(m)} = ${num(-2 * p0)}, ${b} − ${paren(n)} = ${num(p0 * p0 - t)} → ${a} = ${num(A)}, ${b} = ${num(B)}<br>${a} + ${b} = ${num(w)}` };
    } },
    // 접할 조건
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const p = R.nz(-4, 4); const v = -p * p; return { q: `이차함수 ${y} = ${sup(x, 2)}의 그래프와 직선 ${y} = ${poly([[2 * p, x], [1, k]])}가 접할 때, 상수 ${k}의 값은?`, a: num(v), n: v, d: [num(p * p), num(-2 * p), num(-4 * p * p), num(2 * p), num(v - 1)], e: `${poly([[1, sup(x, 2)], [-2 * p, x], [-1, k]])} = 0<br>${D4} = ${paren(-p)}<sup>2</sup> + ${k} = 0 → ${k} = ${num(v)}` }; }
      const m = R.nz(-4, 4); let P = R.int(-5, 5); if ((P - m) % 2) P += 1; const Q = R.int(-4, 6); const e = P - m; const v = Q - e * e / 4;
      const e0 = `${polyX([1, e, Q])} − ${k} = 0, ${DD} = ${paren(e)}<sup>2</sup> − 4(${num(Q)} − ${k}) = 0`;
      if (L === 4) return { q: `이차함수 ${qf_([1, P, Q])}의 그래프와 직선 ${y} = ${poly([[m, x], [1, k]])}가 접할 때, 상수 ${k}의 값은?`, a: num(v), n: v, d: [num(Q + e * e / 4), num(Q - e * e), num(-v), num(Q), num(v + e)], e: `${e0}<br>${k} = ${num(v)}` };
      const x0 = -e / 2, y0 = x0 * x0 + P * x0 + Q;
      return { q: `이차함수 ${qf_([1, P, Q])}의 그래프에 접하고 기울기가 ${num(m)}인 직선의 접점의 좌표는?`, a: pt(x0, y0), d: [pt(-x0, y0), pt(x0, -y0), pt(y0, x0), pt(x0, v), pt(x0 + 1, (x0 + 1) ** 2 + P * (x0 + 1) + Q)].filter(s => s !== pt(x0, y0)), order: false, e: `${y} = ${poly([[m, x], [1, k]])}: ${e0} → ${k} = ${num(v)}<br>중근 ${x} = ${num(x0)}, ${y} = ${num(y0)}<br>접점 ${pt(x0, y0)}` };
    } },
    // 최대 · 최소
    (R, L) => {
      const h = R.nz(-3, 3), q = R.int(-6, 6);
      const cq = q === 0 ? '' : ` ${q < 0 ? '−' : '+'} ${Math.abs(q)}`;
      if (L === 1) { const up = R.chance(.6); return { q: `이차함수 ${y} = ${up ? '' : '−'}(${lin(h)})<sup>2</sup>${cq}의 ${up ? '최솟값' : '최댓값'}은?`, a: num(q), n: q, d: [num(h), num(-h), num(-q), num(q + h)], e: `${x} = ${num(h)}일 때 ${up ? '최소' : '최대'}<br>${up ? '최솟값' : '최댓값'} ${num(q)}` }; }
      if (L === 2) { const C = h * h + q; const up = R.chance(.6); const cf = up ? [1, -2 * h, C] : [-1, 2 * h, -C]; const v = up ? q : -q; return { q: `이차함수 ${qf_(cf)}의 ${up ? '최솟값' : '최댓값'}은?`, a: num(v), n: v, d: [num(cf[2]), num(h), num(-v), num(v - 2 * h * h), num(h * h)], e: `${y} = ${up ? '' : '−'}(${lin(h)})<sup>2</sup>${v === 0 ? '' : ` ${v < 0 ? '−' : '+'} ${Math.abs(v)}`}<br>${up ? '최솟값' : '최댓값'} ${num(v)}` }; }
      const C = h * h + q; const f = t => t * t - 2 * h * t + C;
      const vf = `${y} = (${lin(h)})<sup>2</sup>${cq}`;
      if (L === 3) { const s = h - R.int(1, 3), e = h + R.int(1, 3); const M = Math.max(f(s), f(e)), m = q; const tp = R.int(0, 2); const v = [M, m, M + m][tp]; const nm = ['최댓값', '최솟값', '최댓값과 최솟값의 합'][tp]; return { q: `${num(s)} ≤ ${x} ≤ ${num(e)}에서 이차함수 ${qf_([1, -2 * h, C])}의 ${nm}은?`, a: num(v), n: v, d: [num(f(s)), num(f(e)), num(Math.min(f(s), f(e))), num(M + m), num(q), num(M), num(f(s) + f(e))], e: `${vf}<br>${x} = ${num(s)}: ${num(f(s))}, ${x} = ${num(e)}: ${num(f(e))}, 꼭짓점: ${num(q)}<br>${nm} ${num(v)}` }; }
      if (L === 4) { const s = h + R.int(1, 2), e = s + R.int(1, 3); const sg = R.sign(); const s2 = sg > 0 ? s : 2 * h - e, e2 = sg > 0 ? e : 2 * h - s; const M = Math.max(f(s2), f(e2)), m = Math.min(f(s2), f(e2)); const v = M + m; return { q: `${num(s2)} ≤ ${x} ≤ ${num(e2)}에서 이차함수 ${qf_([1, -2 * h, C])}의 최댓값과 최솟값의 합은?`, a: num(v), n: v, d: [num(M + q), num(m + q), num(M - m), num(M), num(q)], e: `${vf} (꼭짓점이 범위 밖)<br>${x} = ${num(s2)}: ${num(f(s2))}, ${x} = ${num(e2)}: ${num(f(e2))}<br>합 ${num(M)} + ${paren(m)} = ${num(v)}` }; }
      const kk = R.int(-5, 5); const s = h - R.int(1, 2), e = h + R.int(2, 3); const g = t => t * t - 2 * h * t + kk; const M = Math.max(g(s), g(e)); const v = kk - h * h;
      return { q: `${num(s)} ≤ ${x} ≤ ${num(e)}에서 이차함수 ${y} = ${poly([[1, sup(x, 2)], [-2 * h, x], [1, k]])}의 최댓값이 ${num(M)}일 때, 최솟값은? (단, ${k}는 상수)`, a: num(v), n: v, d: [num(kk), num(Math.min(g(s), g(e))), num(M - h * h), num(-v), num(v + 1)], e: `${y} = (${lin(h)})<sup>2</sup> + ${k} − ${h * h}<br>최댓값(${x} = ${num(e)}): ${(e - h) ** 2} + ${k} − ${h * h} = ${num(M)} → ${k} = ${num(kk)}<br>최솟값 ${num(kk)} − ${h * h} = ${num(v)}` };
    },
    // 꼭짓점
    { min: 1, max: 3, f: (R, L) => {
      const p = R.nz(-4, 4), q = R.int(-5, 5);
      const ds = [pt(-p, q), pt(p, -q), pt(q, p), pt(-p, -q), pt(p, q + 1)];
      const cq = q === 0 ? '' : ` ${q < 0 ? '−' : '+'} ${Math.abs(q)}`;
      if (L === 1) return { q: `이차함수 ${y} = (${lin(p)})<sup>2</sup>${cq}의 그래프의 꼭짓점의 좌표는?`, a: pt(p, q), d: ds, order: false, e: `${y} = ${a}(${x} − ${b})<sup>2</sup> + ${c} 꼴 → 꼭짓점 (${b}, ${c})<br>${pt(p, q)}` };
      const m = L === 3 ? R.pick([2, 3, -1, -2]) : 1; const cf = [m, -2 * m * p, m * p * p + q];
      return { q: `이차함수 ${qf_(cf)}의 그래프의 꼭짓점의 좌표는?`, a: pt(p, q), d: ds.concat([pt(p, cf[2]), pt(-cf[1] / 2, q)]), order: false, e: `${y} = ${m === 1 ? '' : m === -1 ? '−' : num(m)}(${lin(p)})<sup>2</sup>${cq}<br>꼭짓점 ${pt(p, q)}` };
    } },
    // 활용 (최대 · 최소)
    { min: 3, max: 5, f: (R, L) => {
      const T = '<i>t</i>', H = '<i>h</i>';
      if (L === 3) { const s = R.int(3, 10); const v = s * s; if (R.chance(.5)) return { q: `둘레의 길이가 ${4 * s}인 직사각형의 넓이의 최댓값은?`, a: num(v), n: v, d: [num(4 * s * s), num(2 * s * s), num(v - 1), num(s * 4), num(v + s)], e: `가로 ${x}, 세로 ${2 * s} − ${x}<br>넓이 = ${x}(${2 * s} − ${x}) = −(${lin(s)})<sup>2</sup> + ${v}<br>최댓값 ${v}` }; return { q: `합이 ${2 * s}인 두 실수의 곱의 최댓값은?`, a: num(v), n: v, d: [num(2 * s * s), num(v - 1), num(4 * s * s), num(2 * s), num(v + 1)], e: `두 수 ${x}, ${2 * s} − ${x}<br>${x}(${2 * s} − ${x}) = −(${lin(s)})<sup>2</sup> + ${v}<br>최댓값 ${v}` }; }
      if (L === 4) { const kk = R.int(1, 4), h0 = R.int(0, 30); const v = 5 * kk * kk + h0; return { q: `지면으로부터 ${h0}m 높이에서 똑바로 위로 던진 공의 ${T}초 후의 높이를 ${H}m라 하면 ${H} = −5${sup(T, 2)} + ${10 * kk}${T}${h0 ? ' + ' + h0 : ''}인 관계가 성립한다. 이 공이 가장 높이 올라갔을 때의 높이는?`, a: v + 'm', d: [(5 * kk * kk) + 'm', (10 * kk * kk + h0) + 'm', (v + 5) + 'm', (kk + h0) + 'm', (v - 5) + 'm', (20 * kk * kk + h0) + 'm'], order: false, e: `${H} = −5(${T} − ${kk})<sup>2</sup> + ${v}<br>${T} = ${kk}일 때 최대 ${v}m` }; }
      const s = R.int(1, 5); const v = 2 * s * s;
      if (R.chance(.5)) return { q: `실수 ${x}, ${y}에 대하여 2${x} + ${y} = ${4 * s}일 때, ${x}${y}의 최댓값은?`, a: num(v), n: v, d: [num(4 * s * s), num(s * s), num(8 * s * s), num(v + 2), num(4 * s)], e: `${y} = ${4 * s} − 2${x}<br>${x}${y} = −2${sup(x, 2)} + ${4 * s}${x} = −2(${lin(s)})<sup>2</sup> + ${v}<br>최댓값 ${v}` };
      return { q: `실수 ${x}, ${y}에 대하여 ${x} + ${y} = ${2 * s}일 때, ${sup(x, 2)} + ${sup(y, 2)}의 최솟값은?`, a: num(v), n: v, d: [num(s * s), num(4 * s * s), num(v + 1), num(2 * s), num(v - 2)], e: `${y} = ${2 * s} − ${x}<br>${sup(x, 2)} + (${2 * s} − ${x})<sup>2</sup> = 2(${lin(s)})<sup>2</sup> + ${v}<br>최솟값 ${v}` };
    } },
    // 그래프 읽기
    { min: 1, max: 3, f: (R, L) => {
      const u = R.int(-4, 3), d = R.int(1, Math.min(5, 4 - u)); const v = u + d;
      const g = plane({ xmin: -5, xmax: 5, ymin: -7, ymax: 4, unit: 14, fns: [t => (t - u) * (t - v)], pts: [[u, 0], [v, 0]], ticks: 1 });
      const F = `${y} = ${poly([[1, sup(x, 2)], [1, a + x], [1, b]])}`;
      const e0 = `그래프가 ${x}축과 ${x} = ${num(u)}, ${num(v)}에서 만남`;
      if (L === 1) return { q: `이차함수 ${F}의 그래프가 아래와 같을 때, 이차방정식 ${poly([[1, sup(x, 2)], [1, a + x], [1, b]])} = 0의 해는?${g}`, a: twoRoots(u, v), d: [[-u, -v], [u, -v], [-u, v], [u, v + 1], [u - 1, v]].filter(([p, q]) => twoRoots(p, q) !== twoRoots(u, v)).map(([p, q]) => twoRoots(p, q)), order: false, e: `${e0}<br>${twoRoots(u, v)}` };
      if (L === 2) { const w = -(u + v); return { q: `이차함수 ${F}의 그래프가 아래와 같을 때, 상수 ${a}의 값은?${g}`, a: num(w), n: w, d: [num(u + v), num(u * v), num(-u * v), num(w + 1)], e: `${e0}<br>두 근의 합 ${num(u + v)} = −${a} → ${a} = ${num(w)}` }; }
      const w = -(u + v) + u * v; return { q: `이차함수 ${F}의 그래프가 아래와 같을 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?${g}`, a: num(w), n: w, d: [num(u + v + u * v), num(-w), num(u + v - u * v), num(u * v), num(w + 1)], e: `${e0}<br>${a} = −(${num(u + v)}) = ${num(-(u + v))}, ${b} = ${num(u * v)}<br>${a} + ${b} = ${num(w)}` };
    } },
    // 그래프가 지나는 점
    { min: 1, max: 2, f: (R, L) => {
      const A = R.nz(-5, 5), p = R.nz(L === 1 ? 1 : -3, 3), C = R.int(-6, 6); const q = p * p + A * p + C;
      return { q: `이차함수 ${y} = ${poly([[1, sup(x, 2)], [1, a + x], [C, '']])}의 그래프가 점 ${eul(pt(p, q))} 지날 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(A + 1), num(q - C), num(q), num(A - 2)], e: `${x} = ${num(p)}, ${y} = ${num(q)} 대입<br>${num(q)} = ${poly([[p * p, ''], [p, a], [C, '']])}<br>${a} = ${num(A)}` };
    } },
  ];


  /* ---------- 팁 · 공식 (교사용 손풀이 💡) ---------- */
  const has = (q, w) => q.indexOf(w) >= 0;
  const S2 = n => `<sup>${n}</sup>`;
  const TIPS = [
    [ // 1. 다항식의 연산
      () => '괄호를 풀 때 앞에 − 가 있으면 모든 항의 부호를 바꾼 뒤 동류항끼리 계산',
      (q, L) => [`(${x} + ${a})(${x} + ${b}) = ${sup(x, 2)} + (${a} + ${b})${x} + ${a}${b}`, `(${a}${x} + ${b})(${c}${x} + <i>d</i>) = ${a}${c}${sup(x, 2)} + (${a}<i>d</i> + ${b}${c})${x} + ${b}<i>d</i>`, `(${a} ± ${b})${S2(2)} = ${sup(a, 2)} ± 2${a}${b} + ${sup(b, 2)}`, `(${a} + ${b})${S2(3)} = ${sup(a, 3)} + 3${sup(a, 2)}${b} + 3${a}${sup(b, 2)} + ${sup(b, 3)}`, `(<i>A</i> + <i>B</i>)(<i>A</i> − <i>B</i>) = ${sup('<i>A</i>', 2)} − ${sup('<i>B</i>', 2)} 꼴로 묶어서 전개`][L - 1],
      () => '전체를 전개하지 말고 원하는 차수가 나오는 항끼리의 곱만 더한다',
      q => (has(q, '<sup>3</sup> +') && has(q, '1</span><span>') ? `${sup(x, 3)} + ${fr(1, sup(x, 3))} = (${x} + ${fr(1, x)})${S2(3)} − 3(${x} + ${fr(1, x)})` : has(q, fr(1, x)) ? `${sup(x, 2)} + ${fr(1, sup(x, 2))} = (${x} ± ${fr(1, x)})${S2(2)} ∓ 2` : has(q, `${sup(x, 3)} + ${sup(y, 3)}`) ? `${sup(a, 3)} + ${sup(b, 3)} = (${a} + ${b})${S2(3)} − 3${a}${b}(${a} + ${b})` : `${sup(a, 2)} + ${sup(b, 2)} = (${a} + ${b})${S2(2)} − 2${a}${b} = (${a} − ${b})${S2(2)} + 2${a}${b}, (${a} − ${b})${S2(2)} = (${a} + ${b})${S2(2)} − 4${a}${b}`),
      () => `<i>A</i> = <i>B</i><i>Q</i> + <i>R</i> (나머지 <i>R</i>의 차수 &lt; 나누는 식 <i>B</i>의 차수)`,
      () => `${Px} = (나누는 식) × (몫) + (나머지)`,
      () => '차수가 같은 항(동류항)끼리 계수를 더하고, 차수가 높은 항부터 쓴다',
      () => `(${a} + ${b} + ${c})${S2(2)} = ${sup(a, 2)} + ${sup(b, 2)} + ${sup(c, 2)} + 2(${a}${b} + ${b}${c} + ${c}${a})`,
    ],
    [ // 2. 항등식과 나머지정리
      (q, L) => (L === 5 ? `${k}에 대해 정리: (…)${k} + (…) = 0 이 항상 성립 ⇔ 두 괄호가 모두 0` : L === 2 || L === 4 ? '수치대입법: 괄호가 0이 되는 수를 대입하면 미지수가 하나씩 구해진다' : `항등식 ⇔ 양변의 같은 차수 항의 계수가 각각 같다 (계수비교법)`),
      () => `나머지정리: ${fx}를 ${x} − ${a}로 나눈 나머지 = <i>f</i>(${a}), ${a}${x} + ${b}로 나눈 나머지 = <i>f</i>(−${fr(b, a)})`,
      () => `인수정리: ${fx}가 ${x} − ${a}로 나누어떨어진다 ⇔ <i>f</i>(${a}) = 0`,
      () => `이차식으로 나눈 나머지는 ${a}${x} + ${b} 로 놓고, 나누는 식이 0이 되는 ${x}를 대입`,
      () => '조립제법: 아래로 내리고 → 나누는 수를 곱해 대각선 위로 → 더하기를 반복, 마지막 수가 나머지',
      () => `나머지정리 <i>f</i>(${a}) = 나머지, 인수정리 <i>f</i>(${a}) = 0 ⇔ ${x} − ${a}로 나누어떨어짐`,
      () => `조건마다 <i>f</i>(그 수) = 나머지 를 세워 연립방정식으로 푼다`,
      q => (has(q, '몫은') ? `${fx} = (${x} − ${a}){(${x} − ${b})<i>Q</i>'(${x}) + <i>s</i>} + <i>r</i> 로 놓고 정리` : `<i>g</i>(${x})를 ${x} − ${a}로 나눈 나머지 = <i>g</i>(${a}) — 식 안의 ${x}에 ${a}를 그대로 대입`),
    ],
    [ // 3. 인수분해
      () => `${sup(a, 2)} − ${sup(b, 2)} = (${a} + ${b})(${a} − ${b}), ${sup(a, 2)} ± 2${a}${b} + ${sup(b, 2)} = (${a} ± ${b})${S2(2)}`,
      (q, L) => (L <= 2 ? `${sup(x, 2)} + (${a} + ${b})${x} + ${a}${b} = (${x} + ${a})(${x} + ${b}): 곱이 상수항, 합이 ${x}의 계수인 두 수` : `${a}${c}${sup(x, 2)} + (${a}<i>d</i> + ${b}${c})${x} + ${b}<i>d</i> = (${a}${x} + ${b})(${c}${x} + <i>d</i>) — 엇갈려 곱해 더하기`),
      () => `${sup(a, 3)} ± ${sup(b, 3)} = (${a} ± ${b})(${sup(a, 2)} ∓ ${a}${b} + ${sup(b, 2)}), ${sup(a, 3)} ± 3${sup(a, 2)}${b} + 3${a}${sup(b, 2)} ± ${sup(b, 3)} = (${a} ± ${b})${S2(3)}`,
      () => '공통부분을 <i>X</i>로 치환 → 인수분해 → 다시 대입해서 한 번 더 인수분해',
      (q, L) => (L === 5 ? `${sup(x, 4)} + ${a}${sup(x, 2)} + ${b} 꼴이 안 풀리면 <i>A</i>${S2(2)} − <i>B</i>${S2(2)} 꼴로 변형` : `${sup(x, 2)} = <i>X</i> 로 놓고 <i>X</i>에 대한 이차식으로 인수분해`),
      () => `인수정리: <i>f</i>(${a}) = 0 인 ${a}를 (상수항의 약수 중에서) 찾고, 조립제법으로 나눠 (${x} − ${a})(이차식)`,
      (q, L) => (L === 1 ? '모든 항에 공통으로 들어 있는 인수를 괄호 밖으로 묶는다' : L === 2 ? `${sup(x, 2)} − ${sup(y, 2)} = (${x} + ${y})(${x} − ${y})` : '큰 수 계산도 인수분해 공식으로 바꾸면 쉽다'),
      () => `${sup(x, 2)} + ${k}${x} + <i>N</i> = (${x} + ${a})(${x} + ${b}) ⇔ ${a}${b} = <i>N</i>, ${a} + ${b} = ${k} — 곱이 <i>N</i>인 정수 쌍을 모두 찾기`,
      () => `${sup(x, 2)} + (${a} + ${b})${x} + ${a}${b} = (${x} + ${a})(${x} + ${b})`,
      () => '전개해서 계수를 비교: 상수항부터 맞추면 빠르다',
    ],
    [ // 4. 복소수
      () => `복소수 ${a} + ${b}${I} (${a}, ${b}는 실수): 실수부분 ${a}, 허수부분 ${b} (${b}${I}가 아님), ${CM.sqrt('−<i>k</i>')} = ${CM.sqrt('<i>k</i>')}${I}`,
      (q, L) => (L <= 2 ? '실수부분끼리, 허수부분끼리 계산' : L === 3 ? `분배법칙으로 전개한 뒤 ${sup(I, 2)} = −1` : `분모의 켤레복소수를 분모·분자에 곱한다: (${a} + ${b}${I})(${a} − ${b}${I}) = ${sup(a, 2)} + ${sup(b, 2)}`),
      () => `${I}, ${sup(I, 2)} = −1, ${sup(I, 3)} = −${I}, ${sup(I, 4)} = 1 이 반복 (지수를 4로 나눈 나머지), 연속한 4개의 합 = 0`,
      () => `${a} + ${b}${I} = ${c} + <i>d</i>${I} ⇔ ${a} = ${c}, ${b} = <i>d</i> (${a}, ${b}, ${c}, <i>d</i>는 실수)`,
      () => `${z} = ${a} + ${b}${I} → ${zb} = ${a} − ${b}${I}, ${z} + ${zb} = 2${a}, ${z}${zb} = ${sup(a, 2)} + ${sup(b, 2)}`,
      () => `${a} &lt; 0, ${b} &lt; 0 이면 ${CM.sqrt(a)}${CM.sqrt(b)} = −${CM.sqrt(a + b)}; ${a} &gt; 0, ${b} &lt; 0 이면 ${fr(CM.sqrt(a), CM.sqrt(b))} = −${CM.sqrt(fr(a, b))}`.replace(CM.sqrt(a + b), CM.sqrt(a + '' + b)),
      () => `순허수 ⇔ (실수부분) = 0, (허수부분) ≠ 0 / 실수 ⇔ (허수부분) = 0`,
      (q, L) => (L === 4 ? `${x} = <i>p</i> + <i>q</i>${I} → ${x} − <i>p</i> = <i>q</i>${I} 양변 제곱으로 ${x}의 이차식 = 0을 만들어 이용` : `${sup(x, 2)}부터 차례로 구해 대입, ${sup(I, 2)} = −1`),
      () => `${sup(I, 2)} = −1, 허수는 대소 비교를 할 수 없다, 실수 ⊂ 복소수`,
    ],
    [ // 5. 이차방정식
      () => `<i>AB</i> = 0 ⇔ <i>A</i> = 0 또는 <i>B</i> = 0`,
      () => `근의 공식(짝수 공식): ${a}${sup(x, 2)} + 2${b}'${x} + ${c} = 0 → ${x} = ${fr(`−${b}' ± ${CM.sqrt(`${b}'${S2(2)} − ${a}${c}`)}`, a)}`,
      () => `판별식 <i>D</i> = ${sup(b, 2)} − 4${a}${c}: <i>D</i> &gt; 0 서로 다른 두 실근, <i>D</i> = 0 중근, <i>D</i> &lt; 0 서로 다른 두 허근`,
      () => `${x}의 계수가 짝수(2${b}')면 <i>D</i>/4 = ${b}'${S2(2)} − ${a}${c} 로 판별 (중근 = 0, 실근 ≥ 0, 허근 &lt; 0)`,
      () => `근과 계수의 관계: ${al} + ${be} = −${fr(b, a)}, ${al}${be} = ${fr(c, a)}`,
      () => `두 근이 ${al}, ${be}인 이차방정식: ${sup(x, 2)} − (${al} + ${be})${x} + ${al}${be} = 0`,
      (q, L) => (L <= 2 ? '근을 방정식에 대입하면 등식이 성립한다 (또는 근과 계수의 관계)' : L <= 4 ? `계수가 실수이면 ${a} + ${b}${I}가 근일 때 ${a} − ${b}${I}도 근` : `계수가 유리수이면 ${a} + ${CM.sqrt(b)}가 근일 때 ${a} − ${CM.sqrt(b)}도 근`),
      () => `두 근을 ${al}, ${al} + <i>d</i> 또는 ${al}, <i>m</i>${al}로 놓고 근과 계수의 관계 이용`,
      () => `${sup(x, 2)} = ${k} (${k} ≥ 0) → ${x} = ±${CM.sqrt(k)}`,
    ],
    [ // 6. 이차방정식과 이차함수
      () => `${y} = ${a}${sup(x, 2)} + ${b}${x} + ${c}와 ${x}축의 교점의 ${x}좌표 = 방정식 ${a}${sup(x, 2)} + ${b}${x} + ${c} = 0의 실근`,
      () => `포물선과 ${x}축(직선)의 위치: 연립한 이차방정식의 <i>D</i> &gt; 0 두 점, <i>D</i> = 0 접함, <i>D</i> &lt; 0 만나지 않음`,
      () => `포물선과 직선의 교점의 ${x}좌표 = (이차식) = (일차식) 을 정리한 이차방정식의 근`,
      () => `포물선과 직선이 접한다 ⇔ 연립한 이차방정식이 중근 ⇔ <i>D</i> = 0`,
      (q, L) => (L <= 2 ? `${y} = ${a}(${x} − <i>p</i>)${S2(2)} + <i>q</i>: ${a} &gt; 0이면 최솟값 <i>q</i>, ${a} &lt; 0이면 최댓값 <i>q</i>` : '제한된 범위: 꼭짓점이 범위 안이면 꼭짓점과 양 끝값을, 밖이면 양 끝값만 비교'),
      () => `${y} = ${a}${sup(x, 2)} + ${b}${x} + ${c}를 ${y} = ${a}(${x} − <i>p</i>)${S2(2)} + <i>q</i>로 고치면 꼭짓점 (<i>p</i>, <i>q</i>)`,
      () => '구하는 양을 한 문자에 대한 이차식으로 나타내고 완전제곱식으로 고쳐 최대·최소',
      () => `그래프와 ${x}축의 교점 ${x}좌표 = 이차방정식의 두 근 → 근과 계수의 관계`,
      () => '그래프가 점 (<i>p</i>, <i>q</i>)를 지난다 ⇔ <i>x</i> = <i>p</i>, <i>y</i> = <i>q</i>를 대입하면 성립',
    ],
  ];
  const withTip = (gens, tps) => gens.map((g, i) => { const f0 = typeof g === 'function' ? g : g.f; const f = (R, L) => { const it = f0(R, L); if (!it.t) it.t = tps[i](it.q, L); return it; }; return typeof g === 'function' ? f : { ...g, f }; });

  CM.register('g10', { name: '고1', label: '예비고1 (공통수학1 예습)', units: [
    { name: '다항식의 연산', gens: withTip(U1, TIPS[0]) },
    { name: '항등식과 나머지정리', gens: withTip(U2, TIPS[1]) },
    { name: '인수분해', gens: withTip(U3, TIPS[2]) },
    { name: '복소수', gens: withTip(U4, TIPS[3]) },
    { name: '이차방정식', gens: withTip(U5, TIPS[4]) },
    { name: '이차방정식과 이차함수', gens: withTip(U6, TIPS[5]) },
  ] });
})();
