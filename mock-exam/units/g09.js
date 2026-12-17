/* 예비중3 → 중3-1 (2022 개정) */
(function () {
  const { num, frac, fr, poly, polyX, paren, signed, gcd, reduce, plane, sup, comma, rootStr, simpSqrt } = CM;
  const sq = CM.sqrt;
  const x = '<i>x</i>', y = '<i>y</i>', a = '<i>a</i>', b = '<i>b</i>', c = '<i>c</i>', k = '<i>k</i>', t = '<i>t</i>';
  const x2 = sup(x, 2), y2 = sup(y, 2);

  /* ---------- 조사 (을/를, 이/가, 은/는, 과/와) ---------- */
  const tail = h => { let s = String(h).trim(); if (/<\/sup>(<\/span>)*$/.test(s)) return '곱'; s = s.replace(/<[^>]+>/g, '').replace(/[\s)]+$/, ''); return s.slice(-1); };
  const hb = ch => {
    if (/[0-9]/.test(ch)) return { b: '013678'.includes(ch), l: '178'.includes(ch) };
    const cc = ch.charCodeAt(0); if (cc >= 0xAC00 && cc <= 0xD7A3) { const tt = (cc - 0xAC00) % 28; return { b: tt > 0, l: tt === 8 }; }
    return { b: /[lmnr]/i.test(ch), l: /[lr]/i.test(ch) };
  };
  const eul = h => h + (hb(tail(h)).b ? '을' : '를');
  const iga = h => h + (hb(tail(h)).b ? '이' : '가');
  const eun = h => h + (hb(tail(h)).b ? '은' : '는');
  const wa = h => h + (hb(tail(h)).b ? '과' : '와');

  /* ---------- 공통 도구 ---------- */
  const pf = s0 => (s0.startsWith('−') ? `(${s0})` : s0);
  const q0 = (kk, v) => (kk === 1 ? v : `(${kk}${v})`);
  const co = (kk, v) => (kk === 1 ? v : kk === -1 ? '−' + v : num(kk) + v);
  const pt = (p, q) => `(${num(p)}, ${num(q)})`;
  const xe = v => `${x} = ${num(v)}`;
  const paren0 = s0 => (String(s0).startsWith('−') ? `(${s0})` : s0);
  /* null을 돌려주면 다시 만든다. 생성 함수 옆의 t 는 기본 팁 */
  const wrap = arr => arr.map(g => { const o = typeof g === 'function' ? { min: 1, max: 5, f: g } : g; const f = o.f; return { ...o, f: (R, L) => { for (let i = 0; i < 80; i++) { const r = f(R, L); if (r) { if (!r.t) r.t = o.t; return r; } } throw new Error('다시 만들기 실패'); } }; });
  /* 옳은 것 / 옳지 않은 것: T = 참 문장, F = [거짓 문장, 이유] */
  const tf = (R, T, F, tl = '') => {
    if (R.chance(.5)) { const ans = R.pick(T); const ds = R.sample(F, 4); return { q: '다음 중 옳은 것은?' + tl, a: ans, d: ds.map(f => f[0]), order: false, e: `${ds[0][0]} → 틀림: ${ds[0][1]}<br>옳은 것: ${ans}` }; }
    const f = R.pick(F); return { q: '다음 중 옳지 <u>않은</u> 것은?' + tl, a: f[0], d: R.sample(T, 4), order: false, e: `${f[1]}<br>옳지 않은 것: ${f[0]}` };
  };
  /* 값이 정답과 같은 오답 버리기: list = [[문자열, 값], ...] */
  const dv = (av, list) => list.filter(([, v]) => Math.abs(v - av) > 1e-9).map(([s]) => s);
  const factor = n => { const f = []; for (let p = 2; p <= n; p++) { let e = 0; while (n % p === 0) { n /= p; e++; } if (e) f.push([p, e]); } return f; };
  const fStr = f => f.map(([p, e]) => (e === 1 ? String(p) : sup(p, e))).join(' × ');
  const SF = [2, 3, 5, 6, 7, 10, 11, 13, 14, 15]; // 제곱인수가 없는 수

  /* ---------- 근호 도구 ---------- */
  const rt = (kk, m) => { const [s, u] = simpSqrt(m); return rootStr(kk * s, u); }; // k√m 간단히
  /* 근호식 [[계수, 근호 안], ...] → 간단히 정리한 문자열 (√ 항 먼저, 유리수 마지막) */
  const rx = terms => {
    const mp = new Map(); terms.forEach(([cc, m]) => { const [s, u] = simpSqrt(m); mp.set(u, (mp.get(u) || 0) + cc * s); });
    const ks = [...mp.keys()].filter(m => m !== 1).sort((p, q) => p - q); if (mp.has(1)) ks.push(1);
    return poly(ks.map(m => [mp.get(m), m === 1 ? '' : sq(m)]));
  };
  const rv = terms => terms.reduce((s, [cc, m]) => s + cc * Math.sqrt(m), 0);
  /* k√m / n (m은 제곱인수 없음, n > 0) */
  const rq = (kk, m, n) => { const g = gcd(kk, n) || 1; kk /= g; n /= g; if (n === 1) return rootStr(kk, m); if (m === 1) return frac(kk, n); return (kk < 0 ? '−' : '') + fr(rootStr(Math.abs(kk), m), n); };
  /* (p ± s√u) / d */
  const pmr = (p, s, u, d) => { const top = (p === 0 ? '±' : num(p) + ' ± ') + rootStr(s, u); return d === 1 ? top : fr(top, d); };

  /* ---------- 다항식 도구 (계수 배열: 높은 차수부터) ---------- */
  const pad = (A, n) => [...Array(Math.max(0, n - A.length)).fill(0), ...A];
  const padd = (A, B) => { const n = Math.max(A.length, B.length); const p = pad(A, n), q = pad(B, n); return p.map((v, i) => v + q[i]); };
  const psc = (A, s) => A.map(v => v * s);
  const pmul = (A, B) => { const r = Array(A.length + B.length - 1).fill(0); A.forEach((u, i) => B.forEach((v, j) => { r[i + j] += u * v; })); return r; };
  const pev = (A, s) => A.reduce((acc, cf) => acc * s + cf, 0);
  const ptrim = A => { let i = 0; while (i < A.length - 1 && Math.abs(A[i]) < 1e-9) i++; return A.slice(i); };
  const peq = (A, B) => { const p = ptrim(A), q = ptrim(B); return p.length === q.length && p.every((v, i) => Math.abs(v - q[i]) < 1e-9); };
  const pdivides = (A, D) => { const r = A.slice(); const n = D.length - 1; for (let i = 0; i + n < r.length; i++) { const cf = r[i] / D[0]; for (let j = 0; j <= n; j++) r[i + j] -= cf * D[j]; } return r.slice(r.length - n).every(v => Math.abs(v) < 1e-9); };
  /* x, y 동차식: [x²계수, xy계수, y²계수] 또는 [x계수, y계수] */
  const hxy = A => (A.length === 2 ? poly([[A[0], x], [A[1], y]]) : poly([[A[0], x2], [A[1], x + y], [A[2], y2]]));
  /* 인수분해 표기: fs = [계수배열...], kk = 앞의 상수, fm = 한 인수를 글자로 */
  const fac = (fs, kk = 1, fm = polyX) => {
    const keys = [], cnt = {};
    fs.forEach(f => { const s = fm(f); if (!(s in cnt)) { cnt[s] = 0; keys.push(s); } cnt[s]++; });
    keys.sort((p, q) => (p === x ? -1 : q === x ? 1 : 0));
    const pre = kk === 1 ? '' : kk === -1 ? '−' : num(kk);
    return pre + keys.map(s => (s === x && cnt[s] === 1 ? x : `(${s})` + (cnt[s] > 1 ? `<sup>${cnt[s]}</sup>` : ''))).join('');
  };
  const fexp = (fs, kk = 1) => psc(fs.reduce(pmul, [1]), kk);
  /* 정답과 전개식이 같은 오답은 버림 */
  const facQ = (q, ans, dl, e, fm = polyX) => { const E = fexp(...ans), seen = []; return { q, a: fac(...ans, fm), d: dl.filter(dd => { const v = fexp(...dd); if (peq(v, E) || seen.some(w => peq(w, v))) return false; seen.push(v); return true; }).map(dd => fac(...dd, fm)), order: false, e: (e ? e + '<br>' : '') + '= ' + fac(...ans, fm) }; };
  /* 전개 결과 문제: 정답 계수와 같은 오답 버림 */
  const expQ = (q, A, dl, e, fm = polyX) => ({ q, a: fm(A), d: dl.filter(dd => !peq(dd, A)).map(dd => fm(dd)), order: false, e: e + '<br>= ' + fm(A) });

  /* ===== 1. 제곱근과 실수 ===== */
  const U1 = [
    // 제곱근 구하기
    { min: 1, max: 3, t: '양수 <i>a</i>의 제곱근: ±√<i>a</i> (2개) / 0의 제곱근: 0 / 음수의 제곱근은 없다 / 제곱근 <i>a</i> = √<i>a</i>', f: (R, L) => {
      if (L === 1) { const n = R.int(2, 12), A = n * n; const ans = `±${n}`; return { q: `${A}의 제곱근은?`, a: ans, d: [String(n), num(-n), `±${A}`, `±${sq(n)}`, `±${2 * n}`], order: false, e: `${n}<sup>2</sup> = ${A}, (−${n})<sup>2</sup> = ${A}<br>${A}의 제곱근: ${ans}` }; }
      if (L === 2) {
        if (R.chance(.5)) { let p, q; do { p = R.int(1, 8); q = R.int(2, 9); } while (p >= q || gcd(p, q) !== 1); const ans = `±${frac(p, q)}`; return { q: `${frac(p * p, q * q)}의 제곱근은?`, a: ans, d: [frac(p, q), `±${frac(q, p)}`, `±${frac(p * p, q)}`, `±${frac(p, q * q)}`, `−${frac(p, q)}`], order: false, e: `(${frac(p, q)})<sup>2</sup> = ${frac(p * p, q * q)}, (−${frac(p, q)})<sup>2</sup> = ${frac(p * p, q * q)}<br>제곱근: ${ans}` }; }
        const n = R.int(2, 9); const A = num(n * n / 100); const ans = `±${num(n / 10)}`; return { q: `${A}의 제곱근은?`, a: ans, d: [num(n / 10), `±${num(n / 100)}`, `±${n}`, `±${num(n * n / 10)}`, `−${num(n / 10)}`], order: false, e: `${num(n / 10)}<sup>2</sup> = ${A}, (−${num(n / 10)})<sup>2</sup> = ${A}<br>제곱근: ${ans}` };
      }
      const v = R.int(0, 2);
      if (v === 0) { const kk = R.int(2, 5), A = kk ** 4; const ans = `±${kk}`; return { q: `${sq(A)}의 제곱근은?`, a: ans, d: [`±${kk * kk}`, String(kk), `±${A}`, String(kk * kk), `±${sq(kk)}`], order: false, e: `${sq(A)} = ${kk * kk}<br>${kk * kk}의 제곱근: ${ans}` }; }
      if (v === 1) { const n = R.int(3, 11); const ans = `±${n}`; return { q: `(−${n})<sup>2</sup>의 제곱근은?`, a: ans, d: [num(-n), String(n), `±${n * n}`, `±${sq(n)}`, String(n * n)], order: false, e: `(−${n})<sup>2</sup> = ${n * n}<br>${n * n}의 제곱근: ${ans}` }; }
      const n = R.int(3, 12); return { q: `제곱근 ${n * n}의 값은?`, a: String(n), d: [`±${n}`, num(-n), String(n * n), `±${sq(n)}`, sq(n)], order: false, e: `제곱근 ${n * n} = ${sq(n * n)}<br>= ${n}` };
    } },
    // 제곱근의 성질
    { t: `${sq(sup(a, 2))} = |${a}| (${a} ≥ 0이면 ${a}, ${a} &lt; 0이면 −${a}) / (${sq(a)})<sup>2</sup> = ${a} (${a} ≥ 0)`, f: (R, L) => {
      const form = (n) => R.pick([[`(${sq(n)})<sup>2</sup>`, n], [sq(`${n}<sup>2</sup>`), n], [sq(`(−${n})<sup>2</sup>`), n], [`(−${sq(n)})<sup>2</sup>`, n], [`−${sq(`${n}<sup>2</sup>`)}`, -n]]);
      if (L === 1) { const n = R.int(2, 9); const [s, v] = form(n); return { q: `${s}의 값은?`, a: num(v), n: v, d: [num(-v), num(n * n), num(-n * n), sq(n)], order: false, e: `${s} = ${num(v)}` }; }
      if (L === 2) { const f1 = form(R.int(2, 9)), f2 = form(R.int(2, 9)); const op = R.sign(); const v = f1[1] + op * f2[1]; return { q: `${f1[0]} ${op > 0 ? '+' : '−'} ${pf(f2[0])}의 값은?`, a: num(v), n: v, d: [num(f1[1] - op * f2[1]), num(-v), num(Math.abs(f1[1]) + Math.abs(f2[1]) === Math.abs(v) ? v + 2 : Math.abs(f1[1]) + Math.abs(f2[1])), num(v + 1)], e: `${f1[0]} = ${num(f1[1])}, ${f2[0]} = ${num(f2[1])}<br>${num(f1[1])} ${op > 0 ? '+' : '−'} ${paren(f2[1])} = ${num(v)}` }; }
      if (L === 3) { const A = R.int(2, 6), f2 = form(R.int(2, 5)), f3 = form(R.int(2, 9)); const v = A * f2[1] - f3[1]; return { q: `${sq(A * A)} × ${pf(f2[0])} − ${pf(f3[0])}의 값은?`, a: num(v), n: v, d: [num(A * f2[1] + f3[1]), num(-v), num(A * A * f2[1] - f3[1]), num(v + 1)], e: `${sq(A * A)} = ${A}, ${f2[0]} = ${num(f2[1])}, ${f3[0]} = ${num(f3[1])}<br>${A} × ${paren(f2[1])} − ${paren(f3[1])} = ${num(v)}` }; }
      if (L === 4) {
        const k1 = R.int(1, 4), k2 = R.int(1, 4), s = R.sign(), op = R.sign();
        const v1 = s * k1, v2 = s * k2, cc = v1 + op * v2; if (cc === 0) return null;
        const t1 = sq(`(${k1 === 1 ? '' : k1}${a})<sup>2</sup>`).replace(`(${a})`, a), t2 = sq(`(−${k2 === 1 ? '' : k2}${a})<sup>2</sup>`);
        return { q: `${a} ${s > 0 ? '&gt;' : '&lt;'} 0일 때, ${eul(`${t1} ${op > 0 ? '+' : '−'} ${t2}`)} 간단히 하면?`, a: co(cc, a), d: [co(-cc, a), co(v1 - op * v2 || 5, a), co(-(v1 - op * v2) || -5, a), co(k1 + k2 === Math.abs(cc) ? cc + (cc > 0 ? 1 : -1) : k1 + k2, a), '0'], order: false, e: `${a} ${s > 0 ? '&gt;' : '&lt;'} 0 → ${t1} = ${co(v1, a)}, ${t2} = ${co(v2, a)}<br>${co(v1, a)} ${op > 0 ? '+' : '−'} (${co(v2, a)}) = ${co(cc, a)}` };
      }
      let p = R.int(-3, 3), q = p + R.int(2, 6); const op = R.sign();
      const A1 = polyX([1, -p], a), A2 = polyX([1, -q], a);
      const ans = op > 0 ? num(q - p) : polyX([2, -p - q], a);
      const d = op > 0 ? [polyX([2, -p - q], a), polyX([-2, p + q], a), num(p - q), num(q + p) === num(q - p) ? num(q - p + 2) : num(q + p)] : [num(q - p), num(p - q), polyX([-2, p + q], a), polyX([2, p + q], a), polyX([2, -p - q + 2], a)];
      return { q: `${num(p)} &lt; ${a} &lt; ${num(q)}일 때, ${eul(`${sq(p === 0 ? `${a}<sup>2</sup>` : `(${A1})<sup>2</sup>`)} ${op > 0 ? '+' : '−'} ${sq(`(${A2})<sup>2</sup>`)}`)} 간단히 하면?`, a: ans, d, order: false, e: `${A1} &gt; 0, ${A2} &lt; 0<br>(${A1}) ${op > 0 ? '+' : '−'} {−(${A2})}<br>= ${ans}` };
    } },
    // 제곱근의 대소
    { t: '0 &lt; <i>a</i> &lt; <i>b</i> ⇔ √<i>a</i> &lt; √<i>b</i> / 정수나 <i>a</i>√<i>b</i>는 √(<i>a</i><sup>2</sup><i>b</i>) 꼴로 바꿔 근호 안의 수를 비교', f: (R, L) => {
      const items = []; const used = new Set();
      while (items.length < 5) {
        const ty = R.int(0, L >= 4 ? 2 : 1); const neg = L >= 3 && R.chance(.4) ? -1 : 1;
        let s, s2, sqv;
        if (ty === 0) { const n = R.int(1, 6); sqv = n * n; s = String(n); s2 = sq(sqv); }
        else if (ty === 1) { let m; do { m = R.int(2, 40); } while (Number.isInteger(Math.sqrt(m))); sqv = m; s = sq(m); s2 = ''; }
        else { const kk = R.int(2, 4), m = R.pick([2, 3, 5]); sqv = kk * kk * m; s = rootStr(kk, m); s2 = sq(sqv); }
        const key = neg * sqv; if (used.has(key)) continue; used.add(key);
        items.push({ s: neg < 0 ? '−' + s : s, v: neg * Math.sqrt(sqv), conv: s2 ? `${neg < 0 ? '−' : ''}${s} = ${neg < 0 ? '−' : ''}${s2}` : '' });
      }
      const sorted = items.slice().sort((p, q) => p.v - q.v);
      let which, ans;
      if (L <= 3) { const big = R.chance(.5); which = big ? '가장 큰 수' : '가장 작은 수'; ans = big ? sorted[4] : sorted[0]; }
      else { const i = R.pick([1, 3]); which = i === 1 ? '두 번째로 작은 수' : '두 번째로 큰 수'; ans = sorted[i]; }
      const convs = items.filter(it => it.conv).map(it => it.conv);
      return { q: `다음 중 ${which}는?`, a: ans.s, d: items.filter(it => it !== ans).map(it => it.s), order: false, e: `${convs.length ? convs.join(', ') + '<br>' : ''}${sorted.map(it => it.s).join(' &lt; ')}<br>${which}: ${ans.s}` };
    } },
    // √ 가 자연수가 되는 조건
    { min: 3, max: 5, t: '√<i>A</i>가 자연수 ⇔ <i>A</i>가 (자연수)<sup>2</sup> ⇔ 소인수분해했을 때 지수가 모두 짝수', f: (R, L) => {
      const tt = R.pick([2, 3, 5, 6, 7, 10, 15]), s = R.int(2, 4); const n = tt * s * s;
      const e0 = `${n} = ${fStr(factor(n))}`;
      if (L === 3) return { q: `${sq(`${n}${x}`)}가 자연수가 되도록 하는 가장 작은 자연수 ${x}의 값은?`, a: String(tt), n: tt, d: [s, s * s, tt * 2, tt * s, n].map(String), e: `${e0}<br>지수가 홀수인 소인수를 곱함 → ${x} = ${tt}` };
      if (L === 4) {
        if (R.chance(.5)) return { q: `${sq(fr(n, x))}가 자연수가 되도록 하는 가장 작은 자연수 ${x}의 값은?`, a: String(tt), n: tt, d: [s, s * s, tt * 2, tt * s, n].map(String), e: `${e0}<br>${x}는 ${n}의 약수이고, 나눈 몫이 제곱수 → ${x} = ${tt}` };
        const A = R.int(20, 70); const m = Math.floor(Math.sqrt(A - 1));
        return { q: `${sq(`${A} − ${x}`)}가 자연수가 되도록 하는 자연수 ${x}의 개수는?`, a: String(m), n: m, d: [m + 1, m - 1, m + 2, A - m * m].filter(v => v !== m && v > 0).map(String), e: `${A} − ${x} = 1, 4, 9, …, ${m * m} (${A}보다 작은 제곱수)<br>${m}개` };
      }
      if (R.chance(.5)) { let A; do { A = R.int(20, 70); } while (Number.isInteger(Math.sqrt(A))); const m = Math.floor(Math.sqrt(A)); const c0 = m + 1; return { q: `${sq(`${A} − ${x}`)}가 정수가 되도록 하는 자연수 ${x}의 개수는?`, a: String(c0), n: c0, d: [m, m + 2, m - 1, c0 + 2].map(String), e: `${A} − ${x} = 0, 1, 4, …, ${m * m} (0도 정수)<br>${c0}개` }; }
      const t2 = R.pick([2, 3, 5, 6, 7]); const ks = []; for (let kk = 1; t2 * kk * kk <= 99; kk++) if (t2 * kk * kk >= 10) ks.push(kk);
      const cnt = ks.length; const n2 = t2 * R.pick([4, 9, 16]);
      return { q: `${sq(`${n2}${x}`)}가 자연수가 되도록 하는 두 자리 자연수 ${x}의 개수는?`, a: String(cnt), n: cnt, d: [cnt + 1, cnt - 1, cnt + 2, cnt + 3].filter(v => v > 0).map(String), e: `${n2} = ${fStr(factor(n2))} → ${x} = ${t2} × (자연수)<sup>2</sup><br>두 자리: ${ks.map(kk => t2 * kk * kk).join(', ')} → ${cnt}개` };
    } },
    // 무리수 / 실수
    { min: 1, max: 3, t: '무리수: 순환하지 않는 무한소수 (근호 안이 제곱수가 아닌 수, π 등) / 유리수와 무리수를 합쳐 실수', f: (R, L) => {
      const nsq = () => { let m; do { m = R.int(2, 30); } while (Number.isInteger(Math.sqrt(m))); return m; };
      const ra = () => { const n = R.int(2, 9); return R.pick([[sq(n * n), `${sq(n * n)} = ${n}`], [`−${sq(n * n)}`, `−${sq(n * n)} = −${n}`], [sq(num(n * n / 100)), `${sq(num(n * n / 100))} = ${num(n / 10)}`], [sq(frac(n * n, (n + 1) ** 2)), `${sq(frac(n * n, (n + 1) ** 2))} = ${frac(n, n + 1)}`], [`0.<span class="ov">${n}</span>`, `0.<span class="ov">${n}</span> = ${frac(n, 9)}`], [frac(n, n + 2), `${frac(n, n + 2)}는 분수`], [num(-n - 0.5), `${num(-n - 0.5)} = ${frac(-2 * n - 1, 2)}`]]); };
      const ir = () => { const m = nsq(); return R.pick([[sq(m), `${sq(m)}: 근호 안이 제곱수가 아님`], ['π', 'π = 3.14159…는 순환하지 않는 무한소수'], [`${R.int(1, 5)} + ${sq(m)}`, `${sq(m)}가 무리수`], [`−${sq(m)}`, `${sq(m)}가 무리수`], [sq(frac(1, R.pick([2, 3, 5]))), '근호 안이 (유리수)<sup>2</sup>이 아님']]); };
      const uniq = (gen, n, avoid) => { const out = [], seen = new Set([avoid]); let g = 0; while (out.length < n && g++ < 100) { const it = gen(); if (!seen.has(it[0])) { seen.add(it[0]); out.push(it); } } return out; };
      if (L === 1 || (L === 2 && R.chance(.5))) { const A = ir(); const ds = uniq(ra, 5, A[0]); return { q: `다음 중 무리수인 것은?`, a: A[0], d: ds.map(d => d[0]), order: false, e: `${ds[0][1]} (유리수)<br>무리수: ${A[0]}` }; }
      if (L === 2) { const A = ra(); const ds = uniq(ir, 5, A[0]); return { q: `다음 중 무리수가 <u>아닌</u> 것은?`, a: A[0], d: ds.map(d => d[0]), order: false, e: `${A[1]}<br>무리수가 아닌 것: ${A[0]}` }; }
      const T = ['무리수는 순환하지 않는 무한소수이다.', '모든 실수는 수직선 위의 점에 대응한다.', '서로 다른 두 실수 사이에는 무수히 많은 무리수가 있다.', '유리수이면서 무리수인 수는 없다.', '√2는 무리수이다.', '음수의 제곱근은 없다.'];
      const F = [['무한소수는 모두 무리수이다.', '순환하는 무한소수는 유리수이다.'], [`${sq(4)}는 무리수이다.`, `${sq(4)} = 2이므로 유리수이다.`], ['수직선은 유리수에 대응하는 점만으로 완전히 메울 수 있다.', '무리수에 대응하는 점도 있어야 메워진다.'], ['제곱근 9는 ±3이다.', '제곱근 9 = √9 = 3이다.'], ['근호를 사용하여 나타낸 수는 모두 무리수이다.', `${sq(9)} = 3처럼 유리수인 것도 있다.`], ['0의 제곱근은 없다.', '0의 제곱근은 0이다.']];
      return tf(R, T, F);
    } },
    // 수직선 위의 무리수
    { min: 2, max: 5, t: '넓이가 <i>k</i>인 정사각형의 한 변의 길이 = √<i>k</i> → 기준점에서 오른쪽은 + √<i>k</i>, 왼쪽은 − √<i>k</i>', f: (R, L) => {
      const [p, q] = L === 2 ? [1, 1] : L === 3 ? R.pick([[1, 1], [2, 1]]) : L === 4 ? R.pick([[2, 1], [3, 1]]) : R.pick([[2, 1], [3, 1], [2, 2]]);
      const kk = p * p + q * q; const a0 = R.int(-2, 2); const side = L === 5 ? 0 : R.sign();
      const u = 26, xmin = a0 - 4, xmax = a0 + 4, H = (p + q) * u + 42, W = (xmax - xmin) * u + 20;
      const X = s => 10 + (s - xmin) * u, Y = s => H - 24 - s * u;
      let s = `<line x1="0" y1="${Y(0)}" x2="${W}" y2="${Y(0)}" stroke="#333"/>`;
      for (let i = xmin; i <= xmax; i++) s += `<line x1="${X(i)}" y1="${Y(0) - 4}" x2="${X(i)}" y2="${Y(0) + 4}" stroke="#333"/><text x="${X(i) - (i < 0 ? 7 : 3)}" y="${Y(0) + 17}" font-size="11">${num(i)}</text>`;
      const A = [a0, 0], B = [a0 + p, q], C = [a0 + p - q, q + p], D = [a0 - q, p]; const r = Math.sqrt(kk);
      s += `<polygon points="${[A, B, C, D].map(v => X(v[0]) + ',' + Y(v[1])).join(' ')}" fill="#f1f5e6" stroke="#5E7D1B" stroke-width="1.5"/>`;
      [['A', A, -4, 14], ['B', B, 5, 4], ['C', C, -4, -5], ['D', D, -13, 4]].forEach(([nm, v, dx, dy]) => s += `<text x="${X(v[0]) + dx}" y="${Y(v[1]) + dy}" font-size="12" font-weight="700">${nm}</text>`);
      if (side >= 0) s += `<path d="M${X(B[0])} ${Y(B[1])} A ${r * u} ${r * u} 0 0 1 ${X(a0 + r)} ${Y(0)}" fill="none" stroke="#888" stroke-dasharray="4 3"/><circle cx="${X(a0 + r)}" cy="${Y(0)}" r="3" fill="#E72827"/><text x="${X(a0 + r) - 4}" y="${Y(0) - 7}" font-size="12" font-weight="700">P</text>`;
      if (side <= 0) s += `<path d="M${X(D[0])} ${Y(D[1])} A ${r * u} ${r * u} 0 0 0 ${X(a0 - r)} ${Y(0)}" fill="none" stroke="#888" stroke-dasharray="4 3"/><circle cx="${X(a0 - r)}" cy="${Y(0)}" r="3" fill="#028AB9"/><text x="${X(a0 - r) - 4}" y="${Y(0) - 7}" font-size="12" font-weight="700">Q</text>`;
      const g = CM.svg(W, H, s);
      const plus = (a0 === 0 ? '' : num(a0) + ' + ') + rt(1, kk), minus = a0 === 0 ? '−' + rt(1, kk) : `${num(a0)} − ${rt(1, kk)}`;
      const side1 = rt(1, kk);
      if (side === 0) {
        const m = Math.floor(r); const cnt = 2 * m + 1;
        return { q: `그림과 같이 넓이가 ${kk}인 정사각형 ABCD가 있다. AB = AP, AD = AQ일 때, 두 점 P, Q 사이에 있는 정수의 개수는?<br>${g}`, a: String(cnt), n: cnt, d: [...new Set([cnt - 1, cnt + 1, cnt + 2, cnt - 2, 2 * m, kk])].filter(v => v !== cnt && v > 0).map(String), e: `P = ${plus}, Q = ${minus}, ${m} &lt; ${side1} &lt; ${m + 1}<br>정수: ${num(a0 - m)}부터 ${num(a0 + m)}까지 → ${cnt}개` };
      }
      const ans = side > 0 ? plus : minus;
      const other = side > 0 ? minus : plus;
      const ln = (c0, sg0, s0) => (c0 === 0 ? (sg0 > 0 ? s0 : '−' + s0) : `${num(c0)} ${sg0 > 0 ? '+' : '−'} ${s0}`);
      const dd = [other, ln(a0 + side, side, side1), num(a0 + side * kk), ln(a0 - side, side, side1), ln(a0 + side, -side, side1), num(a0 - side * kk)].filter(s0 => s0 !== ans);
      return { q: `그림과 같이 넓이가 ${kk}인 정사각형 ABCD가 있다. ${side > 0 ? 'AB = AP' : 'AD = AQ'}일 때, 점 ${side > 0 ? 'P' : 'Q'}에 대응하는 수는?<br>${g}`, a: ans, d: dd, order: false, e: `정사각형의 한 변: ${side > 0 ? 'AB' : 'AD'} = ${side1}<br>A(${num(a0)})에서 ${side > 0 ? '오른쪽' : '왼쪽'}으로 ${side1} → ${ans}` };
    } },
    // 정수 부분과 소수 부분
    { min: 3, max: 5, t: '<i>m</i><sup>2</sup> &lt; <i>n</i> &lt; (<i>m</i> + 1)<sup>2</sup>이면 √<i>n</i>의 정수 부분은 <i>m</i>, 소수 부분은 √<i>n</i> − <i>m</i>', f: (R, L) => {
      let n; do { n = R.int(3, 99); } while (Number.isInteger(Math.sqrt(n)));
      const m = Math.floor(Math.sqrt(n)); const e0 = `${m * m} &lt; ${n} &lt; ${(m + 1) ** 2} → ${m} &lt; ${sq(n)} &lt; ${m + 1}`;
      if (L === 3) return { q: `${sq(n)}의 정수 부분은?`, a: String(m), n: m, d: [m + 1, m - 1, Math.floor(n / 2), m * m].filter(v => v !== m && v > 0).map(String), e: `${e0}<br>정수 부분: ${m}` };
      if (L === 4) { const ans = `${sq(n)} − ${m}`; return { q: `${sq(n)}의 소수 부분은?`, a: ans, d: [`${sq(n)} − ${m + 1}`, `${m + 1} − ${sq(n)}`, `${m} − ${sq(n)}`, `${sq(n)} − ${m - 1}`, sq(n - m * m)], order: false, e: `${e0}<br>소수 부분: ${ans}` }; }
      const c0 = m + R.int(2, 4); const ip = c0 - m - 1; const ans = `${m + 1} − ${sq(n)}`;
      return { q: `${c0} − ${sq(n)}의 소수 부분은?`, a: ans, d: [`${sq(n)} − ${m}`, `${sq(n)} − ${m + 1}`, `${c0} − ${sq(n)}`, `${m} − ${sq(n)}`, `${ip} − ${sq(n)}`], order: false, e: `${m} &lt; ${sq(n)} &lt; ${m + 1} → ${ip} &lt; ${c0} − ${sq(n)} &lt; ${ip + 1}<br>정수 부분 ${ip}, 소수 부분: (${c0} − ${sq(n)}) − ${ip}<br>= ${ans}` };
    } },
  ];

  /* ===== 2. 근호를 포함한 식의 계산 ===== */
  const sfPair = (R, lim = 80) => { let p, q; do { p = R.pick(SF); q = R.pick(SF); } while (p === q || gcd(p, q) !== 1 || p * q > lim || simpSqrt(p * q)[0] !== 1); return [p, q]; };
  const U2 = [
    // 제곱근의 곱셈
    { min: 1, max: 3, t: '√<i>a</i> × √<i>b</i> = √<i>ab</i> / <i>m</i>√<i>a</i> × <i>n</i>√<i>b</i> = <i>mn</i>√<i>ab</i>', f: (R, L) => {
      if (L === 1) { const [p, q] = sfPair(R); const av = Math.sqrt(p * q); return { q: `${eul(`${sq(p)} × ${sq(q)}`)} 계산하면?`, a: sq(p * q), d: dv(av, [[sq(p + q), Math.sqrt(p + q)], [String(p * q), p * q], [rootStr(p, q), p * Math.sqrt(q)], [rootStr(q, p), q * Math.sqrt(p)], [sq(2 * p * q), Math.sqrt(2 * p * q)]]), order: false, e: `${sq(p)} × ${sq(q)} = ${sq(`${p} × ${q}`)}<br>= ${sq(p * q)}` }; }
      if (L === 2) { const [p, q] = sfPair(R); const m = R.int(2, 5), n = R.int(2, 4); const av = m * n * Math.sqrt(p * q); return { q: `${eul(`${rootStr(m, p)} × ${rootStr(n, q)}`)} 계산하면?`, a: rootStr(m * n, p * q), d: dv(av, [[rootStr(m + n, p * q), (m + n) * Math.sqrt(p * q)], [rootStr(m * n, p + q), m * n * Math.sqrt(p + q)], [String(m * n * p * q), m * n * p * q], [sq(m * n * p * q), Math.sqrt(m * n * p * q)], [rootStr(m * n * p, q), m * n * p * Math.sqrt(q)]]), order: false, e: `(${m} × ${n})${sq(`${p} × ${q}`)}<br>= ${rootStr(m * n, p * q)}` }; }
      let kk, uu, vv; do { kk = R.pick([2, 3, 5]); uu = R.pick([1, 2, 3, 5, 7]); vv = R.pick([1, 2, 3, 5, 7]); } while (uu === vv || gcd(uu, kk) !== 1 || gcd(vv, kk) !== 1 || gcd(uu, vv) !== 1);
      const p = kk * uu, q = kk * vv; const av = kk * Math.sqrt(uu * vv);
      return { q: `${eul(`${sq(p)} × ${sq(q)}`)} 계산하면?`, a: rootStr(kk, uu * vv), d: dv(av, [[rootStr(uu * vv, kk), uu * vv * Math.sqrt(kk)], [rootStr(kk * kk, uu * vv), kk * kk * Math.sqrt(uu * vv)], [rootStr(kk, uu + vv), kk * Math.sqrt(uu + vv)], [String(p * q), p * q], [rootStr(2 * kk, uu * vv), 2 * kk * Math.sqrt(uu * vv)]]), order: false, e: `${sq(p)} × ${sq(q)} = ${sq(p * q)} = ${sq(`${kk}<sup>2</sup> × ${uu * vv}`)}<br>= ${rootStr(kk, uu * vv)}` };
    } },
    // a√b 꼴
    { min: 1, max: 4, t: `${sq(`${a}<sup>2</sup>${b}`)} = ${a}${sq(b)} (${a} &gt; 0) / 근호 밖의 수는 제곱해서 근호 안으로 / ${sq(fr(b, `${a}<sup>2</sup>`))} = ${fr(sq(b), a)}`, f: (R, L) => {
      const m = R.pick([2, 3, 5, 6, 7]);
      if (L <= 2) { const kk = L === 1 ? R.int(2, 3) : R.int(3, 6); const n = kk * kk * m; const av = kk * Math.sqrt(m); return { q: `${eul(sq(n))} <i>a</i>√<i>b</i> 꼴로 나타내면? (단, <i>b</i>는 가장 작은 자연수)`, a: rootStr(kk, m), d: dv(av, [[rootStr(m, kk), m * Math.sqrt(kk)], [rootStr(kk * kk, m), kk * kk * Math.sqrt(m)], [rootStr(kk, m + 1), kk * Math.sqrt(m + 1)], [rootStr(kk + 1, m), (kk + 1) * Math.sqrt(m)], [rootStr(kk - 1 || 3, m * kk), (kk - 1 || 3) * Math.sqrt(m * kk)]]), order: false, e: `${sq(n)} = ${sq(`${kk}<sup>2</sup> × ${m}`)}<br>= ${rootStr(kk, m)}` }; }
      if (L === 3) { const kk = R.int(2, 5); const n = kk * kk * m; const av = Math.sqrt(n); return { q: `${eul(rootStr(kk, m))} √<i>a</i> 꼴로 나타내면?`, a: sq(n), d: dv(av, [[sq(kk * m), Math.sqrt(kk * m)], [sq(kk * kk + m), Math.sqrt(kk * kk + m)], [sq(kk * m * m), Math.sqrt(kk * m * m)], [sq(2 * kk * m), Math.sqrt(2 * kk * m)], [sq(n + kk), Math.sqrt(n + kk)]]), order: false, e: `${rootStr(kk, m)} = ${sq(`${kk}<sup>2</sup> × ${m}`)}<br>= ${sq(n)}` }; }
      if (R.chance(.5)) { const kk = R.int(2, 5), mm = R.pick([2, 3, 5, 7, 11]); const ans = fr(sq(mm), kk); const av = Math.sqrt(mm) / kk; return { q: `${eul(sq(frac(mm, kk * kk)))} 간단히 하면?`, a: ans, d: dv(av, [[fr(sq(mm), kk * kk), Math.sqrt(mm) / kk / kk], [fr(mm, kk), mm / kk], [fr(sq(kk), mm), Math.sqrt(kk) / mm], [fr(sq(mm), 2 * kk), Math.sqrt(mm) / 2 / kk], [rootStr(kk, mm), kk * Math.sqrt(mm)]]), order: false, e: `${sq(frac(mm, kk * kk))} = ${fr(sq(mm), sq(kk * kk))}<br>= ${ans}` }; }
      let kk, mm; do { kk = R.int(2, 6); mm = R.pick([2, 3, 5, 6, 7]); } while (kk * kk * mm >= 100 || kk * kk * mm < 10);
      const n = kk * kk * mm; const ans = rq(kk, mm, 10); const av = kk * Math.sqrt(mm) / 10;
      return { q: `${eul(sq('0.' + String(n).padStart(2, '0')))} 간단히 하면?`, a: ans, d: dv(av, [[rq(kk, mm, 100), kk * Math.sqrt(mm) / 100], [rq(kk, mm, 1), kk * Math.sqrt(mm)], [num(kk * mm / 10), kk * mm / 10], [rq(mm, kk, 10), mm * Math.sqrt(kk) / 10], [rq(1, mm, 10), Math.sqrt(mm) / 10]]), order: false, e: `${sq('0.' + String(n).padStart(2, '0'))} = ${sq(frac(n, 100, { reduce: false }))} = ${fr(rootStr(kk, mm), 10)}<br>= ${ans}` };
    } },
    // 분모의 유리화
    { min: 2, max: 4, t: '분모의 유리화: 분모·분자에 분모의 √를 곱한다 (<i>a</i>/√<i>b</i> = <i>a</i>√<i>b</i>/<i>b</i>)', f: (R, L) => {
      if (L === 2) { const m = R.pick([2, 3, 5, 6, 7]), kk = R.int(1, 6); const ans = rq(kk, m, m); const av = kk / Math.sqrt(m); return { q: `${fr(kk, sq(m))}의 분모를 유리화하면?`, a: ans, d: dv(av, [[rq(kk, m, 1), kk * Math.sqrt(m)], [fr(rootStr(kk, m), m * m), kk * Math.sqrt(m) / m / m], [fr(sq(m), kk), Math.sqrt(m) / kk], [fr(kk, m), kk / m], [rq(m, m, kk), Math.sqrt(m) * m / kk]]), order: false, e: `${fr(`${kk} × ${sq(m)}`, `${sq(m)} × ${sq(m)}`)} = ${fr(rootStr(kk, m), m)}${rq(kk, m, m) === fr(rootStr(kk, m), m) ? '' : `<br>= ${ans}`}` }; }
      if (L === 3) {
        if (R.chance(.5)) { const [p, q] = sfPair(R, 50); const ans = rq(1, p * q, q); const av = Math.sqrt(p / q); return { q: `${fr(sq(p), sq(q))}의 분모를 유리화하면?`, a: ans, d: dv(av, [[fr(sq(p * q), p), Math.sqrt(p * q) / p], [sq(p * q), Math.sqrt(p * q)], [fr(sq(p), q), Math.sqrt(p) / q], [fr(sq(q), p), Math.sqrt(q) / p]]), order: false, e: `${fr(`${sq(p)} × ${sq(q)}`, `${sq(q)} × ${sq(q)}`)}<br>= ${ans}` }; }
        const m = R.pick([2, 3, 5, 6, 7]), cc = R.int(2, 4), kk = R.int(1, 9); const ans = rq(kk, m, cc * m); const av = kk / (cc * Math.sqrt(m)); if (gcd(kk, cc) === cc) return null;
        return { q: `${fr(kk, rootStr(cc, m))}의 분모를 유리화하면?`, a: ans, d: dv(av, [[rq(kk, m, m), kk / Math.sqrt(m)], [rq(kk, m, cc), kk * Math.sqrt(m) / cc], [rq(kk * cc, m, m), kk * cc / Math.sqrt(m)], [fr(sq(m), cc * kk), Math.sqrt(m) / cc / kk], [rq(kk, m, cc * m * m), kk * Math.sqrt(m) / cc / m / m]]), order: false, e: `${fr(`${kk} × ${sq(m)}`, `${rootStr(cc, m)} × ${sq(m)}`)} = ${fr(rootStr(kk, m), cc * m)}${ans === fr(rootStr(kk, m), cc * m) ? '' : `<br>= ${ans}`}` };
      }
      const m = R.pick([2, 3, 5, 6]), s = R.int(2, 3), kk = R.int(1, 4) * m; const n = s * s * m; const ans = rq(kk, m, s * m); const av = kk / Math.sqrt(n);
      return { q: `${fr(kk, sq(n))}의 분모를 유리화하면?`, a: ans, d: dv(av, [[rq(kk, m, m), kk / Math.sqrt(m)], [rq(kk, m, s), kk * Math.sqrt(m) / s], [rq(kk * s, m, m), kk * s / Math.sqrt(m)], [rq(kk, m, s * m * m), kk * Math.sqrt(m) / s / m / m]]), order: false, e: `${sq(n)} = ${rootStr(s, m)} → ${fr(kk, rootStr(s, m))} = ${fr(`${kk} × ${sq(m)}`, `${rootStr(s, m)} × ${sq(m)}`)}<br>= ${ans}` };
    } },
    // 덧셈과 뺄셈
    { t: '근호 안의 수가 같은 것끼리 계수를 계산: <i>m</i>√<i>a</i> + <i>n</i>√<i>a</i> = (<i>m</i> + <i>n</i>)√<i>a</i> / 근호 안은 먼저 가장 작은 자연수로', f: (R, L) => {
      const m = R.pick([2, 3, 5, 7]);
      if (L === 1) { const p = R.int(2, 7), q = R.int(1, 6), op = R.sign(); const cc = p + op * q; if (cc === 0) return null; const av = cc * Math.sqrt(m); return { q: `${eul(`${rootStr(p, m)} ${op > 0 ? '+' : '−'} ${rootStr(q, m)}`)} 계산하면?`, a: rootStr(cc, m), d: dv(av, [[rootStr(p * q, m), p * q * Math.sqrt(m)], [rootStr(p - op * q, m), (p - op * q) * Math.sqrt(m)], [rootStr(cc, 2 * m), cc * Math.sqrt(2 * m)], [String(cc * m), cc * m], [rootStr(-cc, m), -cc * Math.sqrt(m)]]), order: false, e: `(${p} ${op > 0 ? '+' : '−'} ${q})${sq(m)}<br>= ${rootStr(cc, m)}` }; }
      if (L === 2) { let n; do { n = R.pick([2, 3, 5, 7]); } while (n === m); const p = R.int(2, 7), q = R.int(1, 6), r = R.int(1, 6); const T = [[p, m], [-r, n], [-q, m]]; const ans = rx(T); const av = rv(T); return { q: `${eul(`${rootStr(p, m)} − ${rootStr(r, n)} − ${rootStr(q, m)}`)} 계산하면?`, a: ans, d: dv(av, [[rx([[p + q, m], [-r, n]]), rv([[p + q, m], [-r, n]])], [rx([[p - q, m], [r, n]]), rv([[p - q, m], [r, n]])], [rootStr(p - q - r, m), (p - q - r) * Math.sqrt(m)], [rootStr(p - q - r, m + n), (p - q - r) * Math.sqrt(m + n)], [rx([[p - q, m], [-r, m]]), (p - q - r) * Math.sqrt(m)]]), order: false, e: `(${p} − ${q})${sq(m)} − ${rootStr(r, n)}<br>= ${ans}` }; }
      const ks = L === 3 ? [R.int(1, 3), R.int(2, 4)] : [R.int(1, 4), R.int(2, 5), R.int(1, 3)];
      const ops = ks.map((_, i) => (i === 0 ? 1 : R.sign()));
      const terms = ks.map((kk, i) => { if (L === 5 && i === 1) { const cc = kk * m; return { s: fr(cc, sq(m)), c: kk, conv: `${fr(cc, sq(m))} = ${rootStr(kk, m)}` }; } const n = kk * kk * m; return { s: kk === 1 ? sq(m) : sq(n), c: kk, conv: kk === 1 ? '' : `${sq(n)} = ${rootStr(kk, m)}` }; });
      const cc = terms.reduce((s, tm, i) => s + ops[i] * tm.c, 0); if (cc === 0) return null;
      const qs = terms.map((tm, i) => (i === 0 ? '' : ops[i] > 0 ? ' + ' : ' − ') + tm.s).join('');
      const w0 = terms.reduce((s, tm, i) => s + (i === 1 ? -ops[i] : ops[i]) * tm.c, 0) || 7;
      const wrongs = [[rootStr(w0, m), w0 * Math.sqrt(m)], [rootStr(cc, 2 * m), cc * Math.sqrt(2 * m)], [rootStr(-cc, m), -cc * Math.sqrt(m)], [rootStr(cc + 1, m), (cc + 1) * Math.sqrt(m)], [rootStr(2 * cc, m), 2 * cc * Math.sqrt(m)]];
      return { q: `${eul(qs)} 계산하면?`, a: rootStr(cc, m), d: dv(cc * Math.sqrt(m), wrongs), order: false, e: `${terms.filter(tm => tm.conv).map(tm => tm.conv).join(', ')}<br>${terms.map((tm, i) => (i === 0 ? '' : ops[i] > 0 ? ' + ' : ' − ') + rootStr(tm.c, m)).join('')} = ${rootStr(cc, m)}` };
    } },
    // 분배법칙
    { min: 3, max: 5, t: '분배법칙: √<i>a</i>(√<i>b</i> + √<i>c</i>) = √<i>ab</i> + √<i>ac</i> → 근호 안을 간단히 / (√<i>a</i> 로 나누기)는 분모의 유리화', f: (R, L) => {
      if (L === 3) { const m = R.pick([2, 3, 5, 6]), n = R.pick([2, 3, 5, 6, 8, 10, 12]), cc = R.nz(-4, 4); const T = [[1, m * n], [cc, m]]; const ans = rx(T); return { q: `${sq(m)}(${sq(n)} ${cc > 0 ? '+' : '−'} ${Math.abs(cc)})를 계산하면?`, a: ans, d: dv(rv(T), [[rx([[1, m * n], [cc, 1]]), rv([[1, m * n], [cc, 1]])], [rx([[1, m + n], [cc, m]]), rv([[1, m + n], [cc, m]])], [rx([[1, m * n], [-cc, m]]), rv([[1, m * n], [-cc, m]])], [rx([[cc, m * n]]), rv([[cc, m * n]])], [rx([[1, m * n], [cc * m, 1]]), rv([[1, m * n], [cc * m, 1]])]]), order: false, e: `${sq(m)} × ${sq(n)} ${cc > 0 ? '+' : '−'} ${Math.abs(cc)}${sq(m)} = ${sq(m * n)} ${cc > 0 ? '+' : '−'} ${rootStr(Math.abs(cc), m)}<br>= ${ans}` }; }
      if (L === 4) {
        const m = R.pick([2, 3]), n1 = R.pick([6, 8, 12, 2 * m + 2]), n2 = R.pick([2, 3, 6].filter(v => v !== n1)), e3 = R.pick([12, 27, 8, 18, 3, 2]);
        const T = [[1, m * n1], [-1, m * n2], [1, e3]]; const ans = rx(T); if (ans === '0') return null;
        const each = T.map(([c0, v], i) => { const [s0, u0] = simpSqrt(v); return (i === 0 ? (c0 < 0 ? '−' : '') : c0 < 0 ? ' − ' : ' + ') + rootStr(s0, u0); }).join('');
        const alt = U => [rx(U), rv(U)];
        return { q: `${sq(m)}(${sq(n1)} − ${sq(n2)}) + ${eul(sq(e3))} 계산하면?`, a: ans, d: dv(rv(T), [alt([[1, m * n1], [1, m * n2], [1, e3]]), alt([[1, m * n1], [-1, m * n2]]), alt([[1, m + n1], [-1, m + n2], [1, e3]]), alt([[1, m * n1], [-1, m * n2], [-1, e3]]), alt([[-1, m * n1], [1, m * n2], [1, e3]])]), order: false, e: `${sq(m * n1)} − ${sq(m * n2)} + ${sq(e3)}<br>= ${each}<br>= ${ans}` };
      }
      const m = R.pick([2, 3, 5, 6, 7]), p = R.int(1, 5), r = R.nz(-4, 4); const T = [[r, m], [p, 1]]; const ans = rx(T);
      return { q: `${fr(`${rootStr(p, m)} ${r > 0 ? '+' : '−'} ${Math.abs(r) * m}`, sq(m))}${hb(String(Math.abs(r) * m).slice(-1)).b ? '을' : '를'} 계산하면?`, a: ans, d: dv(rv(T), [[rx([[r * m, m], [p, 1]]), rv([[r * m, m], [p, 1]])], [rx([[p, m], [r, 1]]), rv([[p, m], [r, 1]])], [rx([[r, m], [p * m, 1]]), rv([[r, m], [p * m, 1]])], [rx([[-r, m], [p, 1]]), rv([[-r, m], [p, 1]])], [rx([[r, 1], [p, 1]]), r + p]]), order: false, e: `${fr(rootStr(p, m), sq(m))} ${r > 0 ? '+' : '−'} ${fr(Math.abs(r) * m, sq(m))} = ${p} ${r > 0 ? '+' : '−'} ${fr(`${Math.abs(r) * m}${sq(m)}`, m)}<br>= ${ans}` };
    } },
    // 유리수가 될 조건
    { min: 4, max: 5, t: '<i>p</i> + <i>q</i>√<i>m</i> (<i>p</i>, <i>q</i>는 유리수, √<i>m</i>은 무리수)이 유리수 ⇔ <i>q</i> = 0', f: (R, L) => {
      const m = R.pick([2, 3, 5, 6, 7]);
      if (L === 4) { const p = R.nz(-5, 5), q = R.nz(-6, 6), r = R.nz(-6, 6); return { q: `${a}(${sq(m)} ${p > 0 ? '+' : '−'} ${Math.abs(p)}) ${q > 0 ? '+' : '−'} ${rootStr(Math.abs(q), m)} ${r > 0 ? '+' : '−'} ${iga(String(Math.abs(r)))} 유리수가 되도록 하는 유리수 ${a}의 값은?`, a: num(-q), n: -q, d: [num(q), num(p), num(-p), num(r)], e: `= (${a} ${q > 0 ? '+' : '−'} ${Math.abs(q)})${sq(m)} + (${co(p, a)} ${r > 0 ? '+' : '−'} ${Math.abs(r)})<br>√${m}의 계수가 0: ${a} = ${num(-q)}` }; }
      const p = R.int(1, 4), A = R.nz(-4, 4); const q = p * A; // a√m(√m − p) + √m(q + √m): √m 계수 −pa + q = 0
      return { q: `${a}${sq(m)}(${sq(m)} − ${p}) + ${iga(`${sq(m)}(${num(q)} + ${sq(m)})`)} 유리수가 되도록 하는 유리수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(q), num(A * m), num(A + p)], e: `= ${m}${a} − ${p}${a}${sq(m)} ${q > 0 ? '+' : '−'} ${rootStr(Math.abs(q), m)} + ${m}<br>√${m}의 계수: −${p}${a} ${q > 0 ? '+' : '−'} ${Math.abs(q)} = 0 → ${a} = ${num(A)}` };
    } },
    // 곱셈과 나눗셈 혼합
    { min: 1, max: 4, t: '√<i>a</i> ÷ √<i>b</i> = √(<i>a</i>/<i>b</i>), √<i>a</i> × √<i>b</i> = √<i>ab</i> / 계수는 계수끼리, 근호 안은 근호 안끼리', f: (R, L) => {
      if (L === 1) { const [p, q] = sfPair(R); const av = Math.sqrt(p); return { q: `${eul(`${sq(p * q)} ÷ ${sq(q)}`)} 계산하면?`, a: sq(p), d: dv(av, [[sq(p * q - q), Math.sqrt(p * q - q)], [String(p), p], [sq(q), Math.sqrt(q)], [rootStr(q, p), q * Math.sqrt(p)], [sq(p * q * q), Math.sqrt(p * q * q)]]), order: false, e: `${sq(fr(p * q, q))}<br>= ${sq(p)}` }; }
      if (L === 2) { const [p, q] = sfPair(R); const n = R.int(1, 4), m = n * R.int(2, 3); const cc = m / n; const av = cc * Math.sqrt(p); return { q: `${eul(`${rootStr(m, p * q)} ÷ ${rootStr(n, q)}`)} 계산하면?`, a: rootStr(cc, p), d: dv(av, [[rootStr(m * n, p), m * n * Math.sqrt(p)], [rootStr(cc, p * q * q), cc * Math.sqrt(p * q * q)], [rootStr(cc, q), cc * Math.sqrt(q)], [rootStr(m - n, p), (m - n) * Math.sqrt(p)], [String(cc * p), cc * p]]), order: false, e: `(${m} ÷ ${n})${sq(`${p * q} ÷ ${q}`)}<br>= ${rootStr(cc, p)}` }; }
      const cc0 = R.pick([2, 3, 5, 6, 7]), s1 = R.pick([1, 2, 3]), bb = R.pick([2, 3, 5, 6, 7]); const A = cc0 * s1; if (A > 30 || bb === cc0) return null;
      const inner = s1 * bb; const [ss, uu] = simpSqrt(inner);
      if (L === 3) { const ans = rootStr(ss, uu); const av = Math.sqrt(inner); return { q: `${eul(`${sq(A)} × ${sq(bb)} ÷ ${sq(cc0)}`)} 계산하면?`, a: ans, d: dv(av, [[sq(A * bb * cc0), Math.sqrt(A * bb * cc0)], [rt(1, A * bb), Math.sqrt(A * bb)], [rt(1, A + bb), Math.sqrt(A + bb)], [rt(2, inner), 2 * Math.sqrt(inner)], [rt(1, inner + 1), Math.sqrt(inner + 1)]]), order: false, e: `${sq(`${A} × ${bb} ÷ ${cc0}`)} = ${sq(inner)}${ss > 1 ? `<br>= ${ans}` : ''}` }; }
      const p = R.int(2, 6), q = R.pick([1, 2, 3]), r = R.int(1, 4); if ((p * r) % q) return null; const co0 = p * r / q;
      const ans = rootStr(co0 * ss, uu); const av = co0 * Math.sqrt(inner);
      return { q: `${eul(`${rootStr(p, A)} ÷ ${rootStr(q, cc0)} × ${rootStr(r, bb)}`)} 계산하면?`, a: ans, d: dv(av, [[rootStr(p * q * r * ss, uu), p * q * r * Math.sqrt(inner)], [rt(co0, A * bb * cc0), co0 * Math.sqrt(A * bb * cc0)], [rootStr(co0 * ss + 1, uu), (co0 * ss + 1) * Math.sqrt(uu)], [rt(co0, inner * 4), co0 * 2 * Math.sqrt(inner)], [rootStr(-co0 * ss, uu), -av]]), order: false, e: `(${p} ÷ ${q} × ${r})${sq(`${A} ÷ ${cc0} × ${bb}`)} = ${rootStr(co0, inner)}${ss > 1 ? `<br>= ${ans}` : ''}` };
    } },
    // 대소 비교
    { min: 3, max: 5, t: '두 실수의 대소: 각각 제곱하거나 (<i>A</i> − <i>B</i>)의 부호로 비교 / <i>a</i>√<i>b</i> = √(<i>a</i><sup>2</sup><i>b</i>)', f: (R, L) => {
      const mk = () => {
        const ty = L === 3 ? 0 : L === 4 ? R.int(0, 1) : R.int(0, 2);
        if (ty === 0) { let p, m, q, n; do { p = R.int(2, 4); m = R.pick([2, 3, 5, 6, 7]); q = R.int(2, 4); n = R.pick([2, 3, 5, 6, 7]); } while (p * p * m === q * q * n); const A = rootStr(p, m), B = rootStr(q, n); return { A, B, va: p * Math.sqrt(m), vb: q * Math.sqrt(n), why: (sm) => `${A} = ${sq(p * p * m)}, ${B} = ${sq(q * q * n)}<br>${p * p * m} ${sm} ${q * q * n}` }; }
        if (ty === 1) { let m, cc, dd; do { m = R.int(2, 30); cc = R.int(1, 4); dd = R.int(cc + 1, cc + 5); } while (Number.isInteger(Math.sqrt(m)) || m === (dd - cc) ** 2); const A = `${sq(m)} + ${cc}`, B = String(dd); return { A, B, va: Math.sqrt(m) + cc, vb: dd, why: (sm) => `두 수에서 ${eul(String(cc))} 빼면 ${wa(sq(m))} ${dd - cc} = ${sq((dd - cc) ** 2)}<br>${m} ${sm} ${(dd - cc) ** 2}` }; }
        let m, cc, dd; do { m = R.int(2, 30); cc = R.int(4, 8); dd = R.int(1, cc - 1); } while (Number.isInteger(Math.sqrt(m)) || m === (cc - dd) ** 2); const A = `${cc} − ${sq(m)}`, B = String(dd); return { A, B, va: cc - Math.sqrt(m), vb: dd, why: (sm) => `${A} − ${B} = ${cc - dd} − ${sq(m)} = ${sq((cc - dd) ** 2)} − ${sq(m)}<br>${(cc - dd) ** 2}${(cc - dd) ** 2 > m ? ' &gt; ' : ' &lt; '}${m}이므로 ${A} − ${B} ${sm} 0` };
      };
      const rel = (P) => (P.va < P.vb ? '&lt;' : '&gt;'); const inv = s0 => (s0 === '&lt;' ? '&gt;' : '&lt;');
      const P0 = mk(); const r0 = rel(P0); const ans = `${P0.A} ${r0} ${P0.B}`;
      const ds = []; let g = 0; while (ds.length < 5 && g++ < 50) { const P = mk(); const s0 = `${P.A} ${inv(rel(P))} ${P.B}`; if (s0 !== ans && !ds.includes(s0) && Math.abs(P.va - P.vb) > 1e-6) ds.push(s0); }
      const wr = P0.why(r0);
      return { q: '다음 중 두 실수의 대소 관계가 옳은 것은?', a: ans, d: ds, order: false, e: `${wr}<br>${ans}` };
    } },
  ];

  /* ===== 3. 다항식의 곱셈 ===== */
  const sqT = (s0) => (/^[0-9]+$/.test(s0) || s0 === x || s0 === y ? `${s0}<sup>2</sup>` : `(${s0})<sup>2</sup>`);
  const U3 = [
    // (a+b)(c+d) 전개
    { min: 1, max: 3, t: '(<i>a</i> + <i>b</i>)(<i>c</i> + <i>d</i>) = <i>ac</i> + <i>ad</i> + <i>bc</i> + <i>bd</i> → 동류항끼리 정리', f: (R, L) => {
      if (L === 1) { const p = R.int(1, 6), q = R.nz(-6, 6); const A = [1, p + q, p * q]; return expQ(`${eul(`(${polyX([1, p])})(${polyX([1, q])})`)} 전개하면?`, A, [[1, p * q, p + q], [1, p + q, -p * q], [1, 0, p * q], [1, p * q, p * q], [1, p - q, p * q]], poly([[1, x2], [q, x], [p, x], [p * q, '']])); }
      const ac = L === 2 ? [R.int(1, 3), R.int(2, 3)] : [R.int(1, 3), R.int(1, 3)]; const bd = [R.nz(-5, 5), R.nz(-5, 5)];
      const [p, r] = ac, [q, s] = bd; const A = [p * r, p * s + q * r, q * s];
      const fm = L === 2 ? polyX : hxy; const f1 = L === 2 ? polyX([p, q]) : hxy([p, q]), f2 = L === 2 ? polyX([r, s]) : hxy([r, s]);
      const e0 = L === 2 ? poly([[p * r, x2], [p * s, x], [q * r, x], [q * s, '']]) : poly([[p * r, x2], [p * s, x + y], [q * r, x + y], [q * s, y2]]);
      return expQ(`${eul(`(${f1})(${f2})`)} 전개하면?`, A, [[p * r, p * s - q * r, q * s], [p * r, p * s + q * r, -q * s], [p * r, 0, q * s], [p * r, p * q + r * s, q * s], [p + r, p * s + q * r, q * s], [p * r, p * s + q * r + 1, q * s]], e0, fm);
    } },
    // 곱셈 공식: 제곱
    { min: 1, max: 4, t: '(<i>a</i> + <i>b</i>)<sup>2</sup> = <i>a</i><sup>2</sup> + 2<i>ab</i> + <i>b</i><sup>2</sup>, (<i>a</i> − <i>b</i>)<sup>2</sup> = <i>a</i><sup>2</sup> − 2<i>ab</i> + <i>b</i><sup>2</sup>', f: (R, L) => {
      let p, q; // (p x + q y?)²
      if (L === 1) { p = 1; q = R.int(1, 8); } else if (L === 2) { p = R.int(1, 4); q = R.nz(-6, 6); if (p === 1 && q > 0) q = -q; } else { p = R.int(2, 5) * (L === 4 ? R.sign() : 1); q = R.nz(-5, 5); }
      if (gcd(p, q) !== 1 && L >= 2) return null;
      const fm = L >= 3 ? hxy : polyX; const inner = L >= 3 ? hxy([p, q]) : polyX([p, q]);
      const A = [p * p, 2 * p * q, q * q];
      const t1 = co(p, x), t2 = L >= 3 ? co(q, y) : num(q);
      return expQ(`(${inner})<sup>2</sup>${'을'} 전개하면?`, A, [[p * p, 0, q * q], [p * p, 2 * p * q, -q * q], [p * p, p * q, q * q], [p * p, -2 * p * q, q * q], [p, 2 * p * q, q * q], [p * p, 2 * p * q, 2 * q]], `${sqT(t1)} + 2 × ${paren0(t1)} × ${paren0(t2)} + ${sqT(t2)}`, fm);
    } },
    // 곱셈 공식: 합차
    { min: 1, max: 4, t: '(<i>a</i> + <i>b</i>)(<i>a</i> − <i>b</i>) = <i>a</i><sup>2</sup> − <i>b</i><sup>2</sup>', f: (R, L) => {
      if (L === 4) { const p = R.int(1, 3); return expQ(`${eul(`(${polyX([1, -p])})(${polyX([1, p])})(${polyX([1, 0, p * p])})`)} 전개하면?`, [1, 0, 0, 0, -(p ** 4)], [[1, 0, 0, 0, p ** 4], [1, 0, -2 * p * p, 0, p ** 4], [1, 0, 0, 0, -4 * p], [1, 0, 2 * p * p, 0, -(p ** 4)], [1, 0, -(p ** 4)]], `(${polyX([1, 0, -p * p])})(${polyX([1, 0, p * p])}) = (${x2})<sup>2</sup> − ${sqT(String(p * p))}`); }
      let p, q; if (L === 1) { p = 1; q = R.int(1, 9); } else { p = R.int(2, 5); q = R.int(1, 7); } if (gcd(p, q) !== 1) return null;
      const fm = L === 3 ? hxy : polyX; const mk = (u, v) => (L === 3 ? hxy([u, v]) : polyX([u, v]));
      const swap = L === 3 && R.chance(.5);
      const f1 = swap ? mk(-p, q) : mk(p, q), f2 = swap ? mk(-p, -q) : mk(p, -q);
      const A = [p * p, 0, -q * q];
      const t1 = swap ? '−' + co(p, x) : co(p, x), t2 = L === 3 ? co(q, y) : num(q);
      return expQ(`${eul(`(${f1})(${f2})`)} 전개하면?`, A, [[p * p, 0, q * q], [p * p, -2 * p * q, -q * q], [p * p, 2 * p * q, -q * q], [p, 0, -q], [p * p, 0, -q], [-p * p, 0, q * q]], `${sqT(t1)} − ${sqT(t2)}`, fm);
    } },
    // 계수 구하기
    { min: 2, max: 5, t: '(<i>x</i> + <i>a</i>)(<i>x</i> + <i>b</i>) = <i>x</i><sup>2</sup> + (<i>a</i> + <i>b</i>)<i>x</i> + <i>ab</i> → 같은 차수의 계수끼리 비교', f: (R, L) => {
      if (L <= 3) {
        const m = L === 2 ? 1 : R.int(2, 3), p = R.nz(-5, 5), A = R.nz(-6, 6); const kk = m * p + A;
        return { q: `(${polyX([m, 0]).replace(/ .*/, '')} + ${a})(${polyX([1, p])})의 전개식에서 ${x}의 계수가 ${num(kk)}일 때, 상수 ${a}의 값은?`.replace(`(${x} + ${a})`, `(${x} + ${a})`), a: num(A), n: A, d: [num(kk - p), num(kk + m * p), num(-A), num(kk), num(A + 1)], e: `${x}의 계수: ${m === 1 ? '' : m + ' × '}${paren(p)} + ${a} = ${num(kk)}<br>${a} = ${num(A)}` };
      }
      if (L === 4) {
        const B = R.int(2, 4), p = R.nz(-5, 5), A = R.nz(-4, 4); const D = A * p, C = p + A * B;
        return { q: `(${x} + ${a})(${b}${x} ${p > 0 ? '+' : '−'} ${Math.abs(p)}) = ${poly([[B, x2], [1, c + x], [D, '']])}일 때, 상수 ${a}, ${b}, ${c}에 대하여 ${a} + ${b} + ${c}의 값은?`, a: num(A + B + C), n: A + B + C, d: [num(A + B - C), num(-A + B + C), num(A + C), num(B + C)], e: `${x2}의 계수: ${b} = ${B}, 상수항: ${co(p, a)} = ${num(D)} → ${a} = ${num(A)}<br>${x}의 계수: ${c} = ${paren(p)} + ${paren(A)} × ${B} = ${num(C)}<br>${a} + ${b} + ${c} = ${num(A + B + C)}` };
      }
      let p; do { p = R.int(-4, 5); } while (p === 0 || p === 1);
      return { q: `(${x} + ${a})(${polyX([1, p])})의 전개식에서 ${x}의 계수와 상수항이 같을 때, 상수 ${a}의 값은?`, a: frac(p, p - 1), d: [frac(-p, p - 1), frac(p - 1, p), frac(p, p + 1), num(p), frac(-p, p + 1)], order: false, e: `${x}의 계수: ${a} ${p > 0 ? '+' : '−'} ${Math.abs(p)}, 상수항: ${co(p, a)}<br>${a} ${p > 0 ? '+' : '−'} ${Math.abs(p)} = ${co(p, a)} → ${co(p - 1, a)} = ${num(p)}<br>${a} = ${frac(p, p - 1)}` };
    } },
    // 곱셈 공식을 이용한 수의 계산
    { min: 3, max: 5, t: '수의 계산에 곱셈 공식 이용: (<i>a</i> ± <i>b</i>)<sup>2</sup> = <i>a</i><sup>2</sup> ± 2<i>ab</i> + <i>b</i><sup>2</sup>, (<i>a</i> + <i>b</i>)(<i>a</i> − <i>b</i>) = <i>a</i><sup>2</sup> − <i>b</i><sup>2</sup>', f: (R, L) => {
      const B = R.pick([50, 100, 200]), kk = R.int(1, 4);
      if (L === 3) { const sg = R.sign(); const n = B + sg * kk; const v = n * n; return { q: `곱셈 공식을 이용하여 ${n}<sup>2</sup>의 값을 구하면?`, a: comma(v), n: v, fmt: comma, d: [comma(B * B + kk * kk), comma(v + 2 * B * kk * (sg > 0 ? -1 : 1) * 0 + (sg > 0 ? -2 * kk * kk : 2 * kk * kk)), comma(B * B + sg * B * kk + kk * kk), comma(v + 10)], e: `(${B} ${sg > 0 ? '+' : '−'} ${kk})<sup>2</sup> = ${comma(B * B)} ${sg > 0 ? '+' : '−'} ${comma(2 * B * kk)} + ${kk * kk}<br>= ${comma(v)}` }; }
      if (L === 4) { const v = B * B - kk * kk; return { q: `곱셈 공식을 이용하여 ${B + kk} × ${B - kk}의 값을 구하면?`, a: comma(v), n: v, fmt: comma, d: [comma(B * B + kk * kk), comma(B * B - kk), comma(B * B - 2 * kk), comma(v - 100)], e: `(${B} + ${kk})(${B} − ${kk}) = ${B}<sup>2</sup> − ${kk}<sup>2</sup><br>= ${comma(B * B)} − ${kk * kk} = ${comma(v)}` }; }
      const m = R.pick([2, 3, 5, 6, 7]);
      if (R.chance(.5)) { const p = R.int(1, 3), q = R.int(1, 4); if (p * p * m === q * q) return null; const v = p * p * m - q * q; return { q: `${eul(`(${rootStr(p, m)} + ${q})(${rootStr(p, m)} − ${q})`)} 계산하면?`, a: num(v), n: v, d: [num(p * p * m + q * q), num(p * m - q * q), num(p * p * m - q), num(-v)], e: `(${rootStr(p, m)})<sup>2</sup> − ${q}<sup>2</sup> = ${p * p * m} − ${q * q}<br>= ${num(v)}` }; }
      const p = R.int(1, 3), q = R.nz(-4, 4); const T = [[2 * p * q, m], [p * p * m + q * q, 1]]; const ans = rx(T);
      return { q: `(${rootStr(p, m)} ${q > 0 ? '+' : '−'} ${Math.abs(q)})<sup>2</sup>${'을'} 계산하면?`, a: ans, d: dv(rv(T), [[rx([[p * p * m + q * q, 1]]), p * p * m + q * q], [rx([[p * q, m], [p * p * m + q * q, 1]]), rv([[p * q, m], [p * p * m + q * q, 1]])], [rx([[-2 * p * q, m], [p * p * m + q * q, 1]]), rv([[-2 * p * q, m], [p * p * m + q * q, 1]])], [rx([[2 * p * q, m], [p * m + q * q, 1]]), rv([[2 * p * q, m], [p * m + q * q, 1]])], [rx([[2 * p * q, m], [p * p * m - q * q, 1]]), rv([[2 * p * q, m], [p * p * m - q * q, 1]])]]), order: false, e: `(${rootStr(p, m)})<sup>2</sup> ${q > 0 ? '+' : '−'} 2 × ${rootStr(p, m)} × ${Math.abs(q)} + ${Math.abs(q)}<sup>2</sup><br>= ${p * p * m} ${q > 0 ? '+' : '−'} ${rootStr(Math.abs(2 * p * q), m)} + ${q * q}<br>= ${ans}` };
    } },
    // 곱셈 공식의 변형 (식의 값)
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const s = R.nz(-7, 7), p = R.nz(-6, 6); const v = s * s - 2 * p; return { q: `${x} + ${y} = ${num(s)}, ${x}${y} = ${num(p)}일 때, ${x2} + ${y2}의 값은?`, a: num(v), n: v, d: [num(s * s + 2 * p), num(s * s - p), num(s * s), num(2 * s - 2 * p)], t: `${x2} + ${y2} = (${x} + ${y})<sup>2</sup> − 2${x}${y}`, e: `${x2} + ${y2} = (${x} + ${y})<sup>2</sup> − 2${x}${y}<br>= ${paren(s)}<sup>2</sup> − 2 × ${paren(p)} = ${num(v)}` }; }
      if (L === 4) { const s = R.nz(-6, 6), p = R.nz(-5, 5); if (R.chance(.5)) { const v = s * s + 2 * p; return { q: `${x} − ${y} = ${num(s)}, ${x}${y} = ${num(p)}일 때, ${x2} + ${y2}의 값은?`, a: num(v), n: v, d: [num(s * s - 2 * p), num(s * s + p), num(s * s), num(s * s + 4 * p)], t: `${x2} + ${y2} = (${x} − ${y})<sup>2</sup> + 2${x}${y}`, e: `${x2} + ${y2} = (${x} − ${y})<sup>2</sup> + 2${x}${y}<br>= ${paren(s)}<sup>2</sup> + 2 × ${paren(p)} = ${num(v)}` }; }
        const v = s * s - 4 * p; return { q: `${x} + ${y} = ${num(s)}, ${x}${y} = ${num(p)}일 때, (${x} − ${y})<sup>2</sup>의 값은?`, a: num(v), n: v, d: [num(s * s + 4 * p), num(s * s - 2 * p), num(s * s - p), num(-v)], t: `(${x} − ${y})<sup>2</sup> = (${x} + ${y})<sup>2</sup> − 4${x}${y}`, e: `(${x} − ${y})<sup>2</sup> = (${x} + ${y})<sup>2</sup> − 4${x}${y}<br>= ${paren(s)}<sup>2</sup> − 4 × ${paren(p)} = ${num(v)}` }; }
      if (R.chance(.5)) { const kk = R.int(3, 7) * R.sign(); const v = kk * kk - 2; return { q: `${x} + ${fr(1, x)} = ${num(kk)}일 때, ${x2} + ${fr(1, x2)}의 값은?`, a: num(v), n: v, d: [num(kk * kk + 2), num(kk * kk), num(kk * kk - 1), num(2 * kk - 2)], t: `${x2} + ${fr(1, x2)} = (${x} + ${fr(1, x)})<sup>2</sup> − 2`, e: `${x2} + ${fr(1, x2)} = (${x} + ${fr(1, x)})<sup>2</sup> − 2<br>= ${paren(kk)}<sup>2</sup> − 2 = ${num(v)}` }; }
      const cc = R.nz(-4, 4), m = R.pick([2, 3, 5, 6, 7]), dd = R.nz(-6, 6); const v = m - cc * cc + dd;
      return { q: `${x} = ${cc < 0 ? '−' + Math.abs(cc) : cc} + ${sq(m)}일 때, ${polyX([1, -2 * cc, dd])}의 값은?`, a: num(v), n: v, d: [num(m + cc * cc + dd), num(m + dd), num(v + 2 * cc), num(-v)], t: '<i>x</i> = <i>p</i> + √<i>m</i> → <i>x</i> − <i>p</i> = √<i>m</i>의 양변을 제곱해 식을 만들기', e: `${polyX([1, -cc])} = ${sq(m)} → ${polyX([1, -2 * cc, cc * cc])} = ${m}<br>${polyX([1, -2 * cc, 0])} = ${num(m - cc * cc)}<br>${polyX([1, -2 * cc, dd])} = ${num(m - cc * cc)} + ${paren(dd)} = ${num(v)}` };
    } },
    // 복잡한 식의 전개
    { min: 4, max: 5, t: '공통부분은 한 문자로 바꾸어 곱셈 공식 적용 / 각각 전개한 뒤 동류항 정리', f: (R, L) => {
      if (L === 4) {
        const p = R.nz(-5, 5), q = R.nz(-5, 5), r = R.nz(-4, 4); const A = [0, p + q - 2 * r, p * q - r * r]; if (A[1] === 0) return null;
        return { q: `(${polyX([1, p])})(${polyX([1, q])}) − (${polyX([1, r])})<sup>2</sup>${'을'} 간단히 하면?`, a: polyX(A), d: [[0, p + q + 2 * r, p * q + r * r], [0, p + q - r, p * q - r * r], [0, p + q - 2 * r, p * q + r * r], [2, p + q + 2 * r, p * q + r * r], [0, p + q - 2 * r, p * q - r]].filter(dd => !peq(dd, A)).map(dd => polyX(dd)), order: false, e: `(${polyX([1, p + q, p * q])}) − (${polyX([1, 2 * r, r * r])})<br>= ${polyX(A)}` };
      }
      const kk = R.nz(-3, 3), cc = R.int(1, 5); const AT = [[1, x2], [2 * kk, x + y], [kk * kk, y2], [-cc * cc, '']]; const ans = poly(AT);
      const f0 = poly([[1, x], [kk, y]]);
      const W = [[[1, x2], [kk * kk, y2], [-cc * cc, '']], [[1, x2], [2 * kk, x + y], [kk * kk, y2], [cc * cc, '']], [[1, x2], [kk, x + y], [kk * kk, y2], [-cc * cc, '']], [[1, x2], [2 * kk, x + y], [kk, y2], [-cc * cc, '']], [[1, x2], [-2 * kk, x + y], [kk * kk, y2], [-cc * cc, '']]];
      return { q: `(${f0} + ${cc})(${f0} − ${cc})${hb(String(cc)).b ? '을' : '를'} 전개하면?`, a: ans, d: W.map(w => poly(w)), order: false, e: `${f0} = <i>A</i>로 놓으면 (<i>A</i> + ${cc})(<i>A</i> − ${cc}) = <i>A</i><sup>2</sup> − ${cc * cc}<br>= (${f0})<sup>2</sup> − ${cc * cc}<br>= ${ans}` };
    } },
    // 넓이
    { min: 1, max: 4, t: '(직사각형의 넓이) = (가로) × (세로) → 곱셈 공식으로 전개', f: (R, L) => {
      if (L === 1) { const p = R.int(1, 6), q = R.int(1, 6); const A = [1, p + q, p * q]; return expQ(`가로의 길이가 ${x} + ${p}, 세로의 길이가 ${x} + ${q}인 직사각형의 넓이는?`, A, [[1, p * q, p + q], [1, 0, p * q], [2, p + q, p * q], [1, p + q, p + q], [0, 2, p + q]], `(${polyX([1, p])})(${polyX([1, q])})`); }
      if (L === 2) { const p = R.int(1, 5), q = R.int(1, 5); const A = [2, p - 2 * q, -p * q]; return expQ(`가로의 길이가 2${x} + ${p}, 세로의 길이가 ${x} − ${q}인 직사각형의 넓이는?`, A, [[2, p + 2 * q, -p * q], [2, p - 2 * q, p * q], [2, 0, -p * q], [2, p - q, -p * q], [1, p - 2 * q, -p * q]], `(${polyX([2, p])})(${polyX([1, -q])})`); }
      if (L === 3) { const p = R.int(2, 5), q = R.int(1, 7); if (gcd(p, q) !== 1) return null; const A = [p * p, -2 * p * q, q * q]; return expQ(`한 변의 길이가 ${p}${x} − ${q}인 정사각형의 넓이는?`, A, [[p * p, 0, q * q], [p * p, 0, -q * q], [p * p, -p * q, q * q], [p * p, 2 * p * q, q * q], [p, -2 * p * q, q * q]], `(${polyX([p, -q])})<sup>2</sup>`); }
      const p = R.int(2, 6), q = R.int(1, 5); const A = [0, p + q, p * q];
      return { q: `가로의 길이가 ${x} + ${p}, 세로의 길이가 ${x} + ${q}인 직사각형에서 한 변의 길이가 ${x}인 정사각형을 잘라 내었다. 남은 부분의 넓이는?`, a: polyX(A), d: [[0, p * q, p + q], [1, p + q, p * q], [0, p + q, 0], [0, 2 * (p + q), p * q], [0, p + q, p + q]].filter(dd => !peq(dd, A)).map(dd => polyX(dd)), order: false, e: `(${polyX([1, p])})(${polyX([1, q])}) − ${x2}<br>= ${polyX([1, p + q, p * q])} − ${x2} = ${polyX(A)}` };
    } },
  ];

  /* ===== 4. 인수분해 ===== */
  const U4 = [
    // 공통인수
    { min: 1, max: 3, t: '공통인수로 묶기: <i>ma</i> + <i>mb</i> = <i>m</i>(<i>a</i> + <i>b</i>)', f: (R, L) => {
      if (L === 1) {
        if (R.chance(.5)) { const kk = R.int(2, 6), p = R.nz(-7, 7); return facQ(`${eul(polyX([kk, kk * p]))} 인수분해하면?`, [[[1, p]], kk], [[[[1, kk * p]], kk], [[[kk, p]], 1], [[[1, p]], kk + 1], [[[1, -p]], kk], [[[kk, kk * p]], kk]], `공통인수 ${kk}로 묶기`); }
        const p = R.nz(-9, 9), kk = R.int(1, 4); return facQ(`${eul(polyX([kk, kk * p, 0]))} 인수분해하면?`, [[[1, 0], [1, p]], kk], [[[[1, 0], [1, -p]], kk], [[[1, 0], [kk, p]], 1], [[[1, kk * p]], kk], [[[1, 0], [1, p]], kk * p], [[[1, 0], [1, kk * p]], kk]], `공통인수 ${kk === 1 ? '' : kk}${x}로 묶기`);
      }
      if (L === 2) {
        const kk = R.int(2, 6), p = R.int(1, 7);
        const ans = `${kk}${x}${y}(${polyX([1, -p])})`;
        return { q: `${eul(poly([[kk, x2 + y], [-kk * p, x + y]]))} 인수분해하면?`, a: ans, d: [`${kk}${x}${y}(${polyX([1, p])})`, `${x}${y}(${kk}${x} − ${p})`, `${kk}${x}(${x} − ${p}${y})`, `${kk}${y}(${x2} − ${p})`, `${kk}${x}${y}(${x} − ${kk * p})`], order: false, e: `공통인수 ${kk}${x}${y}로 묶기<br>= ${ans}` };
      }
      const ans = `(${a} − ${b})(${x} + ${y})`;
      return { q: `${x}(${a} − ${b}) − ${y}(${b} − ${a})를 인수분해하면?`, a: ans, d: [`(${a} − ${b})(${x} − ${y})`, `(${a} + ${b})(${x} + ${y})`, `(${b} − ${a})(${x} + ${y})`, `(${a} + ${b})(${x} − ${y})`, `(${a} − ${b})(${y} − ${x})`], order: false, e: `−${y}(${b} − ${a}) = ${y}(${a} − ${b})<br>${x}(${a} − ${b}) + ${y}(${a} − ${b}) = ${ans}` };
    } },
    // 완전제곱식
    { min: 1, max: 4, t: '<i>a</i><sup>2</sup> ± 2<i>ab</i> + <i>b</i><sup>2</sup> = (<i>a</i> ± <i>b</i>)<sup>2</sup> / <i>x</i><sup>2</sup> + <i>px</i> + <i>q</i>가 완전제곱식 ⇔ <i>q</i> = (<i>p</i>/2)<sup>2</sup>', f: (R, L) => {
      if (L === 1) { const p = R.int(1, 7) * R.sign(); return facQ(`${eul(polyX([1, 2 * p, p * p]))} 인수분해하면?`, [[[1, p], [1, p]], 1], [[[[1, -p], [1, -p]], 1], [[[1, p], [1, -p]], 1], [[[1, 2 * p], [1, 2 * p]], 1], [[[1, p * p], [1, p * p]], 1], [[[1, p], [1, 2 * p]], 1]], `${polyX([1, 2 * p, p * p])} = ${x2} ${p > 0 ? '+' : '−'} 2 × ${x} × ${Math.abs(p)} + ${Math.abs(p)}<sup>2</sup>`); }
      if (L === 2) { let p, q; do { p = R.int(2, 4); q = R.nz(-5, 5); } while (gcd(p, q) !== 1); return facQ(`${eul(polyX([p * p, 2 * p * q, q * q]))} 인수분해하면?`, [[[p, q], [p, q]], 1], [[[[p, -q], [p, -q]], 1], [[[p * p, q], [1, q]], 1], [[[p, q], [p, -q]], 1], [[[p, q * q], [p, q * q]], 1], [[[p, 2 * q], [p, 2 * q]], 1]], `(${co(p, x)})<sup>2</sup> ${q > 0 ? '+' : '−'} 2 × ${co(p, x)} × ${Math.abs(q)} + ${Math.abs(q)}<sup>2</sup>`); }
      if (L === 3) {
        const p = R.int(2, 9) * R.sign();
        if (R.chance(.5)) { const v = p * p; return { q: `${polyX([1, 2 * p, 0])} + □가 완전제곱식이 되도록 할 때, □ 안에 알맞은 수는?`, a: String(v), n: v, d: [2 * p * 2, Math.abs(p), Math.abs(2 * p), v * 2, v + 1].filter(w => w !== v).map(String), e: `□ = (${num(2 * p)} ÷ 2)<sup>2</sup> = ${paren(p)}<sup>2</sup><br>= ${v}` }; }
        const v = 2 * Math.abs(p); return { q: `${x2} − □${x} + ${iga(String(p * p))} 완전제곱식이 되도록 할 때, □ 안에 알맞은 양수는?`, a: String(v), n: v, d: [Math.abs(p), p * p, 4 * Math.abs(p), v + 1, v - 1].filter(w => w !== v).map(String), e: `${p * p} = ${Math.abs(p)}<sup>2</sup> → ${x2} − 2 × ${Math.abs(p)}${x} + ${Math.abs(p)}<sup>2</sup><br>□ = 2 × ${Math.abs(p)} = ${v}` };
      }
      let p, q; do { p = R.int(2, 5); q = R.int(1, 5); } while (gcd(p, q) !== 1); const v = 2 * p * q;
      return { q: `${co(p * p, x2)} + ${k}${x}${y} + ${co(q * q, y2)}이 완전제곱식이 되도록 하는 양수 ${k}의 값은?`, a: String(v), n: v, d: [p * q, p * p + q * q, 4 * p * q, p + q, v + 2].filter(w => w !== v).map(String), e: `${co(p * p, x2)} = ${q0(p, x)}<sup>2</sup>, ${co(q * q, y2)} = ${q0(q, y)}<sup>2</sup><br>${k} = 2 × ${p} × ${q} = ${v}` };
    } },
    // 합차
    { min: 1, max: 4, t: '<i>a</i><sup>2</sup> − <i>b</i><sup>2</sup> = (<i>a</i> + <i>b</i>)(<i>a</i> − <i>b</i>)', f: (R, L) => {
      if (L === 1) { const p = R.int(1, 9); return facQ(`${eul(polyX([1, 0, -p * p]))} 인수분해하면?`, [[[1, p], [1, -p]], 1], [[[[1, -p], [1, -p]], 1], [[[1, p], [1, p]], 1], [[[1, p * p], [1, -p * p]], 1], [[[1, p], [1, -p * p]], 1], [[[1, 2 * p], [1, -2 * p]], 1]], `${x2} − ${p}<sup>2</sup>`); }
      if (L === 2) { let p, q; do { p = R.int(2, 5); q = R.int(1, 7); } while (gcd(p, q) !== 1); return facQ(`${eul(hxy([p * p, 0, -q * q]))} 인수분해하면?`, [[[p, q], [p, -q]], 1], [[[[p, -q], [p, -q]], 1], [[[p * p, q], [1, -q]], 1], [[[p, q * q], [p, -q * q]], 1], [[[q, p], [q, -p]], 1], [[[p, q], [p, q]], 1]], `(${p}${x})<sup>2</sup> − (${co(q, y)})<sup>2</sup>`, hxy); }
      if (L === 3) { const kk = R.int(2, 5), p = R.int(1, 6); return facQ(`${eul(polyX([kk, 0, -kk * p * p]))} 인수분해하면?`, [[[1, p], [1, -p]], kk], [[[[1, p * p], [1, -p * p]], kk], [[[kk, p], [1, -p]], 1], [[[1, p], [1, -p]], kk * kk], [[[1, kk * p], [1, -kk * p]], 1], [[[1, -p], [1, -p]], kk]], `${kk}(${x2} − ${p * p})`); }
      const p = R.int(1, 3);
      return facQ(`${eul(polyX([1, 0, 0, 0, -(p ** 4)]))} 인수분해하면?`, [[[1, 0, p * p], [1, p], [1, -p]], 1], [[[[1, 0, p * p], [1, 0, -p * p]], 1], [[[1, 0, -p * p], [1, p], [1, -p]], 1], [[[1, p], [1, -p], [1, p], [1, -p]], 1], [[[1, 0, p * p], [1, p], [1, p]], 1], [[[1, 0, p * p], [1, -p], [1, -p]], 1]], `(${x2})<sup>2</sup> − ${sqT(String(p * p))} = (${polyX([1, 0, p * p])})(${polyX([1, 0, -p * p])})`);
    } },
    // x² + (a+b)x + ab
    { min: 1, max: 4, t: '<i>x</i><sup>2</sup> + (<i>a</i> + <i>b</i>)<i>x</i> + <i>ab</i> = (<i>x</i> + <i>a</i>)(<i>x</i> + <i>b</i>): 곱이 상수항, 합이 <i>x</i>의 계수인 두 수 찾기', f: (R, L) => {
      let p, q; do { p = L === 1 ? R.int(1, 6) : R.nz(-7, 7); q = L === 1 ? R.int(1, 6) : R.nz(-7, 7); } while (p === q || p === -q);
      const kk = L === 4 ? R.int(2, 4) : 1; const fm = L === 3 ? hxy : polyX;
      const P = psc([1, p + q, p * q], kk);
      const e0 = `${kk > 1 ? `${kk}(${polyX([1, p + q, p * q])}), ` : ''}곱이 ${num(p * q)}, 합이 ${num(p + q)}인 두 수: ${num(p)}, ${num(q)}`;
      return facQ(`${eul(fm(P))} 인수분해하면?`, [[[1, p], [1, q]], kk], [[[[1, -p], [1, -q]], kk], [[[1, p], [1, -q]], kk], [[[1, -p], [1, q]], kk], [[[1, p + q], [1, p * q]], kk], [[[1, p * q], [1, 1]], kk], [[[1, p], [1, q]], 1]], e0, fm);
    } },
    // acx² + (ad+bc)x + bd
    { min: 2, max: 5, t: '<i>acx</i><sup>2</sup> + (<i>ad</i> + <i>bc</i>)<i>x</i> + <i>bd</i> = (<i>ax</i> + <i>b</i>)(<i>cx</i> + <i>d</i>): 엇갈려 곱해 더하기', f: (R, L) => {
      let p, q, r, s; do { p = R.int(1, 3); r = R.int(2, 3); q = R.nz(-5, 5); s = R.nz(-5, 5); } while (gcd(p, q) !== 1 || gcd(r, s) !== 1 || p * s === q * r);
      const kk = L === 5 && R.chance(.5) ? R.int(2, 3) : 1; const fm = L >= 4 && kk === 1 ? hxy : polyX;
      const P = psc([p * r, p * s + q * r, q * s], kk);
      const e0 = `${kk > 1 ? `${kk}(${polyX([p * r, p * s + q * r, q * s])}), ` : ''}${p * r}${x2} → ${co(p, x)}, ${co(r, x)} / ${num(q * s)} → ${num(q)}, ${num(s)}<br>엇갈려 곱한 합: ${num(p * s)} + ${paren(q * r)} = ${num(p * s + q * r)}`;
      return facQ(`${eul(fm(P))} 인수분해하면?`, [[[p, q], [r, s]], kk], [[[[p, s], [r, q]], kk], [[[p, -q], [r, -s]], kk], [[[p, q], [r, -s]], kk], [[[r, q], [p, s]], kk], [[[p * r, q], [1, s]], kk], [[[p, q], [r, s]], kk === 1 ? 2 : 1]], e0, fm);
    } },
    // 인수 찾기
    { min: 3, max: 5, t: '인수: 인수분해했을 때 곱해져 있는 각각의 식', f: (R, L) => {
      if (L === 3) {
        let p, q, r, s; do { p = R.int(1, 3); r = R.int(1, 3); q = R.nz(-5, 5); s = R.nz(-5, 5); } while (gcd(p, q) !== 1 || gcd(r, s) !== 1 || p * s === q * r || p * r === 1);
        const P = [p * r, p * s + q * r, q * s]; const ansF = R.pick([[p, q], [r, s]]);
        const cands = [[p, -q], [r, -s], [q > 0 ? q : -q, p], [1, q * s], [p + r, q + s], [p, q + s], [1, -q], [1, -s], [p * r, q * s]].filter(f => f[0] > 0 && !pdivides(P, f) && polyX(f) !== polyX(ansF));
        const uniq = [...new Set(cands.map(f => polyX(f)))];
        return { q: `다음 중 ${polyX(P)}의 인수인 것은?`, a: polyX(ansF), d: uniq, order: false, e: `${polyX(P)} = (${polyX([p, q])})(${polyX([r, s])})<br>인수: ${polyX(ansF)}` };
      }
      if (L === 4) {
        let rr, s1, s2; do { rr = R.nz(-5, 5); s1 = R.nz(-6, 6); s2 = R.nz(-6, 6); } while (s1 === s2 || s1 === rr || s2 === rr || s1 === -rr && s2 === -rr);
        const P1 = [1, rr + s1, rr * s1], P2 = [1, rr + s2, rr * s2]; const ans = polyX([1, rr]);
        const d = [[1, -rr], [1, s1], [1, s2], [1, -s1], [1, -s2], [1, rr + s1]].map(f => polyX(f)).filter(s0 => s0 !== ans);
        return { q: `두 다항식 ${polyX(P1)}, ${polyX(P2)}의 공통인 인수는?`, a: ans, d: [...new Set(d)], order: false, e: `${polyX(P1)} = (${polyX([1, rr])})(${polyX([1, s1])}), ${polyX(P2)} = (${polyX([1, rr])})(${polyX([1, s2])})<br>공통인 인수: ${ans}` };
      }
      const C = R.pick([6, 8, 10, 12, 15, 18, 20, 24]); const prs = []; for (let i = 1; i * i <= C; i++) if (C % i === 0) prs.push([i, C / i]);
      if (R.chance(.5)) { const v = 1 + C; return { q: `${x2} + ${k}${x} + ${C}${hb(String(C).slice(-1)).b ? '이' : '가'} (${x} + ${a})(${x} + ${b}) (${a}, ${b}는 정수) 꼴로 인수분해될 때, 상수 ${k}의 최댓값은?`, a: String(v), n: v, d: [C, prs[prs.length - 1][0] + prs[prs.length - 1][1], 2 * C, v + 1].filter(w => w !== v).map(String), e: `곱이 ${C}인 두 정수: ${prs.map(([u, w]) => `(${u}, ${w})`).join(', ')}, 음수 쌍<br>${k} = (두 수의 합) → 최댓값 1 + ${C} = ${v}` }; }
      const cnt = prs.length * 2;
      return { q: `${x2} + ${k}${x} + ${C}${hb(String(C).slice(-1)).b ? '이' : '가'} (${x} + ${a})(${x} + ${b}) (${a}, ${b}는 정수) 꼴로 인수분해될 때, 상수 ${k}의 값의 개수는?`, a: String(cnt), n: cnt, d: [prs.length, cnt + 2, cnt - 1, cnt + 1].map(String), e: `곱이 ${C}인 양의 정수 쌍: ${prs.map(([u, w]) => `(${u}, ${w})`).join(', ')}<br>음수 쌍도 있으므로 ${k} = ${prs.map(([u, w]) => `±${u + w}`).join(', ')} → ${cnt}개` };
    } },
    // 인수분해 공식을 이용한 계산
    { min: 3, max: 5, t: '인수분해 공식으로 수의 계산을 간단히: <i>a</i><sup>2</sup> − <i>b</i><sup>2</sup> = (<i>a</i> + <i>b</i>)(<i>a</i> − <i>b</i>), <i>a</i><sup>2</sup> ± 2<i>ab</i> + <i>b</i><sup>2</sup> = (<i>a</i> ± <i>b</i>)<sup>2</sup>', f: (R, L) => {
      if (L === 3) { const S = R.pick([50, 100, 200]), D = 2 * R.int(1, 8); const A = (S + D) / 2, B = (S - D) / 2; const v = S * D; return { q: `인수분해 공식을 이용하여 ${A}<sup>2</sup> − ${B}<sup>2</sup>의 값을 구하면?`, a: comma(v), n: v, fmt: comma, d: [comma(D * D), comma(S * S - D), comma(v * 2), comma(S * D / 2)], e: `(${A} + ${B})(${A} − ${B}) = ${S} × ${D}<br>= ${comma(v)}` }; }
      if (L === 4) { const S = R.pick([30, 40, 50, 60, 70, 80, 100]), kk = R.int(2, 7), sg = R.sign(); const A = S - sg * kk; const v = S * S; return { q: `인수분해 공식을 이용하여 ${A}<sup>2</sup> ${sg > 0 ? '+' : '−'} 2 × ${A} × ${kk} + ${kk}<sup>2</sup>의 값을 구하면?`, a: comma(v), n: v, fmt: comma, d: [comma(A * A + kk * kk), comma((A - sg * kk) ** 2), comma(v + 100), comma(v - 2 * kk)], e: `(${A} ${sg > 0 ? '+' : '−'} ${kk})<sup>2</sup> = ${S}<sup>2</sup><br>= ${comma(v)}` }; }
      const m = R.pick([2, 3, 5, 6, 7]), cc = R.int(1, 4); const ans = rootStr(4 * cc, m);
      return { q: `${x} = ${sq(m)} + ${cc}, ${y} = ${sq(m)} − ${cc}일 때, ${x2} − ${y2}의 값은?`, a: ans, d: dv(4 * cc * Math.sqrt(m), [[rootStr(2 * cc, m), 2 * cc * Math.sqrt(m)], [String(4 * cc), 4 * cc], [rootStr(4 * cc * cc, m), 4 * cc * cc * Math.sqrt(m)], [String(2 * m), 2 * m], [rootStr(-4 * cc, m), -4 * cc * Math.sqrt(m)]]), order: false, e: `${x} + ${y} = ${rootStr(2, m)}, ${x} − ${y} = ${2 * cc}<br>${x2} − ${y2} = (${x} + ${y})(${x} − ${y}) = ${rootStr(2, m)} × ${2 * cc} = ${ans}` };
    } },
    // 치환·묶어서 인수분해
    { min: 4, max: 5, t: '공통부분은 한 문자로 치환하거나, 항을 적당히 묶어서 인수분해', f: (R, L) => {
      if (L === 4) {
        const cc = R.nz(-3, 3); let r, s; do { r = R.nz(-5, 5); s = R.nz(-5, 5); } while (r === s || r + s === 0 || r + cc === 0 || s + cc === 0);
        const sh = polyX([1, cc]);
        const ans = [[[1, cc + r], [1, cc + s]], 1];
        return facQ(`${eul(`(${sh})<sup>2</sup> ${r + s > 0 ? '+' : '−'} ${Math.abs(r + s) === 1 ? '' : Math.abs(r + s)}(${sh}) ${r * s > 0 ? '+' : '−'} ${Math.abs(r * s)}`)} 인수분해하면?`, ans, [[[[1, r], [1, s]], 1], [[[1, cc - r], [1, cc - s]], 1], [[[1, cc + r], [1, cc - s]], 1], [[[1, cc - r], [1, cc + s]], 1], [[[1, cc + r * s], [1, cc + 1]], 1]], `${sh} = <i>A</i>로 놓으면 (<i>A</i> ${r > 0 ? '+' : '−'} ${Math.abs(r)})(<i>A</i> ${s > 0 ? '+' : '−'} ${Math.abs(s)})`);
      }
      if (R.chance(.5)) {
        let p, q; do { p = R.nz(-5, 5); q = R.nz(-5, 5); } while (Math.abs(p) === Math.abs(q));
        const f = (u, v) => `(${polyX([1, u])})(${polyX([1, v], y)})`; const ans = f(q, p);
        return { q: `${eul(poly([[1, x + y], [p, x], [q, y], [p * q, '']]))} 인수분해하면?`, a: ans, d: [f(-q, -p), f(p, q), f(-q, p), f(q, -p), f(-p, -q)].filter(s0 => s0 !== ans), order: false, e: `${x}(${polyX([1, p], y)}) + ${q === 1 ? '' : q === -1 ? '−' : num(q)}(${polyX([1, p], y)})`.replace('+ −', '− ') + `<br>= ${ans}` };
      }
      const cc = R.int(1, 5); const T = (u, v) => `(${poly([[1, x], [u, y], [v, '']])})`;
      const ans = `${T(1, -cc)}${T(-1, cc)}`;
      return { q: `${eul(poly([[1, x2], [-1, y2], [2 * cc, y], [-cc * cc, '']]))} 인수분해하면?`, a: ans, d: [`${T(1, cc)}${T(-1, -cc)}`, `${T(-1, -cc)}${T(1, -cc)}`, `${T(1, -cc)}${T(1, cc)}`, `${T(-1, cc)}<sup>2</sup>`, `${T(1, cc)}${T(-1, cc)}`], order: false, e: `${x2} − (${polyX([1, -2 * cc, cc * cc], y)}) = ${x2} − (${polyX([1, -cc], y)})<sup>2</sup><br>= ${ans}` };
    } },
  ];

  /* ===== 5. 이차방정식 ===== */
  /* 유리수 근 [분자, 분모] 두 개 → "x = p 또는 x = q" */
  const RQ = (n, d = 1) => reduce(n, d);
  const rootsA = (r1, r2) => { const v1 = r1[0] / r1[1], v2 = r2[0] / r2[1]; if (Math.abs(v1 - v2) < 1e-9) return `${x} = ${frac(...r1)} (중근)`; const [p, q] = v1 < v2 ? [r1, r2] : [r2, r1]; return `${x} = ${frac(...p)} 또는 ${x} = ${frac(...q)}`; };
  const rI = (p, q) => rootsA([p, 1], [q, 1]);
  const U5 = [
    // 이차방정식 판별 / 해 확인
    { min: 1, max: 3, t: '이차방정식: 모든 항을 좌변으로 옮겨 정리했을 때 (<i>x</i>에 대한 이차식) = 0 꼴 / 해: 대입하면 등식이 성립하는 값', f: (R, L) => {
      if (L <= 2 && (L === 1 || R.chance(.5))) {
        const kk = R.int(2, 5), m = R.int(1, 6);
        const T = [[`${x2} = ${kk}${x}`, polyX([1, -kk, 0])], [`${x}(${x} − ${kk}) = ${m}`, polyX([1, -kk, -m])], [`${kk}${x2} − 1 = ${x2} + ${x}`, polyX([kk - 1, -1, -1])], [`(${x} + ${m})<sup>2</sup> = 0`, polyX([1, 2 * m, m * m])]];
        const F = [[`${x2} + ${kk}${x} = ${x2} − ${m}`, polyX([kk, m])], [`${kk}${x} + ${m} = 0`, polyX([kk, m])], [`${x2} + ${kk}${x}`, '등식이 아님'], [`${fr(1, x2)} = ${kk}`, '분모에 문자가 있음'], [`(${x} + 1)<sup>2</sup> = ${x2}`, polyX([2, 1])], [`${sup(x, 3)} + ${x2} = ${x2}`, polyX([1, 0, 0, 0])]];
        const ans = L === 1 ? T[R.int(0, 1)] : R.pick(T); const ds = R.sample(F, 5);
        return { q: '다음 중 이차방정식인 것은?', a: ans[0], d: ds.map(f => f[0]), order: false, e: `${ds[0][0]} → ${/[가-힣]/.test(ds[0][1]) ? ds[0][1] : ds[0][1] + ' = 0 (이차방정식 아님)'}<br>${ans[0]} → ${ans[1]} = 0` };
      }
      const kk = R.nz(-4, 4); const mk = good => { let r2; do { r2 = R.nz(-5, 5); } while (r2 === kk); let r1 = kk; if (!good) { do { r1 = R.nz(-5, 5); } while (r1 === kk || r1 === r2 || r2 === kk); } return { s: `${polyX([1, -(r1 + r2), r1 * r2])} = 0`, A: [1, -(r1 + r2), r1 * r2] }; };
      const g = mk(true); const d = []; let gg = 0; while (d.length < 5 && gg++ < 50) { const w = mk(false); if (pev(w.A, kk) !== 0 && !d.includes(w.s)) d.push(w.s); }
      return { q: `다음 이차방정식 중 ${xe(kk)}${hb(String(Math.abs(kk))).b ? '을' : '를'} 해로 갖는 것은?`, a: g.s, d, order: false, e: `${xe(kk)} 대입: ${paren(kk)}<sup>2</sup>${g.A[1] ? ` + ${paren(g.A[1])} × ${paren(kk)}` : ''} + ${paren(g.A[2])} = 0<br>${g.s}` };
    } },
    // 인수분해로 풀기
    { min: 1, max: 4, t: '<i>AB</i> = 0이면 <i>A</i> = 0 또는 <i>B</i> = 0 → 좌변을 인수분해해서 풀기', f: (R, L) => {
      let p, q; do { p = R.nz(-7, 7); q = R.nz(-7, 7); } while (p === q || p === -q);
      if (L === 1) { const ans = rI(p, q); return { q: `이차방정식 (${polyX([1, -p])})(${polyX([1, -q])}) = 0의 해는?`, a: ans, d: [rI(-p, -q), rI(p, -q), rI(-p, q), rI(p * q, 1) === ans ? rI(p + q, 0) : rI(p * q, 0)], order: false, e: `${polyX([1, -p])} = 0 또는 ${polyX([1, -q])} = 0<br>${ans}` }; }
      if (L === 2) { const ans = rI(p, q); return { q: `이차방정식 ${polyX([1, -(p + q), p * q])} = 0의 해는?`, a: ans, d: [rI(-p, -q), rI(p, -q), rI(-p, q), rI(p + q, 0)], order: false, e: `(${polyX([1, -p])})(${polyX([1, -q])}) = 0<br>${ans}` }; }
      if (L === 3) { let aa, bb, cc, dd; do { aa = R.int(1, 3); cc = R.int(2, 3); bb = R.nz(-5, 5); dd = R.nz(-5, 5); } while (gcd(aa, bb) !== 1 || gcd(cc, dd) !== 1 || aa * dd === bb * cc); const r1 = RQ(-bb, aa), r2 = RQ(-dd, cc); const ans = rootsA(r1, r2); return { q: `이차방정식 ${polyX([aa * cc, aa * dd + bb * cc, bb * dd])} = 0의 해는?`, a: ans, d: [rootsA(RQ(bb, aa), RQ(dd, cc)), rootsA(RQ(-bb, cc), RQ(-dd, aa)), rootsA(RQ(-bb, aa), RQ(dd, cc)), rootsA(RQ(bb, aa), RQ(-dd, cc)), rootsA(RQ(-aa, bb), RQ(-cc, dd))], order: false, e: `(${polyX([aa, bb])})(${polyX([cc, dd])}) = 0<br>${ans}` }; }
      const u = R.nz(-4, 4); const v = -(p + q) - u, w = u * v - p * q; if (v === 0 || w === 0) return null;
      const ans = rI(p, q);
      return { q: `이차방정식 (${polyX([1, u])})(${polyX([1, v])}) = ${num(w)}의 해는?`, a: ans, d: [rI(-p, -q), rI(-u, -v), rI(p, -q), rI(-p, q)], order: false, e: `전개해서 정리: ${polyX([1, -(p + q), p * q])} = 0<br>(${polyX([1, -p])})(${polyX([1, -q])}) = 0<br>${ans}` };
    } },
    // 중근
    { min: 1, max: 4, t: '<i>x</i><sup>2</sup> + <i>ax</i> + <i>b</i> = 0이 중근 ⇔ 좌변이 완전제곱식 ⇔ <i>b</i> = (<i>a</i>/2)<sup>2</sup>', f: (R, L) => {
      const p = R.nz(-7, 7);
      if (L === 1) { const ans = `${xe(p)} (중근)`; return { q: `이차방정식 ${polyX([1, -2 * p, p * p])} = 0의 해는?`, a: ans, d: [`${xe(-p)} (중근)`, rI(p, -p), `${xe(2 * p)} (중근)`, `${xe(p * p)} (중근)`, rI(p, 2 * p)], order: false, e: `(${polyX([1, -p])})<sup>2</sup> = 0<br>${ans}` }; }
      if (L === 2) { const v = p * p; return { q: `이차방정식 ${polyX([1, 2 * p, 0])} + ${k} = 0이 중근을 가질 때, 상수 ${k}의 값은?`, a: String(v), n: v, d: [Math.abs(2 * p), 4 * v, Math.abs(p), v + 1, -v].filter(w => w !== v).map(num), e: `${k} = (${num(2 * p)} ÷ 2)<sup>2</sup> = ${paren(p)}<sup>2</sup><br>= ${v}` }; }
      if (L === 3) { const v = 2 * Math.abs(p); return { q: `이차방정식 ${x2} − ${k}${x} + ${p * p} = 0이 중근을 가질 때, 양수 ${k}의 값은?`, a: String(v), n: v, d: [Math.abs(p), p * p, 4 * Math.abs(p), v + 2].filter(w => w !== v).map(String), e: `${p * p} = (${fr(k, 2)})<sup>2</sup> → ${fr(k, 2)} = ${Math.abs(p)}<br>${k} = ${v}` }; }
      const m = R.nz(-4, 4), s = R.int(2, 6); const v = 2 * m; // (k − m)² = s²
      return { q: `이차방정식 ${x2} + 2(${k} ${m > 0 ? '−' : '+'} ${Math.abs(m)})${x} + ${s * s} = 0이 중근을 갖도록 하는 모든 상수 ${k}의 값의 합은?`, a: num(v), n: v, d: [num(-v), num(2 * s), num(m), num(m * m - s * s)], e: `중근 → ${s * s} = (${k} ${m > 0 ? '−' : '+'} ${Math.abs(m)})<sup>2</sup>, ${k} ${m > 0 ? '−' : '+'} ${Math.abs(m)} = ±${s}<br>${k} = ${num(m + s)} 또는 ${k} = ${num(m - s)}<br>합: ${num(v)}` };
    } },
    // 제곱근을 이용한 풀이
    { min: 1, max: 4, t: '<i>x</i><sup>2</sup> = <i>q</i> (<i>q</i> ≥ 0) → <i>x</i> = ±√<i>q</i> / (<i>x</i> − <i>p</i>)<sup>2</sup> = <i>q</i> → <i>x</i> = <i>p</i> ± √<i>q</i>', f: (R, L) => {
      if (L === 1) { const n = R.int(2, 9); const ans = `${x} = ±${n}`; return { q: `이차방정식 ${x2} = ${n * n}의 해는?`, a: ans, d: [xe(n), `${x} = ±${n * n}`, `${x} = ±${sq(n)}`, xe(-n), `${x} = ±${2 * n}`], order: false, e: `${x} = ±${sq(n * n)}<br>${ans}` }; }
      const m = R.pick([2, 3, 5, 6, 7, 10, 11]);
      if (L === 2) { const kk = R.int(2, 5); const ans = `${x} = ±${sq(m)}`; return { q: `이차방정식 ${kk}${x2} − ${kk * m} = 0의 해는?`, a: ans, d: [`${x} = ±${sq(kk * m)}`, `${x} = ±${m}`, `${x} = ${sq(m)}`, `${x} = ±${rootStr(kk, m)}`, `${x} = ±${sq(m + kk)}`], order: false, e: `${x2} = ${kk * m} ÷ ${kk} = ${m}<br>${ans}` }; }
      const p = R.nz(-5, 5);
      if (L === 3) { const ans = `${x} = ${pmr(p, 1, m, 1)}`; return { q: `이차방정식 (${polyX([1, -p])})<sup>2</sup> = ${m}의 해는?`, a: ans, d: [`${x} = ${pmr(-p, 1, m, 1)}`, `${x} = ${num(p)} ± ${m}`, `${x} = ${pmr(p, 2, m, 1)}`, `${x} = ±${sq(m + p * p)}`], order: false, e: `${polyX([1, -p])} = ±${sq(m)}<br>${ans}` }; }
      const s = R.int(2, 3), u = R.pick([2, 3, 5]), kk = R.int(2, 3); const cc = kk * s * s * u; const ans = `${x} = ${pmr(p, s, u, 1)}`;
      return { q: `이차방정식 ${kk}(${polyX([1, -p])})<sup>2</sup> − ${cc} = 0의 해는?`, a: ans, d: [`${x} = ${pmr(-p, s, u, 1)}`, `${x} = ${pmr(p, kk * s, u, 1)}`, `${x} = ${pmr(p, s * s, u, 1)}`, `${x} = ${num(p)} ± ${sq(cc)}`, `${x} = ${pmr(-p, s * s, u, 1)}`], order: false, e: `(${polyX([1, -p])})<sup>2</sup> = ${s * s * u} → ${polyX([1, -p])} = ±${sq(s * s * u)} = ±${rootStr(s, u)}<br>${ans}` };
    } },
    // 근의 공식
    { min: 3, max: 5, t: '<i>ax</i><sup>2</sup> + <i>bx</i> + <i>c</i> = 0의 근: <i>x</i> = (−<i>b</i> ± √(<i>b</i><sup>2</sup> − 4<i>ac</i>)) ÷ 2<i>a</i>', f: (R, L) => {
      let A, B, C, D;
      do { A = L === 3 ? 1 : R.int(1, 3); B = L === 3 ? 2 * R.nz(-4, 4) : R.nz(-7, 7); C = R.nz(-6, 6); D = B * B - 4 * A * C; } while (D <= 0 || Number.isInteger(Math.sqrt(D)) || (L >= 4 && A === 1 && B % 2 === 0));
      const [s, u] = simpSqrt(D); const g = gcd(gcd(B, s), 2 * A); const P = -B / g, S = s / g, Dn = 2 * A / g;
      const ans = `${x} = ${pmr(P, S, u, Dn)}`;
      const wrong = (p0, s0, u0, d0) => { const g0 = gcd(gcd(p0, s0), d0); return `${x} = ${pmr(p0 / g0, s0 / g0, u0, d0 / g0)}`; };
      const [s2, u2] = simpSqrt(B * B + 4 * A * C > 0 ? B * B + 4 * A * C : D + 4);
      const dl = [wrong(B, s, u, 2 * A), wrong(-B, s, u, A), wrong(-B, s2, u2, 2 * A), wrong(-B, s, u, 4 * A), wrong(B, s, u, A)].filter(s0 => s0 !== ans);
      const qq = L === 5 ? `이차방정식 ${polyX([A / 10, B / 10, C / 10])} = 0의 해는?` : `이차방정식 ${polyX([A, B, C])} = 0의 근을 근의 공식으로 구하면?`;
      const e1 = `${x} = ${fr(`${num(-B)} ± ${sq(`${paren(B)}<sup>2</sup> − 4 × ${A} × ${paren(C)}`)}`, 2 * A)} = ${fr(`${num(-B)} ± ${sq(D)}`, 2 * A)}`;
      return { q: qq, a: ans, d: dl, order: false, e: `${L === 5 ? `양변에 10을 곱하면 ${polyX([A, B, C])} = 0<br>` : ''}${e1}<br>${ans}` };
    } },
    // 한 근이 주어질 때
    { min: 2, max: 5, t: '한 근이 주어지면 그 값을 방정식의 <i>x</i>에 대입하면 등식이 성립', f: (R, L) => {
      let r1, r2; do { r1 = R.nz(-5, 5); r2 = R.nz(-6, 6); } while (r1 === r2);
      const A = -(r1 + r2), C = r1 * r2;
      const eq = `${x2} + ${a}${x} ${C > 0 ? '+' : '−'} ${Math.abs(C)} = 0`;
      const e0 = `${xe(r1)} 대입: ${paren(r1)}<sup>2</sup> + ${co(r1, a)} ${C > 0 ? '+' : '−'} ${Math.abs(C)} = 0 → ${a} = ${num(A)}`;
      if (L === 2) return { q: `이차방정식 ${eq}의 한 근이 ${num(r1)}일 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(r2), num(C), num(A + 1)], e: e0 };
      if (L === 3) return { q: `이차방정식 ${eq}의 한 근이 ${num(r1)}일 때, 다른 한 근은?`, a: num(r2), n: r2, d: [num(-r2), num(A), num(-r1), num(C)], e: `${e0}<br>(${polyX([1, -r1])})(${polyX([1, -r2])}) = 0 → 다른 한 근: ${num(r2)}` };
      if (L === 4) return { q: `이차방정식 ${eq}의 한 근이 ${num(r1)}이고 다른 한 근이 ${b}일 때, ${a} + ${b}의 값은? (단, ${a}는 상수)`, a: num(A + r2), n: A + r2, d: [num(A - r2), num(-A + r2), num(r2), num(A + r1)], e: `${e0}<br>(${polyX([1, -r1])})(${polyX([1, -r2])}) = 0 → ${b} = ${num(r2)}<br>${a} + ${b} = ${num(A + r2)}` };
      const S = R.int(3, 7) * R.sign();
      if (R.chance(.5)) { const v = S; return { q: `이차방정식 ${polyX([1, -S, 1])} = 0의 한 근이 ${a}일 때, ${a} + ${fr(1, a)}의 값은?`, a: num(v), n: v, d: [num(-v), num(v * v - 2), num(v + 1), num(2 * v)], e: `${sup(a, 2)} ${S > 0 ? '−' : '+'} ${Math.abs(S)}${a} + 1 = 0의 양변을 ${a}로 나누면<br>${a} ${S > 0 ? '−' : '+'} ${Math.abs(S)} + ${fr(1, a)} = 0 → ${a} + ${fr(1, a)} = ${num(v)}` }; }
      const P = R.nz(-6, 6), kk = R.nz(-5, 5); const v = -P + kk;
      return { q: `이차방정식 ${polyX([1, -S, P])} = 0의 한 근이 ${a}일 때, ${poly([[1, sup(a, 2)], [-S, a], [kk, '']])}의 값은?`, a: num(v), n: v, d: [num(P + kk), num(-v), num(kk), num(-P)], e: `${poly([[1, sup(a, 2)], [-S, a], [P, '']])} = 0 → ${poly([[1, sup(a, 2)], [-S, a]])} = ${num(-P)}<br>${num(-P)} + ${paren(kk)} = ${num(v)}` };
    } },
    // 근의 개수
    { min: 3, max: 5, t: '<i>ax</i><sup>2</sup> + <i>bx</i> + <i>c</i> = 0의 근의 개수: <i>b</i><sup>2</sup> − 4<i>ac</i> &gt; 0 → 2개, = 0 → 1개(중근), &lt; 0 → 0개', f: (R, L) => {
      if (L === 3) {
        const mk = want => { for (;;) { const A = R.int(1, 3), B = R.int(-6, 6), C = R.nz(-6, 6); const D = B * B - 4 * A * C; if (Math.sign(D) === want || (want === -2 && D <= 0)) return { s: `${polyX([A, B, C])} = 0`, D, A, B, C }; } };
        const two = R.chance(.5);
        const g = two ? mk(1) : mk(-1); const d = []; let gg = 0; while (d.length < 5 && gg++ < 60) { const w = two ? mk(-2) : (R.chance(.5) ? mk(1) : mk(0)); if (!d.includes(w.s) && w.s !== g.s) d.push(w.s); }
        return { q: `다음 이차방정식 중 ${two ? '서로 다른 두 근을 갖는' : '근이 없는'} 것은?`, a: g.s, d, order: false, e: `${g.s}: ${paren(g.B)}<sup>2</sup> − 4 × ${g.A} × ${paren(g.C)} = ${num(g.D)} ${two ? '&gt;' : '&lt;'} 0<br>→ ${g.s}` };
      }
      if (L === 4) { const h = R.nz(-5, 5); const v = h * h; const ans = `${k} &lt; ${v}`; return { q: `이차방정식 ${polyX([1, 2 * h, 0])} + ${k} = 0이 서로 다른 두 근을 갖도록 하는 상수 ${k}의 값의 범위는?`, a: ans, d: [`${k} &gt; ${v}`, `${k} ≤ ${v}`, `${k} &lt; ${4 * v}`, `${k} &lt; ${Math.abs(h)}`, `${k} &gt; ${4 * v}`], order: false, e: `${paren(2 * h)}<sup>2</sup> − 4 × 1 × ${k} &gt; 0<br>${4 * v} − 4${k} &gt; 0 → ${ans}` }; }
      const A = R.int(1, 3), B = R.nz(-7, 7); const lim = B * B / (4 * A); const v = Math.floor(lim) + 1;
      return { q: `이차방정식 ${polyX([A, B, 0])} + ${k} = 0이 근을 갖지 않도록 하는 정수 ${k}의 최솟값은?`, a: String(v), n: v, d: [v - 1, v + 1, B * B, Math.floor(lim) - 1].filter(w => w !== v).map(num), e: `${paren(B)}<sup>2</sup> − 4 × ${A} × ${k} &lt; 0 → ${k} &gt; ${frac(B * B, 4 * A)}<br>정수 ${k}의 최솟값: ${v}` };
    } },
    // 활용
    { min: 3, max: 5, t: '활용: 구하는 것을 <i>x</i>로 놓고 이차방정식을 세워 푼 뒤, 문제의 조건에 맞는 해만 고르기', f: (R, L) => {
      if (L === 3) {
        if (R.chance(.5)) { const n = R.int(5, 15); const P = n * (n + 1); return { q: `연속하는 두 자연수의 곱이 ${P}일 때, 두 수 중 작은 수는?`, a: String(n), n, d: [n + 1, n - 1, n + 2, P / 2 | 0].map(String), e: `${x}(${x} + 1) = ${P} → ${polyX([1, 1, -P])} = 0<br>(${polyX([1, -n])})(${polyX([1, n + 1])}) = 0<br>${x}는 자연수이므로 ${x} = ${n}` }; }
        const n = R.int(5, 12); const D = n * (n - 3) / 2; return { q: `대각선의 개수가 ${D}인 다각형은 몇각형인가? (단, <i>n</i>각형의 대각선의 개수는 ${fr('<i>n</i>(<i>n</i> − 3)', 2)})`, a: n + '각형', n, fmt: v => v + '각형', d: [n + 1, n - 1, n + 2, D].map(v => v + '각형'), e: `${fr('<i>n</i>(<i>n</i> − 3)', 2)} = ${D} → <i>n</i><sup>2</sup> − 3<i>n</i> − ${2 * D} = 0<br>(<i>n</i> − ${n})(<i>n</i> + ${n - 3}) = 0, <i>n</i> &gt; 0이므로 ${n}각형` };
      }
      if (L === 4) {
        const t1 = R.int(1, 3), t2 = t1 + R.int(1, 4); const v = 5 * (t1 + t2), H = 5 * t1 * t2;
        return { q: `지면에서 초속 ${v} m로 쏘아 올린 공의 ${t}초 후의 높이는 (${v}${t} − 5${sup(t, 2)}) m이다. 공의 높이가 처음으로 ${H} m가 되는 것은 몇 초 후인가?`, a: t1 + '초 후', n: t1, fmt: w => w + '초 후', d: [t2, t1 + t2, t1 * t2, t1 + 1].filter(w => w !== t1).map(w => w + '초 후'), e: `${v}${t} − 5${sup(t, 2)} = ${H} → ${sup(t, 2)} − ${t1 + t2}${t} + ${t1 * t2} = 0<br>(${t} − ${t1})(${t} − ${t2}) = 0 → ${t} = ${t1} 또는 ${t} = ${t2}<br>처음: ${t1}초 후` };
      }
      if (R.chance(.5)) { const w = R.int(4, 12), dd = R.int(2, 6); const S = w * (w + dd); return { q: `가로의 길이가 세로의 길이보다 ${dd} cm 더 긴 직사각형의 넓이가 ${S} cm<sup>2</sup>일 때, 세로의 길이는?`, a: w + ' cm', n: w, fmt: v => v + ' cm', d: [...new Set([w + dd, w - 1, w + 1, w + 2, w - 2, S / w / 2 | 0])].filter(v => v !== w && v > 0).map(v => v + ' cm'), e: `세로 ${x} cm: ${x}(${x} + ${dd}) = ${S}<br>(${polyX([1, -w])})(${polyX([1, w + dd])}) = 0<br>${x} &gt; 0이므로 ${w} cm` }; }
      const W = R.int(10, 20), Hh = R.int(8, W - 1), xx = R.int(1, 3); const S = (W - xx) * (Hh - xx);
      return { q: `가로 ${W} m, 세로 ${Hh} m인 직사각형 모양의 땅에 그림처럼 폭이 일정한 길을 가로, 세로로 하나씩 내었더니 남은 땅의 넓이가 ${S} m<sup>2</sup>가 되었다. 길의 폭은?<br>${CM.svg(170, 110, `<rect x="5" y="5" width="160" height="100" fill="#f1f5e6" stroke="#5E7D1B"/><rect x="5" y="45" width="160" height="14" fill="#ddd"/><rect x="70" y="5" width="14" height="100" fill="#ddd"/><text x="76" y="40" font-size="11">${x}</text>`)}`, a: xx + ' m', n: xx, fmt: v => v + ' m', d: [W + Hh - xx, xx + 1, xx + 2, W - Hh].filter(v => v !== xx && v > 0).map(v => v + ' m'), e: `(${W} − ${x})(${Hh} − ${x}) = ${S} → ${polyX([1, -(W + Hh), W * Hh - S])} = 0<br>(${polyX([1, -xx])})(${polyX([1, -(W + Hh - xx)])}) = 0<br>0 &lt; ${x} &lt; ${Hh}이므로 ${xx} m` };
    } },
    // 두 근이 주어질 때
    { min: 4, max: 5, t: '두 근이 α, β이고 <i>x</i><sup>2</sup>의 계수가 <i>a</i>인 이차방정식: <i>a</i>(<i>x</i> − α)(<i>x</i> − β) = 0', f: (R, L) => {
      if (L === 4) { let p, q; do { p = R.nz(-6, 6); q = R.nz(-6, 6); } while (p === q || p === -q); const A = [1, -(p + q), p * q]; const s = A0 => `${polyX(A0)} = 0`; return { q: `두 근이 ${num(p)}, ${num(q)}이고 ${x2}의 계수가 1인 이차방정식은?`, a: s(A), d: [[1, p + q, p * q], [1, -(p + q), -p * q], [1, p + q, -p * q], [1, -p * q, p + q], [1, -(p - q), p * q]].filter(w => !peq(w, A)).map(s), order: false, e: `(${polyX([1, -p])})(${polyX([1, -q])}) = 0<br>${s(A)}` }; }
      let r; do { r = R.nz(-5, 5); } while (Math.abs(r) === 1);
      const sg = R.sign(); const A2 = R.pick([2, 3]); // 근 sg/A2, r
      const P = [A2, -(sg + A2 * r), sg * r]; // A2(x − sg/A2)(x − r) = (A2x − sg)(x − r)
      const v = P[1] + P[2];
      return { q: `두 근이 ${frac(sg, A2)}, ${num(r)}이고 ${x2}의 계수가 ${A2}인 이차방정식을 ${A2}${x2} + ${b}${x} + ${c} = 0이라 할 때, ${b} + ${c}의 값은?`, a: num(v), n: v, d: [num(-v), num(P[1] - P[2]), num(-(P[1]) + P[2]), num(v + A2)], e: `${A2}(${x} ${sg > 0 ? '−' : '+'} ${frac(1, A2)})(${polyX([1, -r])}) = (${polyX([A2, -sg])})(${polyX([1, -r])})<br>= ${polyX(P)} → ${b} = ${num(P[1])}, ${c} = ${num(P[2])}<br>${b} + ${c} = ${num(v)}` };
    } },
  ];

  /* ===== 6. 이차함수와 그래프 ===== */
  const vf = (A, p, q) => { const pre = A === 1 ? '' : A === -1 ? '−' : num(A); const core = p === 0 ? `${pre}${x2}` : `${pre}(${polyX([1, -p])})<sup>2</sup>`; return `${y} = ${core}${q === 0 ? '' : (q > 0 ? ' + ' : ' − ') + Math.abs(q)}`; };
  const quadOf = (p, q) => (p > 0 && q > 0 ? 1 : p < 0 && q > 0 ? 2 : p < 0 && q < 0 ? 3 : p > 0 && q < 0 ? 4 : 0);
  const U6 = [
    // 이차함수 / 함숫값
    { min: 1, max: 3, t: '이차함수: <i>y</i> = <i>ax</i><sup>2</sup> + <i>bx</i> + <i>c</i> (<i>a</i> ≠ 0) 꼴 / 함숫값 <i>f</i>(<i>k</i>): <i>x</i> = <i>k</i>를 대입한 값', f: (R, L) => {
      if (R.chance(.5)) {
        const kk = R.int(2, 5), m = R.int(1, 6);
        const T = [[`${y} = ${kk}${x2}`, ''], [`${y} = ${x}(${x} − ${m})`, `${y} = ${polyX([1, -m, 0])}`], [`${y} = (${x} + 1)<sup>2</sup> − ${x2} + ${kk}${x2}`, `${y} = ${polyX([kk, 2, 1])}`], [`${y} = −${fr(x2, kk)} + ${m}`, '']];
        const F = [[`${y} = ${kk}${x} + ${m}`, '일차함수'], [`${y} = ${x2} − (${x} − ${m})<sup>2</sup>`, `${y} = ${polyX([2 * m, -m * m])} (일차함수)`], [`${y} = ${fr(kk, x2)}`, '분모에 문자가 있음'], [`${y} = ${sup(x, 3)} + ${x2}`, '삼차식'], [`${x2} + ${y} = ${x2} + ${kk}`, `${y} = ${kk} (상수)`], [`${y} = ${x}(${x2} + 1)`, '삼차식']];
        const ans = L === 1 ? T[0] : R.pick(T); const ds = R.sample(F, 4);
        return { q: `다음 중 ${y}가 ${x}에 대한 이차함수인 것은?`, a: ans[0], d: ds.map(f => f[0]), order: false, t: '이차함수: <i>y</i> = <i>ax</i><sup>2</sup> + <i>bx</i> + <i>c</i> (<i>a</i> ≠ 0) 꼴', e: `${ds[0][0]} → ${ds[0][1]}<br>이차함수: ${ans[0]}${ans[1] ? ` (${ans[1]})` : ''}` };
      }
      const fx = '<i>f</i>(<i>x</i>)';
      if (L === 1) { const cc = R.nz(-6, 6), kk = R.int(1, 4); const v = kk * kk + cc; return { q: `이차함수 ${fx} = ${polyX([1, 0, cc])}에서 <i>f</i>(${kk})의 값은?`, a: num(v), n: v, d: [num(2 * kk + cc), num(kk + cc), num(v + 1), num(-v)], e: `<i>f</i>(${kk}) = ${kk}<sup>2</sup> ${signed(cc).replace(/^([+−])/, '$1 ')}<br>= ${num(v)}` }; }
      const A = R.nz(-3, 3), B = R.nz(-5, 5), C = R.nz(-6, 6), kk = R.nz(-3, 3); const v = A * kk * kk + B * kk + C;
      if (L === 2) return { q: `이차함수 ${fx} = ${polyX([A, B, C])}에서 <i>f</i>(${num(kk)})의 값은?`, a: num(v), n: v, d: [num(A * kk * kk - B * kk + C), num(-A * kk * kk + B * kk + C), num(v + 1), num(-v)], e: `<i>f</i>(${num(kk)}) = ${num(A)} × ${paren(kk)}<sup>2</sup> + ${paren(B)} × ${paren(kk)} + ${paren(C)}<br>= ${num(v)}` };
      const v2 = A + B + C; const w = v + v2;
      return { q: `이차함수 ${fx} = ${polyX([A, B, C])}에서 <i>f</i>(1) + <i>f</i>(${num(kk)})의 값은?`, a: num(w), n: w, d: [num(w + 2 * B), num(v - v2), num(-w), num(w + 1)], e: `<i>f</i>(1) = ${num(v2)}, <i>f</i>(${num(kk)}) = ${num(v)}<br>${num(v2)} + ${paren(v)} = ${num(w)}` };
    } },
    // y = ax² 의 그래프
    { min: 1, max: 3, t: '<i>y</i> = <i>ax</i><sup>2</sup>: 꼭짓점 (0, 0), 축 <i>x</i> = 0 / <i>a</i> &gt; 0 아래로 볼록, <i>a</i> &lt; 0 위로 볼록 / |<i>a</i>|가 클수록 폭이 좁다', f: (R, L) => {
      if (L === 1 || R.chance(.5)) {
        const pool = [[1, 3], [1, 2], [1, 1], [3, 2], [2, 1], [3, 1], [4, 1], [5, 1]]; const ch = R.sample(pool, 5).map(([n, d]) => [n * R.sign(), d]);
        const disp = ([n, d]) => `${y} = ${d === 1 ? co(n, x2) : (n < 0 ? '−' : '') + frac(Math.abs(n), d) + x2}`;
        const narrow = R.chance(.5); const sorted = ch.slice().sort((p, q) => Math.abs(p[0] / p[1]) - Math.abs(q[0] / q[1]));
        const ans = narrow ? sorted[4] : sorted[0];
        return { q: `다음 이차함수의 그래프 중 폭이 가장 ${narrow ? '좁은' : '넓은'} 것은?`, a: disp(ans), d: ch.filter(c0 => c0 !== ans).map(disp), order: false, e: `|${x2}의 계수|: ${sorted.map(([n, d]) => frac(Math.abs(n), d)).join(' &lt; ')}<br>|${a}|가 ${narrow ? '가장 큰' : '가장 작은'} 것: ${disp(ans)}` };
      }
      const T = ['꼭짓점의 좌표는 (0, 0)이다.', '축의 방정식은 <i>x</i> = 0이다.', '<i>a</i> &gt; 0이면 아래로 볼록하다.', '<i>a</i>의 절댓값이 클수록 그래프의 폭이 좁아진다.', '<i>y</i> = −<i>ax</i><sup>2</sup>의 그래프와 <i>x</i>축에 대하여 대칭이다.', '점 (1, <i>a</i>)를 지난다.'];
      const F = [['<i>a</i> &lt; 0이면 아래로 볼록하다.', '<i>a</i> &lt; 0이면 위로 볼록하다.'], ['<i>a</i>의 절댓값이 클수록 그래프의 폭이 넓어진다.', '절댓값이 클수록 폭이 좁아진다.'], ['<i>y</i>축에 대하여 대칭이 아니다.', '<i>y</i>축(<i>x</i> = 0)에 대하여 대칭이다.'], ['꼭짓점의 좌표는 (<i>a</i>, 0)이다.', '꼭짓점은 원점 (0, 0)이다.'], ['<i>x</i>축과 서로 다른 두 점에서 만난다.', '<i>x</i>축과 원점에서만 만난다.'], ['점 (1, −<i>a</i>)를 지난다.', '<i>x</i> = 1이면 <i>y</i> = <i>a</i>이므로 (1, <i>a</i>)를 지난다.']];
      return tf(R, T, F, ' (단, 이차함수 <i>y</i> = <i>ax</i><sup>2</sup>, <i>a</i> ≠ 0)');
    } },
    // 꼭짓점과 축
    { t: '<i>y</i> = <i>a</i>(<i>x</i> − <i>p</i>)<sup>2</sup> + <i>q</i>: 꼭짓점 (<i>p</i>, <i>q</i>), 축 <i>x</i> = <i>p</i> / <i>y</i> = <i>ax</i><sup>2</sup> + <i>bx</i> + <i>c</i>는 완전제곱식 꼴로 고치기', f: (R, L) => {
      const A = R.nz(-3, 3), p = R.nz(-5, 5), q = R.nz(-6, 6);
      if (L === 1) { const ans = pt(p, q); return { q: `이차함수 ${vf(A, p, q)}의 그래프의 꼭짓점의 좌표는?`, a: ans, d: [pt(-p, q), pt(p, -q), pt(-p, -q), pt(q, p), pt(A, q)].filter(s0 => s0 !== ans), order: false, e: `${y} = ${a}(${x} − <i>p</i>)<sup>2</sup> + <i>q</i> 꼴 → 꼭짓점 (<i>p</i>, <i>q</i>)<br>${ans}` }; }
      if (L === 2) {
        if (R.chance(.5)) { const ans = pt(0, q); return { q: `이차함수 ${vf(A, 0, q)}의 그래프의 꼭짓점의 좌표는?`, a: ans, d: [pt(q, 0), pt(0, -q), pt(A, q), pt(-q, 0)].filter(s0 => s0 !== ans), order: false, e: `${y} = ${a}${x2} + <i>q</i> → 꼭짓점 (0, <i>q</i>)<br>${ans}` }; }
        const ans = xe(p); return { q: `이차함수 ${vf(A, p, 0)}의 그래프의 축의 방정식은?`, a: ans, d: [xe(-p), `${y} = ${num(p)}`, `${y} = ${num(-p)}`, xe(A)].filter(s0 => s0 !== ans), order: false, e: `${y} = ${a}(${x} − <i>p</i>)<sup>2</sup> → 축 ${x} = <i>p</i><br>${ans}` };
      }
      if (L === 3) { const ans = xe(p); return { q: `이차함수 ${vf(A, p, q)}의 그래프의 축의 방정식은?`, a: ans, d: [xe(-p), xe(q), `${y} = ${num(q)}`, `${y} = ${num(p)}`, xe(-q)].filter(s0 => s0 !== ans), order: false, e: `꼭짓점 ${pt(p, q)}<br>축: ${ans}` }; }
      const A2 = L === 4 ? 1 : R.pick([-1, 2, -2, 3]); const B = -2 * A2 * p, C = A2 * p * p + q; const ans = pt(p, q);
      return { q: `이차함수 ${y} = ${polyX([A2, B, C])}의 그래프의 꼭짓점의 좌표는?`, a: ans, d: [pt(-p, q), pt(p, -q), pt(-p, -q), pt(p, C), pt(B, C)].filter(s0 => s0 !== ans), order: false, e: `${y} = ${polyX([A2, B, C])}<br>= ${vf(A2, p, q).replace(`${y} = `, '')} → 꼭짓점 ${ans}` };
    } },
    // 평행이동
    { t: '<i>y</i> = <i>ax</i><sup>2</sup>을 <i>x</i>축 방향으로 <i>p</i>, <i>y</i>축 방향으로 <i>q</i>만큼 평행이동 → <i>y</i> = <i>a</i>(<i>x</i> − <i>p</i>)<sup>2</sup> + <i>q</i>', f: (R, L) => {
      const A = R.nz(-3, 3), p = R.nz(-5, 5), q = R.nz(-5, 5);
      const base = `${y} = ${co(A, x2)}`;
      if (L === 1) { const ans = vf(A, 0, q); return { q: `이차함수 ${eul(base)} ${y}축의 방향으로 ${num(q)}만큼 평행이동한 그래프의 식은?`, a: ans, d: [vf(A, 0, -q), vf(A, q, 0), vf(A, -q, 0), `${y} = ${co(A + q, x2)}`, vf(-A, 0, q)].filter(s0 => s0 !== ans), order: false, e: `${y}축 방향으로 ${num(q)}만큼 → 식의 끝에 ${signed(q)}<br>${ans}` }; }
      if (L === 2) { const ans = vf(A, p, q); return { q: `이차함수 ${eul(base)} ${x}축의 방향으로 ${num(p)}만큼, ${y}축의 방향으로 ${num(q)}만큼 평행이동한 그래프의 식은?`, a: ans, d: [vf(A, -p, q), vf(A, p, -q), vf(A, -p, -q), vf(A, q, p), vf(-A, p, q)].filter(s0 => s0 !== ans), order: false, e: `${x} 대신 ${x} − ${paren(p)}, 식의 끝에 ${signed(q)}<br>${ans}` }; }
      const p0 = R.nz(-4, 4), q0 = R.nz(-4, 4);
      if (L === 3) { const ans = pt(p0 + p, q0 + q); return { q: `이차함수 ${eul(vf(A, p0, q0))} ${x}축의 방향으로 ${num(p)}만큼, ${y}축의 방향으로 ${num(q)}만큼 평행이동한 그래프의 꼭짓점의 좌표는?`, a: ans, d: [pt(p0 - p, q0 + q), pt(p0 + p, q0 - q), pt(p0 - p, q0 - q), pt(p, q), pt(p0 + q, q0 + p)].filter(s0 => s0 !== ans), order: false, e: `처음 꼭짓점 ${pt(p0, q0)} → (${num(p0)} + ${paren(p)}, ${num(q0)} + ${paren(q)})<br>${ans}` }; }
      if (L === 4) { const s = p + R.nz(-2, 2); const tv = A * (s - p) ** 2 + q; return { q: `이차함수 ${y} = ${a}${x2}의 그래프를 ${x}축의 방향으로 ${num(p)}만큼, ${y}축의 방향으로 ${num(q)}만큼 평행이동한 그래프가 점 ${pt(s, tv)}${hb(tail(pt(s, tv))).b ? '을' : '를'} 지날 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(A + 1), num(tv), num(A * 2)], e: `${y} = ${a}(${polyX([1, -p])})<sup>2</sup> ${q > 0 ? '+' : '−'} ${Math.abs(q)}에 ${pt(s, tv)} 대입<br>${num(tv)} = ${a} × ${paren(s - p)}<sup>2</sup> ${q > 0 ? '+' : '−'} ${Math.abs(q)} → ${a} = ${num(A)}` }; }
      const A2 = R.pick([1, -1, 2]); const B = -2 * A2 * p0, C = A2 * p0 * p0 + q0; const ans = pt(p0 + p, q0 + q);
      return { q: `이차함수 ${y} = ${polyX([A2, B, C])}의 그래프를 ${x}축의 방향으로 ${num(p)}만큼, ${y}축의 방향으로 ${num(q)}만큼 평행이동한 그래프의 꼭짓점의 좌표는?`, a: ans, d: [pt(p0 - p, q0 + q), pt(p0 + p, q0 - q), pt(p0, q0), pt(p, q), pt(p0 - p, q0 - q)].filter(s0 => s0 !== ans), order: false, e: `${vf(A2, p0, q0)} → 꼭짓점 ${pt(p0, q0)}<br>(${num(p0)} + ${paren(p)}, ${num(q0)} + ${paren(q)}) = ${ans}` };
    } },
    // 식 구하기
    { min: 2, max: 5, t: '지나는 점의 좌표를 식에 대입 / 꼭짓점이 (<i>p</i>, <i>q</i>)이면 <i>y</i> = <i>a</i>(<i>x</i> − <i>p</i>)<sup>2</sup> + <i>q</i>로 놓기', f: (R, L) => {
      const A = R.nz(-3, 3);
      if (L === 2) { const s = R.nz(-3, 3); const tv = A * s * s; return { q: `이차함수 ${y} = ${a}${x2}의 그래프가 점 ${pt(s, tv)}${hb(tail(pt(s, tv))).b ? '을' : '를'} 지날 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(tv), num(A * 2), num(tv / s)].filter(s0 => s0 !== num(A)), e: `${num(tv)} = ${a} × ${paren(s)}<sup>2</sup> = ${s * s}${a}<br>${a} = ${num(A)}` }; }
      const p = R.nz(-4, 4), q = R.nz(-5, 5); let s; do { s = p + R.nz(-2, 2); } while (s === 0 && L === 4); const tv = A * (s - p) ** 2 + q;
      if (L === 3) return { q: `꼭짓점의 좌표가 ${pt(p, q)}이고 점 ${pt(s, tv)}${hb(tail(pt(s, tv))).b ? '을' : '를'} 지나는 포물선을 그래프로 하는 이차함수의 식을 ${y} = ${a}(${x} − <i>p</i>)<sup>2</sup> + <i>q</i>라 할 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(tv), num(A + 1), num(q)], e: `${y} = ${a}(${polyX([1, -p])})<sup>2</sup> ${q > 0 ? '+' : '−'} ${Math.abs(q)}에 ${pt(s, tv)} 대입<br>${num(tv)} = ${co((s - p) ** 2, a)} ${q > 0 ? '+' : '−'} ${Math.abs(q)} → ${a} = ${num(A)}` };
      if (L === 4) { const c0 = A * p * p + q; return { q: `꼭짓점의 좌표가 ${pt(p, q)}이고 점 ${pt(s, tv)}${hb(tail(pt(s, tv))).b ? '을' : '를'} 지나는 포물선이 ${y}축과 만나는 점의 ${y}좌표는?`, a: num(c0), n: c0, d: [num(q), num(-c0), num(A * p + q), num(c0 + A)], e: `${num(tv)} = ${a} × ${paren(s - p)}<sup>2</sup> ${q > 0 ? '+' : '−'} ${Math.abs(q)} → ${a} = ${num(A)}<br>${x} = 0 대입: ${num(A)} × ${paren(-p)}<sup>2</sup> ${q > 0 ? '+' : '−'} ${Math.abs(q)} = ${num(c0)}` }; }
      let d1, d2; do { d1 = R.int(1, 3); d2 = R.int(0, 2); } while (d1 === d2);
      const x1 = p + d1, x2v = p - d2; const y1 = A * d1 * d1 + q, y2v = A * d2 * d2 + q;
      return { q: `축의 방정식이 ${xe(p)}이고 두 점 ${pt(x1, y1)}, ${pt(x2v, y2v)}${hb(tail(pt(x2v, y2v))).b ? '을' : '를'} 지나는 포물선의 꼭짓점의 ${y}좌표는?`, a: num(q), n: q, d: [num(-q), num(A), num(y1 - y2v), num(q + A)], e: `${y} = ${a}(${polyX([1, -p])})<sup>2</sup> + <i>q</i>에 대입: ${num(y1)} = ${co(d1 * d1, a)} + <i>q</i>, ${num(y2v)} = ${d2 * d2 === 0 ? '' : co(d2 * d2, a) + ' + '}<i>q</i><br>연립하면 ${a} = ${num(A)}, <i>q</i> = ${num(q)}` };
    } },
    // 그래프 보고 식 / 부호
    { min: 2, max: 5, t: '그래프: 볼록한 방향 → <i>a</i>의 부호, 축의 위치 → <i>b</i>의 부호(<i>y</i>축 왼쪽이면 <i>a</i>와 같은 부호, 오른쪽이면 다른 부호), <i>y</i>절편 → <i>c</i>의 부호', f: (R, L) => {
      const A = R.pick([1, -1, 2, -2].slice(0, L <= 3 ? 4 : 2)), p = R.nz(-3, 3), q = R.int(-3, 3);
      if (L <= 3) {
        const s = p + R.pick([1, -1, 2, -2]); const tv = A * (s - p) ** 2 + q; if (Math.abs(tv) > 6 || Math.abs(s) > 5) return null;
        const g = plane({ xmin: -6, xmax: 6, ymin: -7, ymax: 7, unit: 14, fns: [z => A * (z - p) ** 2 + q], pts: [[p, q, pt(p, q)], [s, tv, pt(s, tv)]], ticks: 0, grid: true });
        const ans = vf(A, p, q);
        return { q: `다음 그림과 같이 꼭짓점의 좌표가 ${pt(p, q)}이고 점 ${pt(s, tv)}${hb(tail(pt(s, tv))).b ? '을' : '를'} 지나는 포물선을 그래프로 하는 이차함수의 식은?<br>${g}`, a: ans, d: [vf(A, -p, q), vf(-A, p, q), vf(A, p, -q), vf(2 * A, p, q), vf(A, -p, -q), vf(A, q, p)].filter(s0 => s0 !== ans), order: false, e: `${y} = ${a}(${polyX([1, -p])})<sup>2</sup>${q === 0 ? '' : (q > 0 ? ' + ' : ' − ') + Math.abs(q)}에 ${pt(s, tv)} 대입 → ${a} = ${num(A)}<br>${ans}` };
      }
      const B = -2 * A * p, C = A * p * p + q; if (C === 0 || Math.abs(C) > 5) return null;
      const g = plane({ xmin: -5, xmax: 5, ymin: -6, ymax: 6, unit: 15, fns: [z => A * (z - p) ** 2 + q], ticks: 0 });
      const sgn = v => (v > 0 ? '&gt;' : '&lt;'); const st = (u, v, w) => `${a} ${sgn(u)} 0, ${b} ${sgn(v)} 0, ${c} ${sgn(w)} 0`;
      const ans = st(A, B, C); const all = []; for (const u of [1, -1]) for (const v of [1, -1]) for (const w of [1, -1]) all.push(st(u, v, w));
      return { q: `이차함수 ${y} = ${a}${x2} + ${b}${x} + ${c}의 그래프가 다음 그림과 같을 때, 상수 ${a}, ${b}, ${c}의 부호는?<br>${g}`, a: ans, d: R.sample(all.filter(s0 => s0 !== ans), 6), order: false, e: `${A > 0 ? '아래로 볼록 → ' + a + ' &gt; 0' : '위로 볼록 → ' + a + ' &lt; 0'}, 축이 ${y}축의 ${p < 0 ? '왼쪽 → ' + a + ', ' + b + ' 같은 부호' : '오른쪽 → ' + a + ', ' + b + ' 다른 부호'}<br>${y}절편 ${C > 0 ? '&gt;' : '&lt;'} 0 → ${c} ${sgn(C)} 0<br>${ans}` };
    } },
    // 증가·감소 / 지나는 사분면
    { min: 3, max: 5, t: '<i>a</i> &gt; 0: 축의 왼쪽에서 감소, 오른쪽에서 증가 / <i>a</i> &lt; 0: 왼쪽에서 증가, 오른쪽에서 감소 / 사분면은 꼭짓점·볼록한 방향·<i>y</i>절편으로 판단', f: (R, L) => {
      const A = R.nz(-3, 3), p = R.nz(-4, 4), q = R.nz(-5, 5);
      if (L === 3) {
        const inc = R.chance(.5); const right = (A > 0) === inc; const ans = `${x} ${right ? '&gt;' : '&lt;'} ${num(p)}`;
        return { q: `이차함수 ${vf(A, p, q)}의 그래프에서 ${x}의 값이 증가할 때 ${y}의 값은 ${inc ? '증가' : '감소'}하는 ${x}의 값의 범위는?`, a: ans, d: [`${x} ${right ? '&lt;' : '&gt;'} ${num(p)}`, `${x} ${right ? '&gt;' : '&lt;'} ${num(-p)}`, `${x} ${right ? '&gt;' : '&lt;'} ${num(q)}`, `${x} ${right ? '&lt;' : '&gt;'} ${num(q)}`, `${x} ${right ? '&lt;' : '&gt;'} ${num(-p)}`].filter(s0 => s0 !== ans), order: false, e: `${A > 0 ? '아래로' : '위로'} 볼록, 축 ${xe(p)}<br>축의 ${right ? '오른쪽' : '왼쪽'}에서 ${inc ? '증가' : '감소'} → ${ans}` };
      }
      const C = A * p * p + q; if (C === 0) return null;
      const seen = new Set(); for (let i = -4000; i <= 4000; i++) { const z = i / 20; if (z === 0) continue; const w = A * (z - p) ** 2 + q; if (w !== 0) seen.add(quadOf(z, w)); }
      const miss = [1, 2, 3, 4].filter(k0 => !seen.has(k0)); if (miss.length !== 1) return null;
      const ans = `제${miss[0]}사분면`; const expr = L === 4 ? vf(A, p, q) : `${y} = ${polyX([A, -2 * A * p, C])}`;
      return { q: `이차함수 ${expr}의 그래프가 지나지 <u>않는</u> 사분면은?`, a: ans, d: [1, 2, 3, 4].filter(k0 => k0 !== miss[0]).map(k0 => `제${k0}사분면`).concat(['모든 사분면을 지난다']), order: false, e: `${L === 5 ? `${vf(A, p, q)}, ` : ''}꼭짓점 ${pt(p, q)}, ${A > 0 ? '아래로' : '위로'} 볼록, ${y}절편 ${num(C)}<br>지나지 않는 사분면: ${ans}` };
    } },
  ];

  CM.register('g09', { name: '중3', label: '예비중3 (중3-1 예습)', units: [
    { name: '제곱근과 실수', gens: wrap(U1) },
    { name: '근호를 포함한 식의 계산', gens: wrap(U2) },
    { name: '다항식의 곱셈', gens: wrap(U3) },
    { name: '인수분해', gens: wrap(U4) },
    { name: '이차방정식', gens: wrap(U5) },
    { name: '이차함수와 그래프', gens: wrap(U6) },
  ] });
})();
