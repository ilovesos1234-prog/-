/* 예비고3 → 미적분Ⅰ (2022 개정) 수능형: 함수의 극한 ~ 정적분의 활용 */
(function () {
  const { num, frac, fr, reduce, sup, gcd, polyX, poly, paren } = CM;
  const x = '<i>x</i>', y = '<i>y</i>', a = '<i>a</i>', b = '<i>b</i>', c_ = '<i>c</i>', k = '<i>k</i>', t_ = '<i>t</i>', h_ = '<i>h</i>';
  const fx = '<i>f</i>(<i>x</i>)', gx = '<i>g</i>(<i>x</i>)', F_ = '<i>f</i>', G_ = '<i>g</i>', al = 'α', be = 'β';
  const fa = v => `<i>f</i>(${v})`, fpa = v => `<i>f</i> ′(${v})`, ga = v => `<i>g</i>(${v})`, gpa = v => `<i>g</i> ′(${v})`;

  /* ---------- 공통 도구 ---------- */
  const toQ = v => { for (let d = 1; d <= 5000; d++) { const n = Math.round(v * d); if (Math.abs(n - v * d) < 1e-6) return [n, d]; } return [Math.round(v * 1000), 1000]; };
  const fq = v => { const [n, d] = toQ(v); return frac(n, d); };
  const pq = v => (v < 0 ? `(${fq(v)})` : fq(v));
  const ok = v => isFinite(v) && !isNaN(v);
  const res = (q, ans, alts, e, t) => {
    const it = { q, a: fq(ans), d: [...alts, ans + 1, ans - 1, ans + 2, ans - 2, 2 * ans, -ans].filter(v => ok(v) && Math.abs(v - ans) > 1e-9).map(fq), e, t };
    if (Number.isInteger(ans)) it.n = ans; return it;
  };
  const TF = (R, head, T, F, neg) => {
    if (neg) { const f = R.pick(F); return { q: `${head} 옳지 <u>않은</u> 것은?`, a: f[0], d: R.sample(T, 4).map(s => s[0]), order: false, e: `${f[1]} → 옳지 않다` }; }
    const tt = R.pick(T); return { q: `${head} 옳은 것은?`, a: tt[0], d: R.sample(F, 4).map(s => s[0]), order: false, e: `${tt[1]} → 옳다` };
  };
  const range = (lo, hi) => { const r = []; for (let i = lo; i <= hi; i++) r.push(i); return r; };
  const bat = ch => /[0-9]/.test(ch) && '013678'.includes(ch);
  const eul = h => { if (/<\/sup>\)?$/.test(String(h))) return h + '을'; const ch = String(h).replace(/<[^>]+>/g, '').replace(/[)\s]+$/, '').slice(-1); return h + (bat(ch) ? '을' : '를'); };
  const wa = h => { const ch = String(h).replace(/<[^>]+>/g, '').replace(/[)\s]+$/, '').slice(-1); return h + (/<\/sup>\)?$/.test(String(h)) || bat(ch) ? '과' : '와'); };
  const iga = h => { if (/<\/sup>\)?$/.test(String(h))) return h + '이'; const ch = String(h).replace(/<[^>]+>/g, '').replace(/[)\s]+$/, '').slice(-1); return h + (bat(ch) ? '이' : '가'); };
  /* 다항식 (계수: 높은 차수부터) */
  const P = (A, v = x) => polyX(A, v);
  const xm = r => P([1, -r]);
  const pev = (A, t) => A.reduce((s, cf) => s * t + cf, 0);
  const pd = A => A.slice(0, -1).map((cf, i) => cf * (A.length - 1 - i));
  const pmul = (A, B) => { const r = Array(A.length + B.length - 1).fill(0); A.forEach((u, i) => B.forEach((v, j) => { r[i + j] += u * v; })); return r; };
  const pint = A => [...A.map((cf, i) => cf / (A.length - i)), 0]; // 부정적분 (상수 0)
  const dint = (A, lo, hi) => { const F = pint(A); return pev(F, hi) - pev(F, lo); };
  const absInt = (A, lo, hi) => { const pts = [lo]; const N = 2400; for (let i = 1; i < N; i++) { const t0 = lo + (hi - lo) * i / N, t1 = lo + (hi - lo) * (i + 1) / N; if (pev(A, t0) * pev(A, t1) < 0 || Math.abs(pev(A, t1)) < 1e-12) { const rt = Math.round(t1 * 12) / 12; if (Math.abs(pev(A, rt)) < 1e-9 && rt > pts[pts.length - 1] + 1e-9 && rt < hi - 1e-9) pts.push(rt); } } pts.push(hi); let s = 0; for (let i = 0; i + 1 < pts.length; i++) s += Math.abs(dint(A, pts[i], pts[i + 1])); return s; };
  const polyQ = (A, v = x) => { const deg = A.length - 1; let out = ''; A.forEach((cf, i) => { if (Math.abs(cf) < 1e-12) return; const p = deg - i; const neg = cf < 0; const [n, d] = toQ(Math.abs(cf)); const vv = p === 0 ? '' : p === 1 ? v : `${v}<sup>${p}</sup>`; let co = d === 1 ? (n === 1 && p > 0 ? '' : String(n)) : fr(n, d); const body = co + vv; out += out === '' ? (neg ? '−' : '') + body : (neg ? ' − ' : ' + ') + body; }); return out || '0'; };
  const subst = (A, t) => { let out = ''; A.forEach((cf, i) => { const p = A.length - 1 - i; if (cf === 0) return; const ac = Math.abs(cf); const body = p === 0 ? String(ac) : `${ac === 1 ? '' : ac + '×'}${paren(t)}${p > 1 ? `<sup>${p}</sup>` : ''}`; out += out === '' ? (cf < 0 ? '−' : '') + body : (cf < 0 ? ' − ' : ' + ') + body; }); return out || '0'; };
  /* 극한 기호 */
  const lim = to => `<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05;margin-right:3px"><span>lim</span><span style="font-size:.62em;white-space:nowrap">${to}</span></span>`;
  const LX = v => lim(`${x}→${v}`), LH = lim(`${h_}→0`);
  /* 구간별 함수 */
  const pw = (name, rows) => `${name} = <span style="display:inline-flex;align-items:center;vertical-align:middle"><span style="font-size:2.1em;line-height:1;margin-right:2px;font-weight:300">{</span><span style="display:inline-flex;flex-direction:column;line-height:1.45;text-align:left">${rows.map(r => `<span>${r[0]} (${r[1]})</span>`).join('')}</span></span>`;
  const vtab = (xs, ys) => `<table style="border-collapse:collapse;margin:4px 0;text-align:center">${[[x, xs.map(num)], [fx, ys.map(num)]].map(([hh, vs]) => `<tr><td style="border:1px solid #333;padding:1px 8px">${hh}</td>${vs.map(v => `<td style="border:1px solid #333;padding:1px 8px">${v}</td>`).join('')}</tr>`).join('')}</table>`;
  const INT = (lo, hi) => `<span style="display:inline-flex;align-items:center;vertical-align:middle"><span style="font-size:1.6em;line-height:1">∫</span><span style="display:inline-flex;flex-direction:column;font-size:.62em;line-height:1.1;margin-left:-1px"><span>${hi}</span><span>${lo}</span></span></span>`;
  const IND = '∫';
  const dd = `${fr('<i>d</i>', `<i>d</i>${x}`)}`;
  const ov = B => (B ? ` ${sgn(B)}/${x}` : '');
  const tm = (c, v) => (c === 0 ? '' : ` ${c < 0 ? '−' : '+'} ${Math.abs(c) === 1 ? '' : Math.abs(c)}${v}`);
  const sgn = v => (v < 0 ? `− ${num(-v)}` : `+ ${num(v)}`);

  /* ===== 1. 함수의 극한 ===== */
  const U1 = [
    // 다항함수·유리함수의 극한 (대입)
    { min: 1, max: 2, f: (R, L) => {
      const r = R.nz(-3, 4);
      if (L === 1) { const A = [1, R.nz(-5, 5), R.int(-6, 6)]; const v = pev(A, r);
        return res(`${LX(num(r))} (${P(A)})의 값은?`, v, [pev(A, -r), A[1] * r + A[2], r * r + A[2], v + r, -v], `다항함수는 ${x} = ${num(r)}를 대입<br>${subst(A, r)} = ${num(v)}`.replace(`${num(r)}를`, eul(num(r))), `다항함수 ${fx}에서 ${LX(a)} ${fx} = ${fa(a)}`); }
      let q; do { q = R.nz(-4, 4); } while (r + q === 0); const p = R.int(-5, 5); const v = (r * r + p) / (r + q);
      return res(`${LX(num(r))} ${fr(P([1, 0, p]), P([1, q]))}의 값은?`, v, [(r * r - p) / (r + q), (r * r + p) / (r - q), r * r + p, (2 * r) / 1, v + 1], `분모 → ${num(r + q)} ≠ 0 이므로 대입<br>${fr(`${paren(r)}<sup>2</sup>${p ? ' ' + sgn(p) : ''}`, `${paren(r)} ${sgn(q)}`)} = ${fq(v)}`, `분모의 극한이 0이 아니면 ${LX(a)} ${fr('<i>f</i>(<i>x</i>)', '<i>g</i>(<i>x</i>)')} = ${fr(fa(a), ga(a))}`);
    } },
    // 0/0 꼴
    (R, L) => {
      const TIP0 = `${fr(0, 0)} 꼴: 분자·분모를 인수분해하여 약분하거나, 무리식은 유리화`;
      if (L === 1) { const r = R.nz(-6, 6); const v = 2 * r;
        return res(`${LX(num(r))} ${fr(P([1, 0, -r * r]), xm(r))}의 값은?`, v, [r, r * r, 0, -v, 2 * r * r], `${fr(`(${xm(r)})(${P([1, r])})`, xm(r))} = ${P([1, r])}<br>${x} → ${num(r)}: ${num(v)}`, TIP0); }
      if (L === 2) { let r, s; do { r = R.nz(-5, 5); s = R.nz(-5, 5); } while (r === s); const v = r - s;
        return res(`${LX(num(r))} ${fr(P([1, -(r + s), r * s]), xm(r))}의 값은?`, v, [r + s, s - r, r * s, -(r + s), 2 * r], `${fr(`(${xm(r)})(${xm(s)})`, xm(r))} = ${xm(s)}<br>${x} → ${num(r)}: ${num(v)}`, TIP0); }
      if (L === 3) {
        if (R.chance(.5)) { const r = R.nz(-3, 3); const v = 3 * r * r;
          return res(`${LX(num(r))} ${fr(P([1, 0, 0, -(r ** 3)]), xm(r))}의 값은?`, v, [r * r, 2 * r * r, r ** 3, 3 * r, v + 1], `${fr(`(${xm(r)})(${P([1, r, r * r])})`, xm(r))} = ${P([1, r, r * r])}<br>${x} → ${num(r)}: ${num(v)}`, `${sup(x, 3)} − ${sup(a, 3)} = (${x} − ${a})(${sup(x, 2)} + ${a}${x} + ${sup(a, 2)}), ${TIP0}`); }
        let r, s, u; do { r = R.nz(-4, 4); s = R.nz(-5, 5); u = R.nz(-5, 5); } while (r === s || r === u || s === u);
        const v = (r - s) / (r - u);
        return res(`${LX(num(r))} ${fr(P([1, -(r + s), r * s]), P([1, -(r + u), r * u]))}의 값은?`, v, [(r - u) / (r - s), s / u, (r + s) / (r + u), -v, 1], `${fr(`(${xm(r)})(${xm(s)})`, `(${xm(r)})(${xm(u)})`)} = ${fr(xm(s), xm(u))}<br>${x} → ${num(r)}: ${fq(v)}`, TIP0);
      }
      const m = R.int(1, 4), r = R.nz(-3, 4); const kk = m * m - r; const rad = CM.sqrt(P([1, kk])); const conj = `${rad} + ${m}`;
      const TIPR = `${CM.sqrt('<i>A</i>')} − <i>m</i> 꼴: 분자·분모에 ${CM.sqrt('<i>A</i>')} + <i>m</i>을 곱하여 유리화`;
      if (L === 4) {
        if (R.chance(.5)) { const v = 1 / (2 * m); return res(`${LX(num(r))} ${fr(`${rad} − ${m}`, xm(r))}의 값은?`, v, [2 * m, 1 / m, m, 1 / (4 * m), -v], `분자·분모에 ${eul(conj)} 곱하면 ${fr(1, conj)}<br>${x} → ${num(r)}: ${fr(1, `${m} + ${m}`)} = ${fq(v)}`, TIPR); }
        const v = 2 * m; return res(`${LX(num(r))} ${fr(xm(r), `${rad} − ${m}`)}의 값은?`, v, [1 / (2 * m), m, m * m, 4 * m, -v], `분자·분모에 ${eul(conj)} 곱하면 ${conj}<br>${x} → ${num(r)}: ${m} + ${m} = ${v}`, TIPR);
      }
      if (R.chance(.5)) { const v = 1 / (4 * m * r); return res(`${LX(num(r))} ${fr(`${rad} − ${m}`, P([1, 0, -r * r]))}의 값은?`, v, [1 / (2 * m * r), 4 * m * r, 1 / (2 * m), 1 / (4 * m), -v], `${fr(`${rad} − ${m}`, `(${xm(r)})(${P([1, r])})`)} = ${fr(1, `(${conj})(${P([1, r])})`)}<br>${x} → ${num(r)}: ${fr(1, `${2 * m} × ${paren(2 * r)}`)} = ${fq(v)}`, TIPR); }
      const v = 4 * m * r; return res(`${LX(num(r))} ${fr(P([1, 0, -r * r]), `${rad} − ${m}`)}의 값은?`, v, [2 * m * r, 1 / v, 2 * m, 4 * m, -v], `${fr(`(${xm(r)})(${P([1, r])})`, `${rad} − ${m}`)} = (${P([1, r])})(${conj})<br>${x} → ${num(r)}: ${paren(2 * r)} × ${2 * m} = ${num(v)}`, TIPR);
    },
    // ∞/∞, ∞−∞ 꼴
    (R, L) => {
      const TIPI = `${fr('∞', '∞')} 꼴: 분모의 최고차항으로 분자·분모를 나눈다 (차수가 같으면 최고차항 계수의 비)`;
      if (L === 1) { const A = R.nz(-6, 6), C = R.int(1, 5), B = R.int(-6, 6), D = R.nz(-6, 6); const v = A / C;
        return res(`${LX('∞')} ${fr(P([A, B]), P([C, D]))}의 값은?`, v, [C / A, B / D, A, A / D, -v], `분자·분모를 ${x}로 나누면 ${fr(`${num(A)}${ov(B)}`, `${C}${ov(D)}`)}<br>→ ${fr(num(A), C)} = ${fq(v)}`, TIPI); }
      if (L === 2) {
        const A = R.nz(-6, 6), C = R.int(1, 5); const low = R.chance(.3); const v = low ? 0 : A / C;
        const num_ = low ? P([A, R.int(-5, 5)]) : P([A, R.int(-5, 5), R.int(-5, 5)]); const den = P([C, R.int(-4, 4), R.nz(-5, 5)]);
        return res(`${LX('∞')} ${fr(num_, den)}의 값은?`, v, low ? [A / C, A, C / A, 1] : [C / A, A, 0, 1, -v], low ? `(분자의 차수) &lt; (분모의 차수)<br>→ 0` : `분자·분모를 ${sup(x, 2)}으로 나누면 최고차항 계수의 비<br>${fr(num(A), C)} = ${fq(v)}`, TIPI);
      }
      if (L === 3) { let A, B, C, D; do { A = R.int(1, 4); B = R.int(-6, 6); C = R.nz(-3, 3); D = R.int(1, 4); } while (A + C === 0); const v = (A + C) / D; const E = R.nz(-5, 5);
        return res(`${LX('∞')} ${fr(`${CM.sqrt(P([A * A, B, 0]))} ${C < 0 ? '−' : '+'} ${Math.abs(C) === 1 ? '' : Math.abs(C)}${x}`, P([D, E]))}의 값은?`, v, [(A * A + C) / D, (A - C) / D, A / D, C / D, (A + C) / E], `분자·분모를 ${x}로 나누면 ${fr(`${CM.sqrt(`${A * A}${ov(B)}`)} ${sgn(C)}`, `${D} ${sgn(E)}/${x}`)}<br>→ ${fr(`${A} ${sgn(C)}`, D)} = ${fq(v)}`, `${x} &gt; 0일 때 ${CM.sqrt(`${sup(a, 2)}${sup(x, 2)} + …`)} = ${x}${CM.sqrt(`${sup(a, 2)} + …`)}, ${TIPI}`); }
      const TIPS = `∞ − ∞ 꼴: ${CM.sqrt('<i>A</i>')} − <i>B</i> = ${fr('<i>A</i> − <i>B</i><sup>2</sup>', `${CM.sqrt('<i>A</i>')} + <i>B</i>`)}로 유리화`;
      if (L === 4) {
        if (R.chance(.5)) { const p = R.nz(-8, 8); const v = p / 2; return res(`${LX('∞')} (${CM.sqrt(P([1, p, 0]))} − ${x})의 값은?`, v, [p, -p / 2, p / 4, 0, 2 * p], `= ${LX('∞')} ${fr(`${p}${x}`, `${CM.sqrt(P([1, p, 0]))} + ${x}`)}<br>= ${fr(p, '1 + 1')} = ${fq(v)}`, TIPS); }
        let p, q, r; do { p = R.int(-6, 8); r = R.int(-6, 8); q = R.int(1, 9); } while (p === r);
        const v = (p - r) / 2; return res(`${LX('∞')} (${CM.sqrt(P([1, p, q]))} − ${CM.sqrt(P([1, r, 0]))})의 값은?`, v, [p - r, (p + r) / 2, (r - p) / 2, (p - r) / 4, q / 2], `= ${LX('∞')} ${fr(P([p - r, q]), `${CM.sqrt(P([1, p, q]))} + ${CM.sqrt(P([1, r, 0]))}`)}<br>= ${fr(num(p - r), 2)} = ${fq(v)}`, TIPS);
      }
      if (R.chance(.5)) { const p = R.nz(-8, 8); const v = -p / 2; return res(`${LX('−∞')} (${CM.sqrt(P([1, p, 0]))} + ${x})의 값은?`, v, [p / 2, -p, p, 0, -p / 4], `${x} = −${t_}로 놓으면 ${LX('∞').replace(`${x}→∞`, `${t_}→∞`)} (${CM.sqrt(P([1, -p, 0], t_))} − ${t_})<br>= ${fr(num(-p), 2)} = ${fq(v)}`, `${x} → −∞이면 ${x} = −${t_}로 치환 (${t_} → ∞), ${TIPS}`); }
      const kk = R.int(2, 9); const v = kk / 2; return res(`${LX('∞')} ${x}(${CM.sqrt(P([1, 0, kk]))} − ${x})의 값은?`, v, [kk, kk / 4, 0, 2 * kk, -v], `= ${LX('∞')} ${fr(`${kk}${x}`, `${CM.sqrt(P([1, 0, kk]))} + ${x}`)}<br>= ${fr(kk, 2)} = ${fq(v)}`, TIPS);
    },
    // 좌극한·우극한
    { min: 1, max: 3, f: (R, L) => {
      const TIPLR = `${LX(`${a}−`)} ${fx}는 ${x} &lt; ${a}인 식, ${LX(`${a}+`)} ${fx}는 ${x} &gt; ${a}인 식에 대입. 극한값 존재 ⇔ 좌극한 = 우극한`;
      if (L === 1) { const r = R.int(-2, 3), p = R.nz(-5, 5), q = R.nz(-5, 5); const lm = r + p, rp = r * r + q; const v = lm + rp;
        return res(`함수 ${pw(fx, [[P([1, p]), `${x} &lt; ${num(r)}`], [P([1, 0, q]), `${x} ≥ ${num(r)}`]])}에 대하여 ${LX(`${num(r)}−`)} ${fx} + ${LX(`${num(r)}+`)} ${fx}의 값은?`, v, [2 * lm, 2 * rp, lm - rp, rp - lm, v + 1], `좌극한: ${num(r)} ${sgn(p)} = ${num(lm)}, 우극한: ${paren(r)}<sup>2</sup> ${sgn(q)} = ${num(rp)}<br>합: ${num(v)}`, TIPLR); }
      if (L === 2) { const r = R.int(-2, 3), m = R.nz(-3, 3), n = R.nz(-5, 5), q = R.nz(-5, 5); const lm = r * r + q, rp = m * r + n; const v = rp - lm;
        return res(`함수 ${pw(fx, [[P([1, 0, q]), `${x} &lt; ${num(r)}`], [P([m, n]), `${x} ≥ ${num(r)}`]])}에 대하여 ${LX(`${num(r)}+`)} ${fx} − ${LX(`${num(r)}−`)} ${fx}의 값은?`, v, [-v, lm + rp, lm, rp, v + 2], `우극한: ${num(rp)}, 좌극한: ${num(lm)}<br>${num(rp)} − ${paren(lm)} = ${num(v)}`, TIPLR); }
      const r = R.nz(-4, 4); const v = 4 * r;
      return res(`${LX(`${num(r)}+`)} ${fr(P([1, 0, -r * r]), `|${xm(r)}|`)} − ${LX(`${num(r)}−`)} ${fr(P([1, 0, -r * r]), `|${xm(r)}|`)}의 값은?`, v, [0, 2 * r, -4 * r, 4 * r * r, 8 * r], `${x} → ${num(r)}+: |${xm(r)}| = ${xm(r)} → ${P([1, r])} → ${num(2 * r)}<br>${x} → ${num(r)}−: |${xm(r)}| = −(${xm(r)}) → −(${P([1, r])}) → ${num(-2 * r)}<br>${num(2 * r)} − ${paren(-2 * r)} = ${num(v)}`, `|${x} − ${a}| = ${x} − ${a} (${x} &gt; ${a}), −(${x} − ${a}) (${x} &lt; ${a})`);
    } },
    // 극한값을 이용한 미정계수
    { min: 3, max: 5, f: (R, L) => {
      if (L === 3) { const r = R.nz(-3, 3), kk = R.nz(-6, 6); const A = kk - 2 * r, B = -r * r - A * r; const ask = R.chance(.5); const v = ask ? A + B : A * B;
        return res(`${LX(num(r))} ${fr(`${sup(x, 2)} + ${a}${x} + ${b}`, xm(r))} = ${num(kk)}일 때, 상수 ${a}, ${b}에 대하여 ${ask ? `${a} + ${b}` : `${a}${b}`}의 값은?`, v, [ask ? A * B : A + B, A - B, B - A, -v, kk], `분모 → 0 이므로 분자 → 0: ${num(r * r)} ${r < 0 ? '−' : '+'} ${Math.abs(r) === 1 ? '' : Math.abs(r)}${a} + ${b} = 0<br>${sup(x, 2)} + ${a}${x} + ${b} = (${xm(r)})(${x} + ${a} ${sgn(r)}) → ${num(2 * r)} + ${a} = ${num(kk)}<br>${a} = ${num(A)}, ${b} = ${num(B)} → ${num(v)}`, `${LX(a)} ${fr('<i>f</i>(<i>x</i>)', '<i>g</i>(<i>x</i>)')}가 수렴하고 분모 → 0이면 분자 → 0`); }
      if (L === 4) { const bb = R.int(2, 4), r = R.nz(-3, 5); const A = bb * bb - r; const v = A + bb;
        return res(`${LX(num(r))} ${fr(`${CM.sqrt(`${x} + ${a}`)} − ${b}`, xm(r))} = ${fq(1 / (2 * bb))}일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, v, [A - bb, bb * bb + bb, A + 2 * bb, v + r, A], `분자 → 0: ${CM.sqrt(`${num(r)} + ${a}`)} = ${b}<br>유리화하면 ${fr(1, `${CM.sqrt(`${x} + ${a}`)} + ${b}`)} → ${fr(1, `2${b}`)} = ${fq(1 / (2 * bb))}<br>${b} = ${bb}, ${a} = ${num(A)} → ${num(v)}`, `분모 → 0이고 극한값이 존재하면 분자 → 0, 무리식은 유리화`); }
      const kk = R.int(1, 3), r = R.nz(-2, 3), m = R.nz(-6, 6), s = R.int(-2, 3); const B = m - 2 * kk * r, C = -kk * r * r - B * r; const A = [kk, B, C]; const v = pev(A, s);
      return res(`다항함수 ${fx}가 ${LX('∞')} ${fr(fx, sup(x, 2))} = ${kk}, ${LX(num(r))} ${fr(fx, xm(r))} = ${num(m)}을 만족시킬 때, ${fa(num(s))}의 값은?`.replace(`= ${num(m)}을`, eul(`= ${num(m)}`)), v, [pev([kk, m, 0], s), pev([kk, -B, C], s), pev([kk, B, -C], s), v + kk, -v], `${fx} = ${kk === 1 ? '' : kk}${sup(x, 2)} + ${a}${x} + ${b}, ${fa(num(r))} = 0, ${fpa(num(r))} = ${num(m)}<br>${fx} = ${P(A)}<br>${fa(num(s))} = ${num(v)}`, `${LX('∞')} ${fr(fx, sup(x, '<i>n</i>'))} = <i>k</i> (≠ 0) → ${fx}는 최고차항 <i>k</i>${sup(x, '<i>n</i>')}인 <i>n</i>차식, ${LX(a)} ${fr(fx, `${x} − ${a}`)} = <i>m</i> → ${fa(a)} = 0`);
    } },
    // 극한의 성질
    { min: 2, max: 5, f: (R, L) => {
      const TIPP = `${LX(a)} ${fx} = ${al}, ${LX(a)} ${gx} = ${be} (수렴) → 합·차·실수배·곱·몫(${be} ≠ 0)의 극한은 각 극한의 합·차·실수배·곱·몫`;
      const r = R.nz(-3, 3);
      if (L === 2) { const A = R.nz(-5, 5), B = R.nz(-5, 5), p = R.int(2, 4), q = R.int(1, 3); const ask = R.chance(.5); const v = ask ? p * A - q * B : A * B;
        return res(`${LX(num(r))} ${fx} = ${num(A)}, ${LX(num(r))} ${gx} = ${num(B)}일 때, ${LX(num(r))} ${ask ? `{${p}${fx} − ${q === 1 ? '' : q}${gx}}` : `${fx}${gx}`}의 값은?`, v, ask ? [p * A + q * B, A - B, p * B - q * A, A * B] : [A + B, A - B, -v, A * B * 2], ask ? `${p} × ${paren(A)} − ${q} × ${paren(B)}<br>= ${num(v)}` : `${paren(A)} × ${paren(B)}<br>= ${num(v)}`, TIPP); }
      if (L === 3) { const A = R.nz(-4, 4), cc = R.int(2, 3), G = R.nz(-6, 6); const B = cc * A - G; const v = A * B;
        return res(`${LX(num(r))} ${fx} = ${num(A)}, ${LX(num(r))} {${cc}${fx} − ${gx}} = ${num(G)}일 때, ${LX(num(r))} ${fx}${gx}의 값은?`, v, [A * (cc * A + G), A * G, B, -v, A + B], `${LX(num(r))} ${gx} = ${cc} × ${paren(A)} − ${paren(G)} = ${num(B)}<br>${LX(num(r))} ${fx}${gx} = ${paren(A)} × ${paren(B)} = ${num(v)}`, TIPP); }
      if (L === 4) { let kk, p, q, s; do { kk = R.nz(-4, 5); p = R.int(1, 4); q = R.nz(-4, 4); s = R.nz(-3, 3); } while (kk === s || p * kk + q === 0); const v = (p * kk + q) / (kk - s);
        return res(`${LX('∞')} ${fr(fx, x)} = ${num(kk)}일 때, ${LX('∞')} ${fr(`${p === 1 ? '' : p}${fx} ${q < 0 ? '−' : '+'} ${Math.abs(q) === 1 ? '' : Math.abs(q)}${x}`, `${fx} ${s < 0 ? '+' : '−'} ${Math.abs(s) === 1 ? '' : Math.abs(s)}${x}`)}의 값은?`, v, [(p * kk - q) / (kk - s), (p * kk + q) / (kk + s), p / 1, (p + q) / (1 - s), -v], `분자·분모를 ${x}로 나누면 ${fr(`${p === 1 ? '' : p}${fr(fx, x)} ${sgn(q)}`, `${fr(fx, x)} ${sgn(-s)}`)}<br>→ ${fr(`${p}×${paren(kk)} ${sgn(q)}`, `${num(kk)} ${sgn(-s)}`)} = ${fq(v)}`, `${LX('∞')} ${fr(fx, x)} = <i>k</i>이면 분자·분모를 ${x}로 나누어 ${fr(fx, x)}를 만든다`); }
      let s; do { s = R.nz(-3, 3); } while (s === r); const kk = R.nz(-6, 6);
      if (R.chance(.5)) { const v = kk / (r - s); return res(`${LX(num(r))} ${fr(fx, xm(r))} = ${num(kk)}일 때, ${LX(num(r))} ${fr(fx, P([1, -(r + s), r * s]))}의 값은?`, v, [kk / (r + s), kk * (r - s), kk / (s - r), kk, kk / (r * s)], `${fr(fx, `(${xm(r)})(${xm(s)})`)} = ${fr(fx, xm(r))} × ${fr(1, xm(s))}<br>→ ${num(kk)} × ${fr(1, num(r - s))} = ${fq(v)}`, `구하는 식을 주어진 극한식 × (극한값이 있는 식)으로 변형`); }
      const v = 2 * r / kk; return res(`${LX(num(r))} ${fr(fx, xm(r))} = ${num(kk)}일 때, ${LX(num(r))} ${fr(P([1, 0, -r * r]), fx)}의 값은?`, v, [kk / (2 * r), 2 * r * kk, r / kk, -v, 1 / kk], `${fr(P([1, 0, -r * r]), fx)} = ${fr(xm(r), fx)} × (${P([1, r])})<br>→ ${fr(1, num(kk))} × ${paren(2 * r)} = ${fq(v)}`, `구하는 식을 주어진 극한식 × (극한값이 있는 식)으로 변형`);
    } },
    // 함수의 극한의 대소 관계
    { min: 3, max: 5, f: (R, L) => {
      const TIPS = `${gx} ≤ ${fx} ≤ <i>h</i>(${x})이고 ${LX(a)} ${gx} = ${LX(a)} <i>h</i>(${x}) = ${al}이면 ${LX(a)} ${fx} = ${al}`;
      if (L === 3) { const p = R.int(1, 5), q = R.int(-5, 0), r = R.int(1, 6), cc = R.int(1, 3); const v = p / cc;
        return res(`함수 ${fx}가 모든 실수 ${x}에 대하여 ${P([p, 0, q])} ≤ ${fx} ≤ ${eul(P([p, 0, r]))} 만족시킬 때, ${LX('∞')} ${fr(fx, P([cc, 0, 1]))}의 값은?`, v, [cc / p, p, (p + 1) / cc, 0, (q + r) / cc], `${fr(P([p, 0, q]), P([cc, 0, 1]))} ≤ ${fr(fx, P([cc, 0, 1]))} ≤ ${fr(P([p, 0, r]), P([cc, 0, 1]))}<br>양쪽 극한이 모두 ${fq(v)} → ${fq(v)}`, TIPS); }
      if (L === 4) { const kk = R.int(2, 5), p = R.int(1, 4), q = R.int(1, 5); const v = kk * kk;
        return res(`${x} &gt; 0인 모든 실수 ${x}에 대하여 ${P([kk, -p])} &lt; ${fx} &lt; ${P([kk, q])}일 때, ${LX('∞')} ${fr(`{${fx}}<sup>2</sup>`, P([1, 0, 1]))}의 값은?`, v, [kk, 2 * kk, kk * kk + 1, (kk - p) * (kk + q), 1], `${LX('∞')} ${fr(fx, x)} = ${kk} (대소 관계)<br>${fr(`{${fx}}<sup>2</sup>`, P([1, 0, 1]))} = (${fr(fx, x)})<sup>2</sup> × ${fr(sup(x, 2), P([1, 0, 1]))} → ${kk}<sup>2</sup> × 1 = ${v}`, TIPS); }
      const r = R.nz(-3, 4); const v = r * r;
      return res(`함수 ${fx}가 모든 실수 ${x}에 대하여 ${P([2 * r, -r * r])} ≤ ${fx} ≤ ${sup(x, 2)}을 만족시킬 때, ${LX(num(r))} ${fx}의 값은?`, v, [2 * r, -v, 2 * r * r, r, 0], `${LX(num(r))} (${P([2 * r, -r * r])}) = ${num(v)}, ${LX(num(r))} ${sup(x, 2)} = ${num(v)}<br>대소 관계에 의해 ${num(v)}`, TIPS);
    } },
  ];

  /* ===== 2. 함수의 연속 ===== */
  const TIPC = `${fx}가 ${x} = ${a}에서 연속 ⇔ ${LX(a)} ${fx} = ${fa(a)} (좌극한 = 우극한 = 함숫값)`;
  const U2 = [
    // 연속이 되도록 상수 정하기
    (R, L) => {
      const r = R.nz(-2, 3);
      if (L <= 2) { const m = R.nz(-3, 4), n = R.int(-5, 5); const A = L === 1 ? m * r + n - r : m * r + n - r * r;
        const fst = L === 1 ? `${x} + ${a}` : `${sup(x, 2)} + ${a}`;
        return res(`함수 ${pw(fx, [[fst, `${x} &lt; ${num(r)}`], [P([m, n]), `${x} ≥ ${num(r)}`]])}가 실수 전체의 집합에서 연속일 때, 상수 ${a}의 값은?`, A, [-A, m * r + n, A + 1, n - r, A - 2], `${LX(`${num(r)}−`)} ${fx} = ${fa(num(r))}<br>${L === 1 ? num(r) : `${paren(r)}<sup>2</sup>`} + ${a} = ${num(m * r + n)} → ${a} = ${num(A)}`, TIPC); }
      if (L === 3) { let s; do { s = R.nz(-5, 5); } while (s === r); const v = r - s;
        return res(`함수 ${pw(fx, [[fr(P([1, -(r + s), r * s]), xm(r)), `${x} ≠ ${num(r)}`], [k, `${x} = ${num(r)}`]])}가 ${x} = ${num(r)}에서 연속일 때, 상수 ${k}의 값은?`, v, [r + s, s - r, r * s, 0, 2 * r], `${LX(num(r))} ${fr(`(${xm(r)})(${xm(s)})`, xm(r))} = ${num(r)} ${sgn(-s)}<br>${k} = ${num(v)}`, TIPC); }
      if (L === 4) { const kk = R.nz(-6, 6); const A = kk - 2 * r, B = -r * r - A * r; const v = A + B;
        return res(`함수 ${pw(fx, [[fr(`${sup(x, 2)} + ${a}${x} + ${b}`, xm(r)), `${x} ≠ ${num(r)}`], [num(kk), `${x} = ${num(r)}`]])}가 실수 전체의 집합에서 연속일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, v, [A - B, A * B, B - A, -v, kk], `분자 → 0: ${num(r * r)}${tm(r, a)} + ${b} = 0, ${LX(num(r))} ${fx} = ${num(2 * r)} + ${a} = ${num(kk)}<br>${a} = ${num(A)}, ${b} = ${num(B)}<br>${a} + ${b} = ${num(v)}`, TIPC); }
      const rr = R.pick([1, -1, 2]); const kk = R.int(-4, 8); const A = kk - 3 * rr * rr, B = -(rr ** 3) - A * rr; const v = A + B;
      return res(`함수 ${pw(fx, [[fr(`${sup(x, 3)} + ${a}${x} + ${b}`, xm(rr)), `${x} ≠ ${num(rr)}`], [num(kk), `${x} = ${num(rr)}`]])}가 실수 전체의 집합에서 연속일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, v, [A - B, A * B, B - A, -v, kk + 1], `분자 → 0: ${num(rr ** 3)} + ${paren(rr)}${a} + ${b} = 0<br>${sup(x, 3)} + ${a}${x} + ${b} = (${xm(rr)})(${P([1, rr])}${x} + ${num(rr * rr)} + ${a})`.replace(`${P([1, rr])}${x}`, `${sup(x, 2)} ${sgn(rr)}${x}`) + `<br>${num(3 * rr * rr)} + ${a} = ${num(kk)} → ${a} = ${num(A)}, ${b} = ${num(B)} → ${num(v)}`, `${TIPC}, 분모 → 0이면 분자 → 0`);
    },
    // 불연속인 점
    { min: 1, max: 3, f: (R, L) => {
      const TIPD = `유리함수 ${fr('<i>f</i>(<i>x</i>)', '<i>g</i>(<i>x</i>)')}는 ${gx} = 0인 ${x}에서 정의되지 않으므로 불연속`;
      if (L === 1) { const r = R.nz(-6, 6); let p; do { p = R.int(-5, 5); } while (p === -r);
        return res(`함수 ${fx} = ${fr(P([1, p]), xm(r))}가 불연속인 ${x}의 값은?`, r, [-r, -p, p, 0, r + 1], `분모 ${xm(r)} = 0 → ${x} = ${num(r)}<br>불연속: ${x} = ${num(r)}`, TIPD); }
      if (L === 2) { let r, s; do { r = R.nz(-5, 5); s = R.nz(-5, 5); } while (r === s); const p = R.int(-5, 5); const v = r + s;
        return res(`함수 ${fx} = ${fr(P([1, p]), P([1, -(r + s), r * s]))}가 불연속인 모든 ${x}의 값의 합은?`, v, [-v, r * s, r - s, -r * s, v + 1], `${P([1, -(r + s), r * s])} = (${xm(r)})(${xm(s)}) = 0<br>${x} = ${num(r)}, ${num(s)} → 합 ${num(v)}`, TIPD); }
      const tp = R.int(0, 2); let B, C; do { B = R.int(-6, 6); C = R.int(-6, 9); } while (Math.sign(B * B - 4 * C) !== [-1, 0, 1][tp] || (tp === 1 && B % 2));
      const cnt = [0, 1, 2][tp];
      return { q: `함수 ${fx} = ${fr(P([1, R.nz(-3, 3)]), P([1, B, C]))}가 불연속인 ${x}의 개수는?`, a: String(cnt), d: ['0', '1', '2', '3', '4'].filter(s => s !== String(cnt)), e: `${P([1, B, C])} = 0의 판별식 <i>D</i> = ${num(B * B - 4 * C)}<br>서로 다른 실근 ${cnt}개 → 불연속인 점 ${cnt}개`, t: TIPD };
    } },
    // 사잇값 정리
    { min: 2, max: 5, f: (R, L) => {
      const TIPM = `사잇값 정리: ${fx}가 [${a}, ${b}]에서 연속이고 ${fa(a)}${fa(b)} &lt; 0이면 (${a}, ${b})에서 ${fx} = 0의 실근이 적어도 하나`;
      if (L <= 3) { const cc = L === 2 ? 1 : R.int(2, 3); const Fn = t => t ** 3 + cc * t; let n, c0; for (;;) { n = R.int(-2, 1); const lo = Fn(n), hi = Fn(n + 1); const cand = range(lo + 1, hi - 1); if (cand.length) { c0 = -R.pick(cand); break; } }
        const A = [1, 0, cc, c0]; return res(`방정식 ${P(A)} = 0이 열린구간 (${'<i>n</i>'}, ${'<i>n</i>'} + 1)에서 실근을 가질 때, 정수 <i>n</i>의 값은?`, n, [n + 1, n - 1, n + 2, -n, c0], `<i>f</i>(${x}) = ${P(A)}: ${fa(num(n))} = ${num(pev(A, n))} &lt; 0, ${fa(num(n + 1))} = ${num(pev(A, n + 1))} &gt; 0<br>사잇값 정리 → <i>n</i> = ${num(n)}`, TIPM); }
      const xs = range(-1, 3).concat(L === 5 ? [4] : []); let ys, cnt;
      for (;;) { ys = xs.map(() => (L === 5 && R.chance(.25) ? 0 : R.nz(-6, 6))); cnt = ys.filter(v => v === 0).length; for (let i = 0; i + 1 < ys.length; i++) if (ys[i] * ys[i + 1] < 0) cnt++; if (cnt >= 2) break; }
      const I = L === 5 ? `닫힌구간 [−1, 4]` : `열린구간 (−1, 3)`;
      return res(`연속함수 ${fx}에 대하여 다음 표와 같을 때, 방정식 ${fx} = 0은 ${I}에서 적어도 몇 개의 실근을 갖는가?${vtab(xs, ys)}`, cnt, [cnt + 1, cnt - 1, cnt + 2, xs.length], `부호가 바뀌는 구간마다 실근 1개${L === 5 ? ', 함숫값이 0인 점도 실근' : ''}<br>적어도 ${cnt}개`, TIPM);
    } },
    // 연속함수의 성질
    { min: 1, max: 3, f: (R, L) => {
      const T = [[`다항함수는 실수 전체의 집합에서 연속이다.`, `다항함수는 모든 점에서 극한값 = 함숫값`], [`${fx}, ${gx}가 ${x} = ${a}에서 연속이면 ${fx} + ${gx}도 ${x} = ${a}에서 연속이다.`, `연속함수의 합은 연속`], [`${fx}, ${gx}가 ${x} = ${a}에서 연속이면 ${fx}${gx}도 ${x} = ${a}에서 연속이다.`, `연속함수의 곱은 연속`], [`${fx}가 닫힌구간 [${a}, ${b}]에서 연속이면 ${fx}는 이 구간에서 최댓값과 최솟값을 갖는다.`, `최대·최소 정리`], [`함수 ${y} = ${fr(1, x)}은 ${x} = 0에서 불연속이다.`, `${x} = 0에서 정의되지 않는다`], [`${fx}가 [${a}, ${b}]에서 연속이고 ${fa(a)}${fa(b)} &lt; 0이면 방정식 ${fx} = 0은 (${a}, ${b})에서 적어도 하나의 실근을 갖는다.`, `사잇값 정리`]];
      const F = [[`${fx}가 ${x} = ${a}에서 극한값을 가지면 ${fx}는 ${x} = ${a}에서 연속이다.`, `극한값과 함숫값이 다를 수 있다`], [`${fx} + ${gx}가 ${x} = ${a}에서 연속이면 ${fx}, ${gx}도 ${x} = ${a}에서 연속이다.`, `반례: 불연속 함수와 그 반대 부호 함수의 합`], [`${fx}${gx}가 ${x} = ${a}에서 연속이면 ${fx}는 ${x} = ${a}에서 연속이다.`, `반례: ${gx} = 0이면 ${fx}가 불연속이어도 곱은 연속`], [`열린구간 (${a}, ${b})에서 연속인 함수는 반드시 최댓값을 갖는다.`, `최대·최소 정리는 닫힌구간에서만 성립`], [`함수 ${y} = ${fr(P([1, 0, -1]), xm(1))}은 실수 전체의 집합에서 연속이다.`, `${x} = 1에서 정의되지 않는다`], [`모든 함수 ${fx}에 대하여 ${fa(a)}${fa(b)} &lt; 0이면 방정식 ${fx} = 0은 (${a}, ${b})에서 실근을 갖는다.`, `연속이라는 조건이 있어야 한다`]];
      const r = TF(R, '함수의 연속에 대한 설명으로', T, F, R.chance(.4)); r.t = `${TIPC}, 연속함수의 합·차·곱·몫(분모 ≠ 0)은 연속`; return r;
    } },
    // 두 조건으로 상수 결정 · 곱의 연속
    { min: 3, max: 5, f: (R, L) => {
      if (L <= 4) { const r = R.pick([1, 2, -2]); const A = R.nz(-4, 4), B = R.nz(-4, 4); const c0 = r * r + A * r - B * r; const s = r + 1; const V = B * s + c0; const v = A + B;
        return res(`함수 ${pw(fx, [[`${sup(x, 2)} + ${a}${x}`, `${x} &lt; ${num(r)}`], [`${b}${x} ${sgn(c0)}`, `${x} ≥ ${num(r)}`]])}가 실수 전체의 집합에서 연속이고 ${fa(num(s))} = ${num(V)}일 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`.replace(` + 0`, ''), v, [A - B, A * B, B - A, -v, v + 2], `${fa(num(s))} = ${s === 1 ? '' : s === -1 ? '−' : num(s)}${b} ${sgn(c0)} = ${num(V)} → ${b} = ${num(B)}<br>연속: ${num(r * r)}${tm(r, a)} = ${num(B * r + c0)} → ${a} = ${num(A)}<br>${a} + ${b} = ${num(v)}`.replace(` + 0 =`, ' ='), `${TIPC}, 조건이 2개면 미지수 2개를 정할 수 있다`); }
      const r = R.pick([1, -1, 2, -2]); let p, q; do { p = R.int(-4, 4); q = R.int(-4, 4); } while (r * r + p === 2 * r + q);
      let A, B0; do { A = R.nz(-4, 4); B0 = -r * r - A * r; } while (B0 === 0);
      const s = R.int(-2, 3); const v = s * s + A * s + B0;
      return res(`두 함수 ${pw(fx, [[P([1, 0, p]), `${x} &lt; ${num(r)}`], [P([2, q]), `${x} ≥ ${num(r)}`]])}, ${gx} = ${sup(x, 2)} + ${a}${x} + ${b}에 대하여 함수 ${fx}${gx}가 실수 전체의 집합에서 연속이고 ${ga(0)} = ${num(B0)}일 때, ${ga(num(s))}의 값은?`, v, [s * s - A * s + B0, s * s + A * s - B0, pev([1, A, 0], s), v + 1, -v], `${fx}는 ${x} = ${num(r)}에서 불연속 (${num(r * r + p)} ≠ ${num(2 * r + q)}) → ${ga(num(r))} = 0<br>${b} = ${num(B0)}, ${num(r * r)}${tm(r, a)} ${sgn(B0)} = 0 → ${a} = ${num(A)}<br>${ga(num(s))} = ${num(v)}`, `${fx}가 ${x} = ${a}에서 불연속이어도 ${ga(a)} = 0이면 ${fx}${gx}는 ${x} = ${a}에서 연속`);
    } },
    // 닫힌구간에서의 최대·최소
    (R, L) => {
      const TIPX = `최대·최소 정리: 닫힌구간에서 연속인 함수는 최댓값과 최솟값을 갖는다 → 꼭짓점과 양 끝값 비교`;
      const lo = R.int(-3, 0), hi = R.int(1, 4);
      if (L === 1) { const K = R.int(-5, 5); const f = t => t * t + K; const v = Math.max(f(lo), f(hi));
        return res(`닫힌구간 [${num(lo)}, ${hi}]에서 함수 ${fx} = ${P([1, 0, K])}의 최댓값은?`, v, [K, Math.min(f(lo), f(hi)), f(lo) + f(hi), v + 1, hi * hi], `꼭짓점 ${x} = 0에서 최소 ${num(K)}, 양 끝값 ${num(f(lo))}, ${num(f(hi))}<br>최댓값 ${num(v)}`, TIPX); }
      if (L <= 3) { const hh = R.int(lo, hi), K = R.int(-5, 5); const sg = L === 2 ? 1 : -1; const f = t => sg * (t - hh) ** 2 + K; const cands = [f(lo), f(hi), f(hh)]; const M = Math.max(...cands), m = Math.min(...cands); const v = M + m;
        return res(`닫힌구간 [${num(lo)}, ${hi}]에서 함수 ${fx} = ${P([sg, -2 * sg * hh, sg * hh * hh + K])}의 최댓값과 최솟값의 합은?`, v, [M - m, M, m, f(lo) + f(hi), v + 1], `${fx} = ${sg < 0 ? '−' : ''}${hh ? `(${xm(hh)})<sup>2</sup>` : sup(x, 2)}${K ? ' ' + sgn(K) : ''}, 양 끝값 ${num(f(lo))}, ${num(f(hi))}<br>최댓값 ${num(M)}, 최솟값 ${num(m)} → ${num(v)}`, TIPX); }
      if (L === 4) { let p, cc, d0, lo2, hi2; do { p = R.nz(-3, 3); cc = R.nz(-3, 3); d0 = R.int(-6, 6); lo2 = p + R.int(1, 2); hi2 = lo2 + R.int(1, 3); } while (cc * p + d0 === 0);
        const f = t => (cc * t + d0) / (t - p); const v = f(lo2) + f(hi2);
        return res(`닫힌구간 [${lo2}, ${hi2}]에서 함수 ${fx} = ${fr(P([cc, d0]), xm(p))}의 최댓값과 최솟값의 합은?`, v, [f(lo2) - f(hi2), f(hi2), f(lo2), v + 1, -v], `분모가 0이 되는 ${iga(`${x} = ${num(p)}`)} 구간 밖 → 구간에서 연속이고 한 방향으로 증가(감소)<br>양 끝값 ${fq(f(lo2))}, ${fq(f(hi2))} → 합 ${fq(v)}`, TIPX); }
      const hh = R.int(1, 3); const lo2 = R.int(-2, 0), hi2 = R.int(2 * hh - 1, 2 * hh + 2); const f = t => Math.abs(t * t - 2 * hh * t); const cs = [lo2, hi2, hh, 0, 2 * hh].filter(t => t >= lo2 && t <= hi2).map(f); const M = Math.max(...cs), m = Math.min(...cs); const v = M + m;
      return res(`닫힌구간 [${num(lo2)}, ${hi2}]에서 함수 ${fx} = |${P([1, -2 * hh, 0])}|의 최댓값과 최솟값의 합은?`, v, [M, M - 1, hh * hh, f(lo2) + f(hi2), v + hh], `${P([1, -2 * hh, 0])} = (${xm(hh)})<sup>2</sup> − ${hh * hh}, 절댓값을 씌워 그래프를 접어 올림<br>후보: 양 끝 ${f(lo2)}, ${f(hi2)}, ${x} = ${hh}에서 ${hh * hh}, 근에서 0<br>최댓값 ${M}, 최솟값 ${m} → ${v}`, `|${fx}|의 그래프: ${fx} &lt; 0인 부분을 ${x}축 위로 접어 올린다`);
    },
  ];

  /* ===== 3. 미분계수와 도함수 ===== */
  const TIPD1 = `${fpa(a)} = ${LH} ${fr(`<i>f</i>(${a} + ${h_}) − ${fa(a)}`, h_)} = ${LX(a)} ${fr(`${fx} − ${fa(a)}`, `${x} − ${a}`)}`;
  const TIPDR = `(${sup(x, '<i>n</i>')})′ = <i>n</i>${sup(x, '<i>n</i>−1')}, {${fx}${gx}}′ = ${F_} ′(${x})${gx} + ${fx}${G_} ′(${x})`;
  const U3 = [
    // 평균변화율
    { min: 1, max: 3, f: (R, L) => {
      const TIPA = `${x}의 값이 ${a}에서 ${b}까지 변할 때의 평균변화율 = ${fr(`${fa(b)} − ${fa(a)}`, `${b} − ${a}`)}`;
      let lo, hi; do { lo = R.int(-3, 2); hi = R.int(lo + 1, 5); } while (false);
      if (L <= 2) { const A = L === 1 ? [1, 0, 0] : [1, R.nz(-5, 5), R.int(-5, 5)]; const v = (pev(A, hi) - pev(A, lo)) / (hi - lo);
        return res(`함수 ${fx} = ${P(A)}에서 ${x}의 값이 ${num(lo)}에서 ${hi}까지 변할 때의 평균변화율은?`, v, [pev(A, hi) - pev(A, lo), (pev(A, hi) + pev(A, lo)) / (hi - lo), 2 * lo + A[1], 2 * hi + A[1], v + 1], `${fr(`${fa(hi)} − ${fa(num(lo))}`, `${hi} − ${paren(lo)}`)} = ${fr(`${num(pev(A, hi))} − ${paren(pev(A, lo))}`, hi - lo)}<br>= ${fq(v)}`, TIPA); }
      if (R.chance(.5)) { const A = [1, 0, 0, 0]; const v = (hi ** 3 - lo ** 3) / (hi - lo);
        return res(`함수 ${fx} = ${sup(x, 3)}에서 ${x}의 값이 ${num(lo)}에서 ${hi}까지 변할 때의 평균변화율은?`, v, [hi ** 3 - lo ** 3, 3 * hi * hi, (hi * hi + lo * lo), v + 1, 3 * lo * lo], `${fr(`${hi ** 3} − ${paren(lo ** 3)}`, hi - lo)}<br>= ${fq(v)}`, TIPA); }
      let lo2, hi2; do { lo2 = R.int(-3, 2); hi2 = lo2 + 2 * R.int(1, 3); } while (false); const p = R.nz(-5, 5); const cc = (lo2 + hi2) / 2;
      return res(`함수 ${fx} = ${P([1, p, 0])}에서 ${x}의 값이 ${num(lo2)}에서 ${hi2}까지 변할 때의 평균변화율과 ${x} = ${c_}에서의 미분계수가 같을 때, ${c_}의 값은?`, cc, [cc + 1, lo2 + hi2 + p, (hi2 - lo2) / 2, cc - 1, lo2 + hi2], `평균변화율 = ${num(lo2)} + ${hi2} ${sgn(p)} = ${num(lo2 + hi2 + p)}<br>${fpa(c_)} = 2${c_} ${sgn(p)} = ${num(lo2 + hi2 + p)} → ${c_} = ${num(cc)}`, `${TIPA}, ${fpa(x)} = 2${x} + <i>p</i>`);
    } },
    // 미분계수의 정의
    (R, L) => {
      const r = R.nz(-3, 3);
      if (L <= 2) { const A = L === 1 ? [1, R.nz(-5, 5), R.int(-5, 5)] : [1, 0, R.nz(-5, 5), R.int(-5, 5)]; const v = pev(pd(A), r);
        return res(`함수 ${fx} = ${P(A)}에 대하여 ${LH} ${fr(`<i>f</i>(${num(r)} + ${h_}) − ${fa(num(r))}`, h_)}의 값은?`, v, [pev(A, r), pev(pd(A), -r), v + 1, 2 * v, -v], `주어진 식 = ${fpa(num(r))}, ${fpa(x)} = ${P(pd(A))}<br>${fpa(num(r))} = ${num(v)}`, TIPD1); }
      const m = R.nz(-6, 6);
      if (L <= 4) { const p = R.int(2, 4), q = L === 4 ? R.int(1, 3) : 0; const v = (p + q) * m; const ex = q ? `<i>f</i>(${num(r)} + ${p}${h_}) − <i>f</i>(${num(r)} − ${q === 1 ? '' : q}${h_})` : `<i>f</i>(${num(r)} + ${p}${h_}) − ${fa(num(r))}`;
        return res(`미분가능한 함수 ${fx}에 대하여 ${fpa(num(r))} = ${num(m)}일 때, ${LH} ${fr(ex, h_)}의 값은?`, v, [p * m, (p - q) * m, m, q ? p * q * m : m / p, -v], q ? `= ${LH} ${fr(`<i>f</i>(${num(r)} + ${p}${h_}) − ${fa(num(r))}`, `${p}${h_}`)}×${p} + ${LH} ${fr(`<i>f</i>(${num(r)} − ${q === 1 ? '' : q}${h_}) − ${fa(num(r))}`, `−${q === 1 ? '' : q}${h_}`)}×${q}<br>= (${p} + ${q}) × ${paren(m)} = ${num(v)}` : `= ${LH} ${fr(`<i>f</i>(${num(r)} + ${p}${h_}) − ${fa(num(r))}`, `${p}${h_}`)} × ${p}<br>= ${p} × ${paren(m)} = ${num(v)}`, `${LH} ${fr(`<i>f</i>(${a} + <i>p</i>${h_}) − ${fa(a)}`, h_)} = <i>p</i>${fpa(a)}`); }
      const u = R.nz(-5, 5);
      if (R.chance(.5)) { const v = 2 * r * u - r * r * m;
        return res(`미분가능한 함수 ${fx}에 대하여 ${fa(num(r))} = ${num(u)}, ${fpa(num(r))} = ${num(m)}일 때, ${LX(num(r))} ${fr(`${sup(x, 2)}${fa(num(r))} − ${num(r * r)}${fx}`, xm(r))}의 값은?`, v, [2 * r * u + r * r * m, r * r * m - 2 * r * u, 2 * r * m - r * r * u, -v, u - m], `분자 = (${sup(x, 2)} − ${r * r})${fa(num(r))} − ${r * r}{${fx} − ${fa(num(r))}}<br>→ ${num(2 * r)}×${paren(u)} − ${r * r}×${paren(m)} = ${num(v)}`, `분자에 ${fa(a)}를 빼고 더해 ${fr(`${fx} − ${fa(a)}`, `${x} − ${a}`)} 꼴을 만든다, ${TIPD1}`); }
      const v = m / (2 * r);
      return res(`미분가능한 함수 ${fx}에 대하여 ${fpa(num(r))} = ${num(m)}일 때, ${LX(num(r))} ${fr(`${fx} − ${fa(num(r))}`, P([1, 0, -r * r]))}의 값은?`, v, [2 * r * m, m / r, -v, m, m / (r * r)], `= ${LX(num(r))} ${fr(`${fx} − ${fa(num(r))}`, xm(r))} × ${fr(1, P([1, r]))}<br>= ${num(m)} × ${fr(1, num(2 * r))} = ${fq(v)}`, TIPD1);
    },
    // 도함수 계산
    { min: 1, max: 4, f: (R, L) => {
      const cc = R.int(-2, 2); let A, how;
      if (L === 1) { A = [R.int(1, 3), 0, R.nz(-5, 5), R.int(-4, 4)]; }
      else if (L === 2) { A = [R.nz(-2, 2), R.nz(-4, 4), R.nz(-5, 5), R.int(-5, 5)]; }
      else if (L === 3) { const p = R.nz(-4, 4), q = R.nz(-3, 3); const A1 = [1, 0, p], A2 = [1, q]; A = pmul(A1, A2); const v = 2 * cc * (cc + q) + (cc * cc + p);
        return res(`함수 ${fx} = (${P(A1)})(${P(A2)})에 대하여 ${fpa(num(cc))}의 값은?`, v, [2 * cc * (cc + q), cc * cc + p, 2 * cc, pev(A, cc), v + 2], `${fpa(x)} = 2${x}(${P(A2)}) + (${P(A1)})×1<br>${fpa(num(cc))} = ${num(2 * cc * (cc + q))} ${sgn(cc * cc + p)} = ${num(v)}`, TIPDR); }
      else { const p = R.nz(-3, 3), q = R.int(-3, 3); const inner = [1, p, q]; const iv = pev(inner, cc); const v = 3 * iv * iv * (2 * cc + p);
        return res(`함수 ${fx} = (${P(inner)})<sup>3</sup>에 대하여 ${fpa(num(cc))}의 값은?`, v, [3 * iv * iv, iv ** 3, 3 * iv * (2 * cc + p), 2 * cc + p, v + 3], `${fpa(x)} = 3(${P(inner)})<sup>2</sup>(${P([2, p])})<br>${fpa(num(cc))} = 3×${paren(iv)}<sup>2</sup>×${paren(2 * cc + p)} = ${num(v)}`, `{${fx}}<sup><i>n</i></sup>의 도함수: <i>n</i>{${fx}}<sup><i>n</i>−1</sup>${F_} ′(${x})`); }
      const D = pd(A); const v = pev(D, cc);
      return res(`함수 ${fx} = ${P(A)}에 대하여 ${fpa(num(cc))}의 값은?`, v, [pev(A, cc), pev(D, -cc), v + 1, D[D.length - 1], -v], `${fpa(x)} = ${P(D)}<br>${fpa(num(cc))} = ${num(v)}`, TIPDR);
    } },
    // 미분가능성
    { min: 3, max: 5, f: (R, L) => {
      const TIPB = `${x} = ${a}에서 미분가능 ⇔ 연속(함숫값 일치) + 좌·우 미분계수 일치`;
      const r = R.pick([1, -1, 2]);
      if (L === 3) { const c0 = R.int(-5, 5); const B = 3 * r * r, A = B * r + c0 - r ** 3; const v = A + B;
        return res(`함수 ${pw(fx, [[`${sup(x, 3)} + ${a}`, `${x} &lt; ${num(r)}`], [`${b}${x} ${sgn(c0)}`, `${x} ≥ ${num(r)}`]])}가 ${x} = ${num(r)}에서 미분가능할 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`.replace(' + 0 (', ' ('), v, [A - B, B, A, -v, v + r], `미분계수: ${3}×${paren(r)}<sup>2</sup> = ${b} → ${b} = ${B}<br>연속: ${num(r ** 3)} + ${a} = ${num(B * r)} ${sgn(c0)} → ${a} = ${num(A)}<br>${a} + ${b} = ${num(v)}`.replace(' + 0 →', ' →'), TIPB); }
      if (L === 4) { const A = 6 * r * r - 2 * r, B = 2 * r ** 3 - r * r - A * r; const v = A + B;
        return res(`함수 ${pw(fx, [[`${sup(x, 2)} + ${a}${x} + ${b}`, `${x} &lt; ${num(r)}`], [`2${sup(x, 3)}`, `${x} ≥ ${num(r)}`]])}가 실수 전체의 집합에서 미분가능할 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, v, [A - B, A * B, B - A, -v, A], `미분계수: ${num(2 * r)} + ${a} = ${num(6 * r * r)} → ${a} = ${num(A)}<br>연속: ${num(r * r)}${tm(r, a)} + ${b} = ${num(2 * r ** 3)} → ${b} = ${num(B)}<br>${a} + ${b} = ${num(v)}`, TIPB); }
      const A = R.nz(-3, 3), B = R.nz(-5, 5), p = R.int(-3, 3); const s = 2 * A * r + B - 3 * r * r - 2 * p * r; const t0 = A * r * r + B * r - r ** 3 - p * r * r - s * r; const Q = [1, p, s, t0]; const v = A * B;
      return res(`함수 ${pw(fx, [[`${a}${sup(x, 2)} + ${b}${x}`, `${x} &lt; ${num(r)}`], [P(Q), `${x} ≥ ${num(r)}`]])}가 실수 전체의 집합에서 미분가능할 때, 상수 ${a}, ${b}에 대하여 ${a}${b}의 값은?`, v, [A + B, A - B, -v, B - A, v + 1], `연속: ${r * r === 1 ? '' : r * r}${a} ${r < 0 ? '−' : '+'} ${Math.abs(r) === 1 ? '' : Math.abs(r)}${b} = ${num(pev(Q, r))}, 미분계수: ${num(2 * r)}${a} + ${b} = ${num(pev(pd(Q), r))}<br>연립하면 ${a} = ${num(A)}, ${b} = ${num(B)}<br>${a}${b} = ${num(v)}`, TIPB);
    } },
    // 조건으로 함수 결정
    { min: 1, max: 4, f: (R, L) => {
      if (L === 1) { const A = R.nz(-5, 5), r = R.nz(-2, 3); const m = 2 * r + A;
        return res(`함수 ${fx} = ${sup(x, 2)} + ${a}${x}에 대하여 ${fpa(num(r))} = ${num(m)}일 때, 상수 ${a}의 값은?`, A, [m - r, -A, m, A + 2, m + 2 * r], `${fpa(x)} = 2${x} + ${a}<br>${num(2 * r)} + ${a} = ${num(m)} → ${a} = ${num(A)}`, `(${sup(x, '<i>n</i>')})′ = <i>n</i>${sup(x, '<i>n</i>−1')}, (상수)′ = 0`); }
      if (L === 2) { const A = R.nz(-4, 4), r = R.nz(-2, 2); const m = 3 * r * r + 2 * A * r;
        return res(`함수 ${fx} = ${sup(x, 3)} + ${a}${sup(x, 2)}에 대하여 ${fpa(num(r))} = ${num(m)}일 때, 상수 ${a}의 값은?`, A, [-A, m - 3, A + 1, (m - 3) / 2, 2 * A], `${fpa(x)} = 3${sup(x, 2)} + 2${a}${x}<br>${num(3 * r * r)} + ${paren(2 * r)}${a} = ${num(m)} → ${a} = ${num(A)}`, `(${sup(x, '<i>n</i>')})′ = <i>n</i>${sup(x, '<i>n</i>−1')}`); }
      if (L === 3) { const A = R.nz(-5, 5), B = R.int(-5, 5); const u = 1 + A + B, m = 2 + A; const s = R.pick([2, 3, -1]); const v = s * s + A * s + B;
        return res(`함수 ${fx} = ${sup(x, 2)} + ${a}${x} + ${b}가 ${fa(1)} = ${num(u)}, ${fpa(1)} = ${num(m)}을 만족시킬 때, ${fa(num(s))}의 값은?`.replace(`= ${num(m)}을`, eul(`= ${num(m)}`)), v, [s * s + A * s - B, s * s - A * s + B, 2 * s + A, v + 1, u], `${fpa(1)} = 2 + ${a} = ${num(m)} → ${a} = ${num(A)}, ${fa(1)} = 1 + ${a} + ${b} = ${num(u)} → ${b} = ${num(B)}<br>${fa(num(s))} = ${num(v)}`, `미지수의 개수만큼 조건식을 세운다, (${sup(x, '<i>n</i>')})′ = <i>n</i>${sup(x, '<i>n</i>−1')}`); }
      const A = R.nz(-3, 3), B = R.nz(-5, 5); const m1 = 3 + 2 * A + B, m2 = 3 - 2 * A + B; const v = 8 + 4 * A + 2 * B;
      return res(`함수 ${fx} = ${sup(x, 3)} + ${a}${sup(x, 2)} + ${b}${x}에 대하여 ${fpa(1)} = ${num(m1)}, ${fpa(-1)} = ${num(m2)}일 때, ${fa(2)}의 값은?`.replace(fpa(-1), fpa('−1')), v, [A * B, 8 + 4 * A - 2 * B, 4 * A + 2 * B, v + 2, m1 + m2], `${fpa(x)} = 3${sup(x, 2)} + 2${a}${x} + ${b}: 3 + 2${a} + ${b} = ${num(m1)}, 3 − 2${a} + ${b} = ${num(m2)}<br>${a} = ${num(A)}, ${b} = ${num(B)}<br>${fa(2)} = 8 + 4${a} + 2${b} = ${num(v)}`, `(${sup(x, '<i>n</i>')})′ = <i>n</i>${sup(x, '<i>n</i>−1')}, 조건식 두 개를 연립`);
    } },
    // 미분과 다항식의 나눗셈
    { min: 4, max: 5, f: (R, L) => {
      const TIPR = `${fx}가 (${x} − ${a})<sup>2</sup>으로 나누어떨어짐 ⇔ ${fa(a)} = 0, ${fpa(a)} = 0`;
      const [n, r] = R.pick([[3, 1], [4, 1], [5, 1], [6, 1], [7, 1], [3, -1], [4, -1], [5, -1], [3, 2], [4, 2]]);
      const A = -n * r ** (n - 1), B = (n - 1) * r ** n;
      if (L === 4) { const ask = R.chance(.5); const v = ask ? B - A : A * B;
        return res(`다항식 ${sup(x, n)} + ${a}${x} + ${b}가 (${xm(r)})<sup>2</sup>으로 나누어떨어질 때, 상수 ${a}, ${b}에 대하여 ${ask ? `${b} − ${a}` : `${a}${b}`}의 값은?`, v, ask ? [A + B, A - B, A * B, v + 1] : [A + B, B - A, -v, A * B + 1], `<i>f</i>(${x}) = ${sup(x, n)} + ${a}${x} + ${b}: ${fpa(num(r))} = ${n}×${paren(r)}<sup>${n - 1}</sup> + ${a} = 0 → ${a} = ${num(A)}<br>${fa(num(r))} = ${num(r ** n)} + ${paren(r)}×${paren(A)} + ${b} = 0 → ${b} = ${num(B)}<br>${ask ? `${b} − ${a}` : `${a}${b}`} = ${num(v)}`, TIPR); }
      const s = R.int(-2, 3); const Rx = t => n * r ** (n - 1) * (t - r) + r ** n; const v = Rx(s);
      return res(`다항식 ${sup(x, n)}을 (${xm(r)})<sup>2</sup>으로 나누었을 때의 나머지를 <i>R</i>(${x})라 할 때, <i>R</i>(${num(s)})의 값은?`, v, [s ** n, n * s - (n - 1), n * r ** (n - 1) * s, v + 1, r ** n], `${sup(x, n)} = (${xm(r)})<sup>2</sup><i>Q</i>(${x}) + <i>p</i>${x} + <i>q</i>, 양변을 미분하여 ${x} = ${num(r)} 대입<br><i>p</i> = ${num(n * r ** (n - 1))}, <i>p</i>×${paren(r)} + <i>q</i> = ${num(r ** n)} → <i>R</i>(${x}) = ${P([n * r ** (n - 1), r ** n - n * r ** n])}<br><i>R</i>(${num(s)}) = ${num(v)}`, `${TIPR}, 나머지 <i>R</i>(${x}) = <i>p</i>${x} + <i>q</i>로 놓고 항등식을 미분`);
    } },
    // 극한으로 주어진 조건 + 곱의 미분
    { min: 3, max: 5, f: (R, L) => {
      const r = R.nz(-2, 3), u = R.nz(-5, 5), m = R.nz(-5, 5); const head = `다항함수 ${fx}가 ${LX(num(r))} ${fr(`${fx} ${sgn(-u)}`, xm(r))} = ${num(m)}을 만족시킨다.`.replace(`= ${num(m)}을`, eul(`= ${num(m)}`));
      const e0 = `${fa(num(r))} = ${num(u)}, ${fpa(num(r))} = ${num(m)}`;
      if (L === 3) { const p = R.int(-3, 3); const v = 2 * r * u + (r * r + p) * m;
        return res(`${head} ${gx} = (${P([1, 0, p])})${fx}일 때, ${gpa(num(r))}의 값은?`, v, [2 * r * m + (r * r + p) * u, (r * r + p) * m, 2 * r * u, v + 1, -v], `${e0}<br>${gpa(x)} = 2${x}${fx} + (${P([1, 0, p])})${F_} ′(${x})<br>${gpa(num(r))} = ${num(2 * r * u)} ${sgn((r * r + p) * m)} = ${num(v)}`, `${TIPDR}, 분모 → 0이고 수렴하면 분자 → 0`); }
      if (L === 4) { const v = 2 * u * m;
        return res(`${head} ${gx} = {${fx}}<sup>2</sup>일 때, ${gpa(num(r))}의 값은?`, v, [u * m, u * u, 2 * m, m * m, v + 2], `${e0}<br>${gpa(x)} = 2${fx}${F_} ′(${x}) → ${gpa(num(r))} = 2 × ${paren(u)} × ${paren(m)} = ${num(v)}`, `{${fx}}<sup>2</sup>의 도함수 = 2${fx}${F_} ′(${x}), 분모 → 0이고 수렴하면 분자 → 0`); }
      const p = R.nz(-3, 3); const v = u + r * m + p * m;
      return res(`${head} ${gx} = (${P([1, p])})${fx}일 때, ${LX(num(r))} ${fr(`${gx} − ${ga(num(r))}`, xm(r))}의 값은?`, v, [u + r * m, r * m + p * m, u * m, v + 1, -v], `${e0}, 구하는 값 = ${gpa(num(r))}<br>${gpa(x)} = ${fx} + (${P([1, p])})${F_} ′(${x})<br>${gpa(num(r))} = ${num(u)} + ${paren(r + p)}×${paren(m)} = ${num(v)}`, `${TIPD1}, ${TIPDR}`);
    } },
  ];

  /* ===== 4. 도함수의 활용 ===== */
  const TIPT = `곡선 ${y} = ${fx} 위의 점 (${a}, ${fa(a)})에서의 접선: ${y} − ${fa(a)} = ${fpa(a)}(${x} − ${a})`;
  const TIPE = `${fpa(x)}의 부호가 + → −로 바뀌면 극대, − → +로 바뀌면 극소`;
  const cubic2 = (r, s, K) => [2, -3 * (r + s), 6 * r * s, K]; // f' = 6(x−r)(x−s)
  const U4 = [
    // 접선
    (R, L) => {
      if (L === 1) { const p = R.nz(-5, 5), q = R.int(-5, 5), r = R.nz(-3, 3); const A = [1, p, q]; const v = 2 * r + p;
        return res(`곡선 ${y} = ${P(A)} 위의 점 (${num(r)}, ${num(pev(A, r))})에서의 접선의 기울기는?`, v, [pev(A, r), 2 * r, r + p, -v, v + 1], `${y}′ = ${P(pd(A))}<br>${x} = ${num(r)}: ${num(v)}`, `접선의 기울기 = ${fpa(a)}`); }
      if (L === 2) { const A = [1, R.nz(-3, 3), R.nz(-4, 4), R.int(-4, 4)]; const r = R.nz(-2, 2); const m = pev(pd(A), r), fr0 = pev(A, r); const v = fr0 - m * r;
        return res(`곡선 ${y} = ${P(A)} 위의 점 (${num(r)}, ${num(fr0)})에서의 접선의 ${y}절편은?`, v, [fr0 + m * r, m, fr0, -v, v + 1], `기울기 ${fpa(num(r))} = ${num(m)} → 접선 ${y} − ${paren(fr0)} = ${num(m)}(${xm(r)})` + `<br>${x} = 0: ${y} = ${num(v)}`, TIPT); }
      if (L === 3) { const p = R.nz(-5, 5), q = R.int(-5, 5); const x0 = R.nz(-3, 3); const m = 2 * x0 + p; const A = [1, p, q]; const v = pev(A, x0) - m * x0;
        return res(`곡선 ${y} = ${P(A)}에 접하고 기울기가 ${num(m)}인 직선의 ${y}절편은?`, v, [pev(A, x0), pev(A, x0) + m * x0, q, -v, v + 2], `${y}′ = ${P(pd(A))} = ${num(m)} → 접점의 ${x}좌표 ${num(x0)}, 접점 (${num(x0)}, ${num(pev(A, x0))})<br>접선: ${y} = ${num(m)}(${xm(x0)}) ${sgn(pev(A, x0))} → ${y}절편 ${num(v)}`, TIPT); }
      if (L === 4) { const s = R.int(1, 3), K = R.int(-3, 4); const v = -4 * s * s; const yP = K - s * s;
        return res(`점 (0, ${num(yP)})에서 곡선 ${y} = ${P([1, 0, K])}에 그은 두 접선의 기울기의 곱은?`, v, [4 * s * s, -2 * s * s, -s * s, 0, -4 * s], `접점 (<i>t</i>, ${P([1, 0, K], t_)}): 접선 ${y} = 2<i>t</i>(${x} − <i>t</i>) + ${iga(P([1, 0, K], t_))} ${eul(`(0, ${num(yP)})`)} 지남<br>−<i>t</i><sup>2</sup> ${sgn(K)} = ${num(yP)} → <i>t</i> = ±${s} → 기울기 ±${2 * s}<br>곱: ${num(v)}`, `곡선 밖의 점에서 그은 접선: 접점을 (<i>t</i>, <i>f</i>(<i>t</i>))로 놓고 그 점을 대입`); }
      let p, r; do { p = R.int(-4, 4); r = R.nz(-2, 2); } while (3 * r === -p); const q = R.int(-5, 5), c0 = R.int(-4, 4); const A = [1, p, q, c0]; const v = -p - 2 * r;
      return res(`곡선 ${y} = ${P(A)} 위의 점 (${num(r)}, ${num(pev(A, r))})에서의 접선이 이 곡선과 만나는 점 중 접점이 아닌 점의 ${x}좌표는?`, v, [p - 2 * r, -p + 2 * r, -2 * r, r, v + 1], `${fx} − (접선) = (${xm(r)})<sup>2</sup>(${x} − ${be}) 꼴, 세 근의 합: ${r} + ${r} + ${be} = ${num(-p)}`.replace(`${r} + ${r}`, `${paren(r)} + ${paren(r)}`) + `<br>${be} = ${num(v)}`, `삼차함수와 접선: (${x} − 접점)<sup>2</sup>(${x} − 교점) = 0, 근과 계수의 관계 (세 근의 합 = −${fr('<i>b</i>', '<i>a</i>')})`);
    },
    // 증가·감소
    { min: 2, max: 5, f: (R, L) => {
      const TIPI = `${fpa(x)} ≥ 0이면 증가, ${fpa(x)} ≤ 0이면 감소. 삼차함수가 실수 전체에서 증가 ⇔ ${fpa(x)} ≥ 0 ⇔ <i>D</i>/4 ≤ 0`;
      if (L <= 3) { let r, s; do { r = R.int(-3, 2); s = R.int(r + 1, 4); } while (L === 3 && (r + s) % 2 !== 0);
        if (L === 2) { const A = cubic2(r, s, R.int(-3, 3)); const ask = R.chance(.5); const v = ask ? s - r : r + s;
          return res(`함수 ${iga(`${fx} = ${P(A)}`)} 감소하는 구간이 [${al}, ${be}]일 때, ${ask ? `${be} − ${al}` : `${al} + ${be}`}의 값은?`, v, ask ? [r + s, r * s, s - r + 1, s] : [s - r, r * s, -v, v + 1], `${fpa(x)} = ${P(pd(A))} = 6(${xm(r)})(${xm(s)}) ≤ 0<br>${num(r)} ≤ ${x} ≤ ${num(s)} → ${num(v)}`, TIPI); }
        const A = -3 * (r + s) / 2, B = 3 * r * s; const v = A + B;
        return res(`함수 ${fx} = ${sup(x, 3)} + ${a}${sup(x, 2)} + ${b}${x}가 닫힌구간 [${num(r)}, ${num(s)}]에서 감소하고, 나머지 구간에서 증가할 때, 상수 ${a}, ${b}에 대하여 ${a} + ${b}의 값은?`, v, [A - B, A * B, B - A, -v, r + s], `${fpa(x)} = 3${sup(x, 2)} + 2${a}${x} + ${b} = 3(${xm(r)})(${xm(s)}) = ${P([3, -3 * (r + s), 3 * r * s])}<br>${a} = ${num(A)}, ${b} = ${num(B)}<br>${a} + ${b} = ${num(v)}`, TIPI); }
      if (L === 4) { const B = R.pick([1, 2, 3, 4, 5, 6, 8, 12]); const as = range(-20, 20).filter(t => t * t <= 3 * B); const sg = R.chance(.5) ? 1 : -1; const v = as.length;
        return res(`함수 ${fx} = ${sg < 0 ? '−' : ''}${sup(x, 3)} ${sg < 0 ? '−' : '+'} ${a}${sup(x, 2)} ${sg < 0 ? '−' : '+'} ${B === 1 ? '' : B}${x}가 실수 전체의 집합에서 ${sg < 0 ? '감소' : '증가'}하도록 하는 정수 ${a}의 개수는?`, v, [v + 1, v - 1, v + 2, 2 * B], `${sg < 0 ? `−${fpa(x)}` : fpa(x)} = 3${sup(x, 2)} + 2${a}${x} + ${B} ≥ 0 이 항상 성립<br><i>D</i>/4 = ${sup(a, 2)} − ${3 * B} ≤ 0 → 정수 ${a}: ${v}개`, TIPI); }
      const kk = R.pick([1, 2, 3, -1, -2]); const as = range(-30, 30).filter(t => t * t - 3 * kk * t <= 0); const v = as.length;
      return res(`함수 ${fx} = ${sup(x, 3)} + ${a}${sup(x, 2)} ${kk < 0 ? '−' : '+'} ${Math.abs(kk) === 1 ? '' : Math.abs(kk)}${a}${x}가 실수 전체의 집합에서 증가하도록 하는 정수 ${a}의 개수는?`, v, [v + 1, v - 1, 3 * Math.abs(kk), v + 2], `${fpa(x)} = 3${sup(x, 2)} + 2${a}${x} ${kk < 0 ? '−' : '+'} ${Math.abs(kk) === 1 ? '' : Math.abs(kk)}${a} ≥ 0<br><i>D</i>/4 = ${sup(a, 2)} ${kk < 0 ? '+' : '−'} ${3 * Math.abs(kk)}${a} ≤ 0 → ${kk > 0 ? `0 ≤ ${a} ≤ ${3 * kk}` : `${3 * kk} ≤ ${a} ≤ 0`}<br>정수 ${a}: ${v}개`, TIPI);
    } },
    // 극값
    (R, L) => {
      if (L === 1) { const r = R.int(1, 2), K = R.int(-4, 4); const A = [1, 0, -3 * r * r, K]; const ask = R.chance(.6); const v = ask ? 2 * r ** 3 + K : -2 * r ** 3 + K;
        return res(`함수 ${fx} = ${P(A)}의 ${ask ? '극댓값' : '극솟값'}은?`, v, [ask ? -2 * r ** 3 + K : 2 * r ** 3 + K, K, 2 * r ** 3, v + 1, -v], `${fpa(x)} = ${P(pd(A))} = 3(${P([1, r])})(${xm(r)})<br>${ask ? `${x} = ${num(-r)}에서 극대` : `${x} = ${r}에서 극소`}: ${ask ? fa(num(-r)) : fa(r)} = ${num(v)}`, TIPE); }
      if (L <= 3) { const r = R.int(-2, 1), s = r + R.int(1, 2), K = R.int(-5, 5); const A = cubic2(r, s, K); const M = pev(A, r), m = pev(A, s);
        if (L === 2) return res(`함수 ${fx} = ${P(A)}의 극댓값은?`, M, [m, M - K, pev(A, s + 1), M + 1, -M], `${fpa(x)} = 6(${xm(r)})(${xm(s)}) → ${x} = ${num(r)}에서 극대<br>극댓값 ${fa(num(r))} = ${num(M)}`, TIPE);
        const v = M - m; return res(`함수 ${fx} = ${P(A)}의 극댓값과 극솟값의 차는?`, v, [M + m, v + 1, (s - r) ** 2, 2 * v, M], `${x} = ${num(r)}에서 극대 ${num(M)}, ${x} = ${num(s)}에서 극소 ${num(m)}<br>차: ${num(v)}`, `${TIPE}, ${y} = 2${sup(x, 3)} + …: 극댓값 − 극솟값 = (${be} − ${al})<sup>3</sup>`); }
      if (L === 4) { const r = R.int(-3, 1), s = r + 2 * R.int(1, 2); const A = -3 * (r + s) / 2, B = 3 * r * s; const C = R.int(-5, 5); const Fn = [1, A, B, C]; const mv = pev(Fn, s), Mv = pev(Fn, r);
        return res(`함수 ${fx} = ${sup(x, 3)} + ${a}${sup(x, 2)} + ${b}${x} + ${c_}가 ${x} = ${num(r)}, ${x} = ${num(s)}에서 극값을 갖고, 극솟값이 ${num(mv)}일 때, 극댓값은?`, Mv, [mv + (s - r) ** 3, mv - (s - r) ** 3 / 2, Mv + 1, -Mv, mv + (s - r) ** 2], `${fpa(x)} = 3(${xm(r)})(${xm(s)}) → ${a} = ${num(A)}, ${b} = ${num(B)}, 극소는 ${x} = ${num(s)}<br>${fa(num(s))} = ${num(mv)} → ${c_} = ${num(C)}<br>극댓값 ${fa(num(r))} = ${num(Mv)}`, TIPE); }
      const p = R.int(1, 3), q = R.int(1, 3), K = R.int(-10, 10); const A = [3, -4 * (p - q), -6 * p * q, 0, K]; const vals = [pev(A, -q), pev(A, 0), pev(A, p)]; const ask = R.chance(.5); const v = ask ? Math.min(vals[0], vals[2]) : vals[0] + vals[1] + vals[2];
      return res(`함수 ${fx} = ${P(A)}의 ${ask ? '극솟값 중 작은 값' : '모든 극값의 합'}은?`, v, ask ? [Math.max(vals[0], vals[2]), vals[1], vals[0] + vals[2], v + 1] : [vals[0] + vals[2], v - vals[1], vals[1], v + 1], `${fpa(x)} = 12${x}(${P([1, q])})(${xm(p)}) → 극소 ${x} = ${num(-q)}, ${p}, 극대 ${x} = 0<br>${fa(num(-q))} = ${num(vals[0])}, ${fa(0)} = ${num(vals[1])}, ${fa(p)} = ${num(vals[2])}<br>${ask ? '작은 극솟값' : '합'}: ${num(v)}`, TIPE);
    },
    // 방정식·부등식에의 활용
    { min: 3, max: 5, f: (R, L) => {
      const TIPQ = `방정식 ${fx} = ${k}의 실근의 개수 = ${y} = ${fx}의 그래프와 직선 ${y} = ${k}의 교점의 개수 (극댓값·극솟값 비교)`;
      if (L <= 4) { let r, s; do { r = R.int(-2, 1); s = r + R.int(1, 2); } while (pev(cubic2(r, s, 0), r) - pev(cubic2(r, s, 0), s) < 3); const A = cubic2(r, s, 0); const M = pev(A, r), m = pev(A, s);
        if (L === 3) { const v = M - m - 1; return res(`방정식 ${P(A)} = ${k}가 서로 다른 세 실근을 갖도록 하는 정수 ${k}의 개수는?`, v, [M - m + 1, M - m, v - 1, v + 2], `극댓값 ${fa(num(r))} = ${num(M)}, 극솟값 ${fa(num(s))} = ${num(m)}<br>${num(m)} &lt; ${k} &lt; ${num(M)} → 정수 ${v}개`, TIPQ); }
        const v = M + m; return res(`방정식 ${P(A)} = ${k}가 서로 다른 두 실근을 갖도록 하는 모든 실수 ${k}의 값의 합은?`, v, [M - m, M, m, -v, v + 1], `극댓값 ${num(M)}, 극솟값 ${num(m)}<br>두 실근 ⇔ ${k} = ${num(M)} 또는 ${k} = ${num(m)} → 합 ${num(v)}`, TIPQ); }
      const ty = R.chance(.5); const mm = R.int(1, 3);
      if (ty) { const v = 2 * mm ** 3; return res(`${x} ≥ 0인 모든 실수 ${x}에 대하여 부등식 ${sup(x, 3)} − ${3 * mm * mm}${x} + ${k} ≥ 0이 성립하도록 하는 실수 ${k}의 최솟값은?`, v, [mm ** 3, 3 * mm ** 3, 2 * mm * mm, 4 * mm ** 3, v + 1], `<i>f</i>(${x}) = ${sup(x, 3)} − ${3 * mm * mm}${x} + ${k}: ${x} = ${mm}에서 최소 ${k} − ${2 * mm ** 3}<br>${k} − ${2 * mm ** 3} ≥ 0 → 최솟값 ${v}`, `${x} ≥ 0에서 ${fx} ≥ 0 ⇔ (${x} ≥ 0에서 ${fx}의 최솟값) ≥ 0`); }
      const v = 4 * mm ** 3; return res(`${x} ≥ 0인 모든 실수 ${x}에 대하여 부등식 ${sup(x, 3)} − ${3 * mm}${sup(x, 2)} + ${k} ≥ 0이 성립하도록 하는 실수 ${k}의 최솟값은?`, v, [2 * mm ** 3, 3 * mm ** 3, 8 * mm ** 3, v + 1, mm ** 3], `<i>f</i>(${x}) = ${sup(x, 3)} − ${3 * mm}${sup(x, 2)} + ${k}: ${fpa(x)} = 3${x}(${xm(2 * mm)}) → ${x} = ${2 * mm}에서 최소 ${k} − ${4 * mm ** 3}<br>${k} − ${4 * mm ** 3} ≥ 0 → 최솟값 ${v}`, `${x} ≥ 0에서 ${fx} ≥ 0 ⇔ (${x} ≥ 0에서 ${fx}의 최솟값) ≥ 0`);
    } },
    // 속도와 가속도
    (R, L) => {
      const TIPV = `위치 ${x}(${t_}) → 속도 <i>v</i> = ${fr(`<i>dx</i>`, `<i>dt</i>`)}, 가속도 = ${fr(`<i>dv</i>`, `<i>dt</i>`)}, 운동 방향이 바뀌는 순간: <i>v</i> = 0 (부호 변화)`;
      const X_ = `${x}(${t_})`;
      if (L === 1) { const p = R.nz(-6, 6), c0 = R.int(1, 4); const v = 2 * c0 + p;
        return res(`수직선 위를 움직이는 점 P의 시각 ${t_}에서의 위치가 ${X_} = ${P([1, p, 0], t_)}일 때, 시각 ${t_} = ${c0}에서 점 P의 속도는?`, v, [c0 * c0 + p * c0, 2 * c0, c0 + p, 2, -v], `<i>v</i> = ${P([2, p], t_)}<br>${t_} = ${c0}: <i>v</i> = ${num(v)}`, TIPV); }
      if (L === 2) { const p = R.nz(-6, 6), q = R.int(-9, 9), c0 = R.int(1, 4); const v = 6 * c0 + 2 * p;
        return res(`수직선 위를 움직이는 점 P의 시각 ${t_}에서의 위치가 ${X_} = ${P([1, p, q, 0], t_)}일 때, 시각 ${t_} = ${c0}에서 점 P의 가속도는?`, v, [3 * c0 * c0 + 2 * p * c0 + q, 6 * c0, 3 * c0 + 2 * p, v + 1, -v], `<i>v</i> = ${P([3, 2 * p, q], t_)}, 가속도 = ${P([6, 2 * p], t_)}<br>${t_} = ${c0}: ${num(v)}`, TIPV); }
      if (L === 3) { const r = R.int(1, 2), s = r + R.int(1, 3); const A = cubic2(r, s, 0); const ask = R.chance(.5); const v = ask ? pev(A, s) : 12 * s - 6 * (r + s);
        return res(`수직선 위를 움직이는 점 P의 시각 ${t_} (${t_} ≥ 0)에서의 위치가 ${X_} = ${P(A, t_)}이다. 점 P가 두 번째로 운동 방향을 바꾸는 순간의 ${ask ? '위치' : '가속도'}는?`, v, ask ? [pev(A, r), v + 1, -v, s] : [12 * r - 6 * (r + s), -v, v + 6, s], `<i>v</i> = 6(${xm(r).replace(x, t_)})(${xm(s).replace(x, t_)}) → ${t_} = ${r}, ${s}에서 방향 전환<br>${ask ? `${x}(${s})` : `가속도 ${P([12, -6 * (r + s)], t_)}에 ${t_} = ${s}`} → ${num(v)}`, TIPV); }
      if (L === 4) { const m = R.int(1, 3), r = R.int(1, 3); const A = -3 * m, B = -3 * r * r - 2 * A * r; const s = R.int(1, 4); const v = s ** 3 + A * s * s + B * s;
        return res(`수직선 위를 움직이는 점 P의 시각 ${t_}에서의 위치가 ${X_} = ${t_}<sup>3</sup> + ${a}${t_}<sup>2</sup> + ${b}${t_}이다. 시각 ${t_} = ${r}에서 점 P의 운동 방향이 바뀌고, ${t_} = ${m}에서 가속도가 0일 때, 시각 ${t_} = ${s}에서 점 P의 위치는? (단, ${a}, ${b}는 상수)`, v, [v + 1, -v, s ** 3 + A * s * s, B * s, v + B], `가속도 6${t_} + 2${a} = 0 (${t_} = ${m}) → ${a} = ${num(A)}<br><i>v</i>(${r}) = ${3 * r * r} + ${paren(2 * r * A)} + ${b} = 0 → ${b} = ${num(B)}<br>${x}(${s}) = ${num(v)}`, TIPV); }
      let t0, u; do { t0 = R.int(1, 3); u = R.int(0, 3); } while ((u - t0) % 2 !== 0); const cc = R.int(-3, 3), d0 = R.int(-5, 5); const a1 = cc + 3 * (u - t0) / 2, b1 = d0 - 3 * t0 * u;
      const XP = [1, a1, b1, 0], XQ = [cc, d0, 0]; const v = Math.abs(pev(XP, t0) - pev(XQ, t0));
      return res(`수직선 위를 움직이는 두 점 P, Q의 시각 ${t_} (${t_} &gt; 0)에서의 위치가 각각 ${P(XP, t_)}, ${P(XQ, t_)}일 때, 두 점 P, Q의 속도가 같아지는 순간 두 점 사이의 거리는?`, v, [v + 1, v + 2, Math.abs(pev(XP, t0)), Math.abs(pev(XQ, t0)), v * 2].filter(z => z !== 0), `속도의 차: ${P(pd(XP), t_)} − (${P(pd(XQ), t_)}) = 3(${t_} − ${t0})(${P([1, u], t_)}) → ${t_} = ${t0}<br>|${num(pev(XP, t0))} − ${paren(pev(XQ, t0))}| = ${num(v)}`, TIPV);
    },
    // 닫힌구간에서의 최대·최소
    { min: 1, max: 4, f: (R, L) => {
      const TIPM = `닫힌구간에서의 최대·최소: 극값과 양 끝값을 모두 비교`;
      let A, lo, hi;
      if (L <= 3) { const r = R.int(1, 2); A = [1, 0, -3 * r * r, R.int(-4, 4)]; lo = L === 1 ? 0 : R.int(-2 * r, 0); hi = R.int(r + 1, 2 * r + 1); }
      else { const r = R.int(-2, 0), s = r + R.int(1, 2); A = cubic2(r, s, R.int(-4, 4)); lo = r - R.int(1, 2); hi = s + R.int(0, 2); }
      const D = pd(A); const crit = range(lo, hi).filter(t => Math.abs(pev(D, t)) < 1e-9); const cs = [...new Set([lo, hi, ...crit])]; const vals = cs.map(t => pev(A, t)); const M = Math.max(...vals), m = Math.min(...vals);
      const ask = L === 1 ? 'max' : L === 2 ? 'min' : 'sum'; const v = ask === 'max' ? M : ask === 'min' ? m : M + m;
      return res(`닫힌구간 [${num(lo)}, ${hi}]에서 함수 ${fx} = ${P(A)}의 ${ask === 'max' ? '최댓값' : ask === 'min' ? '최솟값' : '최댓값과 최솟값의 합'}은?`, v, ask === 'sum' ? [M - m, M, m, pev(A, lo) + pev(A, hi), v + 1] : [ask === 'max' ? m : M, pev(A, lo), pev(A, hi), v + 1, -v], `${fpa(x)} = ${P(D)} = 0 → ${x} = ${crit.map(num).join(', ')}<br>${cs.map(t => `${fa(num(t))} = ${num(pev(A, t))}`).join(', ')}<br>${ask === 'max' ? '최댓값' : ask === 'min' ? '최솟값' : '합'}: ${num(v)}`, TIPM);
    } },
  ];

  /* ===== 5. 부정적분 ===== */
  const TIPI1 = `${IND} ${sup(x, '<i>n</i>')} <i>dx</i> = ${fr(1, '<i>n</i> + 1')}${sup(x, '<i>n</i>+1')} + <i>C</i> (<i>n</i> ≠ −1), ${IND} <i>k</i> <i>dx</i> = <i>k</i>${x} + <i>C</i>`;
  const U5 = [
    // 부정적분 계산
    { min: 1, max: 3, f: (R, L) => {
      let A, shown;
      if (L === 1) { A = [2 * R.nz(-4, 4), R.int(-5, 5)]; shown = `(${P(A)})`; }
      else if (L === 2) { A = [3 * R.nz(-3, 3), 2 * R.int(-4, 4), R.nz(-5, 5)]; shown = `(${P(A)})`; }
      else { let p, q; do { p = R.nz(-3, 3); q = R.nz(-5, 5); } while ((q - p) % 2 !== 0); A = pmul([1, p], [3, q]); shown = `(${P([1, p])})(${P([3, q])})`; }
      const F = pint(A); const C = ' + <i>C</i>';
      const ans = polyQ(F) + C;
      const alts = [polyQ([...A, 0]) + C, polyQ(pd(A)) + C, polyQ(F.map((cf, i) => (i === 0 ? cf * 2 : cf))) + C, polyQ(F.map((cf, i) => (i === F.length - 2 ? -cf : cf))) + C, polyQ(F), polyQ(F.map((cf, i) => (i === 1 ? cf * 2 : cf))) + C];
      const terms = A.map((cf, i) => { const k = A.length - 1 - i; return cf ? `${polyQ([cf, ...Array(k).fill(0)])} → ${polyQ([cf / (k + 1), ...Array(k + 1).fill(0)])}` : null; }).filter(Boolean).join(', ');
      return { q: `${IND} ${shown} <i>dx</i>를 구하면?`, a: ans, d: alts, order: false, e: `${L === 3 ? `${shown} = ${P(A)}<br>` : ''}각 항을 적분: ${terms}<br>= ${ans}`, t: TIPI1 };
    } },
    // 도함수와 함숫값으로 함수 구하기
    (R, L) => {
      const TIPF = `${fx} = ${IND} ${fpa(x)} <i>dx</i>, 주어진 함숫값으로 적분상수 <i>C</i> 결정`;
      if (L <= 3) { let D, x0 = 0; if (L === 1) D = [2, R.nz(-5, 5)]; else if (L === 2) D = [3, 2 * R.nz(-3, 3), R.nz(-5, 5)]; else { D = [3 * R.nz(-2, 2), 2 * R.nz(-3, 3), R.nz(-5, 5)]; x0 = R.nz(-2, 2); }
        const F0 = pint(D); const u = R.int(-5, 5); const C = u - pev(F0, x0); const Fn = [...F0.slice(0, -1), C]; const s = R.pick([2, 3, -1, 1].filter(z => z !== x0)); const v = pev(Fn, s);
        return res(`함수 ${fx}에 대하여 ${fpa(x)} = ${P(D)}이고 ${fa(num(x0))} = ${num(u)}일 때, ${fa(num(s))}의 값은?`, v, [pev(F0, s), v + u, pev(D, s), v - 2 * C, v + 1], `${fx} = ${polyQ(F0.slice(0, -1).concat([0]))} + <i>C</i>, ${fa(num(x0))} = ${num(u)} → <i>C</i> = ${num(C)}<br>${fa(num(s))} = ${num(v)}`, TIPF); }
      if (L === 4) { const A = 2 * R.nz(-3, 3), u = R.int(-5, 5); const Fn = [1, A / 2, 0, u]; const vv = pev(Fn, 1); const v = pev(Fn, 2);
        return res(`함수 ${fx}에 대하여 ${fpa(x)} = 3${sup(x, 2)} + ${a}${x}이고 ${fa(0)} = ${num(u)}, ${fa(1)} = ${num(vv)}일 때, ${fa(2)}의 값은? (단, ${a}는 상수)`, v, [v + 1, pev([1, A, 0, u], 2), 8 + 2 * A + u, -v, v - u], `${fx} = ${sup(x, 3)} + ${fr(a, 2)}${sup(x, 2)} + <i>C</i>, <i>C</i> = ${num(u)}<br>1 + ${fr(a, 2)}${u ? ' ' + sgn(u) : ''} = ${num(vv)} → ${a} = ${num(A)}<br>${fa(2)} = ${num(v)}`, TIPF); }
      const r = R.int(1, 3), s = r + 2 * R.int(1, 2); const D = [3, -3 * (r + s), 3 * r * s]; const F0 = pint(D); const mv = R.int(-6, 6); const C = mv - pev(F0, s); const Fn = [...F0.slice(0, -1), C]; const v = pev(Fn, r);
      return res(`함수 ${fx}에 대하여 ${fpa(x)} = ${P(D)}이고 ${fx}의 극솟값이 ${num(mv)}일 때, ${fx}의 극댓값은?`, v, [mv + (s - r) ** 3, mv - (s - r) ** 3 / 2, v + 1, -v, C], `${fpa(x)} = 3(${xm(r)})(${xm(s)}) → ${x} = ${r}에서 극대, ${x} = ${s}에서 극소<br>${fx} = ${polyQ(F0)} + <i>C</i>, ${fa(s)} = ${num(mv)} → <i>C</i> = ${num(C)}<br>극댓값 ${fa(r)} = ${num(v)}`, `${TIPF}, ${TIPE}`);
    },
    // 미분과 적분의 관계
    (R, L) => {
      const TIPR = `${dd}{${IND} ${fx} <i>dx</i>} = ${fx}, ${IND} {${dd} ${fx}} <i>dx</i> = ${fx} + <i>C</i>`;
      const p = R.nz(-5, 5), q = R.int(-5, 5), s = R.pick([2, 3, -1, -2]);
      if (L === 1) { const A = [1, p, q]; const v = pev(A, s);
        return res(`${fx} = ${dd} ${IND} (${P(A)}) <i>dx</i>일 때, ${fa(num(s))}의 값은?`, v, [pev(pint(A), s), pev(pd(A), s), v + 1, -v, v - q], `${dd} ${IND} (${P(A)}) <i>dx</i> = ${P(A)}<br>${fa(num(s))} = ${num(v)}`, TIPR); }
      if (L <= 3) { const A = L === 2 ? [1, 0, p, 0] : [1, p, 0]; const u = R.int(-5, 5); const x0 = L === 2 ? 0 : 1; const C = u - pev(A, x0); const v = pev(A, s) + C;
        return res(`${fx} = ${IND} {${dd}(${P(A)})} <i>dx</i>이고 ${fa(x0)} = ${num(u)}일 때, ${fa(num(s))}의 값은?`, v, [pev(A, s), pev(pd(A), s), v + 1, v - 2 * C, -v], `${fx} = ${P(A)} + <i>C</i>, ${fa(x0)} = ${num(u)} → <i>C</i> = ${num(C)}<br>${fa(num(s))} = ${num(v)}`, TIPR); }
      if (L === 4) { const A = R.nz(-4, 4); const v = s ** 3 + A * s;
        return res(`${fx} = ${dd} ${IND} (${sup(x, 3)} + ${a}${x}) <i>dx</i>이고 ${fa(1)} = ${num(1 + A)}일 때, ${fa(num(s))}의 값은? (단, ${a}는 상수)`, v, [3 * s * s + A, s ** 3 - A * s, s ** 3, v + 1, A * s], `${fx} = ${sup(x, 3)} + ${a}${x}, ${fa(1)} = 1 + ${a} = ${num(1 + A)} → ${a} = ${num(A)}<br>${fa(num(s))} = ${num(v)}`, TIPR); }
      const pp = R.nz(-3, 3), u = R.int(-5, 5); const A = [1, pp, 0, 0]; const C = u - pev(A, 1); const v = pev(A, 2) + C;
      return res(`${fx} = ${xm(-pp)}일 때, <i>F</i>(${x}) = ${IND} {${dd}(${sup(x, 2)}${fx})} <i>dx</i>이고 <i>F</i>(1) = ${num(u)}이다. <i>F</i>(2)의 값은?`, v, [pev(A, 2), v + 1, v - 2 * C, 4 * (2 + pp), -v], `<i>F</i>(${x}) = ${sup(x, 2)}${fx} + <i>C</i> = ${P(A)} + <i>C</i><br><i>F</i>(1) = ${num(1 + pp)} + <i>C</i> = ${num(u)} → <i>C</i> = ${num(C)}<br><i>F</i>(2) = ${num(v)}`, TIPR);
    },
    // 접선의 기울기로 곡선 구하기
    { min: 2, max: 4, f: (R, L) => {
      const TIPS = `곡선 ${y} = ${fx} 위의 점 (${x}, ${y})에서의 접선의 기울기 = ${fpa(x)} → ${fx} = ${IND} ${fpa(x)} <i>dx</i>`;
      if (L <= 3) { const D = L === 2 ? [2, R.nz(-5, 5)] : [3, 2 * R.nz(-3, 3), R.nz(-5, 5)]; const F0 = pint(D); const r = R.nz(-2, 2), u = R.int(-5, 6); const C = u - pev(F0, r); const s = R.pick([2, 3, 0].filter(z => z !== r)); const v = pev(F0, s) + C;
        return res(`곡선 ${y} = ${fx} 위의 점 (${x}, ${fx})에서의 접선의 기울기가 ${P(D)}이고, 이 곡선이 점 ${eul(`(${num(r)}, ${num(u)})`)} 지날 때, ${fa(s)}의 값은?`, v, [pev(F0, s), pev(D, s), v + 1, -v, v + u], `${fx} = ${polyQ(F0)} + <i>C</i>, ${fa(num(r))} = ${num(u)} → <i>C</i> = ${num(C)}<br>${fa(s)} = ${num(v)}`, TIPS); }
      const A = 2 * R.nz(-3, 3), u = R.int(-5, 5); const Fn = [1, A / 2, 0, u]; const vv = pev(Fn, 1); const v = pev(Fn, 2);
      return res(`곡선 ${y} = ${fx} 위의 점 (${x}, ${fx})에서의 접선의 기울기가 3${sup(x, 2)} + ${a}${x}이고, 이 곡선이 두 점 (0, ${num(u)}), ${eul(`(1, ${num(vv)})`)} 지날 때, ${fa(2)}의 값은? (단, ${a}는 상수)`, v, [v + 1, pev([1, A, 0, u], 2), -v, v - u, 8 + A + u], `${fx} = ${sup(x, 3)} + ${fr(a, 2)}${sup(x, 2)} + <i>C</i>, <i>C</i> = ${num(u)}<br>1 + ${fr(a, 2)}${u ? ' ' + sgn(u) : ''} = ${num(vv)} → ${a} = ${num(A)}<br>${fa(2)} = ${num(v)}`, TIPS);
    } },
    // 적분 관계식에서 함수 구하기
    { min: 3, max: 5, f: (R, L) => {
      const A = 2 * R.nz(-2, 2), B = R.nz(-4, 4); const c0 = R.int(-5, 5); const f = t => (3 * A / 2) * t * t - 2 * B * t + c0; const s = R.pick([1, 2, -1]);
      const head = `다항함수 ${fx}가 ${IND} ${fx} <i>dx</i> = ${x}${fx} ${A < 0 ? '+' : '−'} ${Math.abs(A) === 1 ? '' : Math.abs(A)}${sup(x, 3)} ${B < 0 ? '−' : '+'} ${Math.abs(B) === 1 ? '' : Math.abs(B)}${sup(x, 2)} + <i>C</i>`;
      const e0 = `양변을 미분: ${fx} = ${fx} + ${x}${fpa(x)} ${A < 0 ? '+' : '−'} ${3 * Math.abs(A)}${sup(x, 2)} ${B < 0 ? '−' : '+'} ${2 * Math.abs(B)}${x} → ${fpa(x)} = ${P([3 * A, -2 * B])}`;
      if (L <= 4) { const v = f(s);
        return res(`${head}를 만족시키고 ${fa(0)} = ${num(c0)}일 때, ${fa(s)}의 값은?`, v, [3 * A * s * s - 2 * B * s + c0, (3 * A / 2) * s * s + 2 * B * s + c0, v - c0, v + 1, -v], `${e0}<br>${fx} = ${polyQ([3 * A / 2, -2 * B, c0])}, ${fa(s)} = ${num(v)}`, `${IND} ${fx} <i>dx</i>가 포함된 등식은 양변을 미분, {${x}${fx}}′ = ${fx} + ${x}${fpa(x)}`); }
      const u = f(1); const v = f(3);
      return res(`${head}를 만족시키고 ${fa(1)} = ${num(u)}일 때, ${fa(3)}의 값은?`, v, [3 * A * 9 - 6 * B + c0, v - u, v + 1, -v, f(2)], `${e0}<br>${fx} = ${polyQ([3 * A / 2, -2 * B, 0])} + <i>c</i>, ${fa(1)} = ${num(u)} → <i>c</i> = ${num(c0)}<br>${fa(3)} = ${num(v)}`, `${IND} ${fx} <i>dx</i>가 포함된 등식은 양변을 미분, {${x}${fx}}′ = ${fx} + ${x}${fpa(x)}`);
    } },
    // 구간별 도함수
    { min: 4, max: 5, f: (R, L) => {
      const TIPP = `${fx}가 연속이면 구간마다 적분한 뒤 경계에서 함숫값이 같도록 적분상수를 정한다`;
      const c0 = R.int(-4, 4);
      if (L === 4) { const r = R.int(1, 2), m = 2 * R.nz(-2, 2), n = R.int(-4, 4), kk = R.nz(-4, 4), s = r + R.int(1, 2); const fr0 = c0 + m * r * r / 2 + n * r; const v = fr0 + kk * (s - r);
        return res(`연속함수 ${fx}에 대하여 ${pw(fpa(x), [[P([m, n]), `${x} &lt; ${r}`], [num(kk), `${x} &gt; ${r}`]])}이고 ${fa(0)} = ${num(c0)}일 때, ${fa(s)}의 값은?`, v, [c0 + kk * s, fr0, v + 1, -v, v - kk], `${x} &lt; ${r}: ${fx} = ${polyQ([m / 2, n, c0])}, ${fa(r)} = ${num(fr0)}<br>${x} &gt; ${r}: ${fx} = ${num(kk)}(${xm(r)}) ${sgn(fr0)}<br>${fa(s)} = ${num(v)}`, TIPP); }
      const r = R.int(1, 3), s = r + R.int(1, 3); const v = c0 + r * r + (s - r) ** 2;
      return res(`함수 ${fx}에 대하여 ${fpa(x)} = 2|${xm(r)}|이고 ${fa(0)} = ${num(c0)}일 때, ${fa(s)}의 값은?`, v, [c0 + s * s, c0 + (s - r) ** 2 - r * r, v + 1, c0 + r * r, -v], `${fa(s)} − ${fa(0)} = (${x} &lt; ${r}에서 증가량 ${r * r}) + (${x} &gt; ${r}에서 증가량 ${(s - r) ** 2})<br>${fa(s)} = ${num(c0)} + ${r * r} + ${(s - r) ** 2} = ${num(v)}`, `${TIPP}, |${x} − ${a}|는 ${x} = ${a}를 경계로 나누어 적분`);
    } },
    // 부정적분의 정의
    { min: 1, max: 3, f: (R, L) => {
      const TIPD = `${IND} ${fx} <i>dx</i> = <i>F</i>(${x}) + <i>C</i> ⇔ <i>F</i> ′(${x}) = ${fx}`;
      const F0 = L === 1 ? [1, R.nz(-5, 5), 0] : L === 2 ? [1, R.nz(-4, 4), R.nz(-5, 5), 0] : [R.nz(-2, 2), R.nz(-3, 3), R.nz(-5, 5), 0]; const D = pd(F0); const s = R.pick([1, 2, -1, 3]); const v = pev(D, s);
      return res(`함수 ${fx}에 대하여 ${IND} ${fx} <i>dx</i> = ${P(F0)} + <i>C</i>일 때, ${fa(num(s))}의 값은?`, v, [pev(F0, s), pev(pd(D), s), v + 1, -v, pev(pint(F0), s)], `${fx} = (${P(F0)})′ = ${P(D)}<br>${fa(num(s))} = ${num(v)}`, TIPD);
    } },
  ];

  /* ===== 6. 정적분과 그 활용 ===== */
  const TIPDI = `${INT(a, b)} ${fx} <i>dx</i> = <i>F</i>(${b}) − <i>F</i>(${a}) (<i>F</i> ′ = <i>f</i>)`;
  const U6 = [
    // 정적분 계산
    { min: 1, max: 4, f: (R, L) => {
      if (L <= 2) { const A = L === 1 ? [2 * R.nz(-3, 3), R.int(-4, 4)] : [3 * R.nz(-2, 2), 2 * R.int(-3, 3), R.int(-4, 4)]; const lo = R.int(-2, 1), hi = lo + R.int(1, 3); const v = dint(A, lo, hi); const F = pint(A);
        return res(`${INT(num(lo), hi)} (${P(A)}) <i>dx</i>의 값은?`, v, [pev(A, hi) - pev(A, lo), dint(A, 0, hi), v + 1, -v, pev(F, hi)], `[${polyQ(F)}]<sub>${num(lo)}</sub><sup>${hi}</sup> = ${fq(pev(F, hi))} − ${pq(pev(F, lo))}<br>= ${fq(v)}`, TIPDI); }
      if (L === 3) { const bb = R.int(1, 3); const A = [R.nz(-3, 3) * 4, 3 * R.nz(-2, 2), R.nz(-4, 4) * 2, R.int(-3, 3)]; const v = dint(A, -bb, bb); const ev = [A[1], A[3]];
        return res(`${INT(num(-bb), bb)} (${P(A)}) <i>dx</i>의 값은?`, v, [2 * dint([A[0], 0, A[2], 0], 0, bb), dint(A, 0, bb), v / 2, v + 1, -v], `홀수 차수 항은 0: 2${INT(0, bb)} (${P([ev[0], 0, ev[1]])}) <i>dx</i><br>= 2 × ${fq(dint([ev[0], 0, ev[1]], 0, bb))} = ${fq(v)}`, `${INT(`−${a}`, a)} (홀수 차수 항) <i>dx</i> = 0, ${INT(`−${a}`, a)} (짝수 차수 항) <i>dx</i> = 2${INT(0, a)} (짝수 차수 항) <i>dx</i>`); }
      const cc = R.int(1, 4), hi = cc + R.int(1, 3); const v = (cc * cc + (hi - cc) ** 2) / 2;
      return res(`${INT(0, hi)} |${xm(cc)}| <i>dx</i>의 값은?`, v, [Math.abs(dint([1, -cc], 0, hi)), (hi - cc) ** 2 / 2, cc * cc / 2, v + 1, hi * hi / 2], `${INT(0, cc)} (${cc} − ${x}) <i>dx</i> + ${INT(cc, hi)} (${xm(cc)}) <i>dx</i><br>= ${fq(cc * cc / 2)} + ${fq((hi - cc) ** 2 / 2)} = ${fq(v)}`, `절댓값 함수의 정적분: 절댓값 안이 0이 되는 ${x}를 경계로 구간을 나눈다`);
    } },
    // 정적분의 성질
    { min: 1, max: 4, f: (R, L) => {
      const TIPP = `${INT(a, b)} ${fx} <i>dx</i> + ${INT(b, c_)} ${fx} <i>dx</i> = ${INT(a, c_)} ${fx} <i>dx</i>, ${INT(a, b)} ${fx} <i>dx</i> = −${INT(b, a)} ${fx} <i>dx</i>`;
      if (L <= 2) { const lo = 0, mid = R.int(1, 2), hi = mid + R.int(1, 3); const u = R.nz(-6, 8), w = R.nz(-6, 8);
        if (L === 1) { const v = u + w; return res(`${INT(lo, mid)} ${fx} <i>dx</i> = ${num(u)}, ${INT(mid, hi)} ${fx} <i>dx</i> = ${num(w)}일 때, ${INT(lo, hi)} ${fx} <i>dx</i>의 값은?`, v, [u - w, w - u, u * w, -v, v + 1], `${INT(lo, hi)} = ${INT(lo, mid)} + ${INT(mid, hi)}<br>= ${num(u)} + ${paren(w)} = ${num(v)}`, TIPP); }
        const v = u - w; return res(`${INT(lo, hi)} ${fx} <i>dx</i> = ${num(u)}, ${INT(mid, hi)} ${fx} <i>dx</i> = ${num(w)}일 때, ${INT(lo, mid)} ${fx} <i>dx</i>의 값은?`, v, [u + w, w - u, u * w, -u - w, v + 1], `${INT(lo, mid)} = ${INT(lo, hi)} − ${INT(mid, hi)}<br>= ${num(u)} − ${paren(w)} = ${num(v)}`, TIPP); }
      if (L === 3) { const A = [3, 2 * R.nz(-3, 3), R.int(-3, 3)]; const lo = R.int(-1, 0), mid = R.int(1, 2), hi = mid + R.int(1, 2); const v = dint(A, lo, hi);
        return res(`${INT(num(lo), mid)} (${P(A)}) <i>dx</i> + ${INT(mid, hi)} (${P(A)}) <i>dx</i>의 값은?`, v, [dint(A, lo, mid), dint(A, mid, hi), dint(A, mid, hi) - dint(A, lo, mid), v + 1, -v], `적분 구간을 합치면 ${INT(num(lo), hi)} (${P(A)}) <i>dx</i><br>= [${polyQ(pint(A))}]<sub>${num(lo)}</sub><sup>${hi}</sup> = ${fq(v)}`, TIPP); }
      const p = R.int(1, 3), bb = R.int(1, 3); const v = 2 * p * bb * bb;
      return res(`${INT(0, bb)} (${P([1, p])})<sup>2</sup> <i>dx</i> − ${INT(0, bb)} (${xm(p)})<sup>2</sup> <i>dx</i>의 값은?`, v, [4 * p * bb * bb, p * bb * bb, 2 * p * bb, v + 1, 2 * dint([1, 2 * p, p * p], 0, bb)], `= ${INT(0, bb)} {(${P([1, p])})<sup>2</sup> − (${xm(p)})<sup>2</sup>} <i>dx</i> = ${INT(0, bb)} ${4 * p}${x} <i>dx</i><br>= [${2 * p}${sup(x, 2)}]<sub>0</sub><sup>${bb}</sup> = ${v}`, `적분 구간이 같으면 피적분함수끼리 먼저 계산: ${INT(a, b)} ${fx} <i>dx</i> ± ${INT(a, b)} ${gx} <i>dx</i> = ${INT(a, b)} {${fx} ± ${gx}} <i>dx</i>`);
    } },
    // 정적분으로 정의된 함수
    { min: 2, max: 5, f: (R, L) => {
      const TIPF = `${dd} ${INT(a, x)} <i>f</i>(<i>t</i>) <i>dt</i> = ${fx}, ${INT(a, a)} <i>f</i>(<i>t</i>) <i>dt</i> = 0`;
      if (L === 2) { const p = R.nz(-4, 4), s = R.pick([1, 2, -1, 3]); const rr = R.int(-2, 2); if (R.chance(.5)) { const v = s * s + p * s; return res(`함수 <i>g</i>(${x}) = ${dd} ${INT(num(rr), x)} (${P([1, p, 0], t_)}) <i>dt</i>에 대하여 <i>g</i>(${num(s)})의 값은?`, v, [s ** 3 / 3 + p * s * s / 2, 2 * s + p, v + 1, -v, s * s], `${dd} ${INT(num(rr), x)} (${P([1, p, 0], t_)}) <i>dt</i> = ${P([1, p, 0])}<br>${x} = ${num(s)}: ${num(v)}`, TIPF); }
        const v = s ** 3 + p * s * s; return res(`${fx} = ${INT(0, x)} (${P([3, 2 * p, 0], t_)}) <i>dt</i>일 때, ${fa(num(s))}의 값은?`, v, [3 * s * s + 2 * p * s, v + 1, -v, s ** 3, p * s * s], `${fx} = [${P([1, p, 0, 0], t_)}]<sub>0</sub><sup>${x}</sup> = ${P([1, p, 0, 0])}<br>${fa(num(s))} = ${num(v)}`, TIPF); }
      if (L === 3) { const r = R.pick([1, -1, 2]), A = R.nz(-4, 4); const B = -(r ** 3) - A * r * r; const s = R.pick([1, 2, 3, -1].filter(z => z !== r)); const v = 3 * s * s + 2 * A * s;
        return res(`다항함수 ${fx}가 모든 실수 ${x}에 대하여 ${INT(num(r), x)} <i>f</i>(<i>t</i>) <i>dt</i> = ${sup(x, 3)} + ${a}${sup(x, 2)} ${sgn(B)}을 만족시킬 때, ${fa(num(s))}의 값은? (단, ${a}는 상수)`.replace(/ \+ 0을/, '을').replace(`${sgn(B)}을`, eul(sgn(B))), v, [s ** 3 + A * s * s + B, 3 * s * s + A * s, v + 1, -v, 3 * s * s - 2 * A * s], `${x} = ${num(r)} 대입: 0 = ${num(r ** 3)} + ${r * r === 1 ? '' : r * r}${a} ${sgn(B)} → ${a} = ${num(A)}<br>양변 미분: ${fx} = 3${sup(x, 2)} ${A < 0 ? '−' : '+'} ${2 * Math.abs(A)}${x} → ${fa(num(s))} = ${num(v)}`, TIPF); }
      if (L === 4) { const r = R.pick([1, 2]), p = 2 * R.nz(-2, 2), q = R.nz(-3, 3); const cc = (p / 2) * r * r + q * r; const f = t => -(3 * p / 2) * t * t - 2 * q * t + cc; const s = R.pick([0, 1, 2, 3].filter(z => z !== r)); const v = f(s);
        return res(`다항함수 ${fx}가 모든 실수 ${x}에 대하여 ${INT(r, x)} <i>f</i>(<i>t</i>) <i>dt</i> = ${x}${fx} ${p < 0 ? '−' : '+'} ${Math.abs(p)}${sup(x, 3)} ${q < 0 ? '−' : '+'} ${Math.abs(q) === 1 ? '' : Math.abs(q)}${sup(x, 2)}을 만족시킬 때, ${fa(s)}의 값은?`, v, [v + 1, -v, f(s) - cc, f(r), v + p], `양변 미분: ${fx} = ${fx} + ${x}${fpa(x)} ${p < 0 ? '−' : '+'} ${3 * Math.abs(p)}${sup(x, 2)} ${q < 0 ? '−' : '+'} ${2 * Math.abs(q)}${x} → ${fpa(x)} = ${P([-3 * p, -2 * q])}<br>${x} = ${r} 대입: 0 = ${r}${fa(r)} ${sgn(p * r ** 3)} ${sgn(q * r * r)} → ${fa(r)} = ${num(-p * r * r - q * r)}, ${fx} = ${polyQ([-(3 * p / 2), -2 * q, cc])}<br>${fa(s)} = ${num(v)}`, TIPF); }
      const m = R.pick([2, 3]); let A0, B0; do { A0 = 3 * R.nz(-2, 2); B0 = 2 * R.nz(-2, 2); } while (false); const kk = (A0 * m ** 3 / 3 + B0 * m * m / 2) / (1 - m); const s = R.pick([1, 2, -1]); const v = A0 * s * s + B0 * s + kk;
      return res(`함수 ${fx} = ${P([A0, B0, 0])} + ${INT(0, m)} <i>f</i>(<i>t</i>) <i>dt</i>일 때, ${fa(num(s))}의 값은?`, v, [A0 * s * s + B0 * s - kk, A0 * s * s + B0 * s, v + 1, -v, kk], `${INT(0, m)} <i>f</i>(<i>t</i>) <i>dt</i> = ${k} (상수)로 놓으면 ${k} = ${INT(0, m)} (${P([A0, B0, 0], t_)} + ${k}) <i>dt</i> = ${fq(A0 * m ** 3 / 3 + B0 * m * m / 2)} + ${m}${k}<br>${k} = ${fq(kk)} → ${fa(num(s))} = ${fq(v)}`, `${INT(a, b)} <i>f</i>(<i>t</i>) <i>dt</i>는 상수 → ${k}로 놓고 식에 대입`);
    } },
    // 넓이
    (R, L) => {
      const TIPA = `곡선과 ${x}축 사이의 넓이 = ${INT(a, b)} |${fx}| <i>dx</i>, 두 곡선 사이의 넓이 = ${INT(a, b)} |${fx} − ${gx}| <i>dx</i>`;
      if (L === 1) { const cc = R.int(1, 3), bb = R.int(1, 3); const v = cc * bb ** 3;
        return res(`곡선 ${y} = ${cc * 3}${sup(x, 2)}과 ${x}축 및 직선 ${x} = ${bb}로 둘러싸인 부분의 넓이는?`, v, [3 * cc * bb * bb, cc * bb * bb, v / 3, v + 1, 6 * cc * bb], `${INT(0, bb)} ${cc * 3}${sup(x, 2)} <i>dx</i> = [${cc === 1 ? '' : cc}${sup(x, 3)}]<sub>0</sub><sup>${bb}</sup><br>= ${v}`, TIPA); }
      if (L <= 3) { let r, s, A; if (L === 2) { r = R.int(-3, 1); s = r + R.int(2, 4); A = [1, -(r + s), r * s]; } else { const p = R.int(2, 6) * R.sign(); r = Math.min(0, p); s = Math.max(0, p); A = [-1, p, 0]; } const v = (s - r) ** 3 / 6;
        return res(`${wa(`곡선 ${y} = ${P(A)}`)} ${x}축으로 둘러싸인 부분의 넓이는?`, v, [(s - r) ** 3 / 3, (s - r) ** 2 / 2, dint(A, r, s), v + 1, (s - r) ** 3 / 2], `${x}축과의 교점 ${x} = ${num(r)}, ${num(s)}<br>|${INT(num(r), num(s))} (${P(A)}) <i>dx</i>| = ${fr(`(${num(s)} − ${paren(r)})<sup>3</sup>`, 6)} = ${fq(v)}`, `${TIPA}, 이차함수와 ${x}축: ${fr(`|<i>a</i>|(${be} − ${al})<sup>3</sup>`, 6)}`); }
      if (L === 4) { const r = R.int(-3, 1), s = r + R.int(1, 4); const m = r + s, cc = -r * s; const v = (s - r) ** 3 / 6;
        return res(`곡선 ${y} = ${sup(x, 2)}과 직선 ${y} = ${P([m, cc])}로 둘러싸인 부분의 넓이는?`, v, [(s - r) ** 3 / 3, (s - r) ** 2 / 2, v * 2, v + 1, Math.abs(dint([1, -m, -cc], 0, s))], `교점: ${sup(x, 2)} = ${P([m, cc])} → ${x} = ${num(r)}, ${num(s)}<br>${INT(num(r), num(s))} (${P([-1, m, cc])}) <i>dx</i> = ${fr(`(${num(s)} − ${paren(r)})<sup>3</sup>`, 6)} = ${fq(v)}`, `${TIPA}, 포물선과 직선: ${fr(`|<i>a</i>|(${be} − ${al})<sup>3</sup>`, 6)}`); }
      let p, q; do { p = R.nz(-3, 3); q = R.nz(-3, 3); } while (p >= q); const A = pmul([1, 0], pmul([1, -p], [1, -q])); const lo = Math.min(0, p), hi = Math.max(0, q); const v = absInt(A, lo, hi);
      return res(`${wa(`곡선 ${y} = ${P(A)}`)} ${x}축으로 둘러싸인 부분의 넓이는?`, v, [Math.abs(dint(A, lo, hi)), v * 2, v + 1, v / 2, Math.abs(dint(A, lo, hi)) + 1], `${P(A)} = ${x}(${xm(p)})(${xm(q)}), 교점 ${x} = ${[0, p, q].sort((u, w) => u - w).map(num).join(', ')}<br>각 구간에서 |정적분|을 구해 더하면 ${fq(v)}`, `${TIPA}, ${x}축 아래 부분은 (−) 부호를 붙여 더한다`);
    },
    // 속도와 거리
    { min: 2, max: 5, f: (R, L) => {
      const TIPV = `위치 ${x}(${t_}) = ${x}(0) + ${INT(0, t_)} <i>v</i>(<i>s</i>) <i>ds</i>, 움직인 거리 = ${INT(a, b)} |<i>v</i>(${t_})| <i>dt</i>`;
      if (L === 2) { const p = R.int(1, 5), x0 = R.int(-5, 5), c0 = R.int(1, 4); const v = x0 + c0 * c0 + p * c0;
        return res(`수직선 위를 움직이는 점 P의 시각 ${t_}에서의 속도가 <i>v</i>(${t_}) = ${P([2, p], t_)}이고, 시각 ${t_} = 0에서의 위치가 ${num(x0)}일 때, 시각 ${t_} = ${c0}에서의 위치는?`, v, [c0 * c0 + p * c0, 2 * c0 + p + x0, v + 1, -v, v - 2 * x0], `${x}(${c0}) = ${num(x0)} + ${INT(0, c0)} (${P([2, p], t_)}) <i>dt</i><br>= ${num(x0)} + ${c0 * c0 + p * c0} = ${num(v)}`, TIPV); }
      if (L === 3) { const A = [3, 2 * R.nz(-3, 3), R.int(-3, 3)]; const c0 = R.int(1, 3); const v = dint(A, 0, c0);
        return res(`원점을 출발하여 수직선 위를 움직이는 점 P의 시각 ${t_}에서의 속도가 <i>v</i>(${t_}) = ${P(A, t_)}일 때, 시각 ${t_} = ${c0}에서 점 P의 위치는?`, v, [pev(A, c0), absInt(A, 0, c0) === Math.abs(v) ? v + 2 : absInt(A, 0, c0), v + 1, -v, pev(pd(A), c0)], `${x}(${c0}) = ${INT(0, c0)} (${P(A, t_)}) <i>dt</i><br>= [${polyQ(pint(A), t_)}]<sub>0</sub><sup>${c0}</sup> = ${num(v)}`, TIPV); }
      if (L === 4) { const m = R.int(1, 3), r = R.int(1, 3), c0 = r + R.int(1, 3); const A = [-m, m * r]; const dist = m * (r * r + (c0 - r) ** 2) / 2; const disp = dint(A, 0, c0); const ask = R.chance(.6); const v = ask ? dist : disp;
        return res(`수직선 위를 움직이는 점 P의 시각 ${t_}에서의 속도가 <i>v</i>(${t_}) = ${P(A, t_)}일 때, 시각 ${t_} = 0에서 ${t_} = ${c0}까지 점 P가 ${ask ? '움직인 거리' : '이동한 위치의 변화량'}은?`, v, [ask ? disp : dist, m * r * r / 2, m * (c0 - r) ** 2 / 2, v + 1, -v], `<i>v</i>(${t_}) = 0 → ${t_} = ${r}, ${ask ? `${INT(0, r)} <i>v</i> <i>dt</i> = ${fq(m * r * r / 2)}, ${INT(r, c0)} |<i>v</i>| <i>dt</i> = ${fq(m * (c0 - r) ** 2 / 2)}` : `${INT(0, c0)} <i>v</i>(${t_}) <i>dt</i> 계산`}<br>${ask ? '움직인 거리' : '변화량'} = ${fq(v)}`, `${TIPV}, 위치의 변화량 = ${INT(a, b)} <i>v</i>(${t_}) <i>dt</i>`); }
      const r = R.int(0, 2), s = r + R.int(1, 3), c0 = s + R.int(0, 2); const A = [1, -(r + s), r * s]; const v = absInt(A, 0, c0);
      return res(`수직선 위를 움직이는 점 P의 시각 ${t_}에서의 속도가 <i>v</i>(${t_}) = ${P(A, t_)}일 때, 시각 ${t_} = 0에서 ${t_} = ${c0}까지 점 P가 움직인 거리는?`, v, [Math.abs(dint(A, 0, c0)), v + 1, v * 2, v / 2, Math.abs(dint(A, r, s))], `<i>v</i>(${t_}) = (${xm(r).replace(x, t_)})(${xm(s).replace(x, t_)}): ${t_} = ${[r, s].filter(z => z > 0 && z < c0).join(', ')}에서 부호 바뀜<br>구간별 |정적분|의 합 = ${fq(v)}`, TIPV);
    } },
    // 같은 구간의 정적분 합치기
    { min: 1, max: 3, f: (R, L) => {
      const lo = L === 1 ? 0 : R.int(-1, 1), hi = lo + R.int(1, 3); const p = R.nz(-4, 4), q = R.int(-4, 4), cc = L === 3 ? R.nz(-3, 3) : 1;
      const A1 = [cc, p, 0], A2 = [cc, 0, -q]; const D = [0, p, q]; const v = dint(D, lo, hi);
      return res(`${INT(num(lo), hi)} (${P(A1)}) <i>dx</i> − ${INT(num(lo), hi)} (${P(A2)}) <i>dx</i>의 값은?`, v, [dint(A1, lo, hi), dint([2 * cc, p, -q], lo, hi), v + 1, -v, dint([0, p, -q], lo, hi)], `= ${INT(num(lo), hi)} (${P([p, q])}) <i>dx</i><br>= [${polyQ([p / 2, q, 0])}]<sub>${num(lo)}</sub><sup>${hi}</sup> = ${fq(v)}`, `적분 구간이 같으면 피적분함수끼리 먼저 계산: ${INT(a, b)} ${fx} <i>dx</i> − ${INT(a, b)} ${gx} <i>dx</i> = ${INT(a, b)} {${fx} − ${gx}} <i>dx</i>`);
    } },
    // 정적분과 극한
    { min: 4, max: 5, f: (R, L) => {
      const TIPL = `${LX(a)} ${fr(1, `${x} − ${a}`)} ${INT(a, x)} <i>f</i>(<i>t</i>) <i>dt</i> = ${fa(a)}, ${LH} ${fr(1, h_)} ${INT(a, `${a} + ${h_}`)} <i>f</i>(<i>t</i>) <i>dt</i> = ${fa(a)}`;
      const A = [1, 0, R.nz(-4, 4), R.int(-5, 5)]; const r = R.nz(-2, 2); const fr0 = pev(A, r);
      if (L === 4) { if (R.chance(.5)) { const v = fr0; return res(`${LH} ${fr(1, h_)} ${INT(num(r), `${num(r)} + ${h_}`)} (${P(A, t_)}) <i>dt</i>의 값은?`, v, [pev(pd(A), r), 0, v + 1, -v, pev(pint(A), r)], `<i>F</i> ′ = <i>f</i>라 하면 ${LH} ${fr(`<i>F</i>(${num(r)} + ${h_}) − <i>F</i>(${num(r)})`, h_)} = ${fa(num(r))}<br>${fa(num(r))} = ${num(v)}`, TIPL); }
        const v = 2 * fr0; return res(`${LH} ${fr(1, h_)} ${INT(`${num(r)} − ${h_}`, `${num(r)} + ${h_}`)} (${P(A, t_)}) <i>dt</i>의 값은?`, v, [fr0, 0, v + 1, -v, 4 * fr0], `<i>F</i> ′ = <i>f</i>: ${fr(`<i>F</i>(${num(r)} + ${h_}) − <i>F</i>(${num(r)} − ${h_})`, h_)} → 2${fa(num(r))}<br>= 2 × ${paren(fr0)} = ${num(v)}`, TIPL); }
      const v = fr0 / (2 * r);
      return res(`${LX(num(r))} ${fr(1, P([1, 0, -r * r]))} ${INT(num(r), x)} (${P(A, t_)}) <i>dt</i>의 값은?`, v, [fr0, fr0 / r, 2 * r * fr0, v + 1, -v], `= ${LX(num(r))} ${fr(1, P([1, r]))} × ${fr(1, xm(r))} ${INT(num(r), x)} <i>f</i>(<i>t</i>) <i>dt</i><br>= ${fq(1 / (2 * r))} × ${fa(num(r))} = ${fq(1 / (2 * r))} × ${paren(fr0)} = ${fq(v)}`, TIPL);
    } },
  ];

  /* 음수 표기(−) 통일 */
  const fixH = h => String(h).replace(/(^|[^\w&#;:-])-(\d)/g, '$1−$2').replace(/− −(\d)/g, '+ $1').replace(/\+ −(\d)/g, '− $1').replace(/\(\+ /g, '(');
  const clean = gens => gens.map(g => { const f0 = typeof g === 'function' ? g : g.f; const f = (R, L) => { const it = f0(R, L); ['q', 'a', 'e', 't'].forEach(kk => { if (it[kk] != null) it[kk] = fixH(it[kk]); }); if (it.d) it.d = it.d.map(fixH); return it; }; return typeof g === 'function' ? f : { ...g, f }; });
  CM.register('g12', { name: '고3', label: '예비고3 (미적분Ⅰ 수능형)', units: [
    { name: '함수의 극한', gens: clean(U1) },
    { name: '함수의 연속', gens: clean(U2) },
    { name: '미분계수와 도함수', gens: clean(U3) },
    { name: '도함수의 활용', gens: clean(U4) },
    { name: '부정적분', gens: clean(U5) },
    { name: '정적분과 그 활용', gens: clean(U6) },
  ] });
})();
