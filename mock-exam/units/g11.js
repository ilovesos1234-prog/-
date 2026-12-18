/* 예비고2 → 대수 (2022 개정) 1학기 예습: 지수 ~ 삼각함수의 그래프 */
(function () {
  const { num, frac, fr, reduce, sup, gcd, lcm, polyX, poly } = CM;
  const x = '<i>x</i>', y = '<i>y</i>', a = '<i>a</i>', b = '<i>b</i>', k = '<i>k</i>', N_ = '<i>N</i>', M_ = '<i>M</i>', n_ = '<i>n</i>', m_ = '<i>m</i>', t_ = '<i>t</i>';
  const fx = '<i>f</i>(<i>x</i>)', th = 'θ', al = 'α', be = 'β';

  /* ---------- 공통 도구 ---------- */
  const toQ = v => { for (let d = 1; d <= 5000; d++) { const n = Math.round(v * d); if (Math.abs(n - v * d) < 1e-6) return [n, d]; } return [Math.round(v * 1000), 1000]; };
  const fq = v => { const [n, d] = toQ(v); return frac(n, d); };
  const pq = v => (v < 0 ? `(${fq(v)})` : fq(v));
  const eS = v => { const [n, d] = toQ(v); const r = reduce(n, d); return r[1] === 1 ? num(r[0]) : `${r[0] < 0 ? '−' : ''}${Math.abs(r[0])}/${r[1]}`; };
  const ok = v => isFinite(v) && !isNaN(v);
  /* 숫자 정답: ans(실수값), alts(오답 값들) */
  const res = (q, ans, alts, e, t) => {
    const it = { q, a: fq(ans), d: [...alts, ans + 1, ans - 1, ans + 2, ans - 2, 2 * ans, -ans].filter(v => ok(v) && Math.abs(v - ans) > 1e-9).map(fq), e, t };
    if (Number.isInteger(ans)) it.n = ans; return it;
  };
  const rt = (n, v) => (n === 2 ? CM.sqrt(v) : `<sup>${n}</sup>${CM.sqrt(v)}`);
  const lg = (B, v) => (B === 10 ? `log ${v}` : `log<sub>${B}</sub>${v}`);
  const ex = (B, e) => `${B}<sup>${e}</sup>`;
  const ix = s => s.replace(/x/g, x); // 지수 안의 x 기울임
  const xm = p => polyX([1, -p]); // x − p
  const piS = (n, d = 1) => { [n, d] = reduce(n, d); if (n === 0) return '0'; const s = n < 0 ? '−' : ''; const tt = (Math.abs(n) === 1 ? '' : Math.abs(n)) + 'π'; return d === 1 ? s + tt : s + fr(tt, d); };
  const piF = v => { const [n, d] = toQ(v / Math.PI); return piS(n, d); };
  const resPi = (q, ans, alts, e, t) => ({ q, a: piF(ans), d: alts.filter(v => ok(v) && Math.abs(v - ans) > 1e-9).map(piF), e, t });
  const TF = (R, head, T, F, neg) => {
    if (neg) { const f = R.pick(F); return { q: `${head} 옳지 <u>않은</u> 것은?`, a: f[0], d: R.sample(T, 4).map(s => s[0]), order: false, e: `${f[1]} → 옳지 않다` }; }
    const tt = R.pick(T); return { q: `${head} 옳은 것은?`, a: tt[0], d: R.sample(F, 4).map(s => s[0]), order: false, e: `${tt[1]} → 옳다` };
  };
  const range = (lo, hi) => { const r = []; for (let i = lo; i <= hi; i++) r.push(i); return r; };
  const bat = v => '013678'.includes(String(v).slice(-1));
  const eul = h => { const c = String(h).replace(/<[^>]+>/g, '').replace(/[)\s]+$/, '').slice(-1); return h + (/[0-9]/.test(c) ? (bat(c) ? '을' : '를') : '를'); };
  const eun = v => v + (bat(v) ? '은' : '는');
  const NM = { 2: '제곱근', 3: '세제곱근', 4: '네제곱근', 5: '다섯제곱근', 6: '여섯제곱근' };

  /* ===== 1. 지수 ===== */
  const TIP_ROOT = `<sup>${n_}</sup>√<span class="ov">${a}<sup>${n_}</sup></span> = ${a} (${a} &gt; 0), <sup>${n_}</sup>√${a} × <sup>${n_}</sup>√${b} = <sup>${n_}</sup>√<span class="ov">${a}${b}</span>`;
  const U1 = [
    // 거듭제곱근의 계산
    (R, L) => {
      if (L === 1) {
        const n = R.pick([2, 3]); const bb = R.int(2, n === 2 ? 12 : 5); const v = bb ** n;
        return res(`${rt(n, v)}의 값은?`, bb, [v / n, bb * n, bb * bb, v], `${rt(n, v)} = ${rt(n, sup(bb, n))} = ${bb}`, TIP_ROOT);
      }
      if (L === 2) {
        const p = R.int(2, 4), q = R.int(2, 3);
        return res(`${rt(3, num(-(p ** 3)))} + ${rt(4, q ** 4)}의 값은?`, q - p, [p + q, -p - q, p - q, q * q - p], `${rt(3, num(-(p ** 3)))} = −${p}, ${rt(4, q ** 4)} = ${q}<br>(−${p}) + ${q} = ${num(q - p)}`, `${n_}이 홀수이면 <sup>${n_}</sup>√<span class="ov">−${a}</span> = −<sup>${n_}</sup>√${a}, ${n_}이 짝수이면 <sup>${n_}</sup>√<span class="ov">${a}<sup>${n_}</sup></span> = ${a} (${a} &gt; 0)`);
      }
      if (L === 3) {
        const m = R.int(2, 6); const M = m ** 3; const cube = v => Number.isInteger(Math.round(Math.cbrt(v))) && Math.round(Math.cbrt(v)) ** 3 === v;
        const divs = range(2, M - 1).filter(d => M % d === 0 && !cube(d)); const p = R.pick(divs), q = M / p;
        return res(`${rt(3, p)} × ${rt(3, q)}의 값은?`, m, [m * m, p + q, 3 * m, M], `${rt(3, p)} × ${rt(3, q)} = ${rt(3, `${p}×${q}`)}<br>= ${rt(3, M)} = ${m}`, `<sup>${n_}</sup>√${a} × <sup>${n_}</sup>√${b} = <sup>${n_}</sup>√<span class="ov">${a}${b}</span>`);
      }
      if (L === 4) {
        const opts = []; [2, 3].forEach(bb => [2, 3].forEach(n => [2, 3].forEach(kk => [1, 2].forEach(t2 => { const E = n * kk * t2; if (bb ** E <= 6561) opts.push([bb, n, kk, t2]); }))));
        const [bb, n, kk, t2] = R.pick(opts); const E = n * kk * t2, V = bb ** E, ans = bb ** t2;
        return res(`${rt(n, rt(kk, V))}의 값은?`, ans, [bb ** (t2 + 1), V / n, E, bb * n, ans * kk].filter(Number.isInteger), `${rt(n, rt(kk, V))} = ${rt(n * kk, V)}<br>= ${rt(n * kk, sup(bb, E))} = ${ans}`, `<sup>${m_}</sup>√<span class="ov"><sup>${n_}</sup>√${a}</span> = <sup>${m_}${n_}</sup>√${a}`);
      }
      const c = R.pick([2, 3, 5]); let u = R.int(2, 4), v = R.int(2, 4); if (u === v) v = u === 4 ? 2 : u + 1;
      const cr = q => (q === 1 ? '' : q === -1 ? '−' : num(q)) + rt(3, c);
      const A = u ** 3 * c, B = v ** 3 * c;
      return { q: `${eul(`${rt(3, A)} + ${rt(3, num(-B))}`)} 간단히 하면?`, a: cr(u - v), d: [cr(u + v), cr(v - u), cr(-(u + v)), (u - v === 1 ? '' : u - v === -1 ? '−' : num(u - v)) + CM.sqrt(c), cr(u * v), num(u - v)], order: false,
        e: `${rt(3, A)} = ${rt(3, `${u ** 3}×${c}`)} = ${u}${rt(3, c)}, ${rt(3, num(-B))} = −${v}${rt(3, c)}<br>${u}${rt(3, c)} − ${v}${rt(3, c)} = ${cr(u - v)}`, t: `<sup>3</sup>√<span class="ov">${a}<sup>3</sup>${b}</span> = ${a}<sup>3</sup>√${b}, <sup>3</sup>√<span class="ov">−${a}</span> = −<sup>3</sup>√${a}` };
    },
    // 실수인 거듭제곱근
    (R, L) => {
      const TIP = `${n_}이 짝수: ${a} &gt; 0이면 실수인 ${n_}제곱근은 ±<sup>${n_}</sup>√${a} (2개), ${a} &lt; 0이면 없다 / ${n_}이 홀수: <sup>${n_}</sup>√${a} (1개)`;
      if (L <= 2) {
        const n = R.pick(L === 1 ? [2, 3, 4] : [3, 4, 5, 6]); const bb = R.int(2, n <= 3 ? 5 : 3);
        let A, ans, why;
        if (n % 2 === 0) {
          if (L === 2 && R.chance(.4)) { A = -(bb ** n); ans = '없다'; why = `${eun(n)} 짝수, ${num(A)} &lt; 0<br>실수인 ${NM[n]}은 없다`; }
          else { A = bb ** n; ans = `${bb}, −${bb}`; why = `${eun(n)} 짝수, ${A} &gt; 0 → ±${rt(n, A)}<br>= ${bb}, −${bb}`; }
        } else { A = R.chance(.5) ? bb ** n : -(bb ** n); ans = num(Math.sign(A) * bb); why = `${eun(n)} 홀수 → 실수인 것은 하나<br>${rt(n, num(A))} = ${ans}`; }
        return { q: `${num(A)}의 ${NM[n]} 중 실수인 것은?`, a: ans, d: [`${bb}`, `−${bb}`, `${bb}, −${bb}`, '없다', `${bb * bb}, −${bb * bb}`, `${bb * n}`], order: false, e: why, t: TIP };
      }
      const cnt = L === 3 ? 3 : 4; const LT = ['<i>a</i>', '<i>b</i>', '<i>c</i>', '<i>d</i>'];
      const f = (n, A) => (A === 0 ? 1 : n % 2 ? 1 : A > 0 ? 2 : 0);
      const its = []; while (its.length < cnt) { const n = R.int(2, 6); const A = L === 5 && R.chance(.2) ? 0 : (its.length % 2 ? -1 : 1) * R.int(2, 30); if (its.some(t => t[0] === n || t[1] === A)) continue; its.push([n, A, f(n, A)]); }
      const S = its.reduce((s, t) => s + t[2], 0);
      return res(`${its.map((t, i) => `${num(t[1])}의 ${NM[t[0]]} 중 실수인 것의 개수를 ${LT[i]}`).join(', ')}라 할 때, ${LT.slice(0, cnt).join(' + ')}의 값은?`, S, [S + 1, S - 1, S + 2, S - 2, S + 3].filter(v => v >= 0),
        `${its.map((t, i) => `${LT[i]} = ${t[2]}`).join(', ')}<br>${LT.slice(0, cnt).join(' + ')} = ${S}`, TIP);
    },
    // 지수의 확장 (수 계산)
    (R, L) => {
      if (L === 1) {
        let c, m; do { c = R.int(2, 5); m = R.int(1, 3); } while (c ** m > 125);
        const ans = 1 / c ** m;
        return res(`${ex(c, '−' + m)}의 값은?`, ans, [-(c ** m), -ans, c ** m, 1 / (c * m), m / c, -c * m], `${ex(c, '−' + m)} = ${fr(1, m === 1 ? c : sup(c, m))} = ${fq(ans)}`, `${ex(a, '−' + n_)} = ${fr(1, sup(a, n_))}, ${ex(a, 0)} = 1 (${a} ≠ 0)`);
      }
      if (L === 2) {
        const c = R.pick([2, 3]), kk = R.pick([2, 3]); let m; do { m = R.int(1, 5) * (R.chance(.3) ? -1 : 1); } while (gcd(m, kk) !== 1 || c ** Math.abs(m) > 243);
        const V = c ** kk, ans = c ** m;
        return res(`${ex(V, eS(m / kk))}의 값은?`, ans, [c ** (m + 1), c ** (m - 1), V * m / kk, -ans, kk * m, 1 / ans], `${ex(V, eS(m / kk))} = (${sup(c, kk)})<sup>${eS(m / kk)}</sup><br>= ${ex(c, num(m))} = ${fq(ans)}`, `(${sup(a, m_)})<sup>${n_}</sup> = ${sup(a, m_ + n_)}, ${ex(a, `${m_}/${n_}`)} = <sup>${n_}</sup>√<span class="ov">${sup(a, m_)}</span>`);
      }
      if (L === 3) {
        const c = R.pick([2, 3]); let k1, p1, k2, p2, E;
        do { k1 = R.pick([2, 3]); k2 = R.pick([2, 3]); p1 = R.int(1, 4); p2 = -R.int(1, 3); E = p1 + p2; } while (gcd(p1, k1) !== 1 || gcd(p2, k2) !== 1 || c ** Math.abs(E) > 81 || E === 0);
        const ans = c ** E;
        return res(`${ex(c ** k1, eS(p1 / k1))} × ${ex(c ** k2, eS(p2 / k2))}의 값은?`, ans, [c ** (E + 1), c ** (E - 1), c ** (p1 - p2), c ** (p1 * p2), -ans], `= ${ex(c, p1)} × ${ex(c, num(p2))}<br>= ${ex(c, num(E))} = ${fq(ans)}`, `${sup(a, m_)} × ${sup(a, n_)} = ${sup(a, `${m_}+${n_}`)}, (${sup(a, m_)})<sup>${n_}</sup> = ${sup(a, m_ + n_)}`);
      }
      if (L === 4) {
        for (let tries = 0; tries < 300; tries++) {
          const n1 = R.pick([2, 3, 4, 6]), n2 = R.pick([2, 3, 4, 6]), n3 = R.pick([2, 3, 4, 6]);
          const p1 = R.int(1, 5), p2 = R.int(1, 5), E = R.int(1, 4);
          const p3 = n3 * (p1 / n1 + p2 / n2 - E);
          if (!(Math.abs(p3 - Math.round(p3)) < 1e-9) || p3 < 1 || p3 > 8 || p1 % n1 === 0 || p2 % n2 === 0) continue;
          const ans = 2 ** E;
          return res(`${rt(n1, 2 ** p1)} × ${rt(n2, 2 ** p2)} ÷ ${rt(n3, 2 ** p3)}의 값은?`, ans, [2 ** (E + 1), 2 ** (E - 1), 2 ** (E + 2), E, 2 * E + 1],
            `= ${ex(2, eS(p1 / n1))} × ${ex(2, eS(p2 / n2))} ÷ ${ex(2, eS(p3 / n3))}<br>= ${ex(2, E)} = ${ans}`, `<sup>${n_}</sup>√<span class="ov">${sup(a, m_)}</span> = ${ex(a, `${m_}/${n_}`)}, ${sup(a, m_)} ÷ ${sup(a, n_)} = ${sup(a, `${m_}−${n_}`)}`);
        }
        throw new Error('retry');
      }
      let k1, p1; do { k1 = R.pick([2, 3]); p1 = R.int(1, 4); } while (gcd(k1, p1) !== 1);
      const k2 = R.pick([2, 4]); let p2; do { p2 = R.int(1, 5); } while (p2 % 2 === 0);
      const mul = R.chance(.6); const E = mul ? p1 + p2 : p1 - p2; const ans = 2 ** E;
      return res(`(${fr(1, 2 ** k1)})<sup>−${eS(p1 / k1)}</sup> ${mul ? '×' : '÷'} ${ex(2 ** k2, String(p2 / k2))}의 값은?`, ans, [2 ** (mul ? p1 - p2 : p1 + p2), 2 ** (-p1 + (mul ? p2 : -p2)), 2 ** (E + 1), 2 ** (E - 1), ans * 2 ** k1],
        `(${fr(1, 2 ** k1)})<sup>−${eS(p1 / k1)}</sup> = (${ex(2, '−' + k1)})<sup>−${eS(p1 / k1)}</sup> = ${ex(2, p1)}, ${ex(2 ** k2, String(p2 / k2))} = ${ex(2, p2)}<br>${ex(2, p1)} ${mul ? '×' : '÷'} ${ex(2, p2)} = ${ex(2, num(E))} = ${fq(ans)}`,
        `${sup(a, m_)} × ${sup(a, n_)} = ${sup(a, `${m_}+${n_}`)}, (${fr(1, a)})<sup>${n_}</sup> = ${sup(a, '−' + n_)}, 소수 지수는 분수로 (0.75 = 3/4)`);
    },
    // a^k 꼴로 나타내기
    { min: 2, max: 5, f: (R, L) => {
      const TIP = `${sup(a, m_)}${sup(a, n_)} = ${sup(a, `${m_}+${n_}`)}, (${sup(a, m_)})<sup>${n_}</sup> = ${sup(a, m_ + n_)}, <sup>${n_}</sup>√<span class="ov">${sup(a, m_)}</span> = ${ex(a, `${m_}/${n_}`)}`;
      const ap = p => (p === 1 ? a : sup(a, p));
      const pe = v => (v < 0 ? `(${eS(v)})` : eS(v));
      const Q = (expr, kv, alts, e) => res(`${a} &gt; 0일 때, ${expr} = ${sup(a, k)}이다. 유리수 ${k}의 값은?`, kv, alts, e, TIP);
      if (L === 2) {
        const q = R.pick([2, 3, 4]); let p1, p2; do { p1 = R.nz(-3, 5); p2 = R.nz(-3, 5); } while (p1 + p2 === 0 || gcd(p1, q) !== 1 || gcd(p2, q) !== 1);
        const e1 = p1 / q, e2 = p2 / q, kv = e1 + e2;
        return Q(`${ex(a, eS(e1))} × ${ex(a, eS(e2))}`, kv, [e1 * e2, e1 - e2, (p1 + p2) / (2 * q), kv + 1, -kv], `${ex(a, eS(e1))} × ${ex(a, eS(e2))} = ${ex(a, `${eS(e1)} + ${pe(e2)}`)}<br>= ${ex(a, eS(kv))} → ${k} = ${fq(kv)}`);
      }
      if (L === 3) {
        let e1, e2, e3, kv; do { const q1 = R.pick([2, 3]); let p1; do { p1 = R.nz(-2, 4); } while (gcd(p1, q1) !== 1); e1 = p1 / q1; e2 = R.pick([2, 3, 4, 2 / 3, 3 / 2, 4 / 3]); e3 = R.pick([1 / 2, 1 / 3, 2 / 3, 1, 3 / 2]); kv = e1 * e2 - e3; } while (Math.abs(kv) < 1e-9);
        return Q(`(${ex(a, eS(e1))})<sup>${eS(e2)}</sup> ÷ ${ex(a, eS(e3))}`, kv, [e1 + e2 - e3, e1 * e2 + e3, e1 * e2, e1 / e2 - e3, kv + 1], `(${ex(a, eS(e1))})<sup>${eS(e2)}</sup> = ${ex(a, eS(e1 * e2))}<br>${ex(a, eS(e1 * e2))} ÷ ${ex(a, eS(e3))} = ${ex(a, eS(kv))} → ${k} = ${fq(kv)}`);
      }
      if (L === 4) {
        const n = R.pick([3, 4, 5]); let m; do { m = R.int(1, n - 1); } while (gcd(m, n) !== 1);
        const kk = R.pick([2, 3]); const div = R.chance(.35); const kv = m / n + (div ? -1 : 1) / kk;
        if (Math.abs(kv) < 1e-9) throw new Error('retry');
        return Q(`${rt(n, ap(m))} ${div ? '÷' : '×'} ${rt(kk, a)}`, kv, [m / n * (1 / kk), (m + 1) / (n + kk), n / m + (div ? -1 : 1) * kk, m / n - (div ? -1 : 1) / kk, kv + 1], `${rt(n, ap(m))} = ${ex(a, eS(m / n))}, ${rt(kk, a)} = ${ex(a, eS(1 / kk))}<br>${ex(a, `${eS(m / n)} ${div ? '−' : '+'} ${eS(1 / kk)}`)} = ${ex(a, eS(kv))} → ${k} = ${fq(kv)}`);
      }
      const n = R.pick([2, 3]), m = R.pick([2, 3, 4]), p = R.int(1, 3); let q; do { q = R.int(1, 3); } while (q % m === 0); const kv = (p + q / m) / n;
      return Q(rt(n, ap(p) + rt(m, ap(q))), kv, [(p + q) / (m * n), (p + q * m) / n, p / n + q / m, (p * m + q) / (m + n), kv + 1], `${rt(m, ap(q))} = ${ex(a, eS(q / m))} → ${ap(p)}${rt(m, ap(q))} = ${ex(a, eS(p + q / m))}<br>${rt(n, `${ex(a, eS(p + q / m))}`)} = ${ex(a, eS(kv))} → ${k} = ${fq(kv)}`);
    } },
    // a^(1/2) + a^(−1/2) 활용
    { min: 3, max: 5, f: (R, L) => {
      const A = `${ex(a, '1/2')} + ${ex(a, '−1/2')}`;
      if (L === 3) {
        if (R.chance(.5)) { const s = R.int(3, 7); const v = s * s - 2;
          return res(`${A} = ${s}일 때, ${a} + ${ex(a, '−1')}의 값은?`, v, [s * s + 2, s * s, s * s - 1, 2 * s], `(${A})<sup>2</sup> = ${a} + 2 + ${ex(a, '−1')}<br>${a} + ${ex(a, '−1')} = ${s}<sup>2</sup> − 2 = ${v}`, `(${A})<sup>2</sup> = ${a} + ${ex(a, '−1')} + 2`); }
        const c = R.pick([2, 3]); let m; do { m = R.int(2, 6); } while (m === c); const v = (m * m + 1) / m;
        return res(`${ex(c * c, x)} = ${m * m}일 때, ${ex(c, x)} + ${ex(c, '−' + x)}의 값은?`, v, [(m * m - 1) / m, m + 1, (m * m + 1) / (m * m), m, 2 * m], `${ex(c * c, x)} = (${ex(c, x)})<sup>2</sup> = ${m * m} → ${ex(c, x)} = ${m}<br>${ex(c, x)} + ${ex(c, '−' + x)} = ${m} + ${fr(1, m)} = ${fq(v)}`, `${ex(a, '2' + x)} = (${ex(a, x)})<sup>2</sup>, ${ex(a, '−' + x)} = ${fr(1, ex(a, x))}`);
      }
      if (L === 4) {
        const t0 = R.int(3, 6), s = t0 * t0 - 2;
        return res(`${a} &gt; 0이고 ${a} + ${ex(a, '−1')} = ${s}일 때, ${A}의 값은?`, t0, [s + 2, t0 + 1, t0 - 1, s / 2, t0 * t0], `(${A})<sup>2</sup> = ${a} + ${ex(a, '−1')} + 2 = ${s + 2}<br>${A} &gt; 0 이므로 ${A} = ${t0}`, `(${A})<sup>2</sup> = ${a} + ${ex(a, '−1')} + 2`);
      }
      const t0 = R.int(2, 5); const v = t0 ** 3 - 3 * t0;
      return res(`${A} = ${t0}일 때, ${ex(a, '3/2')} + ${ex(a, '−3/2')}의 값은?`, v, [t0 ** 3, t0 ** 3 + 3 * t0, t0 ** 3 - t0, 3 * t0, t0 * t0 - 2], `${ex(a, '3/2')} + ${ex(a, '−3/2')} = (${A})<sup>3</sup> − 3(${A})<br>= ${t0}<sup>3</sup> − 3×${t0} = ${v}`, `<i>p</i><sup>3</sup> + <i>q</i><sup>3</sup> = (<i>p</i> + <i>q</i>)<sup>3</sup> − 3<i>pq</i>(<i>p</i> + <i>q</i>), ${ex(a, '1/2')}×${ex(a, '−1/2')} = 1`);
    } },
    // a^x = m 일 때 식의 값
    (R, L) => {
      const c = R.pick([2, 3]); const cx_ = s => ex(c, ix(s));
      if (L <= 3) {
        let m; do { m = R.int(2, L === 1 ? 9 : 6); } while (m === c);
        if (L === 1) return res(`${cx_('x')} = ${m}일 때, ${ex(c * c, x)}의 값은?`, m * m, [2 * m, c * m, m + c, m ** 3, m * m + 1], `${ex(c * c, x)} = (${cx_('x')})<sup>2</sup><br>= ${m}<sup>2</sup> = ${m * m}`, `${ex(a, `${m_}${x}`)} = (${ex(a, x)})<sup>${m_}</sup>`);
        if (L === 2) { if (R.chance(.5)) { const v = c * c * m; return res(`${cx_('x')} = ${m}일 때, ${cx_('x+2')}의 값은?`, v, [m + 2, 2 * m, c * m, m * m * c, m + c * c], `${cx_('x+2')} = ${cx_('x')} × ${c}<sup>2</sup><br>= ${m} × ${c * c} = ${v}`, `${ex(a, `${x}+${n_}`)} = ${ex(a, x)} × ${sup(a, n_)}`); }
          const v = m / c; return res(`${cx_('x')} = ${m}일 때, ${cx_('x−1')}의 값은?`, v, [m - 1, m * c, c / m, m / (c * c), m - c], `${cx_('x−1')} = ${cx_('x')} ÷ ${c}<br>= ${m} ÷ ${c} = ${fq(v)}`, `${ex(a, `${x}−${n_}`)} = ${ex(a, x)} ÷ ${sup(a, n_)}`); }
        const v = m ** 3 + 1 / m;
        return res(`${cx_('x')} = ${m}일 때, ${ex(c ** 3, x)} + ${cx_('−x')}의 값은?`, v, [m ** 3 - 1 / m, 3 * m + 1 / m, m ** 3 + m, m * m + 1 / m, m ** 3], `${ex(c ** 3, x)} = (${cx_('x')})<sup>3</sup> = ${m ** 3}, ${cx_('−x')} = ${fr(1, m)}<br>${m ** 3} + ${fr(1, m)} = ${fq(v)}`, `${ex(a, `${m_}${x}`)} = (${ex(a, x)})<sup>${m_}</sup>, ${ex(a, '−' + x)} = ${fr(1, ex(a, x))}`);
      }
      const m = R.pick([2, 3, 5, 6, 7]);
      if (L === 4) { const v = m + 2 + 1 / m;
        return res(`${cx_('2x')} = ${m}일 때, (${cx_('x')} + ${cx_('−x')})<sup>2</sup>의 값은?`, v, [m + 1 / m, m - 2 + 1 / m, m + 2, (m + 1) * (m + 1), m * m + 2], `(${cx_('x')} + ${cx_('−x')})<sup>2</sup> = ${cx_('2x')} + 2 + ${cx_('−2x')}<br>= ${m} + 2 + ${fr(1, m)} = ${fq(v)}`, `(<i>p</i> + <i>q</i>)<sup>2</sup> = <i>p</i><sup>2</sup> + 2<i>pq</i> + <i>q</i><sup>2</sup>, ${ex(a, x)}×${ex(a, '−' + x)} = 1`); }
      const v = m - 1 + 1 / m;
      return res(`${cx_('2x')} = ${m}일 때, ${fr(`${cx_('3x')} + ${cx_('−3x')}`, `${cx_('x')} + ${cx_('−x')}`)}의 값은?`, v, [m + 1 + 1 / m, m + 1 / m, m - 1, m + 1, m * m - 1], `분자 = (${cx_('x')} + ${cx_('−x')})(${cx_('2x')} − 1 + ${cx_('−2x')})<br>(주어진 식) = ${cx_('2x')} − 1 + ${cx_('−2x')} = ${m} − 1 + ${fr(1, m)} = ${fq(v)}`, `<i>p</i><sup>3</sup> + <i>q</i><sup>3</sup> = (<i>p</i> + <i>q</i>)(<i>p</i><sup>2</sup> − <i>pq</i> + <i>q</i><sup>2</sup>)`);
    },
    // 거듭제곱근의 대소 비교
    { min: 4, max: 5, f: (R, L) => {
      const pool = []; [[2, [2, 3, 5]], [3, [2, 3, 4, 5, 6, 7, 9, 10]], [4, [3, 5, 6, 7, 10, 12, 20]], [6, [5, 10, 20, 30, 40, 50]]].forEach(([n, vs]) => vs.forEach(v => pool.push([n, v, v ** (12 / n)])));
      let pick; do { pick = R.sample(pool, 5); } while (new Set(pick.map(p => p[2])).size < 5);
      const sorted = pick.slice().sort((p, q) => q[2] - p[2]);
      const mode = L === 4 ? R.pick([0, 4]) : R.pick([1, 3, 4]); const word = ['가장 큰', '두 번째로 큰', '', '두 번째로 작은', '가장 작은'][mode];
      const A = sorted[mode];
      return { q: `다음 중 ${word} 수는?`, a: rt(A[0], A[1]), d: pick.filter(p => p !== A).map(p => rt(p[0], p[1])), order: false,
        e: `모두 12제곱: ${pick.map(p => `${rt(p[0], p[1])} → ${p[2]}`).join(', ')}<br>${word} 수: ${rt(A[0], A[1])}`, t: `<sup>${m_}</sup>√${a}, <sup>${n_}</sup>√${b} 비교: <i>m</i>, <i>n</i>의 최소공배수만큼 거듭제곱하여 근호를 없앤 뒤 비교` };
    } },
  ];

  /* ===== 2. 로그 ===== */
  const TIP_DEF = `${lg(a, N_)} = ${x} ⇔ ${sup(a, x)} = ${N_} (${a} &gt; 0, ${a} ≠ 1, ${N_} &gt; 0)`;
  const TIP_PROP = `${lg(a, M_)} + ${lg(a, N_)} = ${lg(a, M_ + N_)}, ${lg(a, M_)} − ${lg(a, N_)} = ${lg(a, fr(M_, N_))}, ${lg(a, sup(M_, k))} = ${k}${lg(a, M_)}`;
  const TIP_BASE = `${lg(a, b)} = ${fr(lg('<i>c</i>', b), lg('<i>c</i>', a))}, ${lg(a, b)} × ${lg(b, '<i>c</i>')} = ${lg(a, '<i>c</i>')}, ${lg(sup(a, m_), sup(b, n_))} = ${fr(n_, m_)}${lg(a, b)}`;
  const U2 = [
    // 로그의 정의
    (R, L) => {
      if (L === 1) { let c, m; do { c = R.int(2, 5); m = R.int(1, 4); } while (c ** m > 625);
        return res(`${lg(c, c ** m)}의 값은?`, m, [c ** m / c, c * m, m + 1, c, m + 2].filter(Number.isInteger), `${sup(c, m)} = ${c ** m} 이므로<br>${lg(c, c ** m)} = ${m}`, TIP_DEF); }
      if (L === 2) { let c, m; do { c = R.int(2, 5); m = R.int(1, 3); } while (c ** m > 125);
        if (R.chance(.5)) return res(`${lg(c, fr(1, c ** m))}의 값은?`, -m, [m, 1 / m, -1 / m, c ** m, -c * m], `${fr(1, c ** m)} = ${ex(c, '−' + m)} 이므로<br>${lg(c, fr(1, c ** m))} = −${m}`, TIP_DEF);
        const m2 = R.int(2, 4), c2 = R.int(2, m2 === 4 ? 3 : 5); const v = c2 ** m2;
        return res(`${lg(c2, x)} = ${m2}일 때, ${x}의 값은?`, v, [c2 * m2, m2 ** c2, c2 + m2, c2 ** (m2 - 1), v * c2], `${lg(c2, x)} = ${m2} ⇔ ${x} = ${sup(c2, m2)}<br>${x} = ${v}`, TIP_DEF); }
      if (L === 3) {
        const c = R.pick([2, 3]), p = R.pick([2, 3]); let q; do { q = R.int(1, 5); } while (gcd(p, q) !== 1 || c ** q > 243 || c ** p > 27);
        return res(`${lg(c ** p, c ** q)}의 값은?`, q / p, [p / q, q - p, q * p, q / (p + 1), -q / p], `${lg(c ** p, c ** q)} = ${lg(sup(c, p), sup(c, q))}<br>= ${fr(q, p)}${lg(c, c)} = ${fq(q / p)}`, `${lg(sup(a, m_), sup(a, n_))} = ${fr(n_, m_)} (${lg(a, a)} = 1)`);
      }
      if (L === 4) {
        const c = R.pick([2, 3, 5]), q = R.int(1, 3); const v = 2 * q + 1;
        return res(`${lg(CM.sqrt(c), `${c ** q}${CM.sqrt(c)}`)}의 값은?`, v, [2 * q, q + 1 / 2, q + 1, 4 * q + 2, v / 2], `${CM.sqrt(c)} = ${ex(c, '1/2')}, ${c ** q}${CM.sqrt(c)} = ${ex(c, eS(q + .5))}<br>${eS(q + .5)} ÷ ${fr(1, 2)} = ${v}`, `${lg(sup(a, m_), sup(a, n_))} = ${fr(n_, m_)}, ${CM.sqrt(a)} = ${ex(a, '1/2')}`);
      }
      const c = R.pick([2, 3]), p = R.pick([2, 3]); let n, q; do { n = R.int(2, 5); q = R.int(1, 5); } while (gcd(n, q) !== 1 || c ** q > 243);
      const v = q / (n * p);
      return res(`${lg(c ** p, rt(n, c ** q))}의 값은?`, v, [n * q / p, q / (n + p), p / (n * q), q / n, q / p], `${rt(n, c ** q)} = ${ex(c, eS(q / n))}<br>${lg(sup(c, p), ex(c, eS(q / n)))} = ${eS(q / n)} ÷ ${p} = ${fq(v)}`, `${lg(sup(a, m_), sup(a, n_))} = ${fr(n_, m_)}, <sup>${n_}</sup>√<span class="ov">${sup(a, m_)}</span> = ${ex(a, `${m_}/${n_}`)}`);
    },
    // 로그의 성질
    { min: 1, max: 3, f: (R, L) => {
      const isPow = (v, c) => { let t = v; while (t % c === 0) t /= c; return t === 1; };
      if (L === 1) {
        const opts = [[6, 1], [6, 2], [10, 1], [10, 2], [10, 3], [12, 1], [12, 2], [15, 1], [15, 2]]; const [c, kk] = R.pick(opts); const Nn = c ** kk;
        const divs = range(2, Nn - 1).filter(d => Nn % d === 0 && !isPow(d, c)); const p = R.pick(divs), q = Nn / p;
        return res(`${lg(c, p)} + ${lg(c, q)}의 값은?`, kk, [kk + 1, p + q, 2 * kk, Nn, kk + 2], `${lg(c, p)} + ${lg(c, q)} = ${lg(c, `(${p}×${q})`)}<br>= ${lg(c, Nn)} = ${kk}`, TIP_PROP);
      }
      if (L === 2) {
        let c, kk, q, p; do { c = R.pick([2, 3, 5, 10]); kk = R.int(1, 2); q = R.int(2, 9); p = q * c ** kk; } while (p > 500 || isPow(q, c));
        return res(`${lg(c, p)} − ${lg(c, q)}의 값은?`, kk, [kk + 1, p - q, p / q, kk + 2, 2 * kk], `${lg(c, p)} − ${lg(c, q)} = ${lg(c, fr(p, q))}<br>= ${lg(c, c ** kk)} = ${kk}`, TIP_PROP);
      }
      let c, kk, pp; do { c = R.pick([2, 3, 10]); kk = R.int(1, c === 10 ? 2 : 3); pp = R.pick([2, 3, 5, 6, 7]); } while (isPow(pp, c) || pp === c);
      const [r, s] = reduce(c ** kk, pp * pp);
      const terms = [`2${lg(c, pp)}`]; if (r > 1) terms.push(`+ ${lg(c, r)}`); if (s > 1) terms.push(`− ${lg(c, s)}`);
      return res(`${terms.join(' ')}의 값은?`, kk, [kk + 1, kk + 2, 2 * kk, kk - 1, pp], `= ${lg(c, `(${pp}<sup>2</sup>${r > 1 ? '×' + r : ''}${s > 1 ? '÷' + s : ''})`)}<br>= ${lg(c, c ** kk)} = ${kk}`, TIP_PROP);
    } },
    // 밑의 변환
    { min: 2, max: 5, f: (R, L) => {
      if (L === 2) {
        let c, d, m; do { c = R.pick([2, 3, 5]); d = R.pick([3, 5, 7, 11]); m = R.int(2, 4); } while (c === d || c ** m > 625);
        return res(`${lg(c, d)} × ${lg(d, c ** m)}의 값은?`, m, [m + 1, c * m, d * m, c ** m, 1 / m].filter(v => v < 1000), `= ${fr(`log ${d}`, `log ${c}`)} × ${fr(`${m}log ${c}`, `log ${d}`)}<br>= ${m}`, TIP_BASE);
      }
      if (L === 3) {
        let c, p, d, q; do { c = R.pick([2, 3]); p = R.pick([2, 3]); d = R.pick([3, 5, 7]); q = R.int(1, 3); } while (c === d || d ** q > 343 || c ** p > 27 || q === p);
        return res(`${lg(c ** p, d ** q)} × ${lg(d, c)}의 값은?`, q / p, [p / q, q * p, q / p + 1, q, 1 / (p * q)], `${lg(c ** p, d ** q)} = ${fr(q, p)}${lg(c, d)}<br>${fr(q, p)}${lg(c, d)} × ${lg(d, c)} = ${fq(q / p)}`, TIP_BASE);
      }
      if (L === 4) {
        let c, d, e0, p, q, m; do { [c, d, e0] = R.sample([2, 3, 5, 7], 3); p = R.int(1, 2); q = R.int(1, 2); m = R.int(1, 4); } while (p * q === 1 || d ** p > 49 || e0 ** q > 49 || c ** m > 625 || m % (p * q) === 0 && m / (p * q) === 1);
        const v = m / (p * q); const co = (u, w) => { const [s, t] = reduce(u, w); return t === 1 ? (s === 1 ? '' : num(s)) : fr(s, t); };
        return res(`${lg(c, d)} × ${lg(d ** p, e0)} × ${lg(e0 ** q, c ** m)}의 값은?`, v, [m * p * q, m, m / p, m / q, (p * q) / m], `= ${lg(c, d)} × ${co(1, p)}${lg(d, e0)} × ${co(m, q)}${lg(e0, c)}<br>= ${co(m, p * q) || '1'} × ${lg(c, d)} × ${lg(d, e0)} × ${lg(e0, c)} = ${fq(v)}`, TIP_BASE);
      }
      const opts = [[6, 1], [6, 2], [10, 1], [10, 2], [12, 1], [15, 1], [15, 2]]; const [Nb, kk] = R.pick(opts); const T = Nb ** kk;
      const divs = range(2, T - 1).filter(d => T % d === 0 && d !== Nb && d * d !== T); const p1 = R.pick(divs), p2 = T / p1;
      return res(`${fr(1, lg(p1, Nb))} + ${fr(1, lg(p2, Nb))}의 값은?`, kk, [kk + 1, 1 / kk, p1 + p2, kk + 2, 2 * kk], `${fr(1, lg(p1, Nb))} = ${lg(Nb, p1)}, ${fr(1, lg(p2, Nb))} = ${lg(Nb, p2)}<br>${lg(Nb, p1)} + ${lg(Nb, p2)} = ${lg(Nb, T)} = ${kk}`, `${lg(a, b)} = ${fr(1, lg(b, a))}, ${lg(a, M_)} + ${lg(a, N_)} = ${lg(a, M_ + N_)}`);
    } },
    // log 2 = a, log 3 = b 로 나타내기
    (R, L) => {
      const fmtE = (A, B, C) => { let ts = [[A, a], [B, b], [C, '']].filter(t => t[0] !== 0); if (!ts.length) return '0'; if (ts[0][0] < 0) { const i = ts.findIndex(t => t[0] > 0); if (i > 0) ts = [ts[i], ...ts.filter((_, j) => j !== i)]; } return poly(ts); };
      const disp = (i, j, f) => { const P = v => Math.max(0, v), Ng = v => Math.max(0, -v); const nu = 2 ** P(i) * 3 ** P(j) * 5 ** P(f), de = 2 ** Ng(i) * 3 ** Ng(j) * 5 ** Ng(f); if (de === 1) return String(nu); if (de % 3 === 0) return fr(nu, de); return String(Number((nu / de).toFixed(6))); };
      const dec = (i, j, f) => poly([[i, 'log 2'], [j, 'log 3'], [f, 'log 5']]);
      const head = `log 2 = ${a}, log 3 = ${b}라 할 때,`;
      const TIP = `log ${M_}${N_} = log ${M_} + log ${N_}, log ${fr(M_, N_)} = log ${M_} − log ${N_}, log 5 = log ${fr(10, 2)} = 1 − log 2`;
      if (L <= 4) {
        let i, j, f;
        if (L === 1) { if (R.chance(.5)) { i = R.int(2, 5); j = 0; } else { i = 0; j = R.int(2, 4); } f = 0; }
        else if (L === 2) { i = R.int(1, 3); j = R.int(1, 2); f = 0; }
        else if (L === 3) { do { i = R.int(-2, 3); j = R.int(-1, 2); } while (!((i < 0 || j < 0) && (i > 0 || j > 0))); f = 0; }
        else { f = R.int(1, 2); i = R.int(-1, 2); j = R.int(0, 2); if (i === f && j === 0) j = 1; }
        const A = i - f, B = j, C = f; const ans = fmtE(A, B, C);
        const alts = [[B, A, C], [A, B, -C], [A + 1, B, C], [A, B + 1, C], [A - 1, B, C], [A, B - 1, C], [-A, B, C], [A, -B, C], [i, j, 0]].map(t => fmtE(...t));
        const Nd = disp(i, j, f);
        return { q: `${head} log ${Nd}의 값을 ${a}, ${b}로 나타낸 것은?`, a: ans, d: alts, order: false, e: `log ${Nd} = ${dec(i, j, f)}${f ? `, log 5 = 1 − ${a}` : ''}<br>= ${ans}`, t: TIP };
      }
      const bases = [[1, 1, 0], [2, 1, 0], [0, 0, 1], [0, 1, 1], [1, 2, 0]];
      const B1 = R.pick(bases); const E1 = [B1[0] - B1[2], B1[1], B1[2]];
      let B2; do { B2 = [R.int(0, 3), R.int(0, 2), 0]; } while ((B2[0] === 0 && B2[1] === 0) || (B2[0] * E1[1] === B2[1] * E1[0] && E1[2] === 0) || (B2[0] === B1[0] && B2[1] === B1[1] && B1[2] === 0) || (B2[0] + B2[1] === 1));
      const E2 = [B2[0], B2[1], 0];
      const s1 = fmtE(...E1), s2 = fmtE(...E2); const N1 = disp(...B1), N2 = disp(...B2);
      const ans = fr(s2, s1);
      const alts = [fr(s1, s2), fr(fmtE(E2[1], E2[0], 0), s1), fr(s2, fmtE(E1[1], E1[0], E1[2])), fr(s2, fmtE(E1[0], E1[1], -E1[2])), fmtE(E2[0] - E1[0], E2[1] - E1[1], -E1[2]), fr(fmtE(E2[0] + 1, E2[1], 0), s1)];
      return { q: `${head} ${lg(N1, N2)}의 값을 ${a}, ${b}로 나타낸 것은?`, a: ans, d: alts, order: false, e: `${lg(N1, N2)} = ${fr('log ' + N2, 'log ' + N1)}<br>log ${N2} = ${s2}, log ${N1} = ${s1} → ${ans}`, t: `${lg(a, b)} = ${fr('log ' + b, 'log ' + a)}, log 5 = 1 − log 2` };
    },
    // 밑과 진수의 조건
    { min: 3, max: 5, f: (R, L) => {
      const TIP = `${lg(a, N_)}이 정의될 조건: 밑 ${a} &gt; 0, ${a} ≠ 1, 진수 ${N_} &gt; 0`;
      if (L === 3) {
        const p = R.int(-3, 3), q = p + R.int(4, 9); const xs = range(p + 2, q - 1);
        return res(`${lg(xm(p), `(${q} − ${x})`)}의 값이 존재하기 위한 정수 ${x}의 개수는?`, xs.length, [q - p, q - p - 1, q - p + 1, q], `밑: ${x} &gt; ${p}, ${x} ≠ ${p + 1} / 진수: ${x} &lt; ${q}<br>정수 ${x}: ${xs.map(num).join(', ')} → ${xs.length}개`, TIP);
      }
      if (L === 4) {
        for (let tr = 0; tr < 50; tr++) {
          const r = R.int(-3, 2), s = r + R.int(3, 8), p = R.int(r - 2, s - 2);
          const xs = range(r + 1, s - 1).filter(v => v > p && v !== p + 1); if (!xs.length) continue;
          const all = range(r + 1, s - 1).length;
          return res(`${lg(xm(p), `(${polyX([-1, r + s, -r * s])})`)}의 값이 존재하기 위한 정수 ${x}의 개수는?`, xs.length, [all, all - 1, xs.length + 1, s - r], `밑: ${x} &gt; ${p}, ${x} ≠ ${p + 1}<br>진수: (${xm(r)})(${xm(s)}) &lt; 0 → ${num(r)} &lt; ${x} &lt; ${s}` + `<br>정수 ${x}: ${xs.map(num).join(', ')} → ${xs.length}개`, TIP);
        }
        throw new Error('retry');
      }
      for (let tr = 0; tr < 50; tr++) {
        const m = R.int(4, 9), p = R.int(-1, 2); const as = range(1, m - 1).filter(v => v > p && v !== p + 1); if (!as.length) continue;
        return res(`모든 실수 ${x}에 대하여 ${lg(polyX([1, -p], a), `(${sup(x, 2)} + 2${a}${x} + ${m}${a})`)}가 정의되도록 하는 정수 ${a}의 개수는?`, as.length, [m - 1, m - 2, m, as.length + 1], `밑: ${a} &gt; ${p}, ${a} ≠ ${p + 1}<br>진수 &gt; 0 항상: <i>D</i>/4 = ${sup(a, 2)} − ${m}${a} &lt; 0 → 0 &lt; ${a} &lt; ${m}<br>정수 ${a}: ${as.map(num).join(', ')} → ${as.length}개`, TIP);
      }
      throw new Error('retry');
    } },
    // a^(log_a N)
    { min: 1, max: 4, f: (R, L) => {
      const TIP = `${ex(a, lg(a, N_))} = ${N_}, ${ex(a, lg('<i>c</i>', b))} = ${ex(b, lg('<i>c</i>', a))}`;
      const c = R.pick([2, 3, 5]); let m; do { m = R.int(2, 9); } while (m === c);
      if (L === 1) return res(`${ex(c, lg(c, m))}의 값은?`, m, [c * m, c + m, c ** 2, m - 1, m * m], `${ex(a, lg(a, N_))} = ${N_} 이므로<br>${ex(c, lg(c, m))} = ${m}`, TIP);
      if (L === 2) return res(`${ex(c * c, lg(c, m))}의 값은?`, m * m, [2 * m, c * m, m, m + c, c * m * m], `${ex(c * c, lg(c, m))} = (${ex(c, lg(c, m))})<sup>2</sup><br>= ${m}<sup>2</sup> = ${m * m}`, TIP);
      if (L === 3) {
        if (R.chance(.5)) { const p = R.int(1, 2); const v = m * c ** p; return res(`${ex(c, `${lg(c, m)} + ${p}`)}의 값은?`, v, [m + p, m + c ** p, m * p, m * c ** (p + 1), (m + p) * c], `${ex(c, `${lg(c, m)} + ${p}`)} = ${ex(c, lg(c, m))} × ${sup(c, p)}<br>= ${m} × ${c ** p} = ${v}`, TIP); }
        const v = m * m / c; return res(`${ex(c, `2${lg(c, m)} − 1`)}의 값은?`, v, [2 * m - 1, m * m - 1, 2 * m / c, m * m * c, m / c], `${ex(c, `2${lg(c, m)} − 1`)} = (${ex(c, lg(c, m))})<sup>2</sup> ÷ ${c}<br>= ${m * m} ÷ ${c} = ${fq(v)}`, TIP);
      }
      if (R.chance(.5)) { const v = m * m / (c * c); return res(`${ex(c * c, `${lg(c, m)} − 1`)}의 값은?`, v, [m * m / c, m * m - 1, 2 * m / (c * c), m / c, (m * m - 1) / c], `${ex(c * c, `${lg(c, m)} − 1`)} = (${ex(c, lg(c, m))})<sup>2</sup> ÷ ${c * c}<br>= ${m * m} ÷ ${c * c} = ${fq(v)}`, TIP); }
      const v = m; return res(`${ex(c, lg(c * c, m * m))}의 값은?`, v, [m * m, 2 * m, m / 2, c * m, m + 1], `${lg(c * c, m * m)} = ${lg(sup(c, 2), sup(m, 2))} = ${lg(c, m)}<br>${ex(c, lg(c, m))} = ${m}`, TIP);
    } },
    // 상용로그 (자릿수)
    { min: 3, max: 5, f: (R, L) => {
      const fmt = v => String(Number(v.toFixed(4)));
      const L2 = 0.3010, L3 = 0.4771;
      const pickN = (lv, tl, lo, hi) => { for (let t = 0; t < 100; t++) { const n = R.int(lo, hi); const X = n * lv; const f = X - Math.floor(X); if (f > 0.01 && f < 0.99 && Math.floor(X) === Math.floor(n * tl)) return n; } throw new Error('retry'); };
      if (L <= 4) {
        let B, lv, tl, how, given;
        if (L === 3) { if (R.chance(.6)) { B = 2; lv = L2; tl = Math.log10(2); given = 'log 2 = 0.3010'; how = ''; } else { B = 3; lv = L3; tl = Math.log10(3); given = 'log 3 = 0.4771'; how = ''; } }
        else { const o = R.pick([[6, 1, 1, 0], [12, 2, 1, 0], [18, 1, 2, 0], [5, -1, 0, 1], [15, -1, 1, 1], [24, 3, 1, 0]]); B = o[0]; lv = o[1] * L2 + o[2] * L3 + o[3]; tl = Math.log10(B); given = 'log 2 = 0.3010, log 3 = 0.4771'; how = `log ${B} = ${poly([[o[1], 'log 2'], [o[2], 'log 3'], [o[3], '']])} = ${fmt(lv)}<br>`; }
        const n = pickN(lv, tl, L === 3 ? 15 : 10, L === 3 ? 60 : 30); const X = n * lv; const dg = Math.floor(X) + 1;
        return res(`${given}로 계산할 때, ${sup(B, n)}은 몇 자리의 정수인가?`, dg, [dg + 1, dg - 1, dg + 2, n], `${how}log ${sup(B, n)} = ${n} × ${fmt(lv)} = ${fmt(X)}<br>정수 부분이 ${dg - 1} → ${dg}자리`, `log ${N_}의 정수 부분이 ${n_}이면 ${N_}은 (${n_} + 1)자리의 정수`);
      }
      const B = R.pick([2, 3]); const lv = B === 2 ? L2 : L3; const n = pickN(lv, Math.log10(B), 10, 40); const X = n * lv; const pos = Math.floor(X) + 1;
      return res(`log ${B} = ${lv.toFixed(4)}로 계산할 때, (${fr(1, B)})<sup>${n}</sup>은 소수점 아래 몇째 자리에서 처음으로 0이 아닌 숫자가 나타나는가?`, pos, [pos - 1, pos + 1, pos + 2, n], `log (${fr(1, B)})<sup>${n}</sup> = −${n} × ${lv.toFixed(4)} = −${fmt(X)}<br>= −${pos} + ${fmt(pos - X)} → 소수점 아래 ${pos}째 자리`, `log ${N_}의 정수 부분이 −${n_}이면 소수점 아래 ${n_}째 자리에서 처음으로 0이 아닌 숫자가 나타난다`);
    } },
  ];

  /* ===== 3. 지수함수 ===== */
  const bS = c => (typeof c === 'string' ? c : c > 0 && c < 1 ? `(${fr(1, Math.round(1 / c))})` : String(c));
  const expF = (c, p, q) => `${bS(c)}<sup>${xm(p)}</sup>${q ? ` ${q < 0 ? '−' : '+'} ${Math.abs(q)}` : ''}`;
  const TIP_EXPF = `${y} = ${ex(a, `${x} − ${m_}`)} + ${n_}: ${y} = ${sup(a, x)}를 ${x}축 방향으로 ${m_}, ${y}축 방향으로 ${n_}만큼 평행이동, 점근선 ${y} = ${n_}`;
  const U3 = [
    // 함숫값
    { min: 1, max: 3, f: (R, L) => {
      if (L === 1) {
        const inv = R.chance(.3); const c = R.int(2, inv ? 3 : 5); const m = inv ? -R.int(1, 3) : R.int(-1, 3); const base = inv ? 1 / c : c; const v = base ** m;
        return res(`함수 ${fx} = ${bS(base)}<sup>${x}</sup>에 대하여 <i>f</i>(${num(m)})의 값은?`, v, [c * m, base ** (m + 1), base ** (m - 1), -v, 1 / v], `<i>f</i>(${num(m)}) = ${bS(base)}<sup>${num(m)}</sup><br>= ${fq(v)}`, `${sup(a, '−' + n_)} = ${fr(1, sup(a, n_))}, (${fr(1, a)})<sup>−${n_}</sup> = ${sup(a, n_)}`);
      }
      const c = R.pick([2, 3]), p = R.nz(-3, 3), q = R.nz(-5, 5);
      if (L === 2) { const e0 = R.int(0, 3); const r = p + e0; const v = c ** e0 + q;
        return res(`함수 ${fx} = ${expF(c, p, q)}에 대하여 <i>f</i>(${num(r)})의 값은?`, v, [c ** (r + p) + q, c ** e0 - q, c ** r + q, c * e0 + q, c ** (e0 + 1) + q], `<i>f</i>(${num(r)}) = ${ex(c, `${num(r)} − ${p < 0 ? `(${num(p)})` : p}`)} ${q < 0 ? '−' : '+'} ${Math.abs(q)}<br>= ${c ** e0} ${q < 0 ? '−' : '+'} ${Math.abs(q)} = ${num(v)}`, `${fx}에 ${x} 대신 수를 넣어 계산, ${ex(a, 0)} = 1`); }
      const e0 = R.int(1, 3); const V = c ** e0 + q; const ans = p + e0;
      return res(`함수 ${fx} = ${expF(c, p, q)}에 대하여 <i>f</i>(${k}) = ${V}일 때, 상수 ${k}의 값은?`, ans, [e0, p - e0, e0 - p, ans + 1, V - q], `${ex(c, `${k} − ${p < 0 ? `(${num(p)})` : p}`)} = ${V} − ${q < 0 ? `(${num(q)})` : q} = ${c ** e0} = ${sup(c, e0)}<br>${k} = ${num(p)} + ${e0} = ${num(ans)}`, `${sup(a, '<i>p</i>')} = ${sup(a, '<i>q</i>')} ⇔ <i>p</i> = <i>q</i>`);
    } },
    // 점근선·평행이동·대칭이동
    (R, L) => {
      const c = R.pick([2, 3]);
      if (L === 1) { const p = R.nz(-4, 4), q = R.nz(-5, 5);
        return res(`함수 ${y} = ${expF(c, p, q)}의 그래프의 점근선이 직선 ${y} = ${k}일 때, ${k}의 값은?`, q, [p, -p, -q, q + 1, c], `${ex(c, xm(p))} &gt; 0 이므로 ${y} &gt; ${num(q)}<br>점근선: ${y} = ${num(q)} → ${k} = ${num(q)}`, TIP_EXPF); }
      if (L === 2) { const m = R.nz(-3, 3), nn = R.nz(-5, 5), e0 = R.int(0, 3); const v = c ** e0 + nn;
        return res(`함수 ${y} = ${sup(c, x)}의 그래프를 ${x}축의 방향으로 ${num(m)}만큼, ${y}축의 방향으로 ${num(nn)}만큼 평행이동한 그래프가 점 (${num(m + e0)}, ${k})를 지날 때, ${k}의 값은?`, v, [c ** (m + e0) + nn, c ** e0 - nn, c ** (e0 + 1) + nn, c ** e0, v + c], `평행이동한 식: ${y} = ${expF(c, m, nn)}<br>${k} = ${sup(c, e0)} ${nn < 0 ? '−' : '+'} ${Math.abs(nn)} = ${num(v)}`, TIP_EXPF); }
      if (L === 3) {
        const t = R.int(0, 2);
        if (t === 0) { const m = R.int(1, 3); const v = c ** m;
          return res(`함수 ${y} = ${sup(c, x)}의 그래프를 ${y}축에 대하여 대칭이동한 후, ${x}축의 방향으로 ${m}만큼 평행이동한 그래프가 점 (0, ${k})를 지날 때, ${k}의 값은?`, v, [1 / v, -v, c ** (m + 1), c * m, c ** (m - 1)], `${y}축 대칭: ${y} = ${ex(c, '−' + x)} → 평행이동: ${y} = ${ex(c, `−(${x} − ${m})`)}<br>${x} = 0 대입: ${k} = ${sup(c, m)} = ${v}`, `${y}축 대칭: ${x} → −${x}, ${x}축 대칭: ${y} → −${y}, 원점 대칭: 둘 다`); }
        if (t === 1) { const nn = R.int(1, 9), s = R.int(1, 3); const v = -(c ** s) + nn;
          return res(`함수 ${y} = ${sup(c, x)}의 그래프를 ${x}축에 대하여 대칭이동한 후, ${y}축의 방향으로 ${nn}만큼 평행이동한 그래프가 점 (${s}, ${k})를 지날 때, ${k}의 값은?`, v, [c ** s + nn, c ** s - nn, -(c ** s) - nn, -v, nn - c * s], `${x}축 대칭: ${y} = −${sup(c, x)} → 평행이동: ${y} = −${sup(c, x)} + ${nn}<br>${k} = −${c ** s} + ${nn} = ${num(v)}`, `${y}축 대칭: ${x} → −${x}, ${x}축 대칭: ${y} → −${y}, 원점 대칭: 둘 다`); }
        const s = R.int(1, 3); const v = -(c ** s);
        return res(`함수 ${y} = ${sup(c, x)}의 그래프를 원점에 대하여 대칭이동한 그래프가 점 (−${s}, ${k})를 지날 때, ${k}의 값은?`, v, [c ** s, 1 / c ** s, -1 / c ** s, -c * s, c * s], `원점 대칭: −${y} = ${ex(c, '−' + x)} → ${y} = −${ex(c, '−' + x)}<br>${k} = −${sup(c, s)} = ${num(v)}`, `${y}축 대칭: ${x} → −${x}, ${x}축 대칭: ${y} → −${y}, 원점 대칭: 둘 다`);
      }
      if (L === 4) { const p = R.nz(-3, 3), q = R.nz(-5, 4), e0 = R.int(0, 3), s = p + e0; const T = c ** e0 + q; const v = p + q;
        return res(`함수 ${y} = ${ex(c, `${x} − <i>p</i>`)} + <i>q</i>의 그래프의 점근선이 직선 ${y} = ${num(q)}이고, 그래프가 점 ${eul(`(${num(s)}, ${T})`)} 지날 때, 상수 <i>p</i>, <i>q</i>에 대하여 <i>p</i> + <i>q</i>의 값은?`, v, [q - p, e0 + q, s + q, p - q, -v], `점근선 → <i>q</i> = ${num(q)}<br>${ex(c, `${num(s)} − <i>p</i>`)} = ${T} − ${q < 0 ? `(${num(q)})` : q} = ${sup(c, e0)} → <i>p</i> = ${num(p)}<br><i>p</i> + <i>q</i> = ${num(v)}`, TIP_EXPF); }
      const E = R.int(1, 3), r = R.int(-2, 3); const b0 = -(c ** E), a0 = E - r; const v = a0 + b0;
      return res(`함수 ${y} = ${ex(c, `${x} + ${a}`)} + ${b}의 그래프의 점근선이 직선 ${y} = ${num(b0)}이고, ${x}절편이 ${num(r)}일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, v, [a0 - b0, -a0 + b0, E + b0, -v, r + b0], `점근선 → ${b} = ${num(b0)}<br>${ex(c, `${num(r)} + ${a}`)} = ${-b0} = ${sup(c, E)} → ${a} = ${num(a0)}<br>${a} + ${b} = ${num(v)}`, TIP_EXPF);
    },
    // 최대·최소
    (R, L) => {
      const TIP = `${a} &gt; 1이면 ${sup(a, x)}는 증가함수, 0 &lt; ${a} &lt; 1이면 감소함수 → 닫힌구간의 양 끝에서 최대·최소`;
      const c = R.pick([2, 3]);
      if (L <= 3) {
        const m1 = R.int(-2, 0), m2 = R.int(1, c === 2 ? 3 : 2); const dec = L === 2 || (L === 3 && R.chance(.5)); const base = dec ? 1 / c : c;
        const f = t => base ** t; const M = Math.max(f(m1), f(m2)), mn = Math.min(f(m1), f(m2));
        const I = `${num(m1)} ≤ ${x} ≤ ${m2}`;
        if (L <= 2) { const askMax = R.chance(.6); const v = askMax ? M : mn; const at = (askMax ? M : mn) === f(m1) ? m1 : m2;
          return res(`${I}에서 함수 ${y} = ${bS(base)}<sup>${x}</sup>의 ${askMax ? '최댓값' : '최솟값'}은?`, v, [askMax ? mn : M, base ** (m1 + m2), c * m2, -v, v * c], `밑이 ${dec ? '1보다 작으므로 감소' : '1보다 크므로 증가'}함수<br>${x} = ${num(at)}일 때 ${askMax ? '최댓값' : '최솟값'} ${fq(v)}`, TIP); }
        const p = R.nz(-2, 2), q = R.nz(-4, 4); const g = t => base ** (t - p) + q; const Mx = Math.max(g(m1), g(m2)), Mn = Math.min(g(m1), g(m2)); const v = Mx + Mn;
        return res(`${I}에서 함수 ${y} = ${expF(base, p, q)}의 최댓값과 최솟값의 합은?`, v, [Mx - Mn, Mx, Mn, v - 2 * q, v + q], `${dec ? '감소' : '증가'}함수 → 최댓값 ${fq(Mx)}, 최솟값 ${fq(Mn)}<br>합: ${fq(v)}`, TIP);
      }
      if (L === 4) {
        const h = R.nz(-3, 3); const E = R.int(-2, 1); const dec = R.chance(.5);
        if (dec) { const K = E + h * h; const v = c ** (-E);
          return res(`함수 ${y} = (${fr(1, c)})<sup>${polyX([1, -2 * h, K])}</sup>의 최댓값은?`, v, [c ** E, c ** (-E + 1), c ** (-E - 1), -E, E], `${polyX([1, -2 * h, K])} = (${xm(h)})<sup>2</sup> ${E < 0 ? '−' : '+'} ${Math.abs(E)} ≥ ${num(E)}<br>밑이 1보다 작으므로 지수가 최소일 때 최대: (${fr(1, c)})<sup>${num(E)}</sup> = ${fq(v)}`, `밑이 1보다 작으면 지수가 작을수록, 1보다 크면 지수가 클수록 함숫값이 크다`); }
        const K = E - h * h; const v = c ** E;
        return res(`함수 ${y} = ${bS(c)}<sup>${polyX([-1, 2 * h, K])}</sup>의 최댓값은?`, v, [c ** (-E), c ** (E + 1), c ** (E - 1), E, -E], `${polyX([-1, 2 * h, K])} = −(${xm(h)})<sup>2</sup> ${E < 0 ? '−' : '+'} ${Math.abs(E)} ≤ ${num(E)}<br>밑이 1보다 크므로 지수가 최대일 때 최대: ${ex(c, num(E))} = ${fq(v)}`, `밑이 1보다 크면 지수가 클수록 함숫값이 크다`);
      }
      const x1 = R.int(-1, 0), x2 = R.int(2, 3); const t1 = 2 ** x1, t2 = 2 ** x2; const u = R.int(Math.ceil(t1 + 0.01), t2 - 1); const K = R.int(u * u - 5, u * u + 8);
      const f = t => (t - u) ** 2 + K - u * u; const mn = K - u * u; const Mx = Math.max(f(t1), f(t2)); const tM = f(t1) >= f(t2) ? t1 : t2; const v = Mx + mn;
      return res(`${num(x1)} ≤ ${x} ≤ ${x2}에서 함수 ${y} = ${sup(4, x)} − ${2 * u}·${sup(2, x)} + ${K}의 최댓값과 최솟값의 합은?`, v, [Mx - mn, Mx, mn, f(t1) + f(t2), v + u], `${sup(2, x)} = ${t_} (${fq(t1)} ≤ ${t_} ≤ ${t2}): ${y} = (${t_} − ${u})<sup>2</sup> ${mn < 0 ? '−' : '+'} ${Math.abs(mn)}<br>최솟값 ${num(mn)} (${t_} = ${u}), 최댓값 ${fq(Mx)} (${t_} = ${fq(tM)})<br>합: ${fq(v)}`, `${sup(a, x)} = ${t_}로 치환 (${t_} &gt; 0), ${t_}의 범위 안에서 이차함수의 최대·최소`);
    },
    // 지수방정식
    (R, L) => {
      const TIP = `${ex(a, '<i>f</i>(<i>x</i>)')} = ${ex(a, '<i>g</i>(<i>x</i>)')} ⇔ <i>f</i>(<i>x</i>) = <i>g</i>(<i>x</i>) (${a} &gt; 0, ${a} ≠ 1)`;
      const c = R.pick([2, 3]);
      if (L === 1) { const m = R.int(1, c === 2 ? 6 : 4);
        return res(`방정식 ${sup(c, x)} = ${c ** m}의 해는?`, m, [c ** m / c, m + 1, m - 1, c * m, c ** (m - 1)].filter(Number.isInteger), `${c ** m} = ${sup(c, m)}<br>${x} = ${m}`, TIP); }
      if (L === 2) { const p = R.nz(-3, 3), m = R.int(1, 3); const v = -m - p;
        return res(`방정식 ${ex(c, polyX([1, p]))} = ${fr(1, c ** m)}의 해는?`, v, [m - p, -m + p, m + p, -v, -m], `${fr(1, c ** m)} = ${ex(c, '−' + m)}<br>${polyX([1, p])} = −${m} → ${x} = ${num(v)}`, TIP); }
      if (L === 3) {
        const [u, v] = R.pick([[2, 3], [3, 2], [1, 2], [2, 1], [1, 3], [3, 1]]); const w = R.nz(-2, 2), x0 = R.int(-3, 4); const p = v * w - x0, q = u * w - x0;
        if (p === q) throw new Error('retry');
        const pp = s => polyX([1, s]);
        return res(`방정식 ${ex(c ** u, pp(p))} = ${ex(c ** v, pp(q))}의 해는?`, x0, [-x0, x0 + 1, x0 - 1, p - q, q - p, w], `${ex(c, `${u === 1 ? '' : u}(${pp(p)})`)} = ${ex(c, `${v === 1 ? '' : v}(${pp(q)})`)}<br>${u === 1 ? '' : u}(${pp(p)}) = ${v === 1 ? '' : v}(${pp(q)}) → ${x} = ${num(x0)}`, `밑을 같게 만든 뒤 지수 비교: ${ex(a, '<i>f</i>')} = ${ex(a, '<i>g</i>')} ⇔ <i>f</i> = <i>g</i>`);
      }
      if (L === 4) {
        const e1 = R.int(0, c === 2 ? 2 : 1), e2 = R.int(e1 + 1, c === 2 ? 3 : 2); const S = c ** e1 + c ** e2, P = c ** (e1 + e2);
        return res(`방정식 ${sup(c * c, x)} − ${S}·${sup(c, x)} + ${P} = 0의 모든 실근의 합은?`, e1 + e2, [S, P, e1 * e2, e2 - e1, e1 + e2 + 1], `${sup(c, x)} = ${t_}: ${t_}<sup>2</sup> − ${S}${t_} + ${P} = 0 → ${t_} = ${c ** e1}, ${c ** e2}<br>${x} = ${e1}, ${e2} → 합 ${e1 + e2}`, `${sup(a, x)} = ${t_} (${t_} &gt; 0)로 치환하여 ${t_}에 대한 이차방정식으로 푼다`);
      }
      const e1 = R.int(1, 2), e2 = R.int(e1 + 1, c === 2 ? 4 : 3); const mS = e1 + e2, S = c ** e1 + c ** e2;
      return res(`방정식 ${sup(c, x)} + ${ex(c, `${mS} − ${x}`)} = ${S}의 두 근을 ${al}, ${be}라 할 때, ${al}${be}의 값은?`, e1 * e2, [mS, S, c ** mS, e1 * e2 + 1, e2 - e1], `${sup(c, x)} = ${t_}: ${t_} + ${fr(c ** mS, t_)} = ${S} → ${t_}<sup>2</sup> − ${S}${t_} + ${c ** mS} = 0<br>${t_} = ${c ** e1}, ${c ** e2} → ${x} = ${e1}, ${e2}<br>${al}${be} = ${e1 * e2}`, `${ex(a, `${m_} − ${x}`)} = ${fr(sup(a, m_), sup(a, x))} → ${sup(a, x)} = ${t_}로 치환`);
    },
    // 지수부등식
    (R, L) => {
      const TIP = `${a} &gt; 1: ${ex(a, '<i>f</i>')} &lt; ${ex(a, '<i>g</i>')} ⇔ <i>f</i> &lt; <i>g</i> / 0 &lt; ${a} &lt; 1: ${ex(a, '<i>f</i>')} &lt; ${ex(a, '<i>g</i>')} ⇔ <i>f</i> &gt; <i>g</i>`;
      const c = R.pick([2, 3]);
      if (L === 1) { const m = R.int(3, c === 2 ? 7 : 5);
        return res(`부등식 ${sup(c, x)} &lt; ${c ** m}을 만족시키는 자연수 ${x}의 개수는?`.replace(/(\d)을/, (s, d) => d + ('013678'.includes(d) ? '을' : '를')), m - 1, [m, m + 1, c ** m - 1, m - 2], `${c ** m} = ${sup(c, m)}, 밑 ${c} &gt; 1 → ${x} &lt; ${m}<br>자연수 ${x}: 1, …, ${m - 1} → ${m - 1}개`, TIP); }
      if (L === 2) { const m = R.int(2, c === 2 ? 6 : 4);
        return res(`부등식 (${fr(1, c)})<sup>${x}</sup> ≥ ${fr(1, c ** m)}을 만족시키는 자연수 ${x}의 개수는?`, m, [m - 1, m + 1, c ** m, m + 2], `${fr(1, c ** m)} = (${fr(1, c)})<sup>${m}</sup>, 밑이 1보다 작으므로 ${x} ≤ ${m}<br>자연수 ${x}: 1, …, ${m} → ${m}개`, TIP); }
      if (L <= 4) {
        let r, s, p, q; do { r = R.int(-3, 1); s = r + R.int(2, 6); p = r + s; q = -r * s; } while (p === 0 && q === 0);
        const rev = R.chance(.5); const B = rev ? `(${fr(1, c)})` : String(c);
        if (L === 3) { const cnt = s - r - 1;
          return res(`부등식 ${B}<sup>${x}<sup>2</sup></sup> ${rev ? '&gt;' : '&lt;'} ${B}<sup>${polyX([p, q])}</sup>을 만족시키는 정수 ${x}의 개수는?`, cnt, [cnt + 1, cnt + 2, s - r + 1, cnt - 1], `밑이 1보다 ${rev ? '작으므로 부등호 반대' : '크므로'}: ${sup(x, 2)} &lt; ${polyX([p, q])}<br>(${xm(r)})(${xm(s)}) &lt; 0 → ${r} &lt; ${x} &lt; ${s}<br>정수 ${x}: ${cnt}개`, TIP); }
        const sm = range(r, s).reduce((u, v) => u + v, 0);
        return res(`부등식 ${B}<sup>${polyX([1, -p, 0])}</sup> ${rev ? '≥' : '≤'} ${B}<sup>${num(q)}</sup>을 만족시키는 모든 정수 ${x}의 값의 합은?`, sm, [sm - r, sm - s, sm + r + s, s - r + 1, p], `밑이 1보다 ${rev ? '작으므로 부등호 반대' : '크므로'}: ${polyX([1, -p, 0])} ≤ ${num(q)}<br>(${xm(r)})(${xm(s)}) ≤ 0 → ${r} ≤ ${x} ≤ ${s}<br>합: ${num(sm)}`, TIP);
      }
      const e1 = R.int(0, c === 2 ? 2 : 1), e2 = R.int(e1 + 1, c === 2 ? 4 : 3); const S = c ** e1 + c ** e2, P = c ** (e1 + e2); const sm = range(e1, e2).reduce((u, v) => u + v, 0);
      const mid = S % c === 0 && R.chance(.5) ? `${S / c}·${ex(c, x + '+1')}` : `${S}·${sup(c, x)}`;
      return res(`부등식 ${sup(c * c, x)} − ${mid} + ${P} ≤ 0을 만족시키는 모든 정수 ${x}의 값의 합은?`, sm, [e1 + e2, sm + 1, e2 - e1 + 1, S, sm - e1], `${sup(c, x)} = ${t_}: ${t_}<sup>2</sup> − ${S}${t_} + ${P} ≤ 0 → ${c ** e1} ≤ ${t_} ≤ ${c ** e2}<br>${e1} ≤ ${x} ≤ ${e2} → 합 ${num(sm)}`, `${sup(a, x)} = ${t_}로 치환 → ${t_}의 범위 → ${x}의 범위`);
    },
    // 크기 비교
    { min: 1, max: 4, f: (R, L) => {
      const pool = L === 1 ? [-2, -1, 0, 1, 2, 3, 4] : [-2, -1, -1 / 2, 1 / 3, 1 / 2, 2 / 3, 3 / 4, 1, 4 / 3, 3 / 2, 5 / 3, 2, 5 / 2, 3];
      const es = R.sample(pool, 5);
      const form = e => {
        const fs = [ex(2, eS(e)), `(${fr(1, 2)})<sup>${eS(-e)}</sup>`];
        if (L === 1) { if (e % 2 === 0) fs.push(ex(4, eS(e / 2))); }
        else { fs.push(ex(4, eS(e / 2)), ex(8, eS(e / 3))); const [m, n] = toQ(e); if (e > 0 && n > 1 && 2 ** m <= 64) fs.push(rt(n, 2 ** m)); }
        return R.pick(fs);
      };
      const items = es.map(e => [form(e), e]); const big = R.chance(.5); const A = items.slice().sort((p, q) => (big ? q[1] - p[1] : p[1] - q[1]))[0];
      return { q: `다음 중 가장 ${big ? '큰' : '작은'} 수는?`, a: A[0], d: items.filter(t => t !== A).map(t => t[0]), order: false, e: `밑을 2로: ${items.map(t => `${t[0]} = ${ex(2, eS(t[1]))}`).join(', ')}<br>지수가 가장 ${big ? '큰' : '작은'} 것: ${A[0]}`, t: `밑을 같게 만든 뒤 비교: 밑 ${a} &gt; 1이면 지수가 클수록 ${sup(a, x)}가 크다` };
    } },
    // 지수함수의 성질
    { min: 1, max: 3, f: (R, L) => {
      const ax = sup(a, x), inv = `(${fr(1, a)})<sup>${x}</sup>`;
      const T = [[`그래프는 점 (0, 1)을 지난다.`, `${ex(a, 0)} = 1`], [`치역은 양의 실수 전체의 집합이다.`, `${ax} &gt; 0`], [`그래프의 점근선은 ${x}축이다.`, `${x}의 값이 작아지거나 커지면 ${y}가 0에 가까워진다`], [`${a} &gt; 1이면 ${x}의 값이 증가할 때 ${y}의 값도 증가한다.`, `밑이 1보다 크면 증가함수`], [`${y} = ${ax}와 ${y} = ${inv}의 그래프는 ${y}축에 대하여 대칭이다.`, `${inv} = ${ex(a, '−' + x)}`], [`일대일함수이다.`, `증가 또는 감소함수이므로 일대일함수`]];
      const F = [[`그래프는 점 (1, 0)을 지난다.`, `${x} = 1이면 ${y} = ${a} ≠ 0`], [`치역은 실수 전체의 집합이다.`, `치역은 양의 실수 전체`], [`그래프의 점근선은 ${y}축이다.`, `점근선은 ${x}축`], [`0 &lt; ${a} &lt; 1이면 ${x}의 값이 증가할 때 ${y}의 값도 증가한다.`, `밑이 1보다 작으면 감소함수`], [`${y} = ${ax}와 ${y} = ${inv}의 그래프는 ${x}축에 대하여 대칭이다.`, `${y}축에 대하여 대칭`], [`그래프는 제3사분면을 지난다.`, `${y} &gt; 0이므로 제3, 4사분면을 지나지 않는다`]];
      const r = TF(R, `함수 ${y} = ${ax} (${a} &gt; 0, ${a} ≠ 1)에 대한 설명으로`, T, F, R.chance(.4)); r.t = `${y} = ${sup(a, x)}: 점 (0, 1)을 지나고, 점근선은 ${x}축, ${a} &gt; 1이면 증가 · 0 &lt; ${a} &lt; 1이면 감소`; return r;
    } },
  ];

  /* ===== 4. 로그함수 ===== */
  const logF = (c, p, q) => `${lg(c, p ? `(${xm(p)})` : x)}${q ? ` ${q < 0 ? '−' : '+'} ${Math.abs(q)}` : ''}`;
  const lgI = (c, v) => `log<sub>1/${c}</sub>${v}`;
  const TIP_LOGF = `${y} = ${lg(a, `(${x} − ${m_})`)} + ${n_}: 점근선 ${x} = ${m_}, ${a} &gt; 1이면 증가 · 0 &lt; ${a} &lt; 1이면 감소, ${y} = ${sup(a, x)}의 역함수는 ${y} = ${lg(a, x)}`;
  const U4 = [
    // 함숫값과 그래프
    { min: 1, max: 3, f: (R, L) => {
      const c = R.pick([2, 3]);
      if (L === 1) { const m = R.int(-1, 4); const arg = m >= 0 ? String(c ** m) : fr(1, c ** -m);
        return res(`함수 ${fx} = ${lg(c, x)}에 대하여 <i>f</i>(${arg})의 값은?`, m, [m + 1, c * m, -m, m - 1, c ** Math.abs(m)], `<i>f</i>(${arg}) = ${lg(c, arg)}<br>= ${lg(c, ex(c, num(m)))} = ${num(m)}`, TIP_DEF); }
      if (L === 2) { const p = R.nz(-3, 3), q = R.nz(-4, 4), m = R.int(0, 3); const v = m + q;
        return res(`함수 ${fx} = ${logF(c, p, q)}에 대하여 <i>f</i>(${num(p + c ** m)})의 값은?`, v, [m - q, m + q + 1, (p + c ** m) + q, m, v + p], `<i>f</i>(${num(p + c ** m)}) = ${lg(c, c ** m)} ${q < 0 ? '−' : '+'} ${Math.abs(q)}<br>= ${m} ${q < 0 ? '−' : '+'} ${Math.abs(q)} = ${num(v)}`, TIP_LOGF); }
      const a0 = R.nz(-4, 4), b0 = R.nz(-4, 4), m = R.int(1, 3); const px = -a0 + c ** m, Y = m + b0; const v = a0 + b0;
      return res(`함수 ${y} = ${lg(c, `(${x} + ${a})`)} + ${b}의 그래프의 점근선이 직선 ${x} = ${num(-a0)}이고, 그래프가 점 ${eul(`(${num(px)}, ${num(Y)})`)} 지날 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, v, [-a0 + b0, a0 - b0, a0 + Y, -v, b0 + m], `점근선 ${x} = −${a} → ${a} = ${num(a0)}<br>${lg(c, c ** m)} + ${b} = ${num(Y)} → ${b} = ${num(b0)}<br>${a} + ${b} = ${num(v)}`, TIP_LOGF);
    } },
    // 최대·최소
    (R, L) => {
      const TIP = `${a} &gt; 1이면 ${lg(a, x)}는 증가, 0 &lt; ${a} &lt; 1이면 감소 → 진수가 클수록(작을수록) 크다`;
      const c = R.pick([2, 3]); const as = m => (m >= 0 ? String(c ** m) : fr(1, c ** -m));
      if (L <= 3) {
        const m1 = R.int(-1, 1), m2 = R.int(2, c === 2 ? 4 : 3);
        if (L === 1) { const askMax = R.chance(.6); const v = askMax ? m2 : m1;
          return res(`${as(m1)} ≤ ${x} ≤ ${as(m2)}에서 함수 ${y} = ${lg(c, x)}의 ${askMax ? '최댓값' : '최솟값'}은?`, v, [askMax ? m1 : m2, m1 + m2, c ** v, v + 1, -v], `밑 ${c} &gt; 1 → 증가함수<br>${x} = ${as(v)}일 때 ${askMax ? '최댓값' : '최솟값'} ${num(v)}`, TIP); }
        if (L === 2) { const askMax = R.chance(.6); const v = askMax ? -m1 : -m2;
          return res(`${as(m1)} ≤ ${x} ≤ ${as(m2)}에서 함수 ${y} = ${lgI(c, x)}의 ${askMax ? '최댓값' : '최솟값'}은?`, v, [m2, m1, -m1 - m2, askMax ? -m2 : -m1, v + 1], `밑이 1보다 작으므로 감소함수<br>${x} = ${as(askMax ? m1 : m2)}일 때 ${askMax ? '최댓값' : '최솟값'} ${num(v)}`, TIP); }
        const p = R.nz(-3, 3), q = R.nz(-3, 3); const lo = p + c ** m1, hi = p + c ** m2; const loS = m1 >= 0 ? num(lo) : fq(p + 1 / c); const v = m1 + m2 + 2 * q;
        return res(`${loS} ≤ ${x} ≤ ${num(hi)}에서 함수 ${y} = ${logF(c, p, q)}의 최댓값과 최솟값의 합은?`, v, [m1 + m2 + q, m2 - m1, m1 + m2, v + p, m2 + q], `증가함수 → 최댓값 ${lg(c, c ** m2)} ${q < 0 ? '−' : '+'} ${Math.abs(q)} = ${num(m2 + q)}, 최솟값 ${num(m1 + q)}<br>합: ${num(v)}`, TIP);
      }
      if (L === 4) {
        const h = R.nz(-3, 3), E = R.int(1, 3);
        if (R.chance(.5)) { const K = c ** E - h * h; return res(`함수 ${y} = ${lg(c, `(${polyX([-1, 2 * h, K])})`)}의 최댓값은?`, E, [c ** E, E + 1, h * h, K, -E], `${polyX([-1, 2 * h, K])} = −(${xm(h)})<sup>2</sup> + ${c ** E} ≤ ${c ** E}<br>밑이 1보다 크므로 최댓값 ${lg(c, c ** E)} = ${E}`, `진수의 최대·최소를 먼저 구한다 (밑 &gt; 1이면 진수가 최대일 때 최대)`); }
        const K = c ** E + h * h; return res(`함수 ${y} = ${lgI(c, `(${polyX([1, -2 * h, K])})`)}의 최댓값은?`, -E, [E, -E - 1, c ** E, -(c ** E), 1 - E], `${polyX([1, -2 * h, K])} = (${xm(h)})<sup>2</sup> + ${c ** E} ≥ ${c ** E}<br>밑이 1보다 작으므로 진수가 최소일 때 최대: ${lgI(c, c ** E)} = −${E}`, `진수의 최대·최소를 먼저 구한다 (0 &lt; 밑 &lt; 1이면 진수가 최소일 때 최대)`);
      }
      const m1 = R.int(-1, 0), m2 = m1 + R.int(3, 4); if (c ** m2 > 81) throw new Error('retry');
      const u = R.int(m1 + 1, m2 - 1), K = R.int(-3, 6); const f = t => (t - u) ** 2 + K - u * u; const mn = f(u), Mx = Math.max(f(m1), f(m2)); const v = mn + Mx;
      return res(`${as(m1)} ≤ ${x} ≤ ${as(m2)}에서 함수 ${y} = ${poly([[1, `(${lg(c, x)})<sup>2</sup>`], [-2 * u, lg(c, x)], [K, '']])}의 최댓값과 최솟값의 합은?`, v, [Mx - mn, Mx, mn, f(m1) + f(m2), v + 1], `${lg(c, x)} = ${t_} (${num(m1)} ≤ ${t_} ≤ ${m2}): ${y} = (${polyX([1, -u], t_)})<sup>2</sup> ${K - u * u < 0 ? '−' : '+'} ${Math.abs(K - u * u)}<br>최솟값 ${num(mn)}, 최댓값 ${num(Mx)} → 합 ${num(v)}`, `${lg(a, x)} = ${t_}로 치환하여 ${t_}의 범위에서 이차함수의 최대·최소`);
    },
    // 로그방정식
    (R, L) => {
      const TIP = `${lg(a, '<i>f</i>(<i>x</i>)')} = ${lg(a, '<i>g</i>(<i>x</i>)')} ⇔ <i>f</i>(<i>x</i>) = <i>g</i>(<i>x</i>), 진수 조건 <i>f</i>(<i>x</i>) &gt; 0, <i>g</i>(<i>x</i>) &gt; 0 확인`;
      const c = R.pick([2, 3]);
      if (L === 1) { const m = R.int(2, c === 2 ? 5 : 3); const v = c ** m;
        return res(`방정식 ${lg(c, x)} = ${m}의 해는?`, v, [c * m, m ** c, c + m, c ** (m - 1), m], `${lg(c, x)} = ${m} ⇔ ${x} = ${sup(c, m)}<br>${x} = ${v}`, TIP_DEF); }
      if (L === 2) {
        if (R.chance(.5)) { const p = R.nz(-4, 4), m = R.int(1, 3); const v = c ** m - p;
          return res(`방정식 ${lg(c, `(${polyX([1, p])})`)} = ${m}의 해는?`, v, [c ** m + p, c * m - p, c ** m, m - p, v + c], `${polyX([1, p])} = ${sup(c, m)} = ${c ** m}<br>${x} = ${num(v)}`, TIP_DEF); }
        const m = R.int(2, 3), bb = R.int(2, m === 2 ? 9 : 4); const Nn = bb ** m;
        return res(`방정식 ${lg(x, Nn)} = ${m}의 해는?`, bb, [Nn / m, Nn * m, bb * m, bb + 1, m ** bb].filter(Number.isInteger), `${lg(x, Nn)} = ${m} ⇔ ${sup(x, m)} = ${Nn}<br>${x} &gt; 0, ${x} ≠ 1 이므로 ${x} = ${bb}`, `밑 조건 ${x} &gt; 0, ${x} ≠ 1 확인`);
      }
      if (L === 3) {
        const [x0, p, B, k0] = R.pick([[3, 1, 2, 3], [5, 3, 2, 4], [6, 2, 2, 5], [9, 7, 2, 5], [10, 6, 2, 6], [5, 4, 3, 2], [2, 1, 3, 1], [6, 3, 3, 3], [14, 13, 3, 3]]);
        return res(`방정식 ${lg(B, `(${polyX([1, p])})`)} + ${lg(B, `(${xm(p)})`)} = ${k0}의 해는?`, x0, [-x0, x0 + 1, B ** k0, x0 * x0, x0 - 1], `진수 조건: ${x} &gt; ${p}<br>${lg(B, `(${polyX([1, 0, -p * p])})`)} = ${k0} → ${sup(x, 2)} − ${p * p} = ${B ** k0}<br>${x} = ±${x0}, ${x} &gt; ${p} 이므로 ${x} = ${x0}`, TIP);
      }
      if (L === 4) {
        let e1, e2; do { e1 = R.int(-1, 3); e2 = R.int(-1, 3); } while (e1 === e2 || e1 + e2 === 0 && false); const S = e1 + e2, P = e1 * e2; const v = c ** S;
        const Lx = lg(c, x);
        return res(`방정식 ${poly([[1, `(${Lx})<sup>2</sup>`], [-S, Lx], [P, '']])} = 0의 두 근을 ${al}, ${be}라 할 때, ${al}${be}의 값은?`, v, [c ** P, S, c ** e1 + c ** e2, P, c ** (S + 1)], `${Lx} = ${t_}: ${poly([[1, t_ + '<sup>2</sup>'], [-S, t_], [P, '']])} = 0 → ${t_} = ${num(e1)}, ${num(e2)}<br>${al}${be} = ${ex(c, num(e1))} × ${ex(c, num(e2))} = ${ex(c, num(S))} = ${fq(v)}`, `${lg(a, x)} = ${t_}로 치환: 두 근의 곱 ${al}${be} = ${ex(a, `${t_}<sub>1</sub> + ${t_}<sub>2</sub>`)}`);
      }
      let e1, e2; do { e1 = R.int(1, 3); e2 = -R.int(1, 2); } while (e1 + e2 === 0 || -e1 * e2 > 6);
      const b0 = e1 + e2, c0 = -e1 * e2; const v = 2 ** b0;
      return res(`방정식 ${ex(x, lg(2, x))} = ${2 ** c0}${b0 === 1 ? x : ex(x, num(b0))}의 두 근을 ${al}, ${be}라 할 때, ${al}${be}의 값은?`, v, [2 ** c0, 2 ** (-b0), b0, 2 ** (b0 + 1), c0], `양변에 밑이 2인 로그: (${lg(2, x)})<sup>2</sup> = ${c0} ${b0 < 0 ? '−' : '+'} ${Math.abs(b0) === 1 ? '' : Math.abs(b0)}${lg(2, x)}<br>${lg(2, x)} = ${t_}: ${t_} = ${e1}, ${num(e2)}<br>${al}${be} = ${ex(2, num(b0))} = ${fq(v)}`, `지수에 로그가 있으면 양변에 로그를 취한다: ${lg(a, ex(x, '<i>p</i>'))} = <i>p</i>${lg(a, x)}`);
    },
    // 로그부등식
    (R, L) => {
      const TIP = `${a} &gt; 1: ${lg(a, '<i>f</i>')} &lt; ${lg(a, '<i>g</i>')} ⇔ 0 &lt; <i>f</i> &lt; <i>g</i> / 0 &lt; ${a} &lt; 1이면 부등호 반대 (진수 조건 꼭 확인)`;
      const c = R.pick([2, 3]);
      if (L === 1) { const m = R.int(2, c === 2 ? 5 : 3); const v = c ** m - 1;
        return res(`부등식 ${lg(c, x)} &lt; ${m}을 만족시키는 자연수 ${x}의 개수는?`.replace(/(\d)을/, (s, d) => d + ('013678'.includes(d) ? '을' : '를')), v, [v + 1, m, c * m, v - 1], `진수 ${x} &gt; 0, 밑 ${c} &gt; 1 → 0 &lt; ${x} &lt; ${c ** m}<br>자연수 ${x}: ${v}개`, TIP); }
      if (L === 2) { const p = R.int(-3, 3), m = R.int(1, c === 2 ? 4 : 2); const v = c ** m;
        return res(`부등식 ${lgI(c, p ? `(${xm(p)})` : x)} ≥ ${eul(`−${m}`)} 만족시키는 정수 ${x}의 개수는?`, v, [v - 1, v + 1, m, c * m], `밑이 1보다 작으므로 부등호 반대: 0 &lt; ${xm(p)} ≤ ${v}<br>${p} &lt; ${x} ≤ ${p + v} → ${v}개`, TIP); }
      if (L === 3) {
        const A = R.int(-2, 2), B = A + R.int(4, 10); const lim = (A + c * B) / (1 + c); const xs = range(A + 1, B - 1).filter(v => v <= lim + 1e-9);
        return res(`부등식 ${lg(c, `(${xm(A)})`)} ≤ 1 + ${lg(c, `(${B} − ${x})`)}를 만족시키는 정수 ${x}의 개수는?`, xs.length, [B - A - 1, xs.length + 1, xs.length - 1, B - A], `진수 조건: ${A} &lt; ${x} &lt; ${B}<br>${xm(A)} ≤ ${c}(${B} − ${x}) → ${x} ≤ ${fq(lim)}<br>정수 ${x}: ${xs.map(num).join(', ')} → ${xs.length}개`, TIP);
      }
      if (L === 4) {
        const r = R.int(0, c === 2 ? 2 : 1), s = R.int(r + 1, c === 2 ? 4 : 3); const v = c ** s - c ** r - 1; const Lx = lg(c, x);
        return res(`부등식 ${poly([[1, `(${Lx})<sup>2</sup>`], [-(r + s), Lx], [r * s, '']])} &lt; 0을 만족시키는 정수 ${x}의 개수는?`, v, [v + 1, v + 2, s - r - 1, c ** s - c ** r], `${Lx} = ${t_}: (${t_} − ${r})(${t_} − ${s}) &lt; 0 → ${r} &lt; ${t_} &lt; ${s}`.replace('(' + t_ + ' − 0)', t_) + `<br>${c ** r} &lt; ${x} &lt; ${c ** s} → 정수 ${v}개`, `${lg(a, x)} = ${t_}로 치환 → ${t_}의 범위 → ${x}의 범위`);
      }
      const p = R.int(1, 4), q = R.int(2, 4); const xs = range(-60, 60).filter(v => v * v - p * v > 0 && v * v - p * v <= 2 ** q);
      return res(`부등식 ${lg(2, `(${polyX([1, -p, 0])})`)} ≤ ${q}를 만족시키는 정수 ${x}의 개수는?`.replace(/(\d)를/, (s, d) => d + ('013678'.includes(d) ? '을' : '를')), xs.length, [xs.length + 1, xs.length + 2, xs.length - 1, 2 ** q], `진수: ${x}(${xm(p)}) &gt; 0 → ${x} &lt; 0 또는 ${x} &gt; ${p}<br>${polyX([1, -p, 0])} ≤ ${2 ** q}<br>정수 ${x}: ${xs.map(num).join(', ')} → ${xs.length}개`, TIP);
    },
    // 로그의 크기 비교
    { min: 1, max: 4, f: (R, L) => {
      const mk = () => {
        const t = L === 1 ? R.pick([0, 0, 1]) : R.int(0, 4); const m = R.int(3, 30);
        if (t === 0) return [lg(2, m), Math.log2(m), lg(2, m)];
        if (t === 1) { const kk = R.int(1, 4); return [String(kk), kk, lg(2, 2 ** kk)]; }
        if (t === 2) return [lg(4, m), Math.log2(m) / 2, lg(2, CM.sqrt(m))];
        if (t === 3) return [lg(8, m), Math.log2(m) / 3, lg(2, rt(3, m))];
        return [lgI(2, fr(1, m)), Math.log2(m), lg(2, m)];
      };
      let its; for (let tr = 0; tr < 100; tr++) { its = []; while (its.length < 5) { const c = mk(); if (its.every(t => Math.abs(t[1] - c[1]) > 0.03)) its.push(c); } break; }
      const big = R.chance(.5); const A = its.slice().sort((p, q) => (big ? q[1] - p[1] : p[1] - q[1]))[0];
      return { q: `다음 중 가장 ${big ? '큰' : '작은'} 수는?`, a: A[0], d: its.filter(t => t !== A).map(t => t[0]), order: false, e: `밑을 2로: ${its.map(t => (t[0] === t[2] ? t[0] : `${t[0]} = ${t[2]}`)).join(', ')}<br>진수가 가장 ${big ? '큰' : '작은'} 것: ${A[0]}`, t: `${lg(sup(a, n_), b)} = ${lg(a, `<sup>${n_}</sup>√${b}`)}, ${lgI('<i>a</i>', b)} = −${lg(a, b)} → 밑을 같게 하여 진수 비교` };
    } },
    // 역함수
    { min: 2, max: 5, f: (R, L) => {
      const TIP = `${y} = ${sup(a, x)} ⇔ ${x} = ${lg(a, y)}: 지수함수와 로그함수는 서로 역함수, <i>g</i>(<i>p</i>) = <i>q</i> ⇔ <i>f</i>(<i>q</i>) = <i>p</i>`;
      const c = R.pick([2, 3]); const gg = '<i>g</i>';
      if (L === 2) { const m = R.int(2, c === 2 ? 5 : 3);
        if (R.chance(.5)) return res(`함수 ${y} = ${sup(c, x)}의 역함수를 ${y} = ${gg}(${x})라 할 때, ${gg}(${c ** m})의 값은?`, m, [c ** m / c, c * m, m + 1, c ** (m + 1)].filter(Number.isInteger), `${gg}(${x}) = ${lg(c, x)}<br>${gg}(${c ** m}) = ${lg(c, c ** m)} = ${m}`, TIP);
        return res(`함수 ${y} = ${lg(c, x)}의 역함수를 ${y} = ${gg}(${x})라 할 때, ${gg}(${m})의 값은?`, c ** m, [c * m, m, m ** c, c ** (m - 1)], `${gg}(${x}) = ${sup(c, x)}<br>${gg}(${m}) = ${sup(c, m)} = ${c ** m}`, TIP); }
      if (L === 3) { const p = R.nz(-4, 4), m = R.int(1, 3); const v = c ** m + p;
        return res(`함수 ${y} = ${lg(c, `(${xm(p)})`)}의 역함수를 ${y} = ${gg}(${x})라 할 때, ${gg}(${m})의 값은?`, v, [c ** m - p, c * m + p, m + p, c ** (m + p), v + 1], `${x} = ${lg(c, `(${xm(p)})`).replace(x, y)} ⇔ ${y} = ${sup(c, x)} ${p < 0 ? '−' : '+'} ${Math.abs(p)}<br>${gg}(${m}) = ${c ** m} ${p < 0 ? '−' : '+'} ${Math.abs(p)} = ${num(v)}`, TIP); }
      if (L === 4) { const p = R.nz(-3, 3), q = R.nz(-4, 4), m = R.int(1, 3); const v = m + p;
        return res(`함수 ${fx} = ${expF(c, p, q)}의 역함수를 ${gg}(${x})라 할 때, ${gg}(${num(q + c ** m)})의 값은?`, v, [m - p, c ** m + p, m + q, m, v + q], `${gg}(${x}) = ${logF(c, q, p)}<br>${gg}(${num(q + c ** m)}) = ${lg(c, c ** m)} ${p < 0 ? '−' : '+'} ${Math.abs(p)} = ${num(v)}`, TIP); }
      const a0 = R.int(2, 4), b0 = R.nz(-5, 5); const v1 = a0 * a0 + b0, v2 = a0 ** 3 + b0; const v = a0 + b0;
      return res(`함수 ${fx} = ${sup(a, x)} + ${b} (${a} &gt; 0, ${a} ≠ 1)의 역함수 ${gg}(${x})에 대하여 ${gg}(${num(v1)}) = 2, ${gg}(${num(v2)}) = 3일 때, ${a} + ${b}의 값은?`, v, [a0 - b0, v1, a0 * b0, a0 + b0 + 1, -v], `<i>f</i>(2) = ${num(v1)}, <i>f</i>(3) = ${num(v2)} → ${sup(a, 3)} − ${sup(a, 2)} = ${v2 - v1}<br>${a} = ${a0}, ${b} = ${num(b0)}<br>${a} + ${b} = ${num(v)}`, TIP);
    } },
    // 로그함수의 성질
    { min: 1, max: 3, f: (R, L) => {
      const lx = lg(a, x), ax = sup(a, x);
      const T = [[`그래프는 점 (1, 0)을 지난다.`, `${lg(a, 1)} = 0`], [`정의역은 양의 실수 전체의 집합이다.`, `진수 ${x} &gt; 0`], [`그래프의 점근선은 ${y}축이다.`, `${x}가 0에 가까워지면 그래프가 ${y}축에 가까워진다`], [`${a} &gt; 1이면 ${x}의 값이 증가할 때 ${y}의 값도 증가한다.`, `밑이 1보다 크면 증가함수`], [`${y} = ${ax}의 그래프와 직선 ${y} = ${x}에 대하여 대칭이다.`, `서로 역함수`], [`치역은 실수 전체의 집합이다.`, `${y}는 모든 실수 값을 가진다`]];
      const F = [[`그래프는 점 (0, 1)을 지난다.`, `${x} = 0은 정의역에 없다`], [`정의역은 실수 전체의 집합이다.`, `정의역은 양의 실수 전체`], [`그래프의 점근선은 ${x}축이다.`, `점근선은 ${y}축`], [`0 &lt; ${a} &lt; 1이면 ${x}의 값이 증가할 때 ${y}의 값도 증가한다.`, `밑이 1보다 작으면 감소함수`], [`${y} = ${ax}의 그래프와 ${y}축에 대하여 대칭이다.`, `직선 ${y} = ${x}에 대하여 대칭`], [`치역은 양의 실수 전체의 집합이다.`, `치역은 실수 전체`]];
      const r = TF(R, `함수 ${y} = ${lx} (${a} &gt; 0, ${a} ≠ 1)에 대한 설명으로`, T, F, R.chance(.4)); r.t = `${y} = ${lx}: 점 (1, 0)을 지나고, 점근선은 ${y}축, ${y} = ${ax}와 직선 ${y} = ${x}에 대하여 대칭`; return r;
    } },
  ];

  /* ===== 5. 삼각함수의 뜻 ===== */
  const toQs = v => { for (let d = 1; d <= 12; d++) { const n = Math.round(v * d); if (Math.abs(n - v * d) < 1e-9) return [n, d]; } return null; };
  const trig = (f, ang) => (f === 'sin' ? Math.sin(ang) : f === 'cos' ? Math.cos(ang) : Math.tan(ang));
  const dec2 = (v, m) => (toQs(v) ? [v, 0] : [0, v / Math.sqrt(m)]);
  const add2 = (u, v) => [u[0] + v[0], u[1] + v[1]];
  const mul2 = (u, v, m) => [u[0] * v[0] + u[1] * v[1] * m, u[0] * v[1] + u[1] * v[0]];
  const rq = (u, m) => {
    const A = toQ(u[0]), B = toQ(u[1]);
    if (Math.abs(u[1]) < 1e-9) return frac(A[0], A[1]);
    const D = lcm(A[1], B[1]); const an = A[0] * D / A[1], bn = B[0] * D / B[1];
    const rs = (Math.abs(bn) === 1 ? '' : Math.abs(bn)) + CM.sqrt(m);
    if (Math.abs(an) < 1e-9) return (bn < 0 ? '−' : '') + (D === 1 ? rs : fr(rs, D));
    const top = `${num(an)} ${bn < 0 ? '−' : '+'} ${rs}`; return D === 1 ? top : fr(top, D);
  };
  const angS = (kk, D) => { const s = piS(kk, D); return kk < 0 ? `(${s})` : s; };
  const TRIPLES = [[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25]];
  const QN = ['제1사분면', '제2사분면', '제3사분면', '제4사분면', '어느 사분면에도 속하지 않는다'];
  const U5 = [
    // 호도법
    { min: 1, max: 3, f: (R, L) => {
      const TIP = `180° = π (라디안), 1° = ${fr('π', 180)}, ${x}° = ${x} × ${fr('π', 180)}`;
      const degs = L === 1 ? [30, 45, 60, 90, 120, 135, 150, 180] : L === 2 ? [210, 225, 240, 270, 300, 315, 330, 360, 120, 150] : [-30, -45, -60, -120, -135, 390, 405, 420, 450, 510, 540, 720];
      const d = R.pick(degs);
      if (L === 2 || (L === 3 && R.chance(.5))) {
        const ds = [d + 30, d - 30, 180 - d, d + 90, 2 * d, d / 2].filter(v => v !== d && Number.isInteger(v)).map(v => `${num(v)}°`);
        return { q: `${piS(d, 180)}를 육십분법으로 나타내면?`.replace(/π를/, 'π를'), a: `${num(d)}°`, d: ds, order: false, e: `${piS(d, 180)} × ${fr('180°', 'π')}<br>= ${num(d)}°`, t: TIP };
      }
      const alts = [d + 30, d - 30, d + 45, d * 2, d / 2, 180 - d].filter(v => v !== d && v !== 0).map(v => v * Math.PI / 180);
      return resPi(`${num(d)}°를 호도법으로 나타내면?`, d * Math.PI / 180, alts, `${num(d)}° = ${num(d)} × ${fr('π', 180)}<br>= ${piS(d, 180)}`, TIP);
    } },
    // 부채꼴의 호의 길이와 넓이
    { min: 2, max: 5, f: (R, L) => {
      const TIP = `반지름 <i>r</i>, 중심각 θ(라디안): 호의 길이 <i>l</i> = <i>r</i>θ, 넓이 <i>S</i> = ${fr(1, 2)}<i>r</i><sup>2</sup>θ = ${fr(1, 2)}<i>rl</i>`;
      const r = R.int(2, 9); const [kk, D] = R.pick([[1, 6], [1, 4], [1, 3], [1, 2], [2, 3], [3, 4], [5, 6], [5, 4], [4, 3]]); const thS = piS(kk, D);
      if (L === 2) { const v = r * kk * Math.PI / D;
        return resPi(`반지름의 길이가 ${r}이고 중심각의 크기가 ${thS}인 부채꼴의 호의 길이는?`, v, [v * 2, v / 2, r * r * kk * Math.PI / (2 * D), r * Math.PI, v + Math.PI], `<i>l</i> = <i>r</i>θ = ${r} × ${thS}<br>= ${piF(v)}`, TIP); }
      if (L === 3) { const v = r * r * kk * Math.PI / (2 * D);
        return resPi(`반지름의 길이가 ${r}이고 중심각의 크기가 ${thS}인 부채꼴의 넓이는?`, v, [v * 2, r * kk * Math.PI / D, v / 2, r * r * Math.PI, v + Math.PI], `<i>S</i> = ${fr(1, 2)}<i>r</i><sup>2</sup>θ = ${fr(1, 2)} × ${r * r} × ${thS}<br>= ${piF(v)}`, TIP); }
      if (L === 4) {
        const rr = R.int(2, 10), l = R.int(2, 12);
        if (R.chance(.5)) { const v = rr * l / 2; return res(`반지름의 길이가 ${rr}, 호의 길이가 ${l}인 부채꼴의 넓이는?`, v, [rr * l, l * l / 2, rr * rr / 2, v + rr, rr + l], `<i>S</i> = ${fr(1, 2)}<i>rl</i><br>= ${fr(1, 2)} × ${rr} × ${l} = ${fq(v)}`, TIP); }
        const S = rr * l / 2; const v = l / rr; return res(`호의 길이가 ${l}, 넓이가 ${fq(S)}인 부채꼴의 중심각의 크기는? (단, 라디안)`, v, [rr / l, 2 * l / rr, l / (2 * rr), rr, l], `<i>S</i> = ${fr(1, 2)}<i>rl</i> → ${fq(S)} = ${fr(1, 2)} × <i>r</i> × ${l} → <i>r</i> = ${rr}<br>θ = ${fr('<i>l</i>', '<i>r</i>')} = ${fq(v)}`, TIP);
      }
      const P = 4 * R.int(2, 6);
      if (R.chance(.6)) { const v = P * P / 16; return res(`둘레의 길이가 ${P}인 부채꼴의 넓이의 최댓값은?`, v, [P * P / 8, P * P / 4, P / 2, v / 2, v + P / 4], `반지름 <i>r</i>: <i>l</i> = ${P} − 2<i>r</i>, <i>S</i> = ${fr(1, 2)}<i>r</i>(${P} − 2<i>r</i>) = −(<i>r</i> − ${P / 4})<sup>2</sup> + ${v}<br><i>r</i> = ${P / 4}일 때 최댓값 ${v}`, `${TIP}, 둘레 = 2<i>r</i> + <i>l</i>`); }
      return res(`둘레의 길이가 ${P}인 부채꼴의 넓이가 최대일 때, 중심각의 크기는? (단, 라디안)`, 2, [1, 4, P / 4, 1 / 2, 3], `<i>S</i> = ${fr(1, 2)}<i>r</i>(${P} − 2<i>r</i>) → <i>r</i> = ${P / 4}일 때 최대, <i>l</i> = ${P / 2}<br>θ = ${fr('<i>l</i>', '<i>r</i>')} = ${P / 2} ÷ ${P / 4} = 2`, `${TIP}, 둘레 = 2<i>r</i> + <i>l</i>`);
    } },
    // 일반각과 사분면
    (R, L) => {
      const TIP = `일반각: 360°×${n_} + ${al}, 호도법 2${n_}π + ${al} (${n_}은 정수) → ${al}로 사분면 판단`;
      if (L <= 2) {
        let dg, alp; if (L === 1) { dg = R.int(370, 1000); if (dg % 90 === 0) dg += 10; } else { dg = -R.int(30, 700); if (dg % 90 === 0) dg -= 15; }
        alp = ((dg % 360) + 360) % 360; const nn = (dg - alp) / 360;
        const ds = [360 - alp, alp + 180 > 359 ? alp - 180 : alp + 180, Math.abs(dg) % 360, alp + 90 > 359 ? alp - 90 : alp + 90, (alp + 10) % 360].filter(v => v !== alp).map(v => `${v}°`);
        return { q: `${num(dg)}°를 360°×${n_} + ${al} (${n_}은 정수, 0° ≤ ${al} &lt; 360°) 꼴로 나타낼 때, ${al}의 값은?`, a: `${alp}°`, d: ds, order: false, e: `${num(dg)}° = 360°×${paren1(nn)} + ${alp}°<br>${al} = ${alp}°`, t: TIP };
      }
      if (L === 3) {
        let kk, D; do { D = R.pick([3, 4, 6]); kk = R.sign() * R.int(D + 1, 5 * D); } while ((kk * 2) % D === 0);
        const red = ((kk % (2 * D)) + 2 * D) % (2 * D); const qd = Math.floor(red / (D / 2)); const qs = Math.floor(red * 2 / D);
        const qq = Math.floor((red / D) * 2); // 0..3
        return { q: `${piS(kk, D)}는 제 몇 사분면의 각인가?`, a: QN[qq], d: QN.filter((_, i) => i !== qq), order: false, e: `${piS(kk, D)} = 2π×${paren1((kk - red) / (2 * D))} + ${piS(red, D)}<br>${piS(red, D)}는 ${QN[qq]}의 각`, t: TIP };
      }
      const kk = R.int(3, 9); const ty = R.int(0, 3);
      const nm = ['일치하는', `${x}축에 대하여 대칭인`, `원점에 대하여 대칭인`, `${y}축에 대하여 대칭인`][ty];
      const eq = [`${kk}θ − θ = 2${n_}π`, `${kk}θ + θ = 2${n_}π`, `${kk}θ − θ = (2${n_} + 1)π`, `${kk}θ + θ = (2${n_} + 1)π`][ty];
      if (L === 4) { const cnt = [kk - 2, kk, kk - 1, kk + 1][ty];
        return res(`0 &lt; θ &lt; 2π일 때, 각 θ를 나타내는 동경과 각 ${kk}θ를 나타내는 동경이 ${nm} θ의 개수는?`, cnt, [cnt + 1, cnt - 1, kk, 2 * kk, cnt + 2], `${eq} (${n_}은 정수)<br>0 &lt; θ &lt; 2π를 만족시키는 θ: ${cnt}개`, `동경 일치: ${k}θ − θ = 2${n_}π, ${x}축 대칭: ${k}θ + θ = 2${n_}π, 원점 대칭: ${k}θ − θ = (2${n_} + 1)π`); }
      const ths = []; for (let n = 0; n < 100; n++) { const v = [2 * n / (kk - 1), 2 * n / (kk + 1), (2 * n + 1) / (kk - 1), (2 * n + 1) / (kk + 1)][ty]; if (v > 0 && v < 2 - 1e-9) ths.push(v); }
      const S = ths.reduce((s, v) => s + v, 0) * Math.PI;
      return resPi(`0 &lt; θ &lt; 2π일 때, 각 θ를 나타내는 동경과 각 ${kk}θ를 나타내는 동경이 ${nm} 모든 θ의 값의 합은?`, S, [S + Math.PI, S - Math.PI, S * 2, S / 2, S + 2 * Math.PI], `${eq} → θ = ${ths.slice(0, 3).map(v => piF(v * Math.PI)).join(', ')}${ths.length > 3 ? ', …' : ''}<br>모든 θ의 합: ${piF(S)}`, `동경 일치: ${k}θ − θ = 2${n_}π, ${x}축 대칭: ${k}θ + θ = 2${n_}π, 원점 대칭: ${k}θ − θ = (2${n_} + 1)π`);
    },
    // 삼각함수의 값
    (R, L) => {
      const D = R.pick([6, 4]); const m = D === 4 ? 2 : 3;
      const pickAng = (lo, hi) => { let kk; do { kk = R.int(lo, hi); } while (kk % (D / 2) === 0 || (kk === 0)); return kk; };
      const fs = ['sin', 'cos', 'tan'];
      const term = (f, kk) => ({ f, kk, v: dec2(trig(f, kk * Math.PI / D), m), s: `${f} ${angS(kk, D)}` });
      const TIP1 = `sin ${piS(1, 6)} = ${fr(1, 2)}, sin ${piS(1, 4)} = ${fr(CM.sqrt(2), 2)}, sin ${piS(1, 3)} = ${fr(CM.sqrt(3), 2)}, tan ${piS(1, 6)} = ${fr(CM.sqrt(3), 3)}, tan ${piS(1, 3)} = ${CM.sqrt(3)}`;
      const TIP2 = `sin(π − θ) = sin θ, cos(π − θ) = −cos θ, sin(π + θ) = −sin θ, tan(π + θ) = tan θ, sin(2${n_}π + θ) = sin θ`;
      let ts, val, expr;
      if (L <= 2) { const kk = L === 1 ? pickAng(1, D / 2 - 1) : pickAng(-D, 2 * D - 1); const t0 = term(R.pick(fs), kk); ts = [t0]; val = t0.v; expr = t0.s; }
      else if (L === 3) { ts = [term(R.pick(fs), pickAng(1, 2 * D - 1)), term(R.pick(fs), pickAng(1, 2 * D - 1))]; val = add2(ts[0].v, ts[1].v); expr = `${ts[0].s} + ${ts[1].s}`; }
      else { const span = L === 4 ? [-D, 2 * D - 1] : [-4 * D, 6 * D]; ts = [0, 1, 2].map(() => term(R.pick(fs), pickAng(...span))); val = add2(mul2(ts[0].v, ts[1].v, m), ts[2].v); expr = `${ts[0].s} × ${ts[1].s} + ${ts[2].s}`; }
      const alts = [[-val[0], val[1]], [val[0], -val[1]], [-val[0], -val[1]]];
      if (ts.length === 1) { alts.push([0, 1 / m], [1 / 2, 0], [0, 1 / 2], [-1 / 2, 0], [0, -1 / 2], [1, 0]); }
      else if (ts.length === 2) { alts.push(add2(ts[0].v, [-ts[1].v[0], -ts[1].v[1]]), add2([-ts[0].v[0], -ts[0].v[1]], ts[1].v)); }
      else { alts.push(add2(mul2(ts[0].v, ts[1].v, m), [-ts[2].v[0], -ts[2].v[1]]), add2([-mul2(ts[0].v, ts[1].v, m)[0], -mul2(ts[0].v, ts[1].v, m)[1]], ts[2].v), add2(ts[0].v, ts[2].v)); }
      alts.push([val[0] + 1, val[1]], [val[0] + 1 / 2, val[1]]);
      return { q: `${expr}의 값은?`, a: rq(val, m), d: alts.map(u => rq(u, m)), order: false, e: `${ts.map(t => `${t.s} = ${rq(t.v, m)}`).join(', ')}<br>(주어진 식) = ${rq(val, m)}`, t: L === 1 ? TIP1 : TIP2 };
    },
    // 삼각함수 사이의 관계
    (R, L) => {
      const TIP = `sin<sup>2</sup>θ + cos<sup>2</sup>θ = 1, tan θ = ${fr('sin θ', 'cos θ')}`;
      if (L <= 2) {
        const [p, q, r] = R.pick(TRIPLES); const sw = R.chance(.5); const sv = sw ? q : p, cv = sw ? p : q;
        const quad = L === 1 ? 1 : R.int(2, 4); const ss = quad <= 2 ? 1 : -1, cs = quad === 1 || quad === 4 ? 1 : -1;
        const qn = ['', '0 &lt; θ &lt; π/2', 'π/2 &lt; θ &lt; π', 'π &lt; θ &lt; 3π/2', '3π/2 &lt; θ &lt; 2π'][quad].replace(/π\/2/g, fr('π', 2)).replace('3' + fr('π', 2), fr('3π', 2));
        const giveSin = R.chance(.5);
        if (L === 1) { const v = giveSin ? cs * cv / r : ss * sv / r;
          return res(`${qn}이고 ${giveSin ? 'sin' : 'cos'} θ = ${fq(giveSin ? ss * sv / r : cs * cv / r)}일 때, ${giveSin ? 'cos' : 'sin'} θ의 값은?`, v, [-v, (giveSin ? sv : cv) / r, (giveSin ? cv : sv) / (giveSin ? sv : cv), r / (giveSin ? cv : sv), 1 - (giveSin ? sv : cv) / r], `${giveSin ? 'cos' : 'sin'}<sup>2</sup>θ = 1 − (${fq(giveSin ? sv / r : cv / r)})<sup>2</sup> = ${fq(((giveSin ? cv : sv) / r) ** 2)}<br>제1사분면 → ${giveSin ? 'cos' : 'sin'} θ = ${fq(v)}`, TIP); }
        const tv = (ss * sv) / (cs * cv);
        return res(`${qn}이고 ${giveSin ? 'sin' : 'cos'} θ = ${fq(giveSin ? ss * sv / r : cs * cv / r)}일 때, tan θ의 값은?`, tv, [-tv, 1 / tv, -1 / tv, ss * sv / r, cs * cv / r], `${giveSin ? `cos θ = ${fq(cs * cv / r)}` : `sin θ = ${fq(ss * sv / r)}`} (${QN[quad - 1]})<br>tan θ = ${fr('sin θ', 'cos θ')} = ${fq(tv)}`, TIP);
      }
      const sPool = [[1, 2], [1, 3], [2, 3], [1, 4], [3, 4], [1, 5], [-1, 2], [-1, 3], [-2, 3]];
      const [sn, sd] = R.pick(sPool); const s = sn / sd; const P = (s * s - 1) / 2;
      if (L === 3) {
        if (R.chance(.5)) return res(`sin θ + cos θ = ${fq(s)}일 때, sin θ cos θ의 값은?`, P, [-P, (s * s + 1) / 2, s * s - 1, (1 - s) / 2, s / 2], `(sin θ + cos θ)<sup>2</sup> = 1 + 2sin θ cos θ = ${fq(s * s)}<br>sin θ cos θ = ${fq(P)}`, `(sin θ ± cos θ)<sup>2</sup> = 1 ± 2sin θ cos θ`);
        const Q = (1 - s * s) / 2; return res(`sin θ − cos θ = ${fq(s)}일 때, sin θ cos θ의 값은?`, Q, [-Q, (s * s + 1) / 2, 1 - s * s, s / 2, (s - 1) / 2], `(sin θ − cos θ)<sup>2</sup> = 1 − 2sin θ cos θ = ${fq(s * s)}<br>sin θ cos θ = ${fq(Q)}`, `(sin θ ± cos θ)<sup>2</sup> = 1 ± 2sin θ cos θ`);
      }
      if (L === 4) {
        if (R.chance(.5)) { const v = s * (1 - P); return res(`sin θ + cos θ = ${fq(s)}일 때, sin<sup>3</sup>θ + cos<sup>3</sup>θ의 값은?`, v, [s * (1 + P), s ** 3, s * (1 - 3 * P), s - P, -v], `sin θ cos θ = ${fq(P)}<br>sin<sup>3</sup>θ + cos<sup>3</sup>θ = (sin θ + cos θ)(1 − sin θ cos θ) = ${fq(v)}`, `<i>p</i><sup>3</sup> + <i>q</i><sup>3</sup> = (<i>p</i> + <i>q</i>)(<i>p</i><sup>2</sup> − <i>pq</i> + <i>q</i><sup>2</sup>), sin<sup>2</sup>θ + cos<sup>2</sup>θ = 1`); }
        const v = 1 / P; return res(`sin θ + cos θ = ${fq(s)}일 때, tan θ + ${fr(1, 'tan θ')}의 값은?`, v, [-v, P, 2 / P, 1 / (2 * P), s / P], `sin θ cos θ = ${fq(P)}<br>tan θ + ${fr(1, 'tan θ')} = ${fr('sin<sup>2</sup>θ + cos<sup>2</sup>θ', 'sin θ cos θ')} = ${fq(v)}`, `tan θ + ${fr(1, 'tan θ')} = ${fr(1, 'sin θ cos θ')}`);
      }
      const [pn, qd] = R.pick([[1, 2], [1, 3], [2, 3], [1, 4], [3, 4], [1, 5], [2, 5], [-1, 2], [-1, 3], [-1, 4]]);
      const Nn = 2 * qd * qd - pn * pn; const sq = (N0, d0) => { const [kq, mq] = CM.simpSqrt(N0); const g = gcd(kq, d0); const k2 = kq / g, d2 = d0 / g; const core = CM.rootStr(k2, mq); return d2 === 1 ? core : fr(core, d2); };
      const ans = sq(Nn, qd);
      return { q: `${fr('π', 2)} &lt; θ &lt; π이고 sin θ + cos θ = ${fq(pn / qd)}일 때, sin θ − cos θ의 값은?`, a: ans, d: ['−' + ans, sq(qd * qd - pn * pn, qd), sq(Nn, 2 * qd), sq(qd * qd + pn * pn, qd), sq(2 * qd * qd + pn * pn, qd)], order: false, e: `(sin θ − cos θ)<sup>2</sup> = 2 − (sin θ + cos θ)<sup>2</sup> = ${fq(Nn / (qd * qd))}<br>sin θ &gt; 0, cos θ &lt; 0 → sin θ − cos θ = ${ans}`, t: `(sin θ + cos θ)<sup>2</sup> + (sin θ − cos θ)<sup>2</sup> = 2, 사분면으로 부호 결정` };
    },
    // 부호와 사분면
    { min: 1, max: 3, f: (R, L) => {
      const sg = [[1, 1, 1], [1, -1, -1], [-1, -1, 1], [-1, 1, -1]]; // sin, cos, tan
      const ex_ = L === 1 ? [['sin θ', q => sg[q][0]], ['cos θ', q => sg[q][1]]] : L === 2 ? [['sin θ', q => sg[q][0]], ['cos θ', q => sg[q][1]], ['tan θ', q => sg[q][2]]] : [['sin θ cos θ', q => sg[q][0] * sg[q][1]], ['sin θ tan θ', q => sg[q][0] * sg[q][2]], ['cos θ tan θ', q => sg[q][1] * sg[q][2]], ['sin θ', q => sg[q][0]], ['tan θ', q => sg[q][2]]];
      for (let tr = 0; tr < 50; tr++) {
        const q = R.int(0, 3); const [e1, e2] = R.sample(ex_, 2);
        const okQ = [0, 1, 2, 3].filter(z => e1[1](z) === e1[1](q) && e2[1](z) === e2[1](q)); if (okQ.length !== 1) continue;
        const cond = e => `${e[0]} ${e[1](q) > 0 ? '&gt;' : '&lt;'} 0`;
        return { q: `${cond(e1)}, ${cond(e2)}을 만족시키는 θ는 제 몇 사분면의 각인가?`, a: QN[q], d: QN.filter((_, i) => i !== q), order: false, e: `각 사분면의 부호 (sin, cos, tan): 1(+, +, +), 2(+, −, −), 3(−, −, +), 4(−, +, −)<br>두 조건을 모두 만족: ${QN[q]}`, t: `양수인 삼각함수: 제1사분면 모두, 제2사분면 sin, 제3사분면 tan, 제4사분면 cos (얼–싸–안–코)` };
      }
      throw new Error('retry');
    } },
    // 동경 위의 점
    (R, L) => {
      const TIP = `동경 위의 점 P(${x}, ${y}), <i>r</i> = OP = ${CM.sqrt(`${x}<sup>2</sup> + ${y}<sup>2</sup>`)}: sin θ = ${fr(y, '<i>r</i>')}, cos θ = ${fr(x, '<i>r</i>')}, tan θ = ${fr(y, x)}`;
      if (L <= 3) {
        const [p, q, r] = R.pick(TRIPLES); const sw = R.chance(.5); let X = sw ? q : p, Y = sw ? p : q;
        if (L >= 2) { X *= R.sign(); Y *= R.sign(); }
        const head = `원점 O와 점 P(${num(X)}, ${num(Y)})에 대하여 동경 OP가 나타내는 각을 θ라 할 때,`; const e0 = `OP = ${CM.sqrt(`${X * X} + ${Y * Y}`)} = ${r}`;
        if (L === 1) { const f = R.pick(['sin', 'cos']); const v = (f === 'sin' ? Y : X) / r;
          return res(`${head} ${f} θ의 값은?`, v, [(f === 'sin' ? X : Y) / r, Y / X, X / Y, r / (f === 'sin' ? Y : X), -v], `${e0}<br>${f} θ = ${fr(f === 'sin' ? y : x, '<i>r</i>')} = ${fq(v)}`, TIP); }
        if (L === 2) { const f = R.pick(['cos', 'tan', 'sin']); const v = f === 'sin' ? Y / r : f === 'cos' ? X / r : Y / X;
          return res(`${head} ${f} θ의 값은?`, v, [-v, f === 'tan' ? X / Y : Y / X, f === 'sin' ? X / r : Y / r, f === 'tan' ? Y / r : r / X, 1 / v], `${e0}<br>${f} θ = ${fq(v)}`, TIP); }
        const v = (X + Y) / r; return res(`${head} sin θ + cos θ의 값은?`, v, [(Y - X) / r, (X - Y) / r, -v, (X * Y) / (r * r), Y / X + 1], `${e0}, sin θ = ${fq(Y / r)}, cos θ = ${fq(X / r)}<br>sin θ + cos θ = ${fq(v)}`, TIP);
      }
      let X, Y; do { X = R.nz(-4, 4); Y = R.nz(-4, 4); } while (Number.isInteger(Math.sqrt(X * X + Y * Y)) || Math.abs(X) === Math.abs(Y));
      const r2 = X * X + Y * Y; const head = `원점 O와 점 P(${num(X)}, ${num(Y)})에 대하여 동경 OP가 나타내는 각을 θ라 할 때,`;
      if (L === 4) { const v = X * Y / r2; return res(`${head} sin θ cos θ의 값은?`, v, [-v, X * Y / Math.sqrt(r2) > 0 ? (X * Y) / (2 * r2) : -(X * Y) / (2 * r2), Y / X, 2 * v, X * Y], `OP = ${CM.sqrt(r2)}, sin θ = ${fr(num(Y), CM.sqrt(r2))}, cos θ = ${fr(num(X), CM.sqrt(r2))}<br>sin θ cos θ = ${fq(v)}`, TIP); }
      const v = 1 - 2 * X * Y / r2; return res(`${head} (sin θ − cos θ)<sup>2</sup>의 값은?`, v, [1 + 2 * X * Y / r2, 2 * X * Y / r2, ((Y - X) ** 2) / r2 + 1, 1, -v], `sin θ cos θ = ${fr(num(X * Y), r2)}<br>(sin θ − cos θ)<sup>2</sup> = 1 − 2sin θ cos θ = ${fq(v)}`, `${TIP}, (sin θ − cos θ)<sup>2</sup> = 1 − 2sin θ cos θ`);
    },
  ];
  function paren1(v) { return v < 0 ? `(${num(v)})` : num(v); }

  /* ===== 6. 삼각함수의 그래프 ===== */
  const PI = Math.PI;
  const bx = bb => (bb === 1 ? x : Number.isInteger(bb) ? `${bb}${x}` : fr(x, Math.round(1 / bb)));
  const lin = (f, A, bb, C) => `${A === 1 ? '' : A === -1 ? '−' : num(A)}${f} ${bx(bb)}${C ? ` ${C < 0 ? '−' : '+'} ${Math.abs(C)}` : ''}`;
  const TIP_PER = `${y} = ${a} sin <i>b</i>${x} + <i>c</i>, ${y} = ${a} cos <i>b</i>${x} + <i>c</i>: 주기 ${fr('2π', '|<i>b</i>|')}, 최댓값 |${a}| + <i>c</i>, 최솟값 −|${a}| + <i>c</i> / ${y} = tan <i>b</i>${x}: 주기 ${fr('π', '|<i>b</i>|')}`;
  const sv = v => (toQs(v) ? fq(v) : Math.abs(v * v - 0.5) < 1e-9 ? rq([0, v / Math.SQRT2], 2) : rq([0, v / Math.sqrt(3)], 3));
  const U6 = [
    // 주기
    (R, L) => {
      const f = R.pick(['sin', 'cos']);
      if (L === 1) { const bb = R.int(2, 4); const v = 2 * PI / bb; return resPi(`함수 ${y} = ${f} ${bb}${x}의 주기는?`, v, [PI / bb, 2 * PI * bb, PI * bb, 2 * PI, PI], `주기 = ${fr('2π', bb)}<br>= ${piF(v)}`, TIP_PER); }
      if (L === 2) { const bb = R.int(2, 4), A = R.nz(-4, 4), C = R.nz(-3, 3); const v = 2 * PI * bb; return resPi(`함수 ${y} = ${lin(f, A, 1 / bb, C)}의 주기는?`, v, [PI * bb, 2 * PI / bb, PI / bb, 2 * PI, 4 * PI * bb], `${x}의 계수 ${fr(1, bb)} → 주기 = 2π ÷ ${fr(1, bb)}<br>= ${piF(v)}`, TIP_PER); }
      if (L === 3) {
        if (R.chance(.5)) { const bb = R.int(2, 5); const v = PI / bb; return resPi(`함수 ${y} = tan ${bb}${x}의 주기는?`, v, [2 * PI / bb, PI * bb, PI, 2 * PI * bb, PI / (2 * bb)], `tan의 주기 = ${fr('π', '|<i>b</i>|')}<br>= ${fr('π', bb)}`, TIP_PER); }
        const bb = R.int(2, 6); const T = R.pick(['sin', 'cos', 'tan']); const v = T === 'tan' ? bb : 2 * bb;
        return res(`함수 ${y} = ${T} ${fr(`π${x}`, bb)}의 주기는?`, v, [T === 'tan' ? 2 * bb : bb, bb / 2, 2 * bb + 1, bb * bb, 4 * bb], `${x}의 계수 ${fr('π', bb)} → 주기 = ${T === 'tan' ? 'π' : '2π'} ÷ ${fr('π', bb)}<br>= ${v}`, TIP_PER);
      }
      if (L === 4) { const bb = R.int(2, 4); const T = R.pick(['sin', 'cos', 'tan']); const v = PI / bb; const A = R.int(1, 3), C = R.int(-2, 2);
        return resPi(`함수 ${y} = ${A === 1 ? '' : A}|${T} ${bb}${x}|${C ? ` ${C < 0 ? '−' : '+'} ${Math.abs(C)}` : ''}의 주기는?`, v, [2 * PI / bb, PI / (2 * bb), PI * bb, PI, 2 * PI], `${T} ${bb}${x}의 주기 ${piF((T === 'tan' ? 1 : 2) * PI / bb)}${T === 'tan' ? ', 절댓값을 씌워도 주기는 그대로' : ' → 절댓값을 씌우면 음수 부분이 접혀 올라가 주기가 절반'}<br>= ${piF(v)}`, `${y} = |sin <i>b</i>${x}|, |cos <i>b</i>${x}|의 주기 ${fr('π', '|<i>b</i>|')} (절반), ${y} = |tan <i>b</i>${x}|의 주기 ${fr('π', '|<i>b</i>|')}`); }
      const bb = R.int(2, 6); const T = R.pick(['sin', 'cos']); const A = R.int(2, 4), C = R.int(1, 3);
      return res(`함수 ${y} = |${A} ${T} ${fr(`π${x}`, bb)}| + ${C}의 주기는?`, bb, [2 * bb, bb / 2, 4 * bb, bb + C, A * bb], `${A} ${T} ${fr(`π${x}`, bb)}의 주기 = 2π ÷ ${fr('π', bb)} = ${2 * bb}<br>절댓값 → 주기 절반: ${bb}`, `${y} = |sin <i>b</i>${x}|, |cos <i>b</i>${x}|의 주기 ${fr('π', '|<i>b</i>|')}, 상수를 더해도 주기는 그대로`);
    },
    // 최대·최소
    (R, L) => {
      const f = R.pick(['sin', 'cos']);
      if (L <= 3) {
        const A = L === 1 ? R.int(2, 5) : R.nz(-5, 5) || 2, bb = L === 1 ? 1 : R.int(1, 4), C = R.nz(-4, 4); const Mx = Math.abs(A) + C, mn = -Math.abs(A) + C;
        if (Math.abs(A) === 1) throw new Error('retry');
        const F = `${y} = ${lin(f, A, bb, C)}`;
        if (L <= 2) { const askMax = L === 1 ? R.chance(.6) : R.chance(.5); const v = askMax ? Mx : mn;
          return res(`함수 ${F}의 ${askMax ? '최댓값' : '최솟값'}은?`, v, [askMax ? mn : Mx, A + C, -A + C, Math.abs(A), C, v + bb], `−1 ≤ ${f} ${bx(bb)} ≤ 1 → ${num(mn)} ≤ ${y} ≤ ${num(Mx)}<br>${askMax ? '최댓값' : '최솟값'} ${num(v)}`, TIP_PER); }
        const t = R.chance(.5); const v = t ? Mx + mn : Mx - mn;
        return res(`함수 ${F}의 최댓값을 ${M_}, 최솟값을 <i>m</i>이라 할 때, ${t ? `${M_} + <i>m</i>` : `${M_} − <i>m</i>`}의 값은?`, v, [t ? Mx - mn : Mx + mn, Mx * mn, Mx, mn, v + 2], `${M_} = |${num(A)}| + ${paren1(C)} = ${num(Mx)}, <i>m</i> = −|${num(A)}| + ${paren1(C)} = ${num(mn)}<br>${t ? `${M_} + <i>m</i>` : `${M_} − <i>m</i>`} = ${num(v)}`, TIP_PER);
      }
      if (L === 4) {
        const A = R.int(2, 5), C = R.nz(-6, 6); const lo = C - A, hi = C + A; const Mx = Math.max(Math.abs(lo), Math.abs(hi)); const mn = lo <= 0 && hi >= 0 ? 0 : Math.min(Math.abs(lo), Math.abs(hi)); const v = Mx + mn;
        return res(`함수 ${y} = |${A} ${f} ${x} ${C < 0 ? '−' : '+'} ${Math.abs(C)}|의 최댓값과 최솟값의 합은?`, v, [Mx, Math.abs(hi) + Math.abs(lo) + 1, hi + lo, Mx - mn, 2 * A], `${num(lo)} ≤ ${A} ${f} ${x} ${C < 0 ? '−' : '+'} ${Math.abs(C)} ≤ ${num(hi)}<br>절댓값: 최댓값 ${Mx}, 최솟값 ${mn} → 합 ${v}`, `|<i>g</i>(${x})|의 최대·최소: <i>g</i>(${x})의 범위를 구한 뒤 절댓값을 씌운다 (0을 포함하면 최솟값 0)`);
      }
      const p = R.pick([-3, -2, -1, 1, 2, 3]), K = R.int(-3, 3); const sw = R.chance(.5); const g = sw ? 'sin' : 'cos', h = sw ? 'cos' : 'sin';
      const F = t => -t * t + p * t + 1 + K; const v0 = p / 2; const Mx = Math.abs(v0) <= 1 ? F(v0) : Math.max(F(-1), F(1)); const mn = Math.min(F(-1), F(1)); const v = Mx + mn;
      return res(`함수 ${y} = ${h}<sup>2</sup>${x} ${p < 0 ? '−' : '+'} ${Math.abs(p) === 1 ? '' : Math.abs(p)}${g} ${x}${K ? ` ${K < 0 ? '−' : '+'} ${Math.abs(K)}` : ''}의 최댓값과 최솟값의 합은?`, v, [Mx - mn, Mx, mn, F(-1) + F(1), v + 1], `${g} ${x} = ${t_} (−1 ≤ ${t_} ≤ 1): ${y} = ${polyX([-1, p, 1 + K], t_)}<br>최댓값 ${fq(Mx)}, 최솟값 ${fq(mn)} → 합 ${fq(v)}`, `${h}<sup>2</sup>${x} = 1 − ${g}<sup>2</sup>${x}로 바꾸고 ${g} ${x} = ${t_} (−1 ≤ ${t_} ≤ 1)로 치환`);
    },
    // 그래프에서 계수 정하기
    { min: 3, max: 5, f: (R, L) => {
      const A = R.int(1, 4), C = R.nz(-3, 3);
      if (L <= 4) {
        const bbs = L === 3 ? [1, 2, 3, 4] : [1 / 2, 1, 2, 3, 4]; const bb = R.pick(bbs); const f = L === 3 ? 'sin' : R.pick(['sin', 'cos']); const Mx = A + C, mn = C - A; const P = 2 * PI / bb;
        const v = A + bb + C;
        return res(`함수 ${y} = ${a} ${f} <i>b</i>${x} + <i>c</i>의 최댓값이 ${num(Mx)}, 최솟값이 ${num(mn)}, 주기가 ${piF(P)}일 때, 상수 ${a}, <i>b</i>, <i>c</i>에 대하여 ${a} + <i>b</i> + <i>c</i>의 값은? (단, ${a} &gt; 0, <i>b</i> &gt; 0)`, v, [A + 1 / bb + C, A + bb - C, 2 * A + bb + C, A * bb * C, Mx + bb], `${a} + <i>c</i> = ${num(Mx)}, −${a} + <i>c</i> = ${num(mn)} → ${a} = ${A}, <i>c</i> = ${num(C)}<br>${fr('2π', '<i>b</i>')} = ${piF(P)} → <i>b</i> = ${fq(bb)}<br>${a} + <i>b</i> + <i>c</i> = ${fq(v)}`, TIP_PER);
      }
      const bb = R.int(2, 4); const P = PI / bb; const Y = A + C; const v = A + bb + C;
      return res(`함수 ${y} = ${a} tan <i>b</i>${x} + <i>c</i>의 주기가 ${piF(P)}이고, 그래프가 두 점 (0, ${num(C)}), ${eul(`(${piF(PI / (4 * bb))}, ${num(Y)})`)} 지날 때, 상수 ${a}, <i>b</i>, <i>c</i>에 대하여 ${a} + <i>b</i> + <i>c</i>의 값은? (단, <i>b</i> &gt; 0)`, v, [A + 1 / bb + C, A + 2 * bb + C, A + bb - C, A * bb, Y + 2 * bb], `${fr('π', '<i>b</i>')} = ${piF(P)} → <i>b</i> = ${bb}, (0, ${num(C)}) → <i>c</i> = ${num(C)}<br>${a} tan ${fr('π', 4)} + ${paren1(C)} = ${num(Y)} → ${a} = ${A}<br>${a} + <i>b</i> + <i>c</i> = ${num(v)}`, `${y} = ${a} tan <i>b</i>${x} + <i>c</i>의 주기 ${fr('π', '|<i>b</i>|')}, tan ${fr('π', 4)} = 1`);
    } },
    // 삼각함수의 성질 (식 간단히)
    (R, L) => {
      const TIP = `sin(π ± θ) = ∓sin θ, cos(π ± θ) = −cos θ, sin(${fr('π', 2)} ± θ) = cos θ, cos(${fr('π', 2)} ± θ) = ∓sin θ, sin(−θ) = −sin θ, cos(−θ) = cos θ`;
      const S = kk => Math.round(Math.sin(kk * PI / 2)), Cc = kk => Math.round(Math.cos(kk * PI / 2));
      const angT = (kk, e) => (kk === 0 ? '−θ' : `${piS(kk, 2)} ${e > 0 ? '+' : '−'} θ`);
      const term = (f, kk, e) => ({ s: `${f}(${angT(kk, e)})`, c: f === 'sin' ? [e * Cc(kk), S(kk)] : [-e * S(kk), Cc(kk)] }); // [sinθ 계수, cosθ 계수]
      const rnd = (lo) => { const kk = R.int(lo, 4); const e = kk === 0 ? -1 : R.sign(); return [kk, e]; };
      const fmt = c => poly([[c[0], 'sin θ'], [c[1], 'cos θ']]);
      if (L <= 2) { const [kk, e] = rnd(L === 1 ? 1 : 0); const f = R.pick(['sin', 'cos']); const t = term(f, kk, e);
        const ans = fmt(t.c); return { q: `${t.s}와 같은 것은?`.replace(/\)와/, ')와'), a: ans, d: ['sin θ', '−sin θ', 'cos θ', '−cos θ', 'tan θ', '−tan θ'].filter(s => s !== ans), order: false, e: `${t.s}<br>= ${ans}`, t: TIP }; }
      if (L === 3) { const ts = [0, 1].map(() => { const [kk, e] = rnd(1); return term(R.pick(['sin', 'cos']), kk, e); }); const c = [ts[0].c[0] + ts[1].c[0], ts[0].c[1] + ts[1].c[1]];
        const cands = [[0, 0], [2, 0], [-2, 0], [0, 2], [0, -2], [1, 1], [1, -1], [-1, 1], [-1, -1]].filter(u => u[0] !== c[0] || u[1] !== c[1]);
        return { q: `${ts[0].s} + ${ts[1].s}를 간단히 하면?`, a: fmt(c), d: R.sample(cands, 6).map(fmt), order: false, e: `${ts[0].s} = ${fmt(ts[0].c)}, ${ts[1].s} = ${fmt(ts[1].c)}<br>(주어진 식) = ${fmt(c)}`, t: TIP }; }
      if (L === 4) {
        const want = (type) => { for (;;) { const [kk, e] = rnd(0); const t = term(R.pick(['sin', 'cos']), kk, e); if ((type === 's' && t.c[0] !== 0) || (type === 'c' && t.c[1] !== 0)) return t; } };
        const p1 = [want('s'), want('s')], p2 = [want('c'), want('c')]; const al_ = p1[0].c[0] * p1[1].c[0], be_ = p2[0].c[1] * p2[1].c[1];
        const f2 = u => (u[0] === u[1] ? num(u[0]) : poly([[u[0], 'sin<sup>2</sup>θ'], [u[1], 'cos<sup>2</sup>θ']]));
        const cands = [[1, 1], [-1, -1], [0, 0], [1, -1], [-1, 1], [2, 0], [0, 2], [-2, 0], [0, -2]].filter(u => u[0] !== al_ || u[1] !== be_);
        return { q: `${p1[0].s}${p1[1].s} + ${p2[0].s}${p2[1].s}를 간단히 하면?`, a: f2([al_, be_]), d: R.sample(cands, 6).map(f2), order: false, e: `${p1[0].s}${p1[1].s} = ${al_ > 0 ? '' : '−'}sin<sup>2</sup>θ, ${p2[0].s}${p2[1].s} = ${be_ > 0 ? '' : '−'}cos<sup>2</sup>θ<br>(주어진 식) = ${f2([al_, be_])}`, t: `${TIP}, sin<sup>2</sup>θ + cos<sup>2</sup>θ = 1` };
      }
      const nn = R.pick([3, 6, 9, 18]); const st = 90 / nn; const inc90 = R.chance(.4); const f = R.pick(['sin', 'cos']); const v = (nn - 1) / 2 + (inc90 && f === 'sin' ? 1 : 0);
      const angs = []; for (let d = st; d <= (inc90 ? 90 : 90 - st) + 1e-9; d += st) angs.push(d);
      const shown = (angs.length <= 4 ? angs : [angs[0], angs[1], angs[2], '…', angs[angs.length - 1]]).map(d => (d === '…' ? '…' : `${f}<sup>2</sup>${d}°`)).join(' + ');
      return res(`${shown}의 값은?`, v, [nn - 1, nn / 2, (nn + 1) / 2, v + 1, v - 1 / 2].filter(u => u !== v), `${f}<sup>2</sup>${x}° + ${f}<sup>2</sup>(90° − ${x}°) = sin<sup>2</sup>${x}° + cos<sup>2</sup>${x}° = 1 로 짝짓기<br>${(nn - 1) % 2 === 0 ? `짝 ${(nn - 1) / 2}개` : `짝 ${(nn - 2) / 2}개 + ${f}<sup>2</sup>45° = ${fr(1, 2)}`}${inc90 ? `, ${f}<sup>2</sup>90° = ${f === 'sin' ? 1 : 0}` : ''} → ${fq(v)}`, `sin(90° − θ) = cos θ → sin<sup>2</sup>θ + sin<sup>2</sup>(90° − θ) = 1`);
    },
    // 삼각방정식·부등식
    { min: 2, max: 5, f: (R, L) => {
      const TIP = `단위원 또는 그래프에서 ${y} = sin ${x}(cos ${x}, tan ${x})와 직선 ${y} = <i>k</i>의 교점의 ${x}좌표를 찾는다`;
      const LIN = [['sin', '2sin ' + x + ' − 1', .5], ['sin', '2sin ' + x + ' + 1', -.5], ['sin', '2sin ' + x + ' − ' + CM.sqrt(3), Math.sqrt(3) / 2], ['sin', CM.sqrt(2) + 'sin ' + x + ' + 1', -Math.SQRT1_2], ['cos', '2cos ' + x + ' − 1', .5], ['cos', '2cos ' + x + ' + ' + CM.sqrt(3), -Math.sqrt(3) / 2], ['cos', CM.sqrt(2) + 'cos ' + x + ' − 1', Math.SQRT1_2], ['cos', '2cos ' + x + ' + 1', -.5], ['tan', 'tan ' + x + ' − ' + CM.sqrt(3), Math.sqrt(3)], ['tan', 'tan ' + x + ' + 1', -1], ['tan', CM.sqrt(3) + 'tan ' + x + ' − 1', 1 / Math.sqrt(3)]];
      const roots = (fn, N) => { const r = []; for (let kk = 0; kk < N; kk++) { const t = kk * PI / 12; if (Math.abs(Math.cos(t)) < 1e-9 && fn.tanOnly) continue; if (Math.abs(fn(t)) < 1e-9) r.push(kk); } return r; };
      if (L <= 3) {
        const [f, disp, v] = R.pick(LIN); const fn = t => trig(f, t) - v; fn.tanOnly = f === 'tan';
        const full = L === 3 && R.chance(.5); const N = full ? 48 : 24; const rs = roots(fn, N); const I = `0 ≤ ${x} &lt; ${full ? '4π' : '2π'}`;
        if (L === 2 || full) { const S = rs.reduce((s, kk) => s + kk, 0) * PI / 12;
          return resPi(`${I}에서 방정식 ${disp} = 0의 모든 해의 합은?`, S, [S + PI, S - PI, S / 2, S * 2, rs[0] * PI / 12, S + 2 * PI], `${f} ${x} = ${sv(v)} → ${x} = ${rs.map(kk => piS(kk, 12)).join(', ')}<br>합: ${piF(S)}`, TIP); }
        const D = (rs[rs.length - 1] - rs[0]) * PI / 12;
        return resPi(`${I}에서 방정식 ${disp} = 0의 해 중 가장 큰 값과 가장 작은 값의 차는?`, D, [D + PI / 2, D - PI / 3, PI, D * 2, D / 2, rs[0] * PI / 12], `${x} = ${rs.map(kk => piS(kk, 12)).join(', ')}<br>차: ${piF(D)}`, TIP);
      }
      if (L === 4) {
        const QL = [[`2sin<sup>2</sup>${x} − 3sin ${x} + 1`, t => 2 * Math.sin(t) ** 2 - 3 * Math.sin(t) + 1], [`2sin<sup>2</sup>${x} + sin ${x} − 1`, t => 2 * Math.sin(t) ** 2 + Math.sin(t) - 1], [`2cos<sup>2</sup>${x} − cos ${x} − 1`, t => 2 * Math.cos(t) ** 2 - Math.cos(t) - 1], [`2cos<sup>2</sup>${x} + 3cos ${x} + 1`, t => 2 * Math.cos(t) ** 2 + 3 * Math.cos(t) + 1], [`2cos<sup>2</sup>${x} + sin ${x} − 1`, t => 2 * Math.cos(t) ** 2 + Math.sin(t) - 1], [`2sin<sup>2</sup>${x} + 3cos ${x} − 3`, t => 2 * Math.sin(t) ** 2 + 3 * Math.cos(t) - 3], [`2sin<sup>2</sup>${x} − sin ${x}`, t => 2 * Math.sin(t) ** 2 - Math.sin(t)]];
        const [disp, fn] = R.pick(QL); const rs = roots(fn, 24); const S = rs.reduce((s, kk) => s + kk, 0) * PI / 12;
        const askCnt = R.chance(.3);
        if (askCnt) return res(`0 ≤ ${x} &lt; 2π에서 방정식 ${disp} = 0의 서로 다른 실근의 개수는?`, rs.length, [rs.length + 1, rs.length - 1, 2, 4, 6].filter(u => u !== rs.length), `인수분해 또는 sin<sup>2</sup>${x} + cos<sup>2</sup>${x} = 1로 한 종류로 통일<br>${x} = ${rs.map(kk => piS(kk, 12)).join(', ')} → ${rs.length}개`, `sin<sup>2</sup>${x} = 1 − cos<sup>2</sup>${x}로 한 종류의 삼각함수로 바꾼 뒤 치환하여 인수분해`);
        return resPi(`0 ≤ ${x} &lt; 2π에서 방정식 ${disp} = 0의 모든 해의 합은?`, S, [S + PI, S - PI, S + PI / 2, S * 2, S - PI / 2], `한 종류의 삼각함수로 정리 후 인수분해<br>${x} = ${rs.map(kk => piS(kk, 12)).join(', ')} → 합 ${piF(S)}`, `sin<sup>2</sup>${x} = 1 − cos<sup>2</sup>${x}로 한 종류의 삼각함수로 바꾼 뒤 치환하여 인수분해`);
      }
      const IQ = [['sin', '&gt;', .5, `2sin ${x} − 1 &gt; 0`], ['sin', '&gt;', Math.SQRT1_2, `${CM.sqrt(2)}sin ${x} − 1 &gt; 0`], ['sin', '&gt;', Math.sqrt(3) / 2, `2sin ${x} − ${CM.sqrt(3)} &gt; 0`], ['sin', '&lt;', -.5, `2sin ${x} + 1 &lt; 0`], ['sin', '&lt;', -Math.SQRT1_2, `${CM.sqrt(2)}sin ${x} + 1 &lt; 0`], ['cos', '&lt;', .5, `2cos ${x} − 1 &lt; 0`], ['cos', '&lt;', -.5, `2cos ${x} + 1 &lt; 0`], ['cos', '&lt;', -Math.sqrt(3) / 2, `2cos ${x} + ${CM.sqrt(3)} &lt; 0`], ['cos', '&lt;', Math.SQRT1_2, `${CM.sqrt(2)}cos ${x} − 1 &lt; 0`]];
      const [f, op, v, disp] = R.pick(IQ); const holds = t => (op === '&gt;' ? trig(f, t) > v + 1e-9 : trig(f, t) < v - 1e-9);
      const ks = []; for (let kk = 0; kk < 24 * 8; kk++) { if (holds(kk * PI / 96)) ks.push(kk); }
      const A0 = (ks[0] - 1) / 96 * PI, B0 = (ks[ks.length - 1] + 1) / 96 * PI; const D = B0 - A0;
      return resPi(`0 ≤ ${x} &lt; 2π에서 부등식 ${disp}의 해가 ${al} &lt; ${x} &lt; ${be}일 때, ${be} − ${al}의 값은?`, D, [2 * PI - D, D / 2, A0 + B0, D + PI / 6, PI], `${f} ${x} ${op} ${sv(v)}<br>${al} = ${piF(A0)}, ${be} = ${piF(B0)} → ${be} − ${al} = ${piF(D)}`, TIP);
    } },
    // 그래프의 성질
    { min: 1, max: 3, f: (R, L) => {
      const T = [[`${y} = sin ${x}의 주기는 2π이다.`, `sin(${x} + 2π) = sin ${x}`], [`${y} = cos ${x}의 그래프는 ${y}축에 대하여 대칭이다.`, `cos(−${x}) = cos ${x}`], [`${y} = sin ${x}의 그래프는 원점에 대하여 대칭이다.`, `sin(−${x}) = −sin ${x}`], [`${y} = tan ${x}의 주기는 π이다.`, `tan(${x} + π) = tan ${x}`], [`${y} = cos ${x}의 최댓값은 1이다.`, `−1 ≤ cos ${x} ≤ 1`], [`${y} = tan ${x}의 그래프의 점근선은 직선 ${x} = ${n_}π + ${fr('π', 2)} (${n_}은 정수)이다.`, `cos ${x} = 0인 곳에서 정의되지 않는다`], [`${y} = sin ${x}의 치역은 {${y} | −1 ≤ ${y} ≤ 1}이다.`, `−1 ≤ sin ${x} ≤ 1`]];
      const F = [[`${y} = tan ${x}의 주기는 2π이다.`, `tan의 주기는 π`], [`${y} = cos ${x}의 그래프는 원점에 대하여 대칭이다.`, `${y}축에 대하여 대칭`], [`${y} = sin ${x}의 최솟값은 0이다.`, `최솟값은 −1`], [`${y} = tan ${x}의 치역은 {${y} | −1 ≤ ${y} ≤ 1}이다.`, `치역은 실수 전체`], [`${y} = cos ${x}의 주기는 π이다.`, `주기는 2π`], [`${y} = sin ${x}의 그래프는 ${y}축에 대하여 대칭이다.`, `원점에 대하여 대칭`], [`${y} = tan ${x}의 그래프의 점근선은 직선 ${x} = ${n_}π (${n_}은 정수)이다.`, `점근선은 ${x} = ${n_}π + ${fr('π', 2)}`]];
      const r = TF(R, '삼각함수의 그래프에 대한 설명으로', T, F, R.chance(.4)); r.t = `sin, cos: 주기 2π, 치역 [−1, 1] / tan: 주기 π, 점근선 ${x} = ${n_}π + ${fr('π', 2)} / sin·tan은 원점 대칭, cos는 ${y}축 대칭`; return r;
    } },
    // 함숫값
    { min: 1, max: 3, f: (R, L) => {
      const f = R.pick(['sin', 'cos']); const A = R.nz(-3, 4) * 2, C = R.int(-4, 4); const bb = L === 1 ? 1 : R.int(2, 3);
      let kk; do { kk = R.int(1, 11); } while (!toQs(trig(f, bb * kk * PI / 6)));
      const tv = Math.round(trig(f, bb * kk * PI / 6) * 2) / 2; const v = A * tv + C; const x0 = piS(kk, 6);
      return res(`함수 ${fx} = ${lin(f, A, bb, C)}에 대하여 <i>f</i>(${x0})의 값은?`, v, [-A * tv + C, A * tv - C, A + C, C - A, A * tv], `<i>f</i>(${x0}) = ${num(A)} ${f} ${piS(bb * kk, 6)}${C ? ` ${C < 0 ? '−' : '+'} ${Math.abs(C)}` : ''}<br>= ${num(A)} × ${pq(tv)}${C ? ` ${C < 0 ? '−' : '+'} ${Math.abs(C)}` : ''} = ${num(v)}`, `sin ${fr('π', 6)} = ${fr(1, 2)}, cos ${fr('π', 3)} = ${fr(1, 2)}, sin ${fr('π', 2)} = 1, cos π = −1 등 특수각의 값`);
    } },
  ];

  /* 음수 표기(−) 통일 */
  const fixH = h => String(h).replace(/(^|[^\w&#;-])-(\d)/g, '$1−$2').replace(/− −(\d)/g, '+ $1').replace(/\+ −(\d)/g, '− $1');
  const clean = gens => gens.map(g => { const f0 = typeof g === 'function' ? g : g.f; const f = (R, L) => { const it = f0(R, L); ['q', 'a', 'e', 't'].forEach(kk => { if (it[kk] != null) it[kk] = fixH(it[kk]); }); if (it.d) it.d = it.d.map(fixH); return it; }; return typeof g === 'function' ? f : { ...g, f }; });
  CM.register('g11', { name: '고2', label: '예비고2 (대수 예습)', units: [
    { name: '지수', gens: clean(U1) },
    { name: '로그', gens: clean(U2) },
    { name: '지수함수', gens: clean(U3) },
    { name: '로그함수', gens: clean(U4) },
    { name: '삼각함수의 뜻', gens: clean(U5) },
    { name: '삼각함수의 그래프', gens: clean(U6) },
  ] });
})();
