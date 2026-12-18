/* 예비중2 → 중2-1 (2022 개정) */
(function () {
  const { num, frac, fr, poly, polyX, paren, signed, gcd, reduce, plane, sup } = CM;
  const x = '<i>x</i>', y = '<i>y</i>', a = '<i>a</i>', b = '<i>b</i>';

  /* ===== 1. 유리수와 순환소수 ===== */
  const U1 = [
    // 유한소수로 나타낼 수 있는 분수 고르기
    (R, L) => {
      const good = () => { const d = R.pick(L < 3 ? [2, 4, 5, 8, 10, 20, 25] : [8, 16, 20, 25, 40, 50, 80]); const m = R.pick(L < 3 ? [1, 3] : [3, 7, 9]); let n = R.int(1, d * m - 1); return [n, d * m]; };
      const bad = () => { const d = R.pick([3, 6, 7, 9, 11, 12, 14, 15, 21, 30]); let n; do { n = R.int(1, d * 2); } while (n % d === 0 || [2, 5].every(p => true) && isFin(n, d)); return [n, d]; };
      function isFin(n, d) { [n, d] = reduce(n, d); while (d % 2 === 0) d /= 2; while (d % 5 === 0) d /= 5; return d === 1; }
      let g; do { g = good(); } while (!isFin(...g) || g[0] % g[1] === 0);
      const ds = []; while (ds.length < 6) { const bb = bad(); if (!isFin(...bb)) ds.push(frac(bb[0], bb[1], { reduce: false })); }
      return { t: '기약분수의 분모의 소인수가 2나 5뿐 → 유한소수', e: `기약분수로 고쳐 분모의 소인수가 2, 5뿐인지 확인<br>${frac(g[0], g[1], { reduce: false })} = ${frac(g[0], g[1])}`, q: '다음 분수 중 유한소수로 나타낼 수 <u>있는</u> 것은?', a: frac(g[0], g[1], { reduce: false }), d: ds, order: false };
    },
    // 순환마디
    (R, L) => {
      const digs = R.lv(L, [1, 2, 2, 3, 3]); let rep = ''; for (let i = 0; i < digs; i++) rep += R.int(i ? 0 : 1, 9);
      if (/^(\d)\1+$/.test(rep)) rep = rep[0] + ((+rep[0] + 1) % 10);
      const pre = L >= 3 ? String(R.int(1, 9)) : '';
      const shown = '0.' + pre + (rep + rep + rep).slice(0, 7) + '…';
      const ds = [rep + rep[0], rep.slice(1) + rep[0], pre + rep, rep.slice(0, -1) || rep + '0', (rep + rep).slice(1, rep.length + 2), rep + rep, String((+rep + 1) % 10 ** digs || 1), rep + '0', '0.' + rep];
      return { t: '순환마디: 소수점 아래 처음으로 되풀이되는 숫자 묶음', e: `소수점 아래에서 되풀이되는 부분 → ${rep}`, q: `순환소수 ${shown} 의 순환마디는?`, a: rep, d: ds, order: false };
    },
    // 순환소수 → 분수
    (R, L) => {
      let n, d, shown;
      if (L <= 2) { const k = R.int(1, 8); shown = `0.<span class="ov">${k}</span>`; [n, d] = reduce(k, 9); }
      else if (L === 3) { const k = R.int(10, 98); shown = `0.<span class="ov">${k}</span>`; [n, d] = reduce(k, 99); }
      else { const p = R.int(1, 9), k = R.int(0, 9); const kk = k === p ? (k + 1) % 10 : k; shown = `0.${p}<span class="ov">${kk}</span>`; [n, d] = reduce(p * 10 + kk - p, 90); if (L === 5) { const w = R.int(1, 3); shown = `${w}.${p}<span class="ov">${kk}</span>`; n = n + w * d; } }
      if (d === 1) return U1[2](R, L);
      return { t: '0.<span class="ov">ab</span> = ab/99, 0.a<span class="ov">b</span> = (ab − a)/90', e: `순환마디 자리 수만큼 9, 순환하지 않는 자리 수만큼 0을 분모에<br>${shown} = ${frac(n, d)}`, q: `순환소수 ${shown} 를 기약분수로 나타내면?`, a: frac(n, d), d: [frac(n, d * 10), frac(n + 1, d), frac(n, d + 1), frac(n * 10, d * 9 > 0 ? d * 9 : 1), frac(n - 1 || n + 2, d)], order: false };
    },
    // x를 곱해 유한소수가 되는 가장 작은 자연수
    (R, L) => {
      const k = R.pick(L <= 2 ? [3, 7] : [3, 7, 9, 11, 13, 21]); const two = R.pick([2, 4, 5, 8, 10]); const n = R.int(1, 9);
      let [nn, dd] = reduce(n, two * k); let m = dd; while (m % 2 === 0) m /= 2; while (m % 5 === 0) m /= 5;
      if (m === 1) return U1[3](R, L);
      return { t: '분모의 소인수 중 2, 5가 아닌 것을 약분으로 없애기', e: `${frac(n, two * k, { reduce: false })} = ${frac(nn, dd)}<br>분모에 2, 5 말고 남는 수 ${m}을 없애야 함 → ${x} = ${m}`, q: `분수 ${frac(n, two * k, { reduce: false })} × ${x} 가 유한소수가 되도록 하는 가장 작은 자연수 ${x}의 값은?`, a: String(m), n: m, d: [String(m * 2), String(m + 2), String(Math.max(1, m - 2)), String(two * k), String(m * 3)] };
    },
    // 순환소수 대소/계산
    (R, L) => {
      const k1 = R.int(1, 8), k2 = R.int(1, 8);
      const [n, d] = reduce(k1 + k2, 9);
      return { t: '0.<span class="ov">a</span> = a/9', e: `${frac(k1, 9, { reduce: false })} + ${frac(k2, 9, { reduce: false })} = ${frac(k1 + k2, 9, { reduce: false, keep: true })} = ${frac(n, d)}`, q: `0.<span class="ov">${k1}</span> + 0.<span class="ov">${k2}</span> 의 값을 기약분수로 나타내면?`, a: frac(n, d), d: [frac(k1 + k2, 10), frac(k1 + k2, 99), frac(k1 + k2 + 1, 9), frac(k1 * k2, 9), frac(k1 + k2, 18)], order: false };
    },
    // 옳은 것 고르기(개념)
    { min: 1, max: 3, f: (R) => {
      const T = ['모든 유한소수는 유리수이다.', '순환소수는 모두 유리수이다.', '정수가 아닌 유리수는 유한소수 또는 순환소수로 나타낼 수 있다.', '기약분수의 분모의 소인수가 2나 5뿐이면 유한소수이다.'];
      const F = ['모든 무한소수는 유리수이다.', '순환소수 중에는 분수로 나타낼 수 없는 것도 있다.', '분모에 3이 있는 분수는 항상 순환소수이다.', '0.333…은 유한소수이다.', '모든 분수는 유한소수로 나타낼 수 있다.', '유한소수 중에는 유리수가 아닌 것도 있다.'];
      return { t: '유리수 = 정수 + 유한소수 + 순환소수', e: '정수가 아닌 유리수 = 유한소수 또는 순환소수', q: '다음 중 옳은 것은?', a: R.pick(T), d: R.sample(F, 4), order: false };
    } },
    { min: 4, max: 5, f: (R, L) => {
      // a/(2^m * 3 * 7)이 유한소수, a는 두자리 자연수 개수
      const k = R.pick([3, 7, 9, 11, 21]); const d = R.pick([2, 4, 8, 5, 20, 40]) * k; const lo = 10, hi = 99;
      let c = 0; for (let i = lo; i <= hi; i++) if (i % k === 0) c++;
      return { t: '분모의 2, 5 이외 소인수의 배수가 분자에 있어야 함', e: `분모 ${d} = ${d / k} × ${k} → ${a}는 ${k}의 배수<br>두 자리 ${k}의 배수: ${c}개`, q: `분수 ${fr(a, d)} 가 유한소수로 나타내어질 때, ${a}가 될 수 있는 두 자리 자연수의 개수는?`, a: String(c), n: c, d: [String(c + 1), String(c - 1), String(c + 2), String(Math.floor(90 / d)), String(c * 2)] };
    } },
  ];

  /* ===== 2. 식의 계산 ===== */
  const U2 = [
    // 지수법칙
    (R, L) => {
      const m = R.int(2, 5), n = R.int(2, 5), p = R.int(2, 3);
      const t = R.lv(L, [0, 1, 2, 2, 3]);
      if (t === 0) return { t: 'a<sup>m</sup> × a<sup>n</sup> = a<sup>m+n</sup>', e: `지수끼리 더하기: ${m} + ${n} = ${m + n}`, q: `${sup(a, m)} × ${sup(a, n)} 을 간단히 하면?`, a: sup(a, m + n), d: [sup(a, m * n), sup(a, Math.abs(m - n) || 1), sup('2' + a, m + n), sup(a, m + n + 1)], order: false };
      if (t === 1) return { t: '(a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup>', e: `지수끼리 곱하기: ${m} × ${p} = ${m * p}`, q: `(${sup(a, m)})<sup>${p}</sup> 을 간단히 하면?`, a: sup(a, m * p), d: [sup(a, m + p), sup(a, m * p + 1), sup(a, m ** p), p + sup(a, m)], order: false };
      if (t === 2) { const k = R.int(2, 3); return { t: '(ab)<sup>n</sup> = a<sup>n</sup>b<sup>n</sup>', e: `${k}<sup>${p}</sup> = ${k ** p}, 지수는 각각 × ${p}`, q: `(${k}${sup(x, m)}${y})<sup>${p}</sup> 을 간단히 하면?`, a: `${k ** p}${sup(x, m * p)}${sup(y, p)}`, d: [`${k * p}${sup(x, m * p)}${sup(y, p)}`, `${k ** p}${sup(x, m + p)}${sup(y, p)}`, `${k}${sup(x, m * p)}${sup(y, p)}`, `${k ** p}${sup(x, m * p)}${y}`], order: false }; }
      const e = R.int(2, 4); const big = m + n + e;
      return { t: 'a<sup>m</sup> ÷ a<sup>n</sup> = a<sup>m−n</sup> (m &gt; n)', e: `${m} + ${n} − ${e} = ${m + n - e}`, q: `${sup(2, m)} × ${sup(2, n)} ÷ ${sup(2, e)} = ${sup(2, '□')} 일 때, □ 안에 알맞은 수는?`, a: String(m + n - e), n: m + n - e, d: [String(big), String(m * n - e), String(m + n), String(m * n / e | 0 || 7)] };
    },
    // 단항식 곱셈 나눗셈
    (R, L) => {
      const c1 = R.nz(-4, 6), c2 = R.nz(-3, 4), e1 = R.int(1, 3), e2 = R.int(1, 3), f1 = R.int(0, 2), f2 = R.int(1, 2);
      if (L <= 2) {
        const c = c1 * c2; const ex = e1 + e2, fy = f1 + f2;
        const mono = (k, ex, fy) => (k === 1 ? '' : k === -1 ? '−' : num(k)) + (ex ? (ex === 1 ? x : sup(x, ex)) : '') + (fy ? (fy === 1 ? y : sup(y, fy)) : '');
        return { t: '계수끼리 곱하고, 같은 문자끼리 지수 더하기', e: `계수 ${paren(c1)} × ${paren(c2)} = ${num(c)}, 문자는 지수끼리 더하기`, q: `${paren(c1)}${e1 === 1 ? x : sup(x, e1)}${f1 ? (f1 === 1 ? y : sup(y, f1)) : ''} × ${paren(c2)}${e2 === 1 ? x : sup(x, e2)}${f2 === 1 ? y : sup(y, f2)} 을 간단히 하면?`, a: mono(c, ex, fy), d: [mono(-c, ex, fy), mono(c1 + c2, ex, fy), mono(c, e1 * e2, fy), mono(c, ex, fy + 1), mono(c, ex + 1, fy)], order: false };
      }
      // A × B ÷ C
      const A = R.nz(2, 6) * R.sign(), B = R.int(2, 6), Cc = R.pick([2, 3, 4, 6].filter(t => (A * B) % t === 0) .concat([1]));
      const ea = R.int(2, 4), eb = R.int(1, 3), ec = R.int(1, 2); const coef = A * B / Cc;
      const mono = (k, ex) => (k === 1 ? '' : k === -1 ? '−' : num(k)) + (ex === 0 ? '' : ex === 1 ? x : sup(x, ex));
      const res = mono(coef, ea + eb - ec) + y;
      return { t: '나눗셈은 역수의 곱셈으로: A ÷ B = A × 1/B', e: `계수 ${paren(A)} × ${B} ÷ ${Cc} = ${num(coef)}<br>${x}의 지수 ${ea} + ${eb} − ${ec} = ${ea + eb - ec}`, q: `${paren(A)}${sup(x, ea)}${y} × ${B}${eb === 1 ? x : sup(x, eb)} ÷ ${Cc}${ec === 1 ? x : sup(x, ec)} 을 간단히 하면?`, a: res, d: [mono(-coef, ea + eb - ec) + y, mono(coef, ea + eb + ec) + y, mono(A * B * Cc, ea + eb - ec) + y, mono(coef, ea * eb - ec) + y, mono(coef, ea + eb - ec)], order: false };
    },
    // 다항식 덧셈뺄셈
    (R, L) => {
      const a1 = R.nz(-5, 6), b1 = R.nz(-6, 6), a2 = R.nz(-5, 6), b2 = R.nz(-6, 6); const k = L >= 3 ? R.int(2, 3) : 1;
      const s = R.chance(.5) ? 1 : -1;
      const A = a1 + s * k * a2, B = b1 + s * k * b2;
      const P1 = `(${polyX([a1, b1])})`, P2 = `(${polyX([a2, b2])})`;
      const q = `${P1} ${s > 0 ? '+' : '−'} ${k > 1 ? k : ''}${P2} 를 간단히 하면?`;
      return { t: '동류항: 문자와 차수가 같은 항끼리 계산', e: `괄호를 풀고 동류항끼리<br>${x}항 ${num(A)}, 상수항 ${num(B)}`, q, a: polyX([A, B]), d: [polyX([a1 - s * k * a2, B]), polyX([A, b1 - s * k * b2]), polyX([A, b1 + s * b2]), polyX([a1 + s * a2, B]), polyX([A + 1, B])], order: false };
    },
    // 이차식 덧셈뺄셈
    { min: 2, max: 5, f: (R, L) => {
      const c = [R.nz(-4, 5), R.nz(-5, 5), R.nz(-6, 6)], d = [R.nz(-4, 5), R.nz(-5, 5), R.nz(-6, 6)];
      const r = c.map((v, i) => v - d[i]);
      return { t: '−(a − b) = −a + b', e: `− 뒤 괄호는 부호를 모두 바꿔서 풀기<br>= ${polyX(r)}`, q: `(${polyX(c)}) − (${polyX(d)}) 를 간단히 하면?`, a: polyX(r), d: [polyX(c.map((v, i) => v + d[i])), polyX([r[0], c[1] + d[1], r[2]]), polyX([r[0], r[1], c[2] + d[2]]), polyX([c[0] + d[0], r[1], r[2]]), polyX([r[0], -r[1], r[2]])], order: false };
    } },
    // 분배법칙 전개 (단항식×다항식)
    (R, L) => {
      const m = R.nz(-4, 5), p = R.nz(-5, 5), q = R.nz(-6, 6);
      const r = R.lv(L, [1, 1, 2, 2, 2]);
      if (r === 1) return { t: '분배법칙: a(b + c) = ab + ac', e: `${x}를 괄호 안 각 항에 곱하기<br>= ${polyX([m * p, m * q, 0])}`, q: `${m === -1 ? '−' : m === 1 ? '' : num(m)}${x}(${polyX([p, q])}) 를 전개하면?`, a: polyX([m * p, m * q, 0]), d: [polyX([m * p, q, 0]), polyX([m * p, m * q]), polyX([p, m * q, 0]), polyX([m * p, -m * q, 0]), polyX([m + p, m * q, 0])], order: false };
      const n = R.nz(-3, 4), s = R.nz(-5, 5);
      // m x(px+q) + n(sx ...) → keep simple: mx(px+q) - n x(x+s)
      const A = m * p - n, B = m * q - n * s;
      const co = c => (c === 1 ? '' : c === -1 ? '−' : num(c));
      return { t: '분배법칙으로 전개 → 동류항 정리', e: `각각 전개 → 동류항 정리<br>= ${polyX([A, B, 0])}`, q: `${co(m)}${x}(${polyX([p, q])}) ${n > 0 ? '−' : '+'} ${co(Math.abs(n))}${x}(${polyX([1, s])}) 를 간단히 하면?`, a: polyX([A, B, 0]), d: [polyX([m * p + n, B, 0]), polyX([A, m * q + n * s, 0]), polyX([A, B]), polyX([A, -B, 0]), polyX([m * p - n, m * q - s, 0])], order: false };
    },
    // 식의 값 대입
    (R, L) => {
      const xv = R.nz(-3, 4), yv = R.nz(-3, 3); const p = R.nz(-4, 5), q = R.nz(-4, 5), r = R.lv(L, [0, 0, 1, 1, 1]) ? R.nz(-3, 3) : 0;
      const val = p * xv + q * yv + r * xv * yv;
      const expr = poly([[p, x], [q, y], [r, x + y]]);
      return { t: '음수 대입은 괄호 씌워서!', e: `${x}에 ${paren(xv)}, ${y}에 ${paren(yv)} 대입<br>= ${num(val)}`, q: `${x} = ${num(xv)}, ${y} = ${num(yv)} 일 때, ${expr} 의 값은?`, a: num(val), n: val, d: [num(p * xv - q * yv + r * xv * yv), num(-val), num(p * yv + q * xv + r * xv * yv), num(val + 2)] };
    },
    // 등식 변형 (y에 대하여 풀기)
    { min: 2, max: 5, f: (R, L) => {
      const p = R.nz(-4, 5), q = R.pick([1, 2, 3, -1, -2]), c = R.nz(-8, 8);
      // p x + q y = c  →  y = (c - p x)/q
      const yExpr = q === 1 ? polyX([-p, c]) : q === -1 ? polyX([p, -c]) : (() => { return `${fr(polyX([-p, c]), q > 0 ? q : num(q))}`; })();
      const wrong1 = q === 1 ? polyX([p, c]) : fr(polyX([p, c]), num(q));
      const wrong2 = q === 1 ? polyX([-p, -c]) : fr(polyX([-p, -c]), num(q));
      const wrong3 = polyX([-p * q, c * q]);
      const wrong4 = q === 1 ? polyX([-p, c * 2]) : fr(polyX([p, -c]), q > 0 ? q : num(q));
      return { t: '구하는 문자만 한쪽에 남기고 이항 → 계수로 나누기', e: `${y}항만 남기고 이항한 뒤 ${num(q)}로 나누기<br>${y} = ${yExpr}`, q: `등식 ${poly([[p, x], [q, y]])} = ${num(c)} 을 ${y}에 대하여 풀면?`, a: `${y} = ${yExpr}`, d: [`${y} = ${wrong1}`, `${y} = ${wrong2}`, `${y} = ${wrong3}`, `${y} = ${wrong4}`, `${y} = ${polyX([p, -c])}`], order: false };
    } },
    // 넓이/부피 문자식 (최상)
    { min: 4, max: 5, f: (R) => {
      const k = R.int(2, 4), m = R.int(2, 5);
      // 직육면체 가로 k a, 세로 m b, 부피 V = k*m*h*a^2 b^2 → 높이
      const h = R.int(2, 5);
      return { t: '(직육면체 부피) = (가로) × (세로) × (높이)', e: `높이 = 부피 ÷ (가로 × 세로)<br>= ${h}${a}${b}`, q: `부피가 ${k * m * h}${sup(a, 3)}${sup(b, 2)} 인 직육면체의 가로가 ${k}${a}, 세로가 ${m}${a}${b} 일 때, 높이는?`, a: `${h}${a}${b}`, d: [`${h}${sup(a, 2)}${b}`, `${h}${a}`, `${h * k}${a}${b}`, `${h}${b}`, `${h + 1}${a}${b}`], order: false };
    } },
  ];

  /* ===== 3. 일차부등식 ===== */
  const esc = s => s.replace('<', '&lt;').replace('>', '&gt;');
  const ineqStr = (s, v) => `${x} ${esc(s)} ${v}`;
  const flip = s => ({ '<': '>', '>': '<', '≤': '≥', '≥': '≤' }[s]);
  const U3 = [
    // 부등식 성질
    (R) => {
      const T = [`${a} &lt; ${b} 이면 ${a} + 3 &lt; ${b} + 3`, `${a} &lt; ${b} 이면 −2${a} &gt; −2${b}`, `${a} &lt; ${b} 이면 ${fr(a, 3)} &lt; ${fr(b, 3)}`, `${a} &lt; ${b} 이면 ${a} − 5 &lt; ${b} − 5`];
      const F = [`${a} &lt; ${b} 이면 −${a} &lt; −${b}`, `${a} &lt; ${b} 이면 −3${a} + 1 &lt; −3${b} + 1`, `${a} &lt; ${b} 이면 ${fr(a, '−2')} &lt; ${fr(b, '−2')}`, `${a} &lt; ${b} 이면 2${a} &gt; 2${b}`, `${a} &lt; ${b} 이면 ${a} − 1 &gt; ${b} − 1`];
      return { t: 'a &lt; b, c &lt; 0 이면 ac &gt; bc', e: '음수를 곱하거나 나누면 부등호 방향이 바뀜', q: '다음 중 옳은 것은?', a: R.pick(T), d: R.sample(F, 4), order: false };
    },
    // 일차부등식 풀기
    (R, L) => {
      const sol = R.int(-6, 6); const s = R.pick(['<', '>', '≤', '≥']);
      let p = R.nz(-5, 6); if (L <= 1) p = Math.abs(p) || 2;
      const q = R.int(-8, 8); const c = p * sol + q;
      const s2 = p > 0 ? s : flip(s);
      let lhs = polyX([p, q]), rhs = num(c);
      if (L >= 3) { const t = R.nz(-3, 3); lhs = polyX([p + t, q]); rhs = polyX([t, c]); }
      return { t: '음수로 곱하거나 나누면 부등호 방향이 바뀐다', e: `이항해서 ${num(p)}${x} ${esc(s)} ${num(c - q)}<br>${p < 0 ? '음수로 나누면 부등호 방향 바뀜 → ' : ''}${ineqStr(s2, num(sol))}`, q: `일차부등식 ${lhs} ${s} ${rhs} 의 해는?`, a: ineqStr(s2, num(sol)), d: [ineqStr(flip(s2), num(sol)), ineqStr(s2, num(-sol)), ineqStr(s2, num(sol + 1)), ineqStr(flip(s2), num(-sol)), ineqStr(s2, num(sol - 1))], order: false };
    },
    // 괄호/분수 부등식
    { min: 3, max: 5, f: (R, L) => {
      const sol = R.int(-5, 6); const d1 = R.pick([2, 3]), d2 = R.pick([4, 6].filter(v => v !== d1));
      // x/d1 - (x - k)/d2 < c  :  solve numerically: L = lcm; choose k, then c
      const k = R.int(1, 6); const Lm = CM.lcm(d1, d2);
      // (Lm/d1) x - (Lm/d2)(x-k) < Lm c → coef = Lm/d1 - Lm/d2
      const coef = Lm / d1 - Lm / d2; if (coef === 0) return U3[1](R, L);
      const rhsTimes = coef * sol + (Lm / d2) * k; // = Lm*c
      if (rhsTimes % Lm !== 0) { /* use fraction c */ }
      const cN = rhsTimes, cD = Lm;
      const s = coef > 0 ? '<' : '>';
      return { t: '분수 계수는 분모의 최소공배수를 양변에 곱하기', e: `양변에 ${Lm} 곱하고 정리<br>${ineqStr(s, num(sol))}`, q: `일차부등식 ${fr(x, d1)} − ${fr(`${x} − ${k}`, d2)} &lt; ${frac(cN, cD)} 의 해는?`, a: ineqStr(s, num(sol)), d: [ineqStr(flip(s), num(sol)), ineqStr(s, num(sol + 2)), ineqStr(s, num(-sol)), ineqStr(s, num(sol - 1)), ineqStr(flip(s), num(sol + 1))], order: false };
    } },
    // 자연수 해 개수
    (R, L) => {
      const p = R.int(2, 5), n = R.int(3, 8); const q = R.int(-5, 5); const c = p * n + q;
      return { t: '부등식을 풀고 범위 안의 자연수 세기', e: `${p}${x} ≤ ${num(c - q)} → ${x} ≤ ${n}<br>자연수 1 ~ ${n} → ${n}개`, q: `일차부등식 ${polyX([p, q])} ≤ ${num(c)} 를 만족하는 자연수 ${x}의 개수는?`, a: String(n), n, d: [String(n + 1), String(n - 1), String(n + 2), String(c)] };
    },
    // 수직선 해 → 부등식
    (R) => {
      const v = R.int(-4, 4), closed = R.chance(.5), right = R.chance(.5);
      const X = t => 20 + (t + 5) * 22;
      let s = `<line x1="10" y1="30" x2="250" y2="30" stroke="#333"/>`;
      for (let t = -5; t <= 5; t++) s += `<line x1="${X(t)}" y1="26" x2="${X(t)}" y2="34" stroke="#333"/><text x="${X(t) - 4}" y="50" font-size="11">${t}</text>`;
      s += `<line x1="${X(v)}" y1="30" x2="${X(v)}" y2="12" stroke="#5E7D1B" stroke-width="2"/><line x1="${X(v)}" y1="12" x2="${right ? 245 : 15}" y2="12" stroke="#5E7D1B" stroke-width="2"/>`;
      s += `<circle cx="${X(v)}" cy="30" r="5" fill="${closed ? '#5E7D1B' : '#fff'}" stroke="#5E7D1B" stroke-width="2"/>`;
      const sym = right ? (closed ? '≥' : '>') : (closed ? '≤' : '<');
      return { t: '● 는 ≤, ≥ (포함) / ○ 는 &lt;, &gt; (포함 안 함)', e: `${closed ? '● 포함' : '○ 포함 안 함'}, ${right ? '오른쪽' : '왼쪽'} 방향<br>${ineqStr(sym, num(v))}`, q: `수직선 위에 나타낸 해와 같은 것은?<br>${CM.svg(260, 56, s)}`, a: ineqStr(sym, num(v)), d: [ineqStr(flip(sym), num(v)), ineqStr(right ? (closed ? '>' : '≥') : (closed ? '<' : '≤'), num(v)), ineqStr(sym, num(-v || 1)), ineqStr(sym, num(v + 1))], order: false };
    },
    // 활용 (개수)
    { min: 2, max: 5, f: (R, L) => {
      const price = R.pick([500, 700, 800, 1000, 1200]), base = R.pick([1000, 2000, 3000]), budget = R.pick([8000, 10000, 12000, 15000, 20000]);
      const n = Math.floor((budget - base) / price);
      return { t: '(전체 금액) ≤ (예산) 으로 식 세우기', e: `${CM.comma(price)}${x} + ${CM.comma(base)} ≤ ${CM.comma(budget)}<br>${x} ≤ ${CM.round((budget - base) / price, 2)} → 최대 ${n}개`, q: `한 개에 ${CM.comma(price)}원인 볼펜을 몇 개 사고, ${CM.comma(base)}원짜리 공책을 한 권 사려고 한다. 전체 금액이 ${CM.comma(budget)}원 이하가 되게 하려면 볼펜은 최대 몇 개까지 살 수 있는가?`, a: n + '개', n, fmt: v => v + '개', d: [(n + 1) + '개', (n - 1) + '개', Math.floor(budget / price) + '개', (n + 2) + '개'] };
    } },
    // 해가 주어질 때 상수 a
    { min: 4, max: 5, f: (R) => {
      const sol = R.int(-4, 5), p = R.int(2, 5), q = R.int(1, 6);
      // p x - a > q  의 해가 x > sol → a = p*sol - q
      const A = p * sol - q;
      return { t: '해를 구한 식과 주어진 해를 비교', e: `${x} &gt; ${fr(`${q} + ${a}`, p)} 이므로 ${fr(`${q} + ${a}`, p)} = ${num(sol)}<br>${a} = ${num(A)}`, q: `일차부등식 ${p}${x} − ${a} &gt; ${q} 의 해가 ${x} &gt; ${num(sol)} 일 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(p * sol + q), num(A + p), num(A - 1)] };
    } },
  ];

  /* ===== 4. 연립일차방정식 ===== */
  function sys(R, L) {
    const xs = R.int(-5, 6), ys = R.int(-5, 6);
    let a1 = R.nz(-4, 5), b1 = R.nz(-4, 5), a2 = R.nz(-4, 5), b2 = R.nz(-4, 5);
    while (a1 * b2 - a2 * b1 === 0) { b2 = R.nz(-4, 5); }
    if (L <= 1) { a1 = 1; b1 = R.pick([1, -1]); }
    return { xs, ys, a1, b1, a2, b2, c1: a1 * xs + b1 * ys, c2: a2 * xs + b2 * ys };
  }
  const eq = (p, q, c) => `${poly([[p, x], [q, y]])} = ${num(c)}`;
  const brace = (e1, e2) => `<span class="sys"><span>${e1}</span><span>${e2}</span></span>`;
  const U4 = [
    // 해 구하기
    (R, L) => {
      const s = sys(R, L); const sol = (p, q) => `${x} = ${num(p)}, ${y} = ${num(q)}`;
      return { t: '가감법: 계수를 맞춰 더하거나 빼서 한 문자 없애기', e: `가감법으로 한 문자 없애기<br>${x} = ${num(s.xs)}, ${y} = ${num(s.ys)}`, q: `연립방정식 ${brace(eq(s.a1, s.b1, s.c1), eq(s.a2, s.b2, s.c2))} 의 해는?`, a: sol(s.xs, s.ys), d: [sol(s.ys, s.xs), sol(-s.xs, s.ys), sol(s.xs, -s.ys), sol(s.xs + 1, s.ys), sol(-s.xs, -s.ys)], order: false };
    },
    // x+y 값
    (R, L) => {
      const s = sys(R, L); const v = s.xs + s.ys;
      return { t: '연립방정식을 먼저 풀고 값 대입', e: `해: ${x} = ${num(s.xs)}, ${y} = ${num(s.ys)}<br>${a} + ${b} = ${num(v)}`, q: `연립방정식 ${brace(eq(s.a1, s.b1, s.c1), eq(s.a2, s.b2, s.c2))} 의 해를 ${x} = ${a}, ${y} = ${b} 라 할 때, ${a} + ${b} 의 값은?`, a: num(v), n: v, d: [num(s.xs - s.ys), num(s.xs * s.ys), num(-v), num(v + 1)] };
    },
    // 해가 주어지고 계수 찾기
    { min: 2, max: 5, f: (R) => {
      const xs = R.int(-4, 5), ys = R.int(-4, 5), p = R.nz(-4, 5), k = R.nz(-4, 5);
      const c = p * xs + k * ys;
      return { t: '해 → 방정식에 대입하면 등식이 성립', e: `${x}, ${y}에 대입: ${num(p * xs)} + ${a} × ${paren(ys)} = ${num(c)}<br>${a} = ${num(k)}`, q: `${x} = ${num(xs)}, ${y} = ${num(ys)} 이 일차방정식 ${p === 1 ? '' : p === -1 ? '−' : num(p)}${x} + ${a}${y} = ${num(c)} 의 해일 때, 상수 ${a}의 값은?`, a: num(k), n: k, d: [num(-k), num(k + 1), num(k * 2), num(c)] };
    } },
    // 일차방정식 자연수 해 개수
    (R, L) => {
      const p = R.int(1, 4), q = R.int(1, 4); const c = R.int(10, 24);
      let n = 0; for (let i = 1; i < c; i++) for (let j = 1; j < c; j++) if (p * i + q * j === c) n++;
      if (n === 0) return U4[3](R, L);
      return { t: 'x에 1, 2, 3 … 을 차례로 대입해 y도 자연수인지 확인', e: (() => { const P = []; for (let i = 1; i < c; i++) for (let j = 1; j < c; j++) if (p * i + q * j === c) P.push(`(${i}, ${j})`); return `${P.join(', ')}<br>${n}개`; })(), q: `${x}, ${y}가 자연수일 때, 일차방정식 ${poly([[p, x], [q, y]])} = ${c} 의 해의 개수는?`, a: n + '개', n, fmt: v => v + '개', d: [(n + 1) + '개', (n - 1 >= 0 ? n - 1 : n + 3) + '개', (n + 2) + '개', c + '개'] };
    },
    // 활용 (닭과 토끼 / 가격)
    { min: 2, max: 5, f: (R, L) => {
      const t = R.pick([0, 1]);
      if (t === 0) { const c = R.int(3, 12), r = R.int(3, 12); return { t: '두 가지 조건 → 미지수 2개, 식 2개', e: `닭 ${x}, 토끼 ${y}<br>${x} + ${y} = ${c + r}, 2${x} + 4${y} = ${2 * c + 4 * r}<br>${y} = ${r}`, q: `닭과 토끼가 모두 ${c + r}마리 있고, 다리 수의 합은 ${2 * c + 4 * r}개이다. 토끼는 몇 마리인가?`, a: r + '마리', n: r, fmt: v => v + '마리', d: [c + '마리', (r + 1) + '마리', (r - 1) + '마리', (r + 2) + '마리'] }; }
      const p1 = R.pick([500, 800, 1000]), p2 = R.pick([1200, 1500, 2000]), n1 = R.int(2, 8), n2 = R.int(2, 8);
      return { t: '(개수의 합), (금액의 합)으로 식 2개 세우기', e: `사탕 ${x}개, 초콜릿 ${y}개<br>${x} + ${y} = ${n1 + n2}, ${p1}${x} + ${p2}${y} = ${p1 * n1 + p2 * n2}<br>${y} = ${n2}`, q: `한 개에 ${CM.comma(p1)}원인 사탕과 ${CM.comma(p2)}원인 초콜릿을 모두 ${n1 + n2}개 사고 ${CM.comma(p1 * n1 + p2 * n2)}원을 냈다. 초콜릿은 몇 개 샀는가?`, a: n2 + '개', n: n2, fmt: v => v + '개', d: [n1 + '개', (n2 + 1) + '개', (n2 - 1) + '개', (n2 + 2) + '개'] };
    } },
    // 해가 무수히 많음/없음
    { min: 4, max: 5, f: (R) => {
      const p = R.nz(-3, 4), q = R.nz(-3, 4), c = R.nz(-6, 6), k = R.pick([2, 3, -2]);
      const none = R.chance(.5);
      const A = q * k;
      const cc = none ? c * k + R.nz(-3, 3) : c * k;
      return { t: '해가 없다: a/a\' = b/b\' ≠ c/c\', 무수히 많다: a/a\' = b/b\' = c/c\'', e: `${none ? '해가 없으려면' : '해가 무수히 많으려면'} ${x}, ${y}의 계수 비가 같아야 함<br>${fr(p, p * k)} = ${fr(q, a)} → ${a} = ${num(A)}`, q: `연립방정식 ${brace(eq(p, q, c), `${poly([[p * k, x], [1, a + y]])} = ${num(cc)}`)} 의 해가 ${none ? '없을' : '무수히 많을'} 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(q), num(A + k), num(p * k)] };
    } },
  ];

  /* ===== 5. 일차함수와 그래프 ===== */
  const lin = (m, n) => `${y} = ${polyX([m, n])}`;
  const U5 = [
    // 함숫값
    (R, L) => {
      const m = R.nz(-4, 5), n = R.int(-6, 6), t = R.int(-4, 4); const v = m * t + n;
      return { t: 'f(a) → x 대신 a 대입', e: `f(${num(t)}) = ${num(m)} × ${paren(t)} ${n < 0 ? '−' : '+'} ${Math.abs(n)} = ${num(v)}`, q: `일차함수 f(${x}) = ${polyX([m, n])} 에서 f(${num(t)}) 의 값은?`, a: num(v), n: v, d: [num(m * t - n), num(-v), num(m + t + n), num(v + m)] };
    },
    // 기울기·y절편·x절편
    (R, L) => {
      const m = R.nz(-4, 4), k = R.int(-4, 4), n = -m * k; // x절편 k (정수)
      const ask = R.pick(L <= 1 ? ['기울기', 'y절편'] : ['기울기', 'y절편', 'x절편', '합']);
      const vals = { 기울기: m, 'y절편': n, 'x절편': k, 합: m + n + k };
      const v = vals[ask];
      const label = { 기울기: '기울기는', 'y절편': `${y}절편은`, 'x절편': `${x}절편은`, 합: `기울기, ${x}절편, ${y}절편의 합은` }[ask];
      return { t: 'y = ax + b 에서 기울기 a, y절편 b, x절편 −b/a', e: `기울기 ${num(m)}, ${y}절편 ${num(n)}, ${x}절편 ${num(k)}`, q: `일차함수 ${lin(m, n)} 의 그래프의 ${label}?`, a: num(v), n: v, d: [num(-v), num(m), num(n), num(k), num(v + 1)] };
    },
    // 평행이동
    (R) => {
      const m = R.nz(-4, 4), n = R.int(-5, 5), k = R.nz(-5, 5);
      return { t: 'y축 방향으로 k만큼 평행이동: y = ax + k', e: `${y} = ${polyX([m, k])} 에 ${x} = 2 대입<br>${a} = ${num(2 * m + k)}`, q: `일차함수 ${y} = ${polyX([m, 0])} 의 그래프를 ${y}축의 방향으로 ${num(k)}만큼 평행이동한 그래프가 점 (2, ${a})를 지날 때, ${a}의 값은?`, a: num(2 * m + k), n: 2 * m + k, d: [num(2 * m - k), num(m + k), num(-2 * m + k), num(2 * k + m)] };
    },
    // 두 점 지나는 직선 기울기
    (R, L) => {
      const x1 = R.int(-4, 3), dx = R.nz(-3, 4), m = R.nz(-3, 3); const y1 = R.int(-5, 5); const x2 = x1 + dx, y2 = y1 + m * dx;
      if (L <= 2) return { t: '(기울기) = (y의 증가량) / (x의 증가량)', e: `기울기 = ${fr(`${y}의 증가량`, `${x}의 증가량`)} = ${fr(num(y2 - y1), num(dx))} = ${num(m)}`, q: `두 점 (${num(x1)}, ${num(y1)}), (${num(x2)}, ${num(y2)})를 지나는 직선의 기울기는?`, a: num(m), n: m, d: [num(-m), frac(dx, m * dx || 1), num(m + 1), num(y2 - y1)] };
      const n = y1 - m * x1;
      return { t: '기울기 구하기 → 한 점 대입해 y절편 구하기', e: `기울기 = ${fr(num(y2 - y1), num(dx))} = ${num(m)}<br>점 대입 → ${y}절편 ${num(n)}`, q: `두 점 (${num(x1)}, ${num(y1)}), (${num(x2)}, ${num(y2)})를 지나는 직선을 그래프로 하는 일차함수의 식은?`, a: lin(m, n), d: [lin(-m, n), lin(m, -n), lin(m, n + 1), lin(m, y1), lin(-m, -n)], order: false };
    },
    // 그래프 보고 식
    (R) => {
      const m = R.nz(-2, 2), n = R.int(-3, 3); if (n === 0 && m === 1) return U5[4](R);
      const g = plane({ xmin: -5, xmax: 5, ymin: -5, ymax: 5, unit: 18, fns: [t => m * t + n], ticks: 1 });
      return { t: '그래프 → y절편과 기울기 읽기', e: `${y}절편 ${num(n)}, 오른쪽으로 1칸 갈 때 ${num(m)}칸 → 기울기 ${num(m)}`, q: `다음 그래프가 나타내는 일차함수의 식은?<br>${g}`, a: lin(m, n), d: [lin(-m, n), lin(m, -n), lin(m * 2, n), lin(-m, -n), lin(m, n + 1)], order: false };
    },
    // 그래프 성질 (지나지 않는 사분면)
    { min: 3, max: 5, f: (R) => {
      const m = R.nz(-4, 4), n = R.nz(-5, 5);
      const quad = m > 0 && n > 0 ? 4 : m > 0 && n < 0 ? 2 : m < 0 && n > 0 ? 3 : 1;
      return { t: 'a &gt; 0, b &gt; 0 이면 제4사분면을 지나지 않음 (부호로 판단)', e: `기울기 ${m > 0 ? '양수' : '음수'}, ${y}절편 ${n > 0 ? '양수' : '음수'}<br>제${quad}사분면을 지나지 않음`, q: `일차함수 ${lin(m, n)} 의 그래프가 지나지 <u>않는</u> 사분면은?`, a: `제${quad}사분면`, d: [1, 2, 3, 4].filter(v => v !== quad).map(v => `제${v}사분면`).concat(['모든 사분면을 지난다']), order: false };
    } },
    // 기울기 a, 절편 조건으로 a+b
    { min: 4, max: 5, f: (R) => {
      const m = R.nz(-3, 3), xi = R.nz(-4, 4); const n = -m * xi; const yi = R.nz(-4, 4);
      // y = ax + b 가 y = mx + 5 와 평행, 점 (xi, 0) 지남 → a=m, b = -m*xi
      return { t: '평행한 두 직선은 기울기가 같다', e: `평행 → ${a} = ${num(m)}<br>(${num(xi)}, 0) 대입 → ${b} = ${num(n)}<br>${a} + ${b} = ${num(m + n)}`, q: `일차함수 ${y} = ${a}${x} + ${b} 의 그래프가 ${lin(m, yi === n ? yi + 1 : yi)} 의 그래프와 평행하고, ${x}절편이 ${num(xi)}일 때, ${a} + ${b} 의 값은?`, a: num(m + n), n: m + n, d: [num(m - n), num(-m + n), num(m * n), num(m + n + 1)] };
    } },
  ];

  /* ===== 6. 일차함수와 일차방정식의 관계 ===== */
  const U6 = [
    // 일차방정식 → 기울기
    (R, L) => {
      const p = R.nz(-4, 4), q = R.pick([1, 2, -1, -2, 3]), c = R.int(-8, 8);
      const [sn, sd] = reduce(-p, q);
      return { t: 'ax + by + c = 0 → 기울기 −a/b', e: `${y}에 대하여 풀면 ${x}의 계수가 기울기<br>${fr(num(-p), num(q))} = ${frac(sn, sd)}`, q: `일차방정식 ${poly([[p, x], [q, y]])} ${c < 0 ? '−' : '+'} ${Math.abs(c)} = 0 의 그래프의 기울기는?`, a: frac(sn, sd), d: [frac(-sn, sd), frac(sd, sn), frac(p, 1), frac(-c, q), frac(sn + sd, sd)], order: false };
    },
    // 두 직선 교점
    (R, L) => {
      const xs = R.int(-4, 4), ys = R.int(-4, 4); const m1 = R.nz(-3, 3); let m2 = R.nz(-3, 3); if (m2 === m1) m2 = -m1 || 2;
      const n1 = ys - m1 * xs, n2 = ys - m2 * xs; const pt = (p, q) => `(${num(p)}, ${num(q)})`;
      return { t: '교점 = 두 식을 연립한 해', e: `${polyX([m1, n1])} = ${polyX([m2, n2])}<br>${x} = ${num(xs)}, ${y} = ${num(ys)}`, q: `두 일차함수 ${lin(m1, n1)}, ${lin(m2, n2)} 의 그래프의 교점의 좌표는?`, a: pt(xs, ys), d: [pt(ys, xs), pt(-xs, ys), pt(xs, -ys), pt(xs + 1, ys), pt(-xs, -ys)], order: false };
    },
    // x=k, y=k 그래프
    (R) => {
      const px = R.nz(-4, 4), py = R.nz(-4, 4); const vert = R.chance(.5);
      const q = `점 (${num(px)}, ${num(py)})을 지나고 ${vert ? y + '축에 평행한' : x + '축에 평행한'} 직선의 방정식은?`;
      if (vert) return { q, a: `${x} = ${num(px)}`, d: [`${y} = ${num(px)}`, `${x} = ${num(py)}`, `${y} = ${num(py)}`, `${x} = ${num(-px)}`, `${y} = ${num(px)}${x}`], order: false, t: 'y축에 평행: x = p, x축에 평행: y = q', e: `${y}축에 평행 → ${x}좌표가 항상 ${num(px)}<br>${x} = ${num(px)}` };
      return { q, a: `${y} = ${num(py)}`, d: [`${x} = ${num(py)}`, `${x} = ${num(px)}`, `${y} = ${num(px)}`, `${y} = ${num(-py)}`, `${y} = ${num(py)}${x}`], order: false, t: 'y축에 평행: x = p, x축에 평행: y = q', e: `${x}축에 평행 → ${y}좌표가 항상 ${num(py)}<br>${y} = ${num(py)}` };
    },
    // 연립방정식 해 없음 ↔ 평행
    { min: 3, max: 5, f: (R) => {
      const p = R.nz(-3, 3), q = R.nz(-3, 3), k = R.pick([2, 3]); const c = R.nz(-5, 5);
      return { t: '평행: a/a\' = b/b\' ≠ c/c\'', e: `평행 → 계수 비는 같고 상수 비는 다름<br>${fr(p, p * k)} = ${fr(q, a)} → ${a} = ${num(q * k)}`, q: `두 일차방정식 ${poly([[p, x], [q, y]])} = ${num(c)}, ${poly([[p * k, x], [1, a + y]])} = ${num(c * k + 1)} 의 그래프가 서로 평행할 때, 상수 ${a}의 값은?`, a: num(q * k), n: q * k, d: [num(-q * k), num(q), num(p * k), num(q * k + 1)] };
    } },
    // 세 직선/넓이 (삼각형)
    { min: 2, max: 5, f: (R, L) => {
      const m = R.nz(-3, 3), xi = R.nz(-4, 4) * (L >= 4 ? 1 : 1), n = -m * xi;
      const area = Math.abs(xi * n) / 2;
      return { t: '(넓이) = ½ × |x절편| × |y절편|', e: `${x}절편 ${num(xi)}, ${y}절편 ${num(n)}<br>넓이 = ${fr(1, 2)} × ${Math.abs(xi)} × ${Math.abs(n)} = ${num(area)}`, q: `일차함수 ${lin(m, n)} 의 그래프와 ${x}축, ${y}축으로 둘러싸인 삼각형의 넓이는?`, a: num(area), n: area, d: [num(area * 2), num(area + 1), num(Math.abs(n)), num(Math.abs(xi) + Math.abs(n)), num(area + 0.5), num(area * 4), num(area + 2), num(area + 3)] };
    } },
    // 그래프에서 연립 해 읽기
    (R) => {
      const xs = R.int(-3, 3), ys = R.int(-3, 3); const m1 = R.pick([1, 2, -1]), m2 = R.pick([-2, -1, 1, 2].filter(v => v !== m1));
      const g = plane({ xmin: -5, xmax: 5, ymin: -5, ymax: 5, unit: 17, fns: [t => m1 * (t - xs) + ys, t => m2 * (t - xs) + ys], pts: [[xs, ys, 'P']], ticks: 1 });
      const pt = (p, q) => `${x} = ${num(p)}, ${y} = ${num(q)}`;
      return { t: '연립방정식의 해 = 두 그래프의 교점 좌표', e: `두 그래프의 교점 (${num(xs)}, ${num(ys)})이 해`, q: `두 일차방정식의 그래프가 아래와 같을 때, 이 연립방정식의 해는?<br>${g}`, a: pt(xs, ys), d: [pt(ys, xs), pt(-xs, ys), pt(xs, -ys), pt(xs + 1, ys + 1), pt(0, ys)], order: false };
    },
  ];

  CM.register('g08', { name: '중2', label: '예비중2 (중2-1 예습)', units: [
    { name: '유리수와 순환소수', gens: U1 },
    { name: '식의 계산', gens: U2 },
    { name: '일차부등식', gens: U3 },
    { name: '연립일차방정식', gens: U4 },
    { name: '일차함수와 그래프', gens: U5 },
    { name: '일차함수와 일차방정식의 관계', gens: U6 },
  ] });
})();
