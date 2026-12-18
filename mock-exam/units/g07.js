/* 예비중1 → 중1-1 (2022 개정) */
(function () {
  const { num, frac, fr, poly, polyX, paren, signed, gcd, lcm, reduce, plane, sup, comma } = CM;
  const x = '<i>x</i>', y = '<i>y</i>', a = '<i>a</i>', b = '<i>b</i>';
  /* 받침 있는 수인지 (조사 고르기) */
  const bat = n => { const s = String(Math.abs(n)); const d = s[s.length - 1]; return !'2459'.includes(d); };
  const jo = (n, p) => (bat(n) ? p[0] : p[1]); // jo(n,'을를')
  const co = (k, v) => (k === 1 ? v : k === -1 ? '−' + v : num(k) + v);
  const pt = (p, q) => `(${num(p)}, ${num(q)})`;
  const sg = v => (v > 0 ? '+' : v < 0 ? '−' : '0');
  const isPrime = n => { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; };
  const minf = n => { for (let i = 2; i <= n; i++) if (n % i === 0) return i; return n; };
  const factor = n => { const f = []; for (let p = 2; p <= n; p++) { let e = 0; while (n % p === 0) { n /= p; e++; } if (e) f.push([p, e]); } return f; };
  const fStr = f => f.filter(([, e]) => e > 0).map(([p, e]) => (e === 1 ? String(p) : sup(p, e))).join(' × ');
  const fVal = f => f.reduce((s, [p, e]) => s * p ** e, 1);
  const fExp = f => f.flatMap(([p, e]) => Array(e).fill(p)).join(' × ');
  /* null을 돌려주면 다시 만든다. 생성 함수 옆의 t 는 기본 팁 */
  const wrap = arr => arr.map(g => { const o = typeof g === 'function' ? { min: 1, max: 5, f: g } : g; const f = o.f; return { ...o, f: (R, L) => { for (let i = 0; i < 80; i++) { const r = f(R, L); if (r) { if (!r.t) r.t = o.t; return r; } } throw new Error('다시 만들기 실패'); } }; });
  const tbl = rows => `<table style="border-collapse:collapse;margin:4px 0">${rows.map(r => '<tr>' + r.map((c, i) => `<td style="border:1px solid #888;padding:3px 10px;text-align:center;${i === 0 ? 'background:#f1f5e6;font-weight:700' : ''}">${c}</td>`).join('') + '</tr>').join('')}</table>`;
  /* 옳은 것 / 옳지 않은 것: T = 참 문장, F = [거짓 문장, 이유] */
  const tf = (R, T, F, tail = '') => {
    if (R.chance(.5)) { const ans = R.pick(T); const ds = R.sample(F, 4); return { q: '다음 중 옳은 것은?' + tail, a: ans, d: ds.map(f => f[0]), order: false, e: `${ds[0][0]} → 틀림: ${ds[0][1]}<br>옳은 것: ${ans}` }; }
    const f = R.pick(F); return { q: '다음 중 옳지 <u>않은</u> 것은?' + tail, a: f[0], d: R.sample(T, 4), order: false, e: `${f[1]}<br>옳지 않은 것: ${f[0]}` };
  };
  /* 소인수분해 꼴의 오답 */
  const fWrong = (f) => {
    const out = [];
    f.forEach(([p, e], i) => {
      out.push(f.map((t, j) => (j === i ? [t[0], t[1] + 1] : t)));
      if (e > 1) out.push(f.map((t, j) => (j === i ? [t[0], t[1] - 1] : t)));
    });
    if (f.length >= 2) out.push(f.map((t, j) => [t[0], f[(j + 1) % f.length][1]]));
    out.push(f.map(t => [t[0], t[1] + 1]));
    const ans = fVal(f);
    return out.filter(g => fVal(g) !== ans).map(fStr);
  };

  /* ===== 1. 소인수분해 ===== */
  const U1 = [
    // 소수 고르기
    { min: 1, max: 3, t: '소수: 1보다 큰 자연수 중 약수가 1과 자기 자신뿐인 수 (1은 소수가 아니다)', f: (R, L) => {
      const hi = R.lv(L, [30, 50, 100]);
      const ps = []; const cs = [];
      for (let i = 1; i <= hi; i++) (isPrime(i) ? ps : cs).push(i);
      const hard = cs.filter(c => c % 2 && c % 5 && c > 1); // 홀수 합성수
      const pool = L >= 3 ? hard.concat([1]) : cs;
      if (R.chance(.6)) { const ans = R.pick(L >= 2 ? ps.filter(p => p > 10) : ps); return { q: '다음 중 소수인 것은?', a: String(ans), d: R.sample(pool, 6).map(String), e: `${ans}의 약수는 1과 ${ans}뿐<br>소수: ${ans}` }; }
      const ans = R.pick(pool);
      const why = ans === 1 ? '1은 약수가 1개뿐이라 소수가 아님' : `${ans} = ${minf(ans)} × ${ans / minf(ans)} → 약수가 3개 이상`;
      return { q: '다음 중 소수가 <u>아닌</u> 것은?', a: String(ans), d: R.sample(ps, 6).map(String), e: `${why}<br>소수가 아닌 것: ${ans}` };
    } },
    // 소인수분해 결과
    { t: '작은 소수부터 차례로 나누어 소수들만의 곱으로 나타내고, 같은 소수의 곱은 거듭제곱으로', f: (R, L) => {
      const pool = R.lv(L, [[2, 3], [2, 3, 5], [2, 3, 5, 7], [2, 3, 5, 7], [2, 3, 5, 7, 11]]);
      const k = R.lv(L, [2, 2, R.pick([2, 3]), 3, 3]); const maxE = R.lv(L, [2, 3, 3, 3, 4]);
      let f, n;
      do { f = R.sample(pool, k).sort((p, q) => p - q).map(p => [p, R.int(1, maxE)]); n = fVal(f); } while (n > R.lv(L, [60, 200, 400, 1000, 2000]) || f.every(t => t[1] === 1));
      return { q: `${n}${jo(n, '을를')} 소인수분해하면?`, a: fStr(f), d: fWrong(f), order: false, e: `${n} = ${fExp(f)}<br>= ${fStr(f)}` };
    } },
    // 소인수 구하기
    { min: 1, max: 3, t: '소인수: 소인수분해했을 때 곱해져 있는 소수들', f: (R, L) => {
      const pool = R.lv(L, [[2, 3, 5], [2, 3, 5, 7], [2, 3, 5, 7, 11, 13]]);
      let f, n; do { f = R.sample(pool, R.lv(L, [2, 2, 3])).sort((p, q) => p - q).map(p => [p, R.int(1, 3)]); n = fVal(f); } while (n > R.lv(L, [80, 200, 600]));
      const ps = f.map(t => t[0]); const s = arr => arr.join(', ');
      const other = [2, 3, 5, 7, 11].filter(p => !ps.includes(p));
      const d = [s(ps.slice(1)), s(ps.slice(0, -1)), s([...ps, R.pick(other)].sort((p, q) => p - q)), s([...ps, ps[0] * ps[1]]), s(ps.map(p => p * 2)), s([1, ...ps])];
      if (f[0][1] > 1) d.push(s([ps[0], ps[0] ** 2, ...ps.slice(1)]));
      return { q: `${n}의 소인수를 모두 구하면?`, a: s(ps), d, order: false, e: `${n} = ${fStr(f)}<br>소인수: ${s(ps)}` };
    } },
    // 약수의 개수
    { t: `<i>a</i><sup><i>m</i></sup> × <i>b</i><sup><i>n</i></sup>의 약수의 개수 = (<i>m</i> + 1) × (<i>n</i> + 1)`, f: (R, L) => {
      let f, n;
      if (L <= 2) { do { f = factor(R.int(12, L === 1 ? 40 : 100)); n = fVal(f); } while (f.length < 2); }
      else { const k = L >= 4 ? 3 : 2; f = R.sample([2, 3, 5, 7], k).sort((p, q) => p - q).map(p => [p, R.int(1, L >= 4 ? 4 : 3)]); n = fVal(f); }
      const c = f.reduce((s, [, e]) => s * (e + 1), 1);
      const sumE = f.reduce((s, [, e]) => s + e, 0), prodE = f.reduce((s, [, e]) => s * e, 1);
      const shown = L <= 2 ? String(n) : fStr(f);
      return { q: `${shown}의 약수의 개수는?`, a: String(c), n: c, d: [prodE, sumE, sumE + f.length, c + 1, c - 1, c + 2, prodE + 1].map(String), e: `${L <= 2 ? `${n} = ${fStr(f)}<br>` : ''}${f.map(([, e]) => `(${e} + 1)`).join(' × ')} = ${c}` };
    } },
    // 최대공약수
    (R, L) => gcdLcm(R, L, true),
    // 최소공배수
    (R, L) => gcdLcm(R, L, false),
    // 제곱수 만들기
    { min: 3, max: 5, t: '어떤 자연수의 제곱 ⇔ 소인수분해했을 때 모든 지수가 짝수', f: (R, L) => {
      const t = R.pick([2, 3, 5, 6, 7, 10, 15]), s = R.int(2, L >= 4 ? 6 : 4); const n = t * s * s;
      const k = L === 3 ? 0 : L === 4 ? R.int(0, 1) : R.int(0, 2);
      const e0 = `${n} = ${fStr(factor(n))}`;
      if (k === 0) return { q: `${n}에 가장 작은 자연수 ${x}를 곱하여 어떤 자연수의 제곱이 되게 하려고 한다. ${x}의 값은?`, a: String(t), n: t, d: [s, s * s, t * 2, t * s, n].map(String), e: `${e0}<br>지수가 홀수인 소인수를 곱함 → ${x} = ${t}` };
      if (k === 1) return { q: `${n}${jo(n, '을를')} 가장 작은 자연수 ${x}로 나누어 어떤 자연수의 제곱이 되게 하려고 한다. ${x}의 값은?`, a: String(t), n: t, d: [s, s * s, t * 2, t * s, n / 2 | 0].map(String), e: `${e0}<br>지수가 홀수인 소인수로 나눔 → ${x} = ${t}` };
      return { q: `${n} × ${x}가 어떤 자연수의 제곱이 되도록 하는 자연수 ${x} 중에서 두 번째로 작은 수는?`, a: String(4 * t), n: 4 * t, d: [t, 2 * t, 3 * t, 9 * t, t * s].map(String), e: `${e0}<br>${x} = ${t} × (자연수)<sup>2</sup> → ${t} × 1<sup>2</sup>, ${t} × 2<sup>2</sup>, …<br>두 번째로 작은 수: ${4 * t}` };
    } },
    // 활용
    { min: 2, max: 5, t: '똑같이 나누기·가장 큰 타일 → 최대공약수 / 동시에 다시·가장 작은 정사각형 → 최소공배수', f: (R, L) => {
      const g = R.int(L >= 4 ? 4 : 3, L >= 4 ? 12 : 8); let m1, m2; do { m1 = R.int(2, 7); m2 = R.int(2, 7); } while (m1 === m2 || gcd(m1, m2) !== 1);
      const A = g * m1, B = g * m2, Lc = g * m1 * m2;
      const t = L <= 3 ? R.int(0, 1) : R.int(2, 3);
      if (t === 0) return { q: `사과 ${A}개와 귤 ${B}개를 될 수 있는 대로 많은 학생에게 남김없이 똑같이 나누어 주려고 한다. 몇 명에게 나누어 줄 수 있는가?`, a: g + '명', n: g, fmt: v => v + '명', d: [Lc, m1, m2, g * 2, g / 2 | 0 || g + 2].filter(v => v !== g).map(v => v + '명'), e: `${A} = ${g} × ${m1}, ${B} = ${g} × ${m2}<br>${A}, ${B}의 최대공약수 → ${g}명` };
      if (t === 1) return { q: `두 버스가 각각 ${A}분, ${B}분 간격으로 출발한다. 오전 7시에 두 버스가 동시에 출발한 뒤, 처음으로 다시 동시에 출발하는 것은 몇 분 후인가?`, a: Lc + '분', n: Lc, fmt: v => v + '분', d: [A * B, g, A + B, Lc * 2, Lc / 2].filter(v => v !== Lc && Number.isInteger(v)).map(v => v + '분'), e: `${A}, ${B}의 최소공배수 = ${g} × ${m1} × ${m2}<br>→ ${Lc}분` };
      if (t === 2) { const c = m1 * m2; return { q: `가로 ${A} cm, 세로 ${B} cm인 직사각형 모양의 바닥에 될 수 있는 대로 큰 정사각형 모양의 타일을 빈틈없이 깔려고 한다. 필요한 타일은 모두 몇 장인가?`, a: c + '장', n: c, fmt: v => v + '장', d: [g, m1 + m2, A * B, c + m1, 2 * c].filter(v => v !== c).map(v => v + '장'), e: `타일 한 변 = ${A}, ${B}의 최대공약수 = ${g} cm<br>(${A} ÷ ${g}) × (${B} ÷ ${g}) = ${m1} × ${m2} = ${c}장` }; }
      const c = m1 * m2;
      return { q: `가로 ${A} cm, 세로 ${B} cm인 직사각형 모양의 종이를 같은 방향으로 빈틈없이 이어 붙여 가장 작은 정사각형을 만들려고 한다. 필요한 종이는 모두 몇 장인가?`, a: c + '장', n: c, fmt: v => v + '장', d: [Lc, g, m1 + m2, c * g, c + 1].filter(v => v !== c).map(v => v + '장'), e: `정사각형 한 변 = ${A}, ${B}의 최소공배수 = ${Lc} cm<br>(${Lc} ÷ ${A}) × (${Lc} ÷ ${B}) = ${m2} × ${m1} = ${c}장` };
    } },
    // 거듭제곱
    { min: 1, max: 2, t: '같은 수를 여러 번 곱한 것 → 거듭제곱 <i>a</i><sup><i>n</i></sup> (<i>a</i>를 <i>n</i>번 곱함)', f: (R, L) => {
      if (R.chance(.5)) {
        const p = R.pick([2, 3]), q = R.pick([5, 7]), m = R.int(2, 4), n = R.int(2, 3);
        const prod = [...Array(m).fill(p), ...Array(n).fill(q)].join(' × ');
        const ans = `${sup(p, m)} × ${sup(q, n)}`;
        return { q: `${prod}${jo(q, '을를')} 거듭제곱을 사용하여 나타내면?`, a: ans, d: [`${sup(p, n)} × ${sup(q, m)}`, `${sup(p, m)} + ${sup(q, n)}`, `${sup(p * q, m + n)}`, `${sup(p, m + n)} × ${q}`, `${sup(m, p)} × ${sup(n, q)}`, `${sup(p, m - 1)} × ${sup(q, n)}`], order: false, e: `${p}${jo(p, '을를')} ${m}번, ${q}${jo(q, '을를')} ${n}번 곱함<br>→ ${ans}` };
      }
      const p = R.pick(L === 1 ? [2, 3, 5] : [2, 3, 4, 5, 10]), m = R.int(2, L === 1 ? 4 : 5); const v = p ** m;
      return { q: `${sup(p, m)}의 값은?`, a: String(v), n: v, d: [p * m, p + m, m ** p, p ** (m + 1), p ** (m - 1)].filter(t => t !== v).map(String), e: `${sup(p, m)} = ${Array(m).fill(p).join(' × ')} = ${v}` };
    } },
    // 약수가 아닌 것
    { min: 1, max: 2, t: '약수: 어떤 수를 나누어떨어지게 하는 수', f: (R, L) => {
      const n = R.pick(L === 1 ? [12, 18, 20, 24, 30] : [36, 40, 48, 60, 72, 84, 90]);
      const ds = [], nd = []; for (let i = 2; i < n; i++) (n % i === 0 ? ds : nd).push(i);
      const ans = R.pick(nd.filter(v => v < n / 1.5));
      return { q: `다음 중 ${n}의 약수가 <u>아닌</u> 것은?`, a: String(ans), d: R.sample(ds, 6).map(String), e: `${n}의 약수: 1, ${ds.join(', ')}, ${n}<br>약수가 아닌 것: ${ans}` };
    } },
    // 약수 중 배수의 개수
    { min: 4, max: 5, t: '<i>N</i>의 약수 중 <i>p</i>의 배수 = <i>p</i> × (<i>N</i> ÷ <i>p</i>의 약수) → 개수는 (<i>N</i> ÷ <i>p</i>)의 약수의 개수', f: (R, L) => {
      const f = [[2, R.int(1, 3)], [3, R.int(1, 3)], [5, R.int(1, 2)]]; const i = R.int(0, 2); const p = f[i][0];
      const c = f.reduce((s, [, e], j) => s * (j === i ? e : e + 1), 1); const all = f.reduce((s, [, e]) => s * (e + 1), 1);
      const f2 = f.map((t, j) => (j === i ? [t[0], t[1] - 1] : t));
      return { q: `${fStr(f)}의 약수 중에서 ${p}의 배수는 모두 몇 개인가?`, a: String(c), n: c, d: [all, c + 1, c - 1, all - c, c * 2, f[i][1]].filter(v => v !== c && v > 0).map(String), e: `${p}의 배수인 약수 = ${p} × (${fStr(f2)}의 약수)<br>${f2.map(([, e]) => `(${e} + 1)`).join(' × ')} = ${c}` };
    } },
  ];
  function gcdLcm(R, L, isG) {
    const word = isG ? '최대공약수' : '최소공배수';
    const tip = isG ? '최대공약수: 공통인 소인수를 모두 곱하되, 지수는 같거나 작은 것으로' : '최소공배수: 모든 소인수를 곱하되, 지수는 같거나 큰 것으로';
    if (L <= 2) {
      const g = R.int(2, L === 1 ? 6 : 12); let m1, m2; do { m1 = R.int(2, L === 1 ? 5 : 7); m2 = R.int(2, L === 1 ? 5 : 7); } while (m1 === m2 || gcd(m1, m2) !== 1);
      const A = g * m1, B = g * m2, G = g, Lc = g * m1 * m2, v = isG ? G : Lc;
      const e0 = `${A} = ${g} × ${m1}, ${B} = ${g} × ${m2} (${m1}, ${m2}${jo(m2, '은는')} 서로소)`;
      return { q: `두 수 ${A}, ${B}의 ${word}는?`, a: String(v), n: v, d: [isG ? Lc : G, A * B, isG ? G * 2 : Lc * 2, isG ? m1 * m2 : Lc + G, isG ? (G % 2 ? G + 1 : G / 2) : A * m2 * 2].filter(t => t !== v && t > 0).map(String), t: '두 수를 공약수로 계속 나누기 → 최대공약수 = 나눈 수의 곱, 최소공배수 = 나눈 수 × 남은 몫', e: `${e0}<br>${isG ? `최대공약수 = ${G}` : `최소공배수 = ${g} × ${m1} × ${m2} = ${Lc}`}` };
    }
    if (L === 3 || L === 5) {
      const ps = [2, 3, 5, 7].slice(0, L === 3 ? 3 : 4); const k = L === 3 ? 2 : 3;
      const fs = []; for (let i = 0; i < k; i++) fs.push(ps.map(p => [p, R.int(0, 3)]));
      const G = ps.map((p, j) => [p, Math.min(...fs.map(f => f[j][1]))]), Lm = ps.map((p, j) => [p, Math.max(...fs.map(f => f[j][1]))]);
      if (G.every(t => t[1] === 0) || fs.some(f => f.every(t => t[1] === 0)) || fStr(G) === fStr(Lm)) return gcdLcm(R, L, isG);
      const A = isG ? G : Lm, B = isG ? Lm : G;
      const ds = [fStr(B), ...fWrong(A.filter(t => t[1] > 0))];
      const sum = ps.map((p, j) => [p, fs.reduce((s, f) => s + f[j][1], 0)]); if (fVal(sum) !== fVal(A)) ds.push(fStr(sum));
      return { q: `${k === 2 ? '두' : '세'} 수 ${fs.map(f => fStr(f) || '1').join(', ')}의 ${word}를 소인수의 곱으로 나타내면?`, a: fStr(A), d: ds.filter(s => s !== ''), order: false, t: tip, e: `${isG ? '공통인 소인수만, 지수는 작은 것' : '모든 소인수, 지수는 큰 것'}<br>${word} = ${fStr(A)}` };
    }
    // 세 수
    const g = R.int(2, 6); const ms = R.sample([2, 3, 4, 5, 6, 7], 3); if (gcd(gcd(ms[0], ms[1]), ms[2]) !== 1) return gcdLcm(R, L, isG);
    const ns = ms.map(m => m * g); const Lc = ns.reduce((s, t) => CM.lcm(s, t)); const v = isG ? g : Lc;
    if (!isG && Lc > 600) return gcdLcm(R, L, isG);
    return { q: `세 수 ${ns.join(', ')}의 ${word}는?`, a: String(v), n: v, d: [isG ? Lc : g, isG ? g * 2 : Lc * 2, isG ? g + 1 : Lc / 2, isG ? 1 : ns[0] * ns[1], isG ? g * ms[0] : Lc + g].filter(t => t !== v && Number.isInteger(t) && t > 0).map(String), t: tip, e: `${ns.map(n => `${n} = ${fStr(factor(n))}`).join(', ')}<br>${word} = ${isG ? fStr(factor(g)) : fStr(factor(Lc))} = ${v}` };
  }

  /* ===== 2. 정수와 유리수 ===== */
  const fp = (n, d) => `(${n < 0 ? '−' : '+'}${frac(Math.abs(n), d, { reduce: false })})`;
  const U2 = [
    // 수의 분류
    { min: 1, max: 3, t: '정수: 양의 정수, 0, 음의 정수 / 유리수: (정수)/(0이 아닌 정수) 꼴로 나타낼 수 있는 수', f: (R, L) => {
      const k = R.int(1, 9), p = R.int(1, 7), q = R.pick([2, 3, 5]);
      const t = R.int(0, L >= 2 ? 2 : 1);
      if (t === 0) return { q: '다음 중 음의 정수는?', a: num(-k), d: [String(R.int(1, 9)), '0', frac(-p * q - 1, q), '−' + R.int(1, 9) + '.5', frac(p, q + 1 + (p % (q + 1) === 0 ? 1 : 0)), '+' + R.int(1, 9)], order: false, e: `0보다 작은 정수 찾기<br>음의 정수: ${num(-k)}` };
      if (t === 1) { const ans = R.chance(.5) ? frac(-(p * q + 1), q) : num(-(k + 0.5)); return { q: '다음 중 정수가 <u>아닌</u> 것은?', a: ans, d: ['0', num(-k), '+' + R.int(1, 9), String(R.int(10, 20)), frac(q * p, q, { reduce: false }), num(-(k + 1))], order: false, e: `${frac(q * p, q, { reduce: false })} = ${p}처럼 정수가 되는 것을 빼면<br>정수가 아닌 것: ${ans}` }; }
      const ans = R.pick(['0', num(-k), frac(-p, p + 1)]);
      return { q: '다음 중 양의 유리수가 <u>아닌</u> 것은?', a: ans, d: [frac(p, p + 1), '+' + k, String(k + 0.5), frac(q * 2, q, { reduce: false }), '+' + (p + 0.25)], order: false, e: `${ans === '0' ? '0은 양수도 음수도 아님' : '음수는 양의 유리수가 아님'}<br>양의 유리수가 아닌 것: ${ans}` };
    } },
    // 절댓값
    { t: '절댓값: 수직선에서 0으로부터의 거리 → 부호를 뗀 수 (항상 0 이상)', f: (R, L) => {
      const k = R.int(2, 9);
      if (L === 1) return { q: `|${num(-k)}|의 값은?`, a: String(k), n: k, d: [num(-k), '0', String(k + 1), String(2 * k), String(k - 1)], e: `${num(-k)}는 0에서 ${k}만큼 떨어짐<br>|${num(-k)}| = ${k}` };
      if (L === 2) return { q: `절댓값이 ${k}인 수를 모두 구하면?`, a: `${num(-k)}, ${k}`, d: [String(k), num(-k), `0, ${k}`, `${num(-2 * k)}, ${2 * k}`, `${num(-k)}, 0, ${k}`], order: false, e: `0에서 ${k}만큼 떨어진 수는 양쪽에 하나씩<br>${num(-k)}, ${k}` };
      if (L === 3) return { q: `절댓값이 ${k} 이하인 정수의 개수는?`, a: String(2 * k + 1), n: 2 * k + 1, d: [k, k + 1, 2 * k, 2 * k - 1, 2 * k + 2].map(String), e: `${num(-k)}, …, −1, 0, 1, …, ${k}<br>${k} + 1 + ${k} = ${2 * k + 1}` };
      if (L === 4) { const p = R.int(5, 13), q = R.pick([2, 3, 4]); const s = Math.floor(p / q) === p / q ? null : Math.floor(p / q); if (s === null) return null; const c = 2 * s + 1; return { q: `절댓값이 ${frac(p, q)}보다 작은 정수의 개수는?`, a: String(c), n: c, d: [c - 1, c + 1, c + 2, s, s + 1].map(String), e: `${frac(p, q)}는 ${s}${jo(s, '과와')} ${s + 1} 사이 → ${num(-s)}부터 ${s}까지<br>${s} + 1 + ${s} = ${c}` }; }
      const dd = 2 * R.int(3, 9);
      return { q: `수직선 위에서 절댓값이 같고 부호가 반대인 두 수 ${a}, ${b}를 나타내는 두 점 사이의 거리가 ${dd}이다. ${a} &gt; ${b}일 때, ${a}의 값은?`, a: String(dd / 2), n: dd / 2, d: [num(-dd / 2), String(dd), num(-dd), String(dd / 2 + 1), String(dd * 2)], e: `두 점은 0에서 각각 ${dd} ÷ 2 = ${dd / 2}만큼 떨어짐<br>${a} = ${dd / 2}` };
    } },
    // 대소 비교
    { t: '음수 &lt; 0 &lt; 양수 / 음수끼리는 절댓값이 클수록 작다', f: (R, L) => {
      const vals = []; const seen = new Set();
      const add = (v, s) => { const k = CM.round(v, 6); if (seen.has(k)) return; seen.add(k); vals.push({ v, s }); };
      while (vals.length < 5) {
        const t = R.int(0, L <= 1 ? 0 : L === 2 ? 1 : 2);
        if (t === 0) { const v = R.int(-9, 9); add(v, num(v)); }
        else if (t === 1) { const v = R.int(-9, 9) + 0.5 * R.sign(); add(v, num(v)); }
        else { const q = R.pick([2, 3, 4, 5]); const p = R.int(1, 4 * q); if (p % q === 0) continue; const v = R.sign() * p / q; add(v, frac(v * q, q)); }
      }
      const sorted = vals.slice().sort((p, q) => p.v - q.v);
      let which, ans;
      if (L <= 3) { const big = R.chance(.5); which = big ? '가장 큰 수' : '가장 작은 수'; ans = big ? sorted[4] : sorted[0]; }
      else { const i = R.int(1, 3); which = `작은 수부터 차례로 나열할 때 ${['', '두', '세', '네'][i]} 번째에 오는 수`; ans = sorted[i]; }
      return { q: `다음 중 ${which}는?`, a: ans.s, d: vals.filter(v => v !== ans).map(v => v.s), order: false, e: `${sorted.map(v => v.s).join(' &lt; ')}<br>${which}: ${ans.s}` };
    } },
    // 덧셈과 뺄셈
    { t: '빼기는 빼는 수의 부호를 바꾸어 더하기: <i>a</i> − (−<i>b</i>) = <i>a</i> + (+<i>b</i>)', f: (R, L) => {
      if (L <= 3) {
        const n = L === 3 ? 3 : 2; const vs = [], ops = [];
        for (let i = 0; i < n; i++) { vs.push(R.nz(-R.lv(L, [9, 15, 12]), R.lv(L, [9, 15, 12]))); ops.push(i === 0 ? 1 : L === 1 ? 1 : R.sign()); }
        if (L === 1 && R.chance(.5)) ops[1] = -1;
        const v = vs.reduce((s, t, i) => s + ops[i] * t, 0);
        const q = vs.map((t, i) => (i === 0 ? '' : ops[i] > 0 ? ' + ' : ' − ') + `(${signed(t)})`).join('');
        const wrong = vs.reduce((s, t, i) => s + (i === 0 ? t : -ops[i] * t), 0);
        const conv = vs.map((t, i) => `(${signed(ops[i] * t)})`).join(' + ');
        return { q: `다음을 계산하면?<br>${q}`, a: num(v), n: v, d: [num(-v), num(wrong), num(vs.reduce((s, t) => s + Math.abs(t), 0)), num(v + 2), num(v - 2)], e: `${ops.some(o => o < 0) ? '빼기를 부호 바꾼 더하기로: ' : ''}${conv}<br>= ${num(v)}` };
      }
      // 분수
      const d1 = R.pick([2, 3, 4, 6]), d2 = R.pick([2, 3, 4, 5, 6].filter(t => t !== d1));
      const n1 = R.nz(-2 * d1, 2 * d1), n2 = R.nz(-2 * d2, 2 * d2); const op = R.sign();
      if (n1 % d1 === 0 || n2 % d2 === 0) return null;
      const [an, ad] = reduce(n1 * d2 + op * n2 * d1, d1 * d2);
      let pre = '', extra = 0;
      if (L === 5) { extra = R.nz(-3, 3); pre = ` ${extra > 0 ? '+' : '−'} (${signed(extra)})`; } // '+(+k)' 또는 '−(−k)' → 모두 +|k|
      let tn = an, td = ad; if (L === 5) { [tn, td] = reduce(an * 1 + (extra > 0 ? 1 : -1) * extra * ad, ad); }
      const term = (n, d) => `(${n < 0 ? '−' : '+'}${frac(Math.abs(n), d)})`;
      const q = `${term(n1, d1)} ${op > 0 ? '+' : '−'} ${term(n2, d2)}${pre}`;
      const [wn, wd] = reduce(n1 * d2 - op * n2 * d1, d1 * d2);
      const D = lcm(d1, d2), N1 = n1 * D / d1, N2 = op * n2 * D / d2;
      return { q: `다음을 계산하면?<br>${q}`, a: frac(tn, td), d: [frac(-tn, td), frac(wn, wd), frac(n1 + op * n2, d1 + d2), frac(tn + td, td), frac(tn, td * 2), frac(tn - td, td)], order: false, t: '분모가 다르면 통분 / 빼기는 부호를 바꾸어 더하기', e: `통분: ${fp(N1, D)} + ${fp(N2, D)}${L === 5 ? ` + (+${Math.abs(extra)})` : ''}<br>= ${frac(tn, td)}` };
    } },
    // 곱셈과 나눗셈
    { t: '곱셈·나눗셈의 부호: 음수가 짝수 개 → +, 홀수 개 → −', f: (R, L) => {
      if (L === 1) { const p = R.nz(-9, 9), q = R.nz(-9, 9); const v = p * q; return { q: `다음을 계산하면?<br>(${signed(p)}) × (${signed(q)})`, a: num(v), n: v, d: [num(-v), num(p + q), num(v + 1), num(v - 1)], e: `${p * q > 0 ? '같은 부호 → +' : '다른 부호 → −'}<br>${Math.abs(p)} × ${Math.abs(q)} = ${Math.abs(v)} → ${num(v)}` }; }
      if (L === 2) { const q = R.nz(-9, 9), v = R.nz(-9, 9); const p = q * v; return { q: `다음을 계산하면?<br>(${signed(p)}) ÷ (${signed(q)})`, a: num(v), n: v, d: [num(-v), num(p - q), num(p * q), num(v + 1)], e: `${v > 0 ? '같은 부호 → +' : '다른 부호 → −'}<br>${Math.abs(p)} ÷ ${Math.abs(q)} = ${Math.abs(v)} → ${num(v)}` }; }
      if (L === 3) { const p = R.nz(-6, 6), q = R.nz(-5, 5), r = R.nz(-4, 4); const v = p * q * r; const ng = [p, q, r].filter(t => t < 0).length; return { q: `다음을 계산하면?<br>(${signed(p)}) × (${signed(q)}) × (${signed(r)})`, a: num(v), n: v, d: [num(-v), num(p * q + r), num(v + p), num(Math.abs(p * q) * r * -1 === v ? v * 2 : -Math.abs(v))], e: `음수가 ${ng}개 → ${v > 0 ? '+' : '−'}<br>${Math.abs(p)} × ${Math.abs(q)} × ${Math.abs(r)} = ${Math.abs(v)} → ${num(v)}` }; }
      if (L === 4) {
        const bse = R.pick([2, 3]), m = R.int(2, 3); const pw = (-bse) ** m; const c = R.nz(-4, 4); const dv = R.pick([1, 2, 3, 4, 6].filter(t => (pw * c) % t === 0)) * R.sign();
        const v = pw * c / dv;
        return { q: `다음을 계산하면?<br>(−${bse})<sup>${m}</sup> × (${signed(c)}) ÷ (${signed(dv)})`, a: num(v), n: v, d: [num(-v), num(-(bse ** m) * c / dv), num(-bse * m * c / dv), num(v * 2)], t: '음수의 거듭제곱: 지수가 짝수면 +, 홀수면 −', e: `(−${bse})<sup>${m}</sup> = ${num(pw)}<br>${num(pw)} × ${paren(c)} ÷ ${paren(dv)} = ${num(v)}` };
      }
      const p1 = R.int(1, 5), q1 = R.int(2, 6), p2 = R.int(1, 6), q2 = R.int(2, 7), p3 = R.int(1, 5), q3 = R.int(2, 5);
      const s1 = R.sign(), s2 = R.sign(), s3 = R.sign();
      const [vn, vd] = reduce(s1 * s2 * s3 * p1 * q2 * p3, q1 * p2 * q3);
      const t = (s, p, q) => `(${s < 0 ? '−' : '+'}${frac(p, q, { reduce: false })})`;
      const [wn, wd] = reduce(s1 * s2 * s3 * p1 * p2 * p3, q1 * q2 * q3);
      return { q: `다음을 계산하면?<br>${t(s1, p1, q1)} ÷ ${t(s2, p2, q2)} × ${t(s3, p3, q3)}`, a: frac(vn, vd), d: [frac(-vn, vd), frac(wn, wd), frac(-wn, wd), frac(vd * Math.sign(vn), Math.abs(vn)), frac(vn * 2, vd)], order: false, t: '나눗셈은 역수의 곱셈으로: <i>a</i> ÷ <i>b</i> = <i>a</i> × (<i>b</i>의 역수)', e: `÷ ${t(s2, p2, q2)} → × ${t(s2, q2, p2)}<br>${t(s1, p1, q1)} × ${t(s2, q2, p2)} × ${t(s3, p3, q3)} = ${frac(vn, vd)}` };
    } },
    // 혼합계산
    { min: 2, max: 5, t: '계산 순서: 거듭제곱 → 괄호 → ×, ÷ → +, −', f: (R, L) => {
      if (L === 2) { const p = R.nz(-9, 9), q = R.int(2, 6), r = R.nz(-6, 6); const v = p + q * r; return { q: `다음을 계산하면?<br>${num(p)} + ${q} × ${paren(r)}`, a: num(v), n: v, d: [num((p + q) * r), num(p - q * r), num(-v), num(v + q)], e: `곱셈 먼저: ${q} × ${paren(r)} = ${num(q * r)}<br>${num(p)} + ${paren(q * r)} = ${num(v)}` }; }
      if (L === 3) { const r = R.nz(-5, 5), s = R.int(2, 5), q = r * R.nz(-4, 4), p = R.nz(-9, 9); const v = p - q / r * s; return { q: `다음을 계산하면?<br>${num(p)} − ${paren(q)} ÷ ${paren(r)} × ${s}`, a: num(v), n: v, d: [num(p - q / (r * s)), num((p - q) / r * s), num(p + q / r * s), num(-v)].filter(t => !/\./.test(t)), e: `${paren(q)} ÷ ${paren(r)} × ${s} = ${num(q / r)} × ${s} = ${num(q / r * s)}<br>${num(p)} − ${paren(q / r * s)} = ${num(v)}` }; }
      if (L === 4) { const p = R.int(2, 4), q = R.int(2, 5), r = R.nz(-6, 6), s = R.int(1, 6); const v = p * p - q * (r + s); return { q: `다음을 계산하면?<br>(−${p})<sup>2</sup> − ${q} × (${num(r)} + ${s})`, a: num(v), n: v, d: [num(-p * p - q * (r + s)), num((p * p - q) * (r + s)), num(p * p - q * r + s), num(2 * p - q * (r + s))], e: `(−${p})<sup>2</sup> = ${p * p}, ${num(r)} + ${s} = ${num(r + s)}<br>${p * p} − ${q} × ${paren(r + s)} = ${p * p} − ${paren(q * (r + s))} = ${num(v)}` }; }
      const m = R.pick([2, 3]), d = R.pick([2, 3, 4, 5]); const base = (-2) ** (m + 1);
      let k; do { k = R.nz(-12, 12); } while ((base + k) % d !== 0 || base + k === 0);
      const n = R.int(2, 5), t = R.int(2, 3); const v = (base + k) / d - n * (-1) ** t;
      return { q: `다음을 계산하면?<br>{(−2)<sup>${m + 1}</sup> + ${paren(k)}} ÷ ${d} − ${n} × (−1)<sup>${t}</sup>`, a: num(v), n: v, d: [num((base + k) / d + n * (-1) ** t), num((-(2 ** (m + 1)) * (base < 0 ? 1 : -1) + k) / d - n * (-1) ** t), num(-v), num(v + 2)].filter(s => !/\./.test(s)), e: `(−2)<sup>${m + 1}</sup> = ${num(base)}, (−1)<sup>${t}</sup> = ${num((-1) ** t)}<br>{${num(base)} + ${paren(k)}} ÷ ${d} = ${num((base + k) / d)}<br>${num((base + k) / d)} − ${paren(n * (-1) ** t)} = ${num(v)}` };
    } },
    // 수직선
    { min: 1, max: 3, t: '수직선: 0의 오른쪽은 양수, 왼쪽은 음수 / 두 점 사이의 거리 = (오른쪽 수) − (왼쪽 수)', f: (R, L) => {
      const X = t => 20 + (t + 5) * 22; let s = `<line x1="10" y1="30" x2="250" y2="30" stroke="#333"/>`;
      for (let t = -5; t <= 5; t++) s += `<line x1="${X(t)}" y1="25" x2="${X(t)}" y2="35" stroke="#333"/><text x="${X(t) - (t < 0 ? 7 : 3)}" y="50" font-size="11">${t < 0 ? '−' + -t : t}</text>`;
      if (L <= 2) {
        const v = L === 1 ? R.nz(-5, 5) : R.int(-5, 4) + 0.5;
        s += `<circle cx="${X(v)}" cy="30" r="4" fill="#E72827"/><text x="${X(v) - 4}" y="18" font-size="13" font-weight="700">A</text>`;
        const fl = Math.floor(v), ce = Math.ceil(v);
        const e = L === 1 ? `A는 0에서 ${v > 0 ? '오른쪽' : '왼쪽'}으로 ${Math.abs(v)}칸<br>A: ${num(v)}` : `A는 ${num(fl)}${jo(fl, '과와')} ${num(ce)}의 한가운데<br>A: ${num(v)}`;
        return { q: `수직선 위의 점 A가 나타내는 수는?<br>${CM.svg(260, 56, s)}`, a: num(v), n: v, d: [num(-v), num(v + 1), num(v - 1), num(Math.trunc(v)), num(v + 0.5)].filter(t => t !== num(v)), e };
      }
      let p, q; do { p = R.int(-5, 2); q = R.int(-2, 5); } while (q - p < 3 || p >= 0 === q >= 0 && R.chance(.7));
      s += `<circle cx="${X(p)}" cy="30" r="4" fill="#E72827"/><text x="${X(p) - 4}" y="18" font-size="13" font-weight="700">A</text><circle cx="${X(q)}" cy="30" r="4" fill="#028AB9"/><text x="${X(q) - 4}" y="18" font-size="13" font-weight="700">B</text>`;
      const v = q - p;
      return { q: `수직선 위의 두 점 A, B 사이의 거리는?<br>${CM.svg(260, 56, s)}`, a: String(v), n: v, d: [Math.abs(q + p), v + 1, v - 1, Math.abs(p) * Math.abs(q), v + 2].filter(t => t !== v && t > 0).map(String), e: `A: ${num(p)}, B: ${num(q)}<br>${num(q)} − ${paren(p)} = ${v}` };
    } },
    // 두 수 사이의 정수 개수
    { min: 2, max: 5, t: '두 수 사이의 정수는 수직선에 나타내어 차례로 세기', f: (R, L) => {
      let lo, hi, ls, hs, lj = '와';
      if (L === 2) { lo = R.int(-6, -1) - 0.5; hi = R.int(1, 6) + 0.5; ls = num(lo); hs = num(hi); }
      else { const q1 = R.pick([2, 3, 4, 5]), q2 = R.pick([2, 3, 4, 5]); let p1, p2; do { p1 = R.int(1, 5 * q1); } while (p1 % q1 === 0); do { p2 = R.int(1, 5 * q2); } while (p2 % q2 === 0); lo = -p1 / q1; hi = p2 / q2; ls = frac(-p1, q1); hs = frac(p2, q2); lj = jo(reduce(p1, q1)[0], '과와'); }
      let c = 0; for (let i = Math.ceil(lo); i <= Math.floor(hi); i++) c++;
      const lc = Math.ceil(lo), hf = Math.floor(hi);
      const e0 = `정수: ${c <= 4 ? Array.from({ length: c }, (_, i) => num(lc + i)).join(', ') : `${num(lc)}, ${num(lc + 1)}, …, ${num(hf)}`}<br>${num(hf)} − ${paren(lc)} + 1 = ${c}`;
      if (L === 5) { const c2 = c - (lc <= 0 && 0 <= hf ? 1 : 0); return { q: `두 수 ${ls}${lj} ${hs} 사이에 있는 정수 중에서 0이 <u>아닌</u> 정수의 개수는?`, a: String(c2), n: c2, d: [c, c2 + 2, c2 - 1, hf - lc, c + 1].filter(t => t !== c2).map(String), e: `${e0}<br>0을 빼면 ${c} − 1 = ${c2}` }; }
      return { q: `두 수 ${ls}${lj} ${hs} 사이에 있는 정수의 개수는?`, a: String(c), n: c, d: [c - 1, c + 1, c + 2, hf, c - 2].filter(t => t !== c && t >= 0).map(String), e: e0 };
    } },
    // 개념
    { min: 1, max: 3, t: '0은 양수도 음수도 아니다 / 정수는 모두 유리수 / 절댓값은 항상 0 이상', f: (R) => {
      const T = ['0은 양수도 음수도 아니다.', '모든 정수는 유리수이다.', '음수는 0보다 작다.', '절댓값이 가장 작은 수는 0이다.', '수직선에서 오른쪽에 있는 수가 왼쪽에 있는 수보다 크다.', '서로 다른 두 유리수 사이에는 무수히 많은 유리수가 있다.', '자연수는 양의 정수이다.'];
      const F = [['0은 양의 정수이다.', '0은 양수도 음수도 아니다.'], ['모든 유리수는 정수이다.', `${frac(1, 2)}처럼 정수가 아닌 유리수도 있다.`], ['음수의 절댓값은 음수이다.', '절댓값은 항상 0 이상이다.'], ['절댓값이 같은 수는 항상 2개이다.', '절댓값이 0인 수는 0 하나뿐이다.'], ['−5는 −3보다 크다.', '음수는 절댓값이 클수록 작으므로 −5 &lt; −3이다.'], ['가장 작은 정수는 −1이다.', '−2, −3, …처럼 정수는 한없이 작아진다.'], ['음수끼리는 절댓값이 큰 수가 더 크다.', '음수끼리는 절댓값이 큰 수가 더 작다.'], ['0보다 작은 유리수는 모두 음의 정수이다.', `−${frac(1, 2)}처럼 음의 정수가 아닌 것도 있다.`]];
      return tf(R, T, F);
    } },
    // 응용
    { min: 4, max: 5, f: (R, L) => {
      if (R.chance(.5)) {
        const k = R.nz(-6, 6), r = R.nz(-9, 9); const xv = r + k; const v = xv + k; // 더해야 할 것을 뺐다: x - k = r
        return { q: `어떤 수에 ${paren(k)}${jo(k, '을를')} 더해야 할 것을 잘못하여 뺐더니 ${num(r)}${jo(r, '이가')} 되었다. 바르게 계산한 값은?`, a: num(v), n: v, d: [num(xv), num(r - k), num(-v), num(r), num(v + k)].filter(t => t !== num(v)), t: '잘못 계산한 식을 거꾸로 풀어 어떤 수를 먼저 구하기', e: `(어떤 수) − ${paren(k)} = ${num(r)} → 어떤 수 = ${num(r)} + ${paren(k)} = ${num(xv)}<br>바른 계산: ${num(xv)} + ${paren(k)} = ${num(v)}` };
      }
      const p = R.int(1, 5), q = R.int(2, 6), s = R.int(1, 6), t = R.int(2, 6); const s1 = R.sign(), s2 = R.sign();
      if (gcd(p, q) !== 1 || gcd(s, t) !== 1 || (p === q) || (s === t)) return null;
      // a의 역수 = s1 p/q  → a = s1 q/p,  b의 역수 = s2 s/t → b = s2 t/s
      const [vn, vd] = reduce(s1 * s2 * q * t, p * s);
      return { q: `${a}의 역수가 ${frac(s1 * p, q)}이고, ${b}의 역수가 ${frac(s2 * s, t)}일 때, ${a} × ${b}의 값은?`, a: frac(vn, vd), d: [frac(-vn, vd), frac(s1 * s2 * p * s, q * t), frac(vd * Math.sign(vn), Math.abs(vn)), frac(vn * 2, vd), frac(vn, vd * 2)], order: false, t: '역수: 곱해서 1이 되는 수 (<i>b</i>/<i>a</i>의 역수는 <i>a</i>/<i>b</i>)', e: `${a} = ${frac(s1 * q, p)}, ${b} = ${frac(s2 * t, s)}<br>${a} × ${b} = ${frac(s1 * q, p)} × ${s2 < 0 ? `(${frac(s2 * t, s)})` : frac(s2 * t, s)} = ${frac(vn, vd)}` };
    } },
  ];

  /* ===== 3. 문자와 식 ===== */
  const cf = (k, s) => (k === 1 ? s : k + s);
  const U3 = [
    // 곱셈·나눗셈 기호 생략
    { min: 1, max: 3, t: '곱셈 기호 생략: 수는 문자 앞에, 문자는 알파벳 순, 같은 문자의 곱은 거듭제곱 / 나눗셈은 분수 꼴로', f: (R, L) => {
      const t = R.int(0, L === 1 ? 1 : 3); const k = R.int(2, 9);
      if (t === 0) return { q: `${a} × ${b} × (−${k})${jo(k, '을를')} 곱셈 기호를 생략하여 나타내면?`, a: `−${k}${a}${b}`, d: [`${a}${b} − ${k}`, `${k}${a}${b}`, `−${k} + ${a}${b}`, `${a}${b}−${k}${a}`, `−${a}${b}`], order: false, e: `수를 문자 앞에 쓰기<br>→ −${k}${a}${b}` };
      if (t === 1) return { q: `${x} × ${y} × ${x} × ${k}${jo(k, '을를')} 곱셈 기호를 생략하여 나타내면?`, a: `${k}${sup(x, 2)}${y}`, d: [`${2 * k}${x}${y}`, `${k}${x}${sup(y, 2)}`, `${sup(x, 2)}${y} + ${k}`, `${k + 2}${x}${y}`, `${k}${sup(x, 3)}${y}`], order: false, e: `${x} × ${x} = ${sup(x, 2)}, 수는 맨 앞에<br>→ ${k}${sup(x, 2)}${y}` };
      if (t === 2) return { q: `${a} ÷ ${b} × ${k}${jo(k, '을를')} 기호를 생략하여 나타내면?`, a: fr(k + a, b), d: [fr(a, k + b), `${k}${a}${b}`, fr(k + b, a), fr(a + b, k), fr(k, a + b)], order: false, e: `${a} ÷ ${b} × ${k} = ${a} × ${fr(1, b)} × ${k}<br>= ${fr(k + a, b)}` };
      return { q: `(${x} − ${y}) ÷ ${k}${jo(k, '을를')} 나눗셈 기호를 생략하여 나타내면?`, a: fr(`${x} − ${y}`, k), d: [`${x} − ${fr(y, k)}`, `${k}(${x} − ${y})`, fr(k, `${x} − ${y}`), `${x} − ${k}${y}`, `${fr(x, k)} − ${y}`], order: false, e: `÷ ${k}는 분모 ${k}로<br>→ ${fr(`${x} − ${y}`, k)}` };
    } },
    // 식의 값
    { t: '문자에 수를 대입: 음수는 괄호를 씌워서 대입', f: (R, L) => {
      if (L === 1) { const v = R.int(1, 6), p = R.int(2, 5), q = R.int(1, 9); const r = p * v + q; return { q: `${x} = ${v}일 때, ${polyX([p, q])}의 값은?`, a: String(r), n: r, d: [p + v + q, p * q + v, 10 * p + v + q, r + p, r - 1].map(String), e: `${p} × ${v} + ${q} = ${p * v} + ${q} = ${r}` }; }
      if (L === 2) { const v = R.int(-5, -1), p = R.int(2, 6), q = R.int(1, 9); const r = p * v - q; return { q: `${x} = ${num(v)}일 때, ${polyX([p, -q])}의 값은?`, a: num(r), n: r, d: [num(-p * v - q), num(p * v + q), num(-r), num(p - v - q)], e: `${p} × (${num(v)}) − ${q} = ${num(p * v)} − ${q} = ${num(r)}` }; }
      if (L === 3) { const v = R.int(-4, -1), p = R.nz(-5, 5); const r = v * v + p * v; return { q: `${x} = ${num(v)}일 때, ${polyX([1, p, 0])}의 값은?`, a: num(r), n: r, d: [num(-v * v + p * v), num(v * v - p * v), num(2 * v + p * v), num(-r)], e: `(${num(v)})<sup>2</sup> + ${paren(p)} × (${num(v)})<br>= ${v * v} + ${paren(p * v)} = ${num(r)}` }; }
      if (L === 4) { const v1 = R.nz(-4, 4), v2 = R.nz(-4, 4), q = R.int(2, 4); const r = v1 * v1 - q * v1 * v2; return { q: `${x} = ${num(v1)}, ${y} = ${num(v2)}일 때, ${sup(x, 2)} − ${q}${x}${y}의 값은?`, a: num(r), n: r, d: [num(-v1 * v1 - q * v1 * v2), num(v1 * v1 + q * v1 * v2), num(2 * v1 - q * v1 * v2), num(-r)], e: `${paren(v1)}<sup>2</sup> − ${q} × ${paren(v1)} × ${paren(v2)}<br>= ${v1 * v1} − ${paren(q * v1 * v2)} = ${num(r)}` }; }
      const m = R.int(2, 4), k = R.int(2, 4), p = R.int(1, 5), q = R.int(1, 5); // x = 1/m, y = -1/k
      const r = p * m + q * k; // p/x - q/y
      return { q: `${x} = ${frac(1, m)}, ${y} = ${frac(-1, k)}일 때, ${fr(p, x)} − ${fr(q, y)}의 값은?`, a: num(r), n: r, d: [num(p * m - q * k), num(-r), num(-p * m + q * k), num(r + 1)], t: '분모에 분수를 대입하면 역수를 곱하기: <i>a</i> ÷ 1/<i>m</i> = <i>a</i> × <i>m</i>', e: `${fr(p, x)} = ${p} ÷ ${frac(1, m)} = ${p * m}, ${fr(q, y)} = ${q} ÷ (${frac(-1, k)}) = ${num(-q * k)}<br>${p * m} − ${paren(-q * k)} = ${num(r)}` };
    } },
    // 항·계수·차수
    { t: '계수: 문자 앞에 곱해진 수(부호 포함) / 상수항: 문자가 없는 항 / 차수: 문자가 곱해진 개수', f: (R, L) => {
      if (L <= 3) {
        const A = R.nz(-6, 6), B = R.nz(-9, 9), C = R.nz(-9, 9);
        if (L === 1) return { q: `다항식 ${polyX([B, C])}에서 ${x}의 계수는?`, a: num(B), n: B, d: [num(C), num(-B), num(B + C), '1'], e: `${x} 앞에 곱해진 수(부호 포함)<br>${x}의 계수: ${num(B)}` };
        if (L === 2) return { q: `다항식 ${polyX([A, B, C])}에서 상수항은?`, a: num(C), n: C, d: [num(A), num(B), num(-C), num(A + B + C)], e: `문자가 없는 항(부호 포함)<br>상수항: ${num(C)}` };
        return { q: `다항식 ${polyX([A, B, C])}에서 ${x}의 계수와 상수항의 합은?`, a: num(B + C), n: B + C, d: [num(A + C), num(A + B), num(B - C), num(A + B + C)], e: `${x}의 계수 ${num(B)}, 상수항 ${num(C)}<br>${num(B)} + ${paren(C)} = ${num(B + C)}` };
      }
      if (L === 4) {
        const A = R.nz(-6, 6), B = R.nz(-9, 9), C = R.nz(-9, 9), deg = R.pick([1, 2]);
        const P = deg === 2 ? polyX([A, B, C]) : polyX([B, C]); const v = deg + B + C;
        return { q: `다항식 ${P}의 차수를 ${a}, ${x}의 계수를 ${b}, 상수항을 <i>c</i>라 할 때, ${a} + ${b} + <i>c</i>의 값은?`, a: num(v), n: v, d: [num(B + C), num(v + 1), num(deg - B + C), num(deg + B - C)], e: `${a} = ${deg}, ${b} = ${num(B)}, <i>c</i> = ${num(C)}<br>${deg} + ${paren(B)} + ${paren(C)} = ${num(v)}` };
      }
      const p = R.int(1, 5), q = R.pick([2, 3, 5, 7]), s = R.int(1, 3), t = R.pick([2, 4, 5]); const c = R.int(1, 9);
      if (gcd(p, q) !== 1 || gcd(s, t) !== 1) return null;
      const [vn, vd] = reduce(-p * s, q * t);
      return { q: `다항식 ${fr(p === 1 ? x : p + x, q)} − ${fr(s === 1 ? y : s + y, t)} + ${c}에서 ${x}의 계수와 ${y}의 계수의 곱은?`, a: frac(vn, vd), d: [frac(-vn, vd), frac(p - s, q + t), frac(p * s * c, q * t), frac(vn * c, vd), frac(p * t, q * s) === frac(vn, vd) ? frac(2, 9) : frac(-p * t, q * s)], order: false, e: `${x}의 계수 ${frac(p, q)}, ${y}의 계수 ${frac(-s, t)}<br>${frac(p, q)} × (${frac(-s, t)}) = ${frac(vn, vd)}` };
    } },
    // 일차식 고르기
    { min: 1, max: 3, t: '일차식: 차수가 1인 다항식 (분모에 문자가 있으면 다항식이 아님)', f: (R, L) => {
      const p = R.nz(-5, 6), q = R.nz(-9, 9), k = R.int(2, 5);
      const T = [polyX([p, q]), `${fr(x, k)} + ${R.int(1, 9)}`, `${co(p, x)} − ${co(k, y)}`];
      const F = [`${sup(x, 2)} + ${k}`, `${fr(k, x)} + 1`, String(R.int(2, 9)), `0 × ${x} + ${k}`, `${sup(x, 2)} − ${x}`, `${fr(1, x)}`, `${k}${x}${y}`];
      const ans = R.pick(L === 1 ? T.slice(0, 1) : T);
      return { q: '다음 중 일차식인 것은?', a: ans, d: R.sample(F, 5), order: false, e: `차수가 가장 큰 항의 차수가 1인 다항식 찾기<br>일차식: ${ans}` };
    } },
    // 일차식과 수의 곱셈·나눗셈
    { min: 1, max: 3, t: '분배법칙: <i>k</i>(<i>a</i> + <i>b</i>) = <i>ka</i> + <i>kb</i> / 나눗셈은 역수를 곱하기', f: (R, L) => {
      if (L === 1) { const k = R.int(2, 6), p = R.int(1, 6), q = R.nz(-8, 8); return { q: `${k}(${polyX([p, q])})${jo(q, '을를')} 계산하면?`, a: polyX([k * p, k * q]), d: [polyX([k * p, q]), polyX([p, k * q]), polyX([k + p, k * q]), polyX([k * p, -k * q]), polyX([k * p, k + q])], order: false, e: `${k} × ${co(p, x)} + ${k} × ${paren(q)}<br>= ${polyX([k * p, k * q])}` }; }
      if (L === 2) { const k = R.int(2, 6), p = R.nz(-6, 6), q = R.nz(-8, 8); return { q: `−${k}(${polyX([p, q])})${jo(q, '을를')} 계산하면?`, a: polyX([-k * p, -k * q]), d: [polyX([-k * p, k * q]), polyX([k * p, -k * q]), polyX([-k * p, q]), polyX([-k * p, -q * k + 1]), polyX([k * p, k * q])], order: false, e: `(−${k}) × (${co(p, x)}) + (−${k}) × ${paren(q)}<br>= ${polyX([-k * p, -k * q])}` }; }
      if (R.chance(.5)) { const k = R.int(2, 6), p = R.nz(-5, 5), q = R.nz(-6, 6); return { q: `(${polyX([k * p, k * q])}) ÷ (−${k})${jo(k, '을를')} 계산하면?`, a: polyX([-p, -q]), d: [polyX([p, q]), polyX([-p, q]), polyX([p, -q]), polyX([-k * k * p, -k * k * q]), polyX([-p, -k * q])], order: false, e: `각 항을 −${k}로 나누기: (${co(k * p, x)}) ÷ (−${k}) + ${paren(k * q)} ÷ (−${k})<br>= ${polyX([-p, -q])}` }; }
      const m = R.int(2, 5), n = R.int(2, 4); if (gcd(m, n) !== 1) return null; const p = R.nz(-4, 4), q = R.nz(-5, 5);
      return { q: `(${polyX([m * p, m * q])}) ÷ ${frac(m, n)}${jo(m, '을를')} 계산하면?`, a: polyX([n * p, n * q]), d: [polyX([m * m * p / n, m * m * q / n].map(v => CM.round(v, 2))).includes('.') ? polyX([p, q]) : polyX([m * m * p / n, m * m * q / n]), polyX([n * p, q]), polyX([p * n, -n * q]), polyX([m * p * n, m * q * n]), polyX([n * p, m * q])], order: false, e: `÷ ${frac(m, n)} → × ${frac(n, m)}<br>(${polyX([m * p, m * q])}) × ${frac(n, m)} = ${polyX([n * p, n * q])}` };
    } },
    // 일차식의 덧셈과 뺄셈
    { t: '괄호 앞이 −이면 괄호 안의 부호를 모두 바꾸어 풀고, 동류항끼리 계산', f: (R, L) => {
      if (L <= 4) {
        const k = L <= 2 ? 1 : R.int(2, L === 3 ? 3 : 5), m = L <= 1 ? 1 : L === 2 ? 1 : R.int(2, L === 3 ? 3 : 5);
        const p = R.nz(-6, 6), q = R.nz(-9, 9), r = R.nz(-6, 6), s = R.nz(-9, 9); const op = L === 1 ? R.pick([1, -1]) : -1;
        const A = k * p + op * m * r, B = k * q + op * m * s; if (A === 0) return null;
        const P1 = (k === 1 ? '' : k) + `(${polyX([p, q])})`, P2 = (m === 1 ? '' : m) + `(${polyX([r, s])})`;
        return { q: `다음을 계산하면?<br>${P1} ${op > 0 ? '+' : '−'} ${P2}`, a: polyX([A, B]), d: [polyX([A, k * q - op * m * s]), polyX([k * p - op * m * r, B]), polyX([A, k * q + op * s]), polyX([-A, -B]), polyX([A, B + 1]), polyX([A + op, B])], order: false, e: `괄호를 풀면 ${poly([[k * p, x], [k * q, ''], [op * m * r, x], [op * m * s, '']])}<br>= ${polyX([A, B])}` };
      }
      const A1 = R.pick([2, 3, 4]), B1 = R.pick([3, 4, 6].filter(t => t !== A1 && t % A1 !== 0 && A1 % t !== 0)) || 3; if (!B1 || A1 === B1) return null;
      const p = R.int(1, 4), q = R.nz(-5, 5), r = R.int(1, 4), s = R.nz(-5, 5); const D = CM.lcm(A1, B1);
      const P0 = D / A1 * p - D / B1 * r, Q0 = D / A1 * q - D / B1 * s;
      let P = P0, Q = Q0; let DD = D; const g = gcd(gcd(P, Q), DD); P /= g; Q /= g; DD /= g; if (P === 0) return null;
      const show = (P, Q, D) => (D === 1 ? polyX([P, Q]) : fr(polyX([P, Q]), D));
      const Q2 = D / A1 * q + D / B1 * s;
      return { q: `다음을 계산하면?<br>${fr(polyX([p, q]), A1)} − ${fr(polyX([r, s]), B1)}`, a: show(P, Q, DD), d: [show(D / A1 * p - D / B1 * r, Q2, D), show(p - r, q - s, A1 + B1), show(p - r, q - s, D), show(-P, -Q, DD), show(P, Q + 1, DD), show(P + 1, Q, DD)], order: false, t: '분모가 다르면 최소공배수로 통분한 뒤 분자끼리 계산 (빼는 식의 분자는 괄호로 묶기)', e: `통분: ${fr(`${D / A1}(${polyX([p, q])}) − ${D / B1}(${polyX([r, s])})`, D)}<br>= ${g === 1 ? show(P, Q, DD) : `${fr(polyX([P0, Q0]), D)} = ${show(P, Q, DD)}`}` };
    } },
    // 동류항
    { min: 1, max: 3, t: '동류항: 문자와 차수가 각각 같은 항 (계수는 달라도 된다)', f: (R, L) => {
      const parts = [x, sup(x, 2), y, x + y, sup(x, 2) + y, x + sup(y, 2), sup(y, 2)];
      const i = R.int(0, parts.length - 1); const c1 = R.nz(-6, 6); let c2; do { c2 = R.nz(-7, 7); } while (c2 === c1);
      const ans = L === 3 && R.chance(.5) ? `${frac(R.sign(), R.int(2, 5))}${parts[i]}` : co(c2, parts[i]);
      const d = parts.filter((_, j) => j !== i).map(p => co(c1, p)); if (L >= 2) d.push(num(c1));
      const wa = /<\/sup>$/.test(parts[i]) ? '과' : '와';
      return { q: `다음 중 ${co(c1, parts[i])}${wa} 동류항인 것은?`, a: ans, d: R.shuffle(d), order: false, e: `문자 부분이 ${parts[i]}로 같은 항<br>→ ${ans}` };
    } },
    // 문자를 사용한 식
    { min: 2, max: 5, f: (R, L) => {
      const t = L === 2 ? R.int(0, 2) : L === 3 ? R.int(1, 3) : R.int(3, 5);
      if (t === 0) { const v = R.int(2, 9); return { q: `시속 ${v} km로 ${x}시간 동안 걸은 거리는?`, a: `${v}${x} km`, d: [`${fr(x, v)} km`, `${fr(v, x)} km`, `(${v} + ${x}) km`, `${v}${sup(x, 2)} km`, `(${x} − ${v}) km`], order: false, t: '(거리) = (속력) × (시간)', e: `(거리) = ${v} × ${x}<br>→ ${v}${x} km` }; }
      if (t === 1) { const v = R.int(3, 9); return { q: `가로의 길이가 ${x} cm, 세로의 길이가 ${v} cm인 직사각형의 둘레의 길이는?`, a: `(${polyX([2, 2 * v])}) cm`, d: [`(${polyX([1, v])}) cm`, `${v}${x} cm`, `(${polyX([2, v])}) cm`, `(${polyX([1, 2 * v])}) cm`, `${2 * v}${x} cm`], order: false, t: '(직사각형의 둘레) = 2 × {(가로) + (세로)}', e: `2 × (${x} + ${v})<br>= (${polyX([2, 2 * v])}) cm` }; }
      if (t === 2) { const p = R.pick([300, 500, 700, 800, 1200]), B = R.pick([5000, 10000]); return { q: `한 자루에 ${comma(p)}원인 연필 ${x}자루를 사고 ${comma(B)}원을 냈을 때의 거스름돈은?`, a: `(${comma(B)} − ${p}${x})원`, d: [`(${p}${x} − ${comma(B)})원`, `(${comma(B)} − ${p} + ${x})원`, `(${comma(B)}${x} − ${p})원`, `${comma(B - p)}${x}원`, `(${comma(B)} + ${p}${x})원`], order: false, t: '(거스름돈) = (낸 돈) − (물건값)', e: `연필값: ${p} × ${x} = ${p}${x}(원)<br>→ (${comma(B)} − ${p}${x})원` }; }
      if (t === 3) return { q: `십의 자리의 숫자가 ${a}, 일의 자리의 숫자가 ${b}인 두 자리의 자연수는?`, a: `10${a} + ${b}`, d: [`${a}${b}`, `${a} + ${b}`, `10${b} + ${a}`, `10(${a} + ${b})`, `${a} + 10${b}`], order: false, t: '두 자리 자연수 = 10 × (십의 자리 숫자) + (일의 자리 숫자)', e: `10 × ${a} + ${b}<br>→ 10${a} + ${b}` };
      if (t === 4) { const W = R.pick([100, 200, 300, 400, 500]); const k = W / 100; return { q: `${x}%의 소금물 ${W} g에 들어 있는 소금의 양은?`, a: `${co(k, x)} g`, d: [`${W}${x} g`, `${fr(x, k === 1 ? 2 : k)} g`, `${10 * k}${x} g`, `(${W} + ${x}) g`, `${fr(W, x)} g`], order: false, t: '(소금의 양) = (농도)/100 × (소금물의 양)', e: `${fr(x, 100)} × ${W}<br>= ${co(k, x)} g` }; }
      const pc = R.pick([10, 20, 30, 40]); const keep = (100 - pc) / 100;
      return { q: `정가가 ${x}원인 물건을 ${pc}% 할인한 가격은?`, a: `${num(keep)}${x}원`, d: [`${num(pc / 100)}${x}원`, `(${x} − ${pc})원`, `(${x} − ${num(pc / 100)})원`, `${num(1 + pc / 100)}${x}원`, `${pc}${x}원`], order: false, t: '<i>a</i>% 할인한 가격 = (정가) × (1 − <i>a</i>/100)', e: `${x} × (1 − ${num(pc / 100)})<br>= ${num(keep)}${x}원` };
    } },
    // 잘못 계산한 식
    { min: 4, max: 5, t: '잘못 계산한 결과를 거꾸로 계산해 어떤 다항식을 먼저 구한 뒤 바르게 계산', f: (R, L) => {
      const A = [R.nz(-6, 6), R.nz(-9, 9)], B = [R.nz(-5, 5), R.nz(-9, 9)]; const op = R.sign(); // 바른 계산 A op B
      const W = [A[0] - op * B[0], A[1] - op * B[1]], C = [A[0] + op * B[0], A[1] + op * B[1]];
      if (W[0] === 0 || C[0] === 0) return null;
      const k = L === 5 ? R.int(2, 3) : 1; // L5: k배
      const Bs = (k === 1 ? '' : k) + `(${polyX(B)})`; const kB = B.map(v => v * k);
      const W2 = [A[0] - op * kB[0], A[1] - op * kB[1]], C2 = [A[0] + op * kB[0], A[1] + op * kB[1]]; if (W2[0] === 0 || C2[0] === 0) return null;
      const o = op > 0 ? '+' : '−';
      return { q: `어떤 다항식에 ${Bs}${jo(B[1], '을를')} ${op > 0 ? '더해야' : '빼야'} 할 것을 잘못하여 ${op > 0 ? '뺐더니' : '더했더니'} ${polyX(W2)}${W2[1] === 0 ? '가' : jo(W2[1], '이가')} 되었다. 바르게 계산한 식은?`, a: polyX(C2), d: [polyX(A), polyX([W2[0] - op * kB[0], W2[1] - op * kB[1]]), polyX([C2[0], -C2[1]]), polyX([C2[0] + 1, C2[1]]), polyX([A[0] + op * B[0], A[1] + op * B[1]])], order: false, e: `어떤 다항식 = ${polyX(W2)} ${o} ${Bs} = ${polyX(A)}<br>바른 계산: ${polyX(A)} ${o} ${Bs} = ${polyX(C2)}` };
    } },
    // 식 대입
    { min: 4, max: 5, t: '식을 먼저 간단히 정리한 뒤 <i>A</i>, <i>B</i>를 대입', f: (R, L) => {
      const A = [R.nz(-4, 5), R.nz(-7, 7)], B = [R.nz(-4, 4), R.nz(-7, 7)]; const k = R.int(2, 4), m = R.int(1, k - 1), n = L === 5 ? R.int(2, 3) : 1;
      // kA − m(A − nB) = (k−m)A + mnB
      const c = [(k - m) * A[0] + m * n * B[0], (k - m) * A[1] + m * n * B[1]]; if (c[0] === 0) return null;
      const wrong = [(k - m) * A[0] - m * n * B[0], (k - m) * A[1] - m * n * B[1]];
      const IA = '<i>A</i>', IB = '<i>B</i>';
      return { q: `${IA} = ${polyX(A)}, ${IB} = ${polyX(B)}일 때, ${k}${IA} − ${m === 1 ? '' : m}(${IA} − ${n === 1 ? '' : n}${IB})를 ${x}에 대한 식으로 나타내면?`, a: polyX(c), d: [polyX(wrong), polyX([(k + m) * A[0] + m * n * B[0], (k + m) * A[1] + m * n * B[1]]), polyX([c[0], -c[1]]), polyX([c[0], c[1] + 1]), polyX([(k - m) * A[0] + n * B[0], (k - m) * A[1] + n * B[1]])], order: false, e: `${k}${IA} − ${m === 1 ? '' : m}(${IA} − ${n === 1 ? '' : n}${IB}) = ${cf(k - m, IA)} + ${cf(m * n, IB)}<br>= ${k - m === 1 ? '' : k - m}(${polyX(A)}) + ${m * n === 1 ? '' : m * n}(${polyX(B)})<br>= ${polyX(c)}` };
    } },
  ];

  /* ===== 4. 일차방정식 ===== */
  const xe = v => `${x} = ${num(v)}`;
  const solD = (s, extra = []) => [xe(-s), xe(s + 1), xe(s - 1), xe(s + 2), ...extra.map(xe)];
  const U4 = [
    // 해 확인
    { min: 1, max: 3, t: '방정식의 해: 대입했을 때 (좌변) = (우변)이 되는 값', f: (R, L) => {
      const k = L === 1 ? R.int(1, 5) : R.nz(-4, 5);
      const mk = (good) => {
        if (L <= 2) { const p = R.int(1, 5) * (L === 1 ? 1 : R.sign()), q = R.nz(-8, 8); const r = p * k + q + (good ? 0 : R.nz(-3, 3)); return { s: `${polyX([p, q])} = ${num(r)}`, l: p * k + q, r }; }
        const p = R.nz(-4, 5), r = R.nz(-4, 4), q = R.nz(-8, 8); if (p === r) return mk(good); const s = (p - r) * k + q + (good ? 0 : R.nz(-3, 3)); return { s: `${polyX([p, q])} = ${polyX([r, s])}`, l: p * k + q, r: r * k + s };
      };
      const d = []; for (let i = 0; i < 6; i++) d.push(mk(false).s);
      const g = mk(true);
      return { q: `다음 방정식 중 해가 ${xe(k)}인 것은?`, a: g.s, d, order: false, e: `${xe(k)}${jo(k, '을를')} 대입해 (좌변) = (우변)인지 확인<br>${g.s}: (좌변) = ${num(g.l)}, (우변) = ${num(g.r)}` };
    } },
    // 등식의 성질
    { min: 1, max: 3, t: '등식의 양변에 같은 수를 더하거나 빼거나 곱하거나, 0이 아닌 같은 수로 나누어도 등식은 성립', f: (R) => {
      const c = '<i>c</i>';
      const T = [`${a} = ${b}이면 ${a} + 3 = ${b} + 3이다.`, `${a} = ${b}이면 ${a} − 5 = ${b} − 5이다.`, `${a} = ${b}이면 2${a} = 2${b}이다.`, `${a} = ${b}이면 ${fr(a, 4)} = ${fr(b, 4)}이다.`, `${a} = ${b}이면 −${a} = −${b}이다.`, `${fr(a, 3)} = ${fr(b, 3)}이면 ${a} = ${b}이다.`, `2${a} = 3${b}이면 ${fr(a, 3)} = ${fr(b, 2)}이다.`];
      const F = [[`${a} = ${b}이면 ${a} + 2 = ${b} − 2이다.`, '양변에 같은 수를 더해야 한다.'], [`${a} = ${b}이면 ${a} − 1 = 1 − ${b}이다.`, '양변에서 같은 수를 빼야 한다.'], [`${a}${c} = ${b}${c}이면 ${a} = ${b}이다.`, `${c} = 0이면 ${a} ≠ ${b}일 수도 있다.`], [`${a} = ${b}이면 3${a} = ${fr(b, 3)}이다.`, '양변에 같은 수를 곱해야 한다.'], [`${a} + 3 = ${b} − 3이면 ${a} = ${b}이다.`, `양변에서 3을 빼면 ${a} = ${b} − 6이다.`], [`2${a} = 3${b}이면 ${fr(a, 2)} = ${fr(b, 3)}이다.`, `양변을 6으로 나누면 ${fr(a, 3)} = ${fr(b, 2)}이다.`]];
      return tf(R, T, F);
    } },
    // 일차방정식 풀기
    { t: '이항: 문자항은 좌변, 수는 우변으로 옮기며 부호를 바꿈 → <i>ax</i> = <i>b</i> → <i>x</i> = <i>b</i> ÷ <i>a</i>', f: (R, L) => {
      const s = L === 1 ? R.int(1, 9) : R.nz(-6, 7);
      if (L === 1) { const q = R.int(1, 9); const op = R.sign(); const r = s + op * q; if (r <= 0) return null; return { q: `일차방정식 ${x} ${op > 0 ? '+' : '−'} ${q} = ${r}의 해는?`, a: xe(s), d: solD(s, [r + op * q, r]), order: false, e: `${x} = ${r} ${op > 0 ? '−' : '+'} ${q}<br>${xe(s)}` }; }
      if (L === 2) { const p = R.nz(-5, 6), q = R.nz(-9, 9); if (Math.abs(p) === 1) return null; const r = p * s + q; return { q: `일차방정식 ${polyX([p, q])} = ${num(r)}의 해는?`, a: xe(s), d: solD(s, [(r + q) / p].filter(Number.isInteger)), order: false, e: `${co(p, x)} = ${num(r)} ${q > 0 ? '−' : '+'} ${Math.abs(q)} = ${num(r - q)}<br>${xe(s)}` }; }
      if (L === 3) { const p = R.nz(-5, 6), r = R.nz(-5, 5), q = R.nz(-9, 9); if (p === r) return null; const t = (p - r) * s + q; return { q: `일차방정식 ${polyX([p, q])} = ${polyX([r, t])}의 해는?`, a: xe(s), d: solD(s, [(t - q) / (p + r)].filter(Number.isInteger)), order: false, e: `이항하면 ${co(p - r, x)} = ${num(t - q)}<br>${xe(s)}` }; }
      if (L === 4) {
        const k = R.int(2, 4), m = R.int(2, 4), u = R.nz(-5, 5), v = R.nz(-5, 5); // k(x + u) = m(x + v) + c
        if (k === m) return null; const c = k * (s + u) - m * (s + v);
        return { q: `일차방정식 ${k}(${polyX([1, u])}) = ${m}(${polyX([1, v])}) ${c < 0 ? '−' : '+'} ${Math.abs(c)}의 해는?`, a: xe(s), d: solD(s), order: false, e: `괄호를 풀면 ${polyX([k, k * u])} = ${polyX([m, m * v + c])}<br>${co(k - m, x)} = ${num(m * v + c - k * u)}<br>${xe(s)}` };
      }
      if (R.chance(.5)) { const p = R.int(2, 9), r = R.int(1, 9), q = R.nz(-9, 9); if (p === r) return null; const t = (p - r) * s + q; return { q: `일차방정식 ${polyX([p / 10, q / 10])} = ${polyX([r / 10, t / 10])}의 해는?`, a: xe(s), d: solD(s), order: false, t: '계수가 소수이면 양변에 10, 100, …을 곱해 정수로 고친 뒤 풀기', e: `양변에 10을 곱하면 ${polyX([p, q])} = ${polyX([r, t])}<br>${co(p - r, x)} = ${num(t - q)}<br>${xe(s)}` }; }
      const p = R.pick([2, 3, 4]), q = R.pick([3, 5, 6].filter(t => t !== p)); const u = R.int(-2, 2), w = R.int(-2, 2);
      const A = s - p * u, B = q * w - s; const c = u - w; // (x−A)/p − (x+B)/q = c
      const D = lcm(p, q), c1 = D / p, c2 = D / q;
      return { q: `일차방정식 ${fr(polyX([1, -A]), p)} − ${fr(polyX([1, B]), q)} = ${num(c)}의 해는?`, a: xe(s), d: solD(s), order: false, t: '계수가 분수이면 양변에 분모의 최소공배수를 곱해 정수로 고친 뒤 풀기', e: `양변에 ${D}${jo(D, '을를')} 곱하면 ${c1}(${polyX([1, -A])}) − ${c2}(${polyX([1, B])}) = ${num(D * c)}<br>${co(c1 - c2, x)} = ${num(D * c + c1 * A + c2 * B)}<br>${xe(s)}` };
    } },
    // 해가 주어질 때 상수
    { min: 2, max: 5, t: '해가 주어지면 그 값을 방정식의 <i>x</i>에 대입해 상수를 구함', f: (R, L) => {
      const k = R.nz(-4, 5);
      if (L === 2) { const A = R.nz(-5, 6), q = R.nz(-9, 9); const r = A * k + q; return { q: `일차방정식 ${a}${x} ${q < 0 ? '−' : '+'} ${Math.abs(q)} = ${num(r)}의 해가 ${xe(k)}일 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(A + 1), num(r), num((r + q) / k === A ? A + 2 : (r + q) / k)].filter(t => !/\./.test(t)), e: `${xe(k)} 대입: ${co(k, a)} ${q < 0 ? '−' : '+'} ${Math.abs(q)} = ${num(r)}<br>${co(k, a)} = ${num(r - q)}, ${a} = ${num(A)}` }; }
      if (L <= 4) { const A = R.nz(-5, 6), p = R.nz(-4, 4), q = R.int(1, 9); if (A === p) return null; const r = A * k - q - p * k; return { q: `일차방정식 ${a}${x} − ${q} = ${polyX([p, r])}의 해가 ${xe(k)}일 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(A + 1), num(A - 1), num(p)], e: `${xe(k)} 대입: ${co(k, a)} − ${q} = ${num(p * k + r)}<br>${co(k, a)} = ${num(p * k + r + q)}, ${a} = ${num(A)}` }; }
      const p = R.nz(-4, 5), q = R.nz(-8, 8); if (p === 1) return null; const r = p * k + q; // eq1: px + q = r
      const A = R.nz(-5, 6), m2 = R.nz(-6, 6); const rhs = A * k + m2;
      return { q: `두 일차방정식 ${polyX([p, q])} = ${num(r)}, ${a}${x} ${m2 < 0 ? '−' : '+'} ${Math.abs(m2)} = ${num(rhs)}의 해가 같을 때, 상수 ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(k), num(A + 1), num(A + k)], e: `${polyX([p, q])} = ${num(r)} → ${co(p, x)} = ${num(r - q)}, ${xe(k)}<br>${co(k, a)} ${m2 < 0 ? '−' : '+'} ${Math.abs(m2)} = ${num(rhs)} → ${a} = ${num(A)}` };
    } },
    // 일차방정식 판정
    { min: 1, max: 2, t: '일차방정식: 모든 항을 좌변으로 이항해 정리했을 때 (일차식) = 0 꼴', f: (R, L) => {
      const p = R.int(2, 6), q = R.int(1, 9), r = R.int(1, 9);
      const T = [[`${polyX([p, q])} = ${r}`, `${polyX([p, q - r])} = 0`], [`${polyX([1, 0, p])} + ${x} = ${polyX([1, 0, -q])}`, `${polyX([1, p + q])} = 0`]];
      const F = [polyX([p, q]), `${polyX([1, 0, -q])} = 0`, `${polyX([p, q])} = ${polyX([p, -r])}`, `${p}(${polyX([1, 1])}) = ${polyX([p, p])}`, `${polyX([1, p, 0])} = ${r}`, `${p} + ${q} = ${p + q}`];
      const ans = L === 1 ? T[0] : R.pick(T);
      return { q: '다음 중 일차방정식인 것은?', a: ans[0], d: R.sample(F, 5), order: false, e: `${ans[0]} → ${ans[1]}<br>일차방정식: ${ans[0]}` };
    } },
    // 어떤 수 활용
    { min: 2, max: 4, t: '구하려는 수를 <i>x</i>로 놓고, 문장을 그대로 식으로 옮기기', f: (R, L) => {
      const v = R.int(2, 12), p = R.int(2, 4), r = p + R.int(1, 3), q = R.int(1, 15); const s = (r - p) * v - q; if (s <= 0) return null;
      return { q: `어떤 수의 ${p}배에 ${q}${jo(q, '을를')} 더한 수는 그 수의 ${r}배에서 ${s}${jo(s, '을를')} 뺀 수와 같다. 어떤 수는?`, a: String(v), n: v, d: [v + 1, v - 1, v + 2, (q + s) * 2, q + s].filter(t => t !== v).map(String), e: `어떤 수 ${x}: ${p}${x} + ${q} = ${r}${x} − ${s}<br>${co(r - p, x)} = ${q + s}, ${x} = ${v}` };
    } },
    // 연속하는 수 / 나이
    { min: 2, max: 5, f: (R, L) => {
      const t = L === 2 ? 0 : L === 3 ? 1 : L === 4 ? 2 : R.int(2, 3);
      if (t === 0) { const n = R.int(10, 60); return { q: `연속하는 두 자연수의 합이 ${2 * n + 1}일 때, 두 수 중 작은 수는?`, a: String(n), n, d: [n + 1, n - 1, n + 2, 2 * n].map(String), t: '연속하는 두 자연수 → <i>x</i>, <i>x</i> + 1', e: `${x} + (${x} + 1) = ${2 * n + 1}<br>2${x} = ${2 * n}, ${x} = ${n}` }; }
      if (t === 1) { const n = R.int(10, 40); return { q: `연속하는 세 자연수의 합이 ${3 * n}일 때, 세 수 중 가장 큰 수는?`, a: String(n + 1), n: n + 1, d: [n, n - 1, n + 2, n + 3].map(String), t: '연속하는 세 자연수 → <i>x</i> − 1, <i>x</i>, <i>x</i> + 1', e: `(${x} − 1) + ${x} + (${x} + 1) = ${3 * n}<br>3${x} = ${3 * n}, ${x} = ${n} → 가장 큰 수 ${n + 1}` }; }
      if (t === 2) { const n = 2 * R.int(5, 20); return { q: `연속하는 세 짝수의 합이 ${3 * n + 6}일 때, 세 수 중 가장 작은 수는?`, a: String(n), n, d: [n + 2, n + 4, n - 2, n + 1].map(String), t: '연속하는 세 짝수 → <i>x</i>, <i>x</i> + 2, <i>x</i> + 4', e: `${x} + (${x} + 2) + (${x} + 4) = ${3 * n + 6}<br>3${x} = ${3 * n}, ${x} = ${n}` }; }
      const k = R.pick([2, 3]), S = R.int(8, 13), xx = R.int(2, 8); const M = k * (S + xx) - xx; if (M - S < 20 || M > 50) return null;
      return { q: `현재 어머니의 나이는 ${M}세, 아들의 나이는 ${S}세이다. 어머니의 나이가 아들의 나이의 ${k}배가 되는 것은 몇 년 후인가?`, a: xx + '년 후', n: xx, fmt: v => v + '년 후', d: [xx + 1, xx - 1, xx + 2, xx + 3].filter(v => v > 0).map(v => v + '년 후'), t: '<i>x</i>년 후에는 두 사람 모두 <i>x</i>살씩 많아진다', e: `${x}년 후: ${M} + ${x} = ${k}(${S} + ${x})<br>${co(k - 1, x)} = ${M - k * S}, ${x} = ${xx} → ${xx}년 후` };
    } },
    // 거리·속력·시간
    { min: 4, max: 5, f: (R, L) => {
      const [p, q] = R.pick([[2, 3], [3, 4], [2, 4], [3, 6], [4, 6], [4, 5]]); const D = CM.lcm(p, q) * R.int(1, 3); const T = D / p + D / q;
      if (L === 4) return { q: `집에서 도서관까지 갈 때는 시속 ${p} km로 걷고, 올 때는 같은 길을 시속 ${q} km로 걸었더니 모두 ${T}시간이 걸렸다. 집에서 도서관까지의 거리는?`, a: D + ' km', n: D, fmt: v => v + ' km', d: [D + 1, D * 2, T * p, D - 1, (p + q) * T / 2].filter(v => v !== D && Number.isInteger(v) && v > 0).map(v => v + ' km'), t: '(시간) = (거리) ÷ (속력)', e: `거리 ${x} km: ${fr(x, p)} + ${fr(x, q)} = ${T}<br>${x} = ${D} → ${D} km` };
      const tq = R.pick([10, 15, 20, 30]); // 동생이 먼저 출발한 뒤 형이 따라감
      const v1 = R.pick([60, 50, 80]), v2 = R.pick([100, 120, 150, 200].filter(v => v > v1)); const lead = v1 * tq; const tm = lead / (v2 - v1);
      if (!Number.isInteger(tm)) return null;
      return { q: `동생이 집을 출발한 지 ${tq}분 후에 형이 같은 길로 따라 나섰다. 동생은 분속 ${v1} m, 형은 분속 ${v2} m로 걸을 때, 형은 출발한 지 몇 분 후에 동생을 만나는가?`, a: tm + '분 후', n: tm, fmt: v => v + '분 후', d: [tm + tq, tm + 1, tm * 2, tm - 1, tq].filter(v => v !== tm && v > 0).map(v => v + '분 후'), t: '따라잡을 때: 두 사람이 이동한 거리가 같다', e: `형이 ${x}분 후 만남: ${v2}${x} = ${v1}(${x} + ${tq})<br>${v2 - v1}${x} = ${lead}, ${x} = ${tm} → ${tm}분 후` };
    } },
    // 과부족
    { min: 3, max: 5, t: '나누어 주는 방법이 달라도 전체 개수는 같다 → 두 식을 등호로 연결', f: (R, L) => {
      const n = R.int(5, 15), p = R.int(2, 5), q = p + R.int(1, 2); const tot = R.int(p * n + 1, q * n - 1); const r1 = tot - p * n, r2 = q * n - tot;
      const e0 = `학생 ${x}명: ${p}${x} + ${r1} = ${q}${x} − ${r2}<br>${q - p === 1 ? '' : `${co(q - p, x)} = ${r1 + r2}, `}${x} = ${n}`;
      if (L === 5) return { q: `학생들에게 사탕을 나누어 주는데, 한 명에게 ${p}개씩 주면 ${r1}개가 남고, ${q}개씩 주면 ${r2}개가 모자란다. 사탕은 모두 몇 개인가?`, a: tot + '개', n: tot, fmt: v => v + '개', d: [tot + p, tot - r1, q * n, n + r1, tot + 1].filter(v => v !== tot).map(v => v + '개'), e: `${e0}<br>사탕: ${p} × ${n} + ${r1} = ${tot}개` };
      return { q: `학생들에게 사탕을 나누어 주는데, 한 명에게 ${p}개씩 주면 ${r1}개가 남고, ${q}개씩 주면 ${r2}개가 모자란다. 학생은 모두 몇 명인가?`, a: n + '명', n, fmt: v => v + '명', d: [n + 1, n - 1, n + 2, r1 + r2, Math.abs(r1 - r2) || n + 3].filter(v => v !== n).map(v => v + '명'), e: `${e0} → ${n}명` };
    } },
    // 비례식
    { min: 1, max: 3, t: '<i>a</i> : <i>b</i> = <i>c</i> : <i>d</i> → <i>ad</i> = <i>bc</i> (외항의 곱 = 내항의 곱)', f: (R, L) => {
      if (L === 1) { const v = R.int(2, 9), A = R.int(2, 9), m = R.int(2, 4); if (v === A) return null; return { q: `비례식 ${x} : ${A} = ${v * m} : ${A * m}에서 ${x}의 값은?`, a: String(v), n: v, d: [v * m, A * m, v + 1, m, A].filter(t => t !== v).map(String), e: `${x} × ${A * m} = ${A} × ${v * m}<br>${A * m}${x} = ${A * v * m}, ${x} = ${v}` }; }
      if (L === 2) { const v = R.int(1, 9), p = R.nz(-5, 5), A = R.int(2, 5), m = R.int(2, 4); if (v + p <= 0) return null; return { q: `비례식 (${polyX([1, p])}) : ${A} = ${(v + p) * m} : ${A * m}에서 ${x}의 값은?`, a: String(v), n: v, d: [v + p, v + 2 * p, v - 1, v + 1, -v].filter(t => t !== v).map(String), e: `${A * m}(${polyX([1, p])}) = ${A} × ${(v + p) * m}<br>${polyX([1, p])} = ${v + p}, ${x} = ${v}` }; }
      let v = R.nz(-5, 8), Q = R.int(2, 5), S = R.int(2, 6), u = R.nz(-3, 3); if (Q === S) return null;
      const r = S * u - v, p = Q * u - v; if (r === 0 || p === 0) return null;
      return { q: `비례식 (${polyX([1, p])}) : ${Q} = (${polyX([1, r])}) : ${S}에서 ${x}의 값은?`, a: num(v), n: v, d: [num(-v), num(v + 1), num(v - 2), num(u)], e: `${S}(${polyX([1, p])}) = ${Q}(${polyX([1, r])})<br>${co(S - Q, x)} = ${num((S - Q) * v)}, ${x} = ${num(v)}` };
    } },
  ];

  /* ===== 5. 좌표평면과 그래프 ===== */
  const quadOf = (p, q) => (p > 0 && q > 0 ? 1 : p < 0 && q > 0 ? 2 : p < 0 && q < 0 ? 3 : p > 0 && q < 0 ? 4 : 0);
  const qName = k => (k ? `제${k}사분면` : '어느 사분면에도 속하지 않는다');
  const qChoices = k => [1, 2, 3, 4, 0].filter(t => t !== k).map(qName);
  const QT = '부호: 제1사분면 (+, +), 제2사분면 (−, +), 제3사분면 (−, −), 제4사분면 (+, −) / 좌표축 위의 점은 어느 사분면에도 속하지 않음';
  const U5 = [
    // 점의 좌표 읽기
    { min: 1, max: 3, t: '점의 좌표는 (<i>x</i>좌표, <i>y</i>좌표) 순서로 쓴다', f: (R, L) => {
      const p = L === 1 ? R.int(1, 4) : R.nz(-4, 4), q = L === 1 ? R.int(1, 4) : R.nz(-4, 4); if (p === q) return null;
      const g = plane({ xmin: -5, xmax: 5, ymin: -5, ymax: 5, unit: 17, pts: [[p, q, 'A']], ticks: 1 });
      return { q: `좌표평면 위의 점 A의 좌표는?<br>${g}`, a: pt(p, q), d: [pt(q, p), pt(-p, q), pt(p, -q), pt(-q, -p), pt(-p, -q)], order: false, e: `A에서 ${x}축 눈금 ${num(p)}, ${y}축 눈금 ${num(q)}<br>A${pt(p, q)}` };
    } },
    // 사분면
    { t: QT, f: (R, L) => {
      if (L <= 2) {
        let p = R.nz(-9, 9), q = R.nz(-9, 9); if (L === 2 && R.chance(.3)) { if (R.chance(.5)) p = 0; else q = 0; }
        const ans = qName(quadOf(p, q));
        return { q: `점 ${pt(p, q)}${jo(q, '은는')} 어느 사분면 위의 점인가?`, a: ans, d: qChoices(quadOf(p, q)), order: false, e: quadOf(p, q) ? `(${sg(p)}, ${sg(q)})<br>→ ${ans}` : `${p === 0 ? y : x}축 위의 점<br>→ ${ans}` };
      }
      const k = R.int(1, 4); const sa = k === 1 || k === 4 ? 1 : -1, sb = k <= 2 ? 1 : -1;
      const forms = [[`(${b}, ${a})`, sb, sa], [`(−${a}, ${b})`, -sa, sb], [`(${a}, −${b})`, sa, -sb], [`(−${a}, −${b})`, -sa, -sb], [`(${a}${b}, ${a})`, sa * sb, sa], [`(${b} − ${a}, ${a}${b})`, null, sa * sb]];
      let f; do { f = R.pick(L === 3 ? forms.slice(0, 4) : forms.slice(2)); } while (f[1] === null && sa === sb);
      const s1 = f[1] === null ? sb : f[1]; const ans = quadOf(s1, f[2]);
      return { q: `점 (${a}, ${b})가 ${qName(k)} 위의 점일 때, 점 ${f[0]}는 어느 사분면 위의 점인가?`, a: qName(ans), d: qChoices(ans), order: false, e: `${a} ${sa > 0 ? '&gt;' : '&lt;'} 0, ${b} ${sb > 0 ? '&gt;' : '&lt;'} 0<br>${f[0]}의 부호: (${sg(s1)}, ${sg(f[2])}) → ${qName(ans)}` };
    } },
    // 대칭인 점
    { min: 2, max: 5, t: '<i>x</i>축 대칭: <i>y</i>좌표 부호만 반대 / <i>y</i>축 대칭: <i>x</i>좌표 부호만 반대 / 원점 대칭: 둘 다 반대', f: (R, L) => {
      const p = R.nz(-6, 6), q = R.nz(-6, 6); if (Math.abs(p) === Math.abs(q)) return null;
      if (L >= 4) { const S = 2 * Math.abs(p * q); return { q: `점 P${pt(p, q)}${jo(q, '과와')} ${x}축에 대하여 대칭인 점을 Q, 원점에 대하여 대칭인 점을 R라 할 때, 삼각형 PQR의 넓이는?`, a: String(S), n: S, d: [S / 2, S * 2, Math.abs(p * q) + 1, 2 * (Math.abs(p) + Math.abs(q)), S + 2].map(String), e: `Q${pt(p, -q)}, R${pt(-p, -q)} → PQ = ${2 * Math.abs(q)}, QR = ${2 * Math.abs(p)}<br>${fr(1, 2)} × ${2 * Math.abs(q)} × ${2 * Math.abs(p)} = ${S}` }; }
      const t = R.int(0, 2); const nm = [`${x}축`, `${y}축`, '원점'][t]; const ans = [pt(p, -q), pt(-p, q), pt(-p, -q)][t];
      const how = [`${y}좌표의 부호만 반대`, `${x}좌표의 부호만 반대`, '두 좌표의 부호가 모두 반대'][t];
      return { q: `점 ${pt(p, q)}${jo(q, '과와')} ${nm}에 대하여 대칭인 점의 좌표는?`, a: ans, d: [pt(p, -q), pt(-p, q), pt(-p, -q), pt(q, p), pt(-q, -p)].filter(s => s !== ans), order: false, e: `${nm} 대칭 → ${how}<br>${ans}` };
    } },
    // 삼각형의 넓이
    { min: 2, max: 5, t: '좌표평면 위 삼각형의 넓이: 축에 평행한 변을 밑변으로 하거나, 둘러싼 직사각형에서 바깥 삼각형을 빼기', f: (R, L) => {
      let P;
      if (L === 2) { const p = R.nz(-5, 5), q = R.nz(-5, 5); P = [[0, 0, 'O'], [p, 0, 'A'], [0, q, 'B']]; }
      else if (L === 3) { const yb = R.int(-4, 0), x1 = R.int(-5, -1), x2 = R.int(1, 5), x3 = R.int(-4, 4), y3 = R.int(yb + 2, 5); P = [[x1, yb, 'A'], [x2, yb, 'B'], [x3, y3, 'C']]; }
      else { let ok = false; while (!ok) { P = [[R.int(-5, -1), R.int(-5, 5), 'A'], [R.int(-3, 3), R.int(-5, 5), 'B'], [R.int(1, 5), R.int(-5, 5), 'C']]; const ar = Math.abs((P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1])); ok = ar > 4 && P.every((p, i) => P.every((t, j) => i === j || p[1] !== t[1])); } }
      const S2 = Math.abs((P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1])); const S = S2 / 2;
      let e;
      if (L === 2) e = `밑변 ${Math.abs(P[1][0])}, 높이 ${Math.abs(P[2][1])}<br>${fr(1, 2)} × ${Math.abs(P[1][0])} × ${Math.abs(P[2][1])} = ${num(S)}`;
      else if (L === 3) e = `밑변 AB = ${P[1][0] - P[0][0]}, 높이 = ${P[2][1] - P[0][1]}<br>${fr(1, 2)} × ${P[1][0] - P[0][0]} × ${P[2][1] - P[0][1]} = ${num(S)}`;
      else {
        const xs = P.map(p => p[0]), ys = P.map(p => p[1]); const W = Math.max(...xs) - Math.min(...xs), H = Math.max(...ys) - Math.min(...ys);
        const tri = [[0, 1], [1, 2], [2, 0]].map(([i, j]) => Math.abs(P[i][0] - P[j][0]) * Math.abs(P[i][1] - P[j][1]) / 2).filter(v => v > 0);
        const sum = tri.reduce((s, v) => s + v, 0); if (W * H - sum !== S) return null;
        e = `둘러싼 직사각형: ${W} × ${H} = ${W * H}<br>바깥 삼각형: ${tri.map(num).join(' + ')} = ${num(sum)}<br>${W * H} − ${num(sum)} = ${num(S)}`;
      }
      const names = P.map(p => `${p[2]}${pt(p[0], p[1])}`).join(', ');
      const g = L <= 3 ? '<br>' + plane({ xmin: -6, xmax: 6, ymin: -6, ymax: 6, unit: 15, pts: P, lines: [[P[0][0], P[0][1], P[1][0], P[1][1]], [P[1][0], P[1][1], P[2][0], P[2][1]], [P[2][0], P[2][1], P[0][0], P[0][1]]], ticks: 2 }) : '';
      return { q: `좌표평면 위의 세 점 ${names}${jo(P[2][1], '을를')} 꼭짓점으로 하는 삼각형의 넓이는?` + g, a: num(S), n: S, d: [num(S2), num(S + 1), num(S - 1), num(S + 2), num(S + 0.5), num(S * 2 + 1)], e };
    } },
    // 축 위의 점
    { min: 3, max: 5, t: '<i>x</i>축 위의 점: <i>y</i>좌표가 0 / <i>y</i>축 위의 점: <i>x</i>좌표가 0', f: (R, L) => {
      if (L <= 4) {
        const A = R.nz(-5, 5), p = R.nz(-3, 3), q = R.nz(-6, 6), r = R.nz(-3, 3); const s = -r * A; const onX = R.chance(.5);
        const P1 = polyX([p, q], a), P2 = polyX([r, s], a);
        return { q: `점 (${onX ? P1 : P2}, ${onX ? P2 : P1})${jo(onX ? s : q, '이가')} ${onX ? x : y}축 위의 점일 때, ${a}의 값은?`, a: num(A), n: A, d: [num(-A), num(A + 1), num(-q / p === A ? A + 2 : -q / p).replace(/\..*/, ''), num(A - 1)], e: `${onX ? x : y}축 위 → ${onX ? y : x}좌표 = 0<br>${P2} = 0, ${a} = ${num(A)}` };
      }
      const A = R.nz(-4, 4), B = R.nz(-4, 4), p = R.int(2, 3), q = R.nz(-5, 5), r = R.nz(-5, 5); const ax = p * A + q; const by = B + r; const t = R.chance(.5);
      if (t) return { q: `두 점 (${polyX([p, q], a)}, ${num(by)}), (${num(-ax)}, ${polyX([1, r], b)})가 ${y}축에 대하여 대칭일 때, ${a} + ${b}의 값은?`, a: num(A + B), n: A + B, d: [num(A - B), num(-A - B), num(A * B), num(A + B + 1)], e: `${x}좌표는 부호만 반대: ${polyX([p, q], a)} = ${num(ax)} → ${a} = ${num(A)}<br>${y}좌표는 같음: ${polyX([1, r], b)} = ${num(by)} → ${b} = ${num(B)}<br>${a} + ${b} = ${num(A + B)}` };
      return { q: `두 점 (${num(by)}, ${polyX([p, q], a)}), (${polyX([1, r], b)}, ${num(-ax)})가 ${x}축에 대하여 대칭일 때, ${a} + ${b}의 값은?`, a: num(A + B), n: A + B, d: [num(A - B), num(-A - B), num(A * B), num(A + B + 1)], e: `${x}좌표는 같음: ${polyX([1, r], b)} = ${num(by)} → ${b} = ${num(B)}<br>${y}좌표는 부호만 반대: ${polyX([p, q], a)} = ${num(ax)} → ${a} = ${num(A)}<br>${a} + ${b} = ${num(A + B)}` };
    } },
    // 그래프 해석 (시간-거리)
    { min: 1, max: 4, t: '그래프가 수평인 구간: 시간이 지나도 거리가 그대로 → 멈춰 있음', f: (R, L) => {
      const u = R.pick([5, 10]); const t1 = u * R.int(1, 3), t2 = t1 + u * R.int(1, 2), t3 = t2 + u * R.int(1, 3); const du = R.pick([100, 200]); const d1 = du * R.int(2, 4), d2 = d1 + du * R.int(1, 3);
      const W = 260, H = 170, ox = 40, oy = 145; const sx = (W - 60) / (t3 + u), sy = (H - 40) / (d2 + du);
      const X = t => ox + t * sx, Y = d => oy - d * sy;
      let s = `<line x1="${ox}" y1="${oy}" x2="${W - 10}" y2="${oy}" stroke="#333"/><line x1="${ox}" y1="${oy}" x2="${ox}" y2="10" stroke="#333"/>`;
      for (let t = u; t <= t3; t += u) s += `<line x1="${X(t)}" y1="${oy}" x2="${X(t)}" y2="${Y(d2)}" stroke="#ddd"/><text x="${X(t) - 6}" y="${oy + 14}" font-size="10">${t}</text>`;
      for (let d = du; d <= d2; d += du) s += `<line x1="${ox}" y1="${Y(d)}" x2="${X(t3)}" y2="${Y(d)}" stroke="#ddd"/><text x="${ox - 30}" y="${Y(d) + 4}" font-size="10">${d}</text>`;
      s += `<polyline points="${X(0)},${Y(0)} ${X(t1)},${Y(d1)} ${X(t2)},${Y(d1)} ${X(t3)},${Y(d2)}" fill="none" stroke="#5E7D1B" stroke-width="2.5"/>`;
      s += `<text x="${W - 30}" y="${oy + 14}" font-size="10">(분)</text><text x="${ox + 4}" y="12" font-size="10">(m)</text><text x="${ox - 12}" y="${oy + 12}" font-size="10">O</text>`;
      const g = CM.svg(W, H, s);
      const head = `민수가 집에서 출발하여 공원까지 갈 때, 시간에 따라 집에서 떨어진 거리를 나타낸 그래프이다.<br>${g}`;
      const t = L === 1 ? R.int(0, 1) : L === 2 ? R.int(1, 2) : L === 3 ? R.int(2, 3) : 3;
      if (t === 0) return { q: `${head}출발한 지 ${t1}분 후 집에서 떨어진 거리는?`, a: d1 + ' m', n: d1, fmt: v => v + ' m', d: [d2, d1 - du, d1 + du, t1 * 10, du].filter(v => v !== d1 && v > 0).map(v => v + ' m'), t: '그래프에서 가로축(시간)의 값에 해당하는 세로축(거리)의 값 읽기', e: `가로축 ${t1}분에서 그래프의 높이 읽기<br>→ ${d1} m` };
      if (t === 1) return { q: `${head}민수가 중간에 멈춰 있었던 시간은 몇 분인가?`, a: (t2 - t1) + '분', n: t2 - t1, fmt: v => v + '분', d: [t1, t2, t3 - t2, t3, t2 - t1 + u].filter(v => v !== t2 - t1).map(v => v + '분'), e: `${t1}분 ~ ${t2}분: 거리가 ${d1} m로 그대로<br>${t2} − ${t1} = ${t2 - t1}분` };
      if (t === 2) return { q: `${head}집에서 공원까지 가는 데 걸린 시간은 몇 분인가?`, a: t3 + '분', n: t3, fmt: v => v + '분', d: [t2, t3 - (t2 - t1), t3 + u, t1 + t3 - t2, t3 - u].filter(v => v !== t3 && v > 0).map(v => v + '분'), t: '그래프의 끝점: 도착한 시각과 거리', e: `거리가 ${d2} m(공원)가 되는 때 읽기<br>→ ${t3}분` };
      return { q: `${head}다시 출발한 후 공원에 도착할 때까지 간 거리는?`, a: (d2 - d1) + ' m', n: d2 - d1, fmt: v => v + ' m', d: [d2, d1, d2 + d1, d2 - d1 + du, du].filter(v => v !== d2 - d1).map(v => v + ' m'), e: `${t2}분에 ${d1} m, ${t3}분에 ${d2} m<br>${d2} − ${d1} = ${d2 - d1} m` };
    } },
    // 개념
    { min: 1, max: 3, t: QT, f: (R) => {
      const T = ['원점의 좌표는 (0, 0)이다.', '<i>x</i>축 위의 점은 <i>y</i>좌표가 0이다.', '<i>y</i>축 위의 점은 어느 사분면에도 속하지 않는다.', '제2사분면 위의 점은 <i>x</i>좌표가 음수이다.', '점 (3, −2)는 제4사분면 위의 점이다.', '제3사분면 위의 점은 <i>x</i>좌표와 <i>y</i>좌표가 모두 음수이다.'];
      const F = [['원점은 제1사분면 위의 점이다.', '원점은 어느 사분면에도 속하지 않는다.'], ['<i>x</i>축 위의 점은 <i>x</i>좌표가 0이다.', '<i>x</i>축 위의 점은 <i>y</i>좌표가 0이다.'], ['점 (−2, 5)는 제4사분면 위의 점이다.', '(−, +)이므로 제2사분면 위의 점이다.'], ['점 (2, 3)과 점 (3, 2)는 같은 점이다.', '좌표의 순서가 다르면 다른 점이다.'], ['제4사분면 위의 점은 <i>y</i>좌표가 양수이다.', '제4사분면 위의 점은 <i>y</i>좌표가 음수이다.'], ['점 (0, −3)은 제3사분면 위의 점이다.', '<i>y</i>축 위의 점이므로 어느 사분면에도 속하지 않는다.']];
      return tf(R, T, F);
    } },
    // 부호로 사분면 판단
    { min: 3, max: 5, t: QT, f: (R, L) => {
      const sa = R.sign(), sb = R.sign(); const cond = `${a} ${sa > 0 ? '&gt;' : '&lt;'} 0, ${b} ${sb > 0 ? '&gt;' : '&lt;'} 0`;
      const ex = [[`${a}${b}`, sa * sb], [fr(a, b), sa * sb], [`−${a}`, -sa], [`−${b}`, -sb], [`${a}`, sa], [`${b}`, sb], [`${sup(a, 2)}`, 1], [`−${sup(b, 2)}`, -1]];
      if (sa !== sb) ex.push([`${a} − ${b}`, sa], [`${b} − ${a}`, sb]); else ex.push([`${a} + ${b}`, sa]);
      const [e1, e2] = R.sample(L === 3 ? ex.slice(0, 6) : ex, 2); const ans = quadOf(e1[1], e2[1]);
      const eun = /<\/sup>$/.test(e2[0]) ? '은' : '는';
      return { q: `${cond}일 때, 점 (${e1[0]}, ${e2[0]})${eun} 어느 사분면 위의 점인가?`, a: qName(ans), d: qChoices(ans), order: false, e: `${e1[0]} ${e1[1] > 0 ? '&gt;' : '&lt;'} 0, ${e2[0]} ${e2[1] > 0 ? '&gt;' : '&lt;'} 0<br>(${sg(e1[1])}, ${sg(e2[1])}) → ${qName(ans)}` };
    } },
    // 좌표 표기
    { min: 1, max: 2, t: '점의 좌표는 (<i>x</i>좌표, <i>y</i>좌표) 순서로 쓴다', f: (R, L) => {
      const p = R.nz(-6, 6), q = R.nz(-6, 6); if (Math.abs(p) === Math.abs(q)) return null;
      return { q: `${x}좌표가 ${num(p)}, ${y}좌표가 ${num(q)}인 점의 좌표는?`, a: pt(p, q), d: [pt(q, p), pt(-p, q), pt(p, -q), pt(-p, -q), pt(-q, -p)], order: false, e: `(${x}좌표, ${y}좌표) 순서로 쓰기<br>→ ${pt(p, q)}` };
    } },
    // 직사각형의 꼭짓점
    { min: 3, max: 5, t: '축에 평행한 변의 길이 = 좌표의 차 (큰 값 − 작은 값)', f: (R, L) => {
      const x1 = R.int(-5, 0), x2 = R.int(1, 5), y1 = R.int(-5, 0), y2 = R.int(1, 5);
      if (L === 3) return { q: `세 점 A${pt(x1, y1)}, B${pt(x2, y1)}, C${pt(x2, y2)}에 대하여 사각형 ABCD가 직사각형이 되도록 하는 점 D의 좌표는?`, a: pt(x1, y2), d: [pt(y2, x1), pt(x2, y2 + 1), pt(x1, y1 + 1), pt(-x1, y2), pt(x1, -y2)].filter(s => s !== pt(x1, y2)), order: false, e: `D는 A와 ${x}좌표가 같고, C와 ${y}좌표가 같음<br>D${pt(x1, y2)}` };
      const S = (x2 - x1) * (y2 - y1);
      return { q: `세 점 A${pt(x1, y1)}, B${pt(x2, y1)}, C${pt(x2, y2)}에 대하여 사각형 ABCD가 직사각형이 되도록 점 D를 잡을 때, 직사각형 ABCD의 넓이는?`, a: String(S), n: S, d: [S / 2, 2 * (x2 - x1 + y2 - y1), S + x2 - x1, S - 1, x2 * y2 || S + 2].filter(v => v !== S && v > 0).map(v => num(v)), e: `가로 AB = ${x2} − ${paren(x1)} = ${x2 - x1}, 세로 BC = ${y2} − ${paren(y1)} = ${y2 - y1}<br>${x2 - x1} × ${y2 - y1} = ${S}` };
    } },
  ];

  /* ===== 6. 정비례와 반비례 ===== */
  const yk = (n, d) => { const [p, q] = reduce(n, d); return q === 1 ? `${y} = ${co(p, x)}` : `${y} = ${frac(p, q)}${x}`; };
  const yi = k => `${y} = ${k < 0 ? '−' : ''}${fr(Math.abs(k), x)}`;
  const PT = `정비례: ${y} = ${a}${x}, 반비례: ${y} = ${fr(a, x)} (${a} ≠ 0)`;
  const U6 = [
    // 정비례·반비례 판정
    { min: 1, max: 3, t: PT, f: (R, L) => {
      const k = R.int(2, 9);
      const P = [[`${y} = ${k}${x}`], [`${y} = ${fr(x, k)}`, `${y} = ${frac(1, k)}${x}`], [`${fr(y, x)} = ${k}`, `${y} = ${k}${x}`], [`${y} = −${k}${x}`]];
      const I = [[yi(k)], [`${x}${y} = ${k}`, yi(k)], [yi(-k)]];
      const N = [`${y} = ${polyX([1, k])}`, `${y} = ${polyX([k, -1])}`, `${x} + ${y} = ${k}`, `${y} = ${sup(x, 2)}`, `${y} = ${fr(k, x)} + 1`];
      const isP = R.chance(.5); const ans = isP ? R.pick(L === 1 ? P.slice(0, 1) : P) : R.pick(L === 1 ? I.slice(0, 1) : I);
      const w = isP ? '정비례' : '반비례';
      return { q: `다음 중 ${y}가 ${x}에 ${w}하는 것은?`, a: ans[0], d: R.sample([...(isP ? I : P).map(t => t[0]), ...N], 6), order: false, e: `${isP ? `${y} = ${a}${x}` : `${y} = ${fr(a, x)}`} 꼴인 것 찾기${ans[1] ? `<br>${ans[0]} → ${ans[1]}` : ''}<br>${w}: ${ans[0]}` };
    } },
    // 정비례 값
    { t: `정비례 ${y} = ${a}${x}: 주어진 ${x}, ${y}의 값을 대입해 ${a}를 먼저 구하기`, f: (R, L) => {
      if (L === 1) { const k = R.int(2, 9), p = R.int(2, 9); return { q: `정비례 관계 ${y} = ${k}${x}에서 ${x} = ${p}일 때, ${y}의 값은?`, a: String(k * p), n: k * p, d: [k + p, p, k, k * p + k].map(String), e: `${y} = ${k} × ${p} = ${k * p}` }; }
      const kn = R.nz(-4, 5), kd = L === 2 ? 1 : R.pick([1, 2, 3]); if (kd > 1 && gcd(Math.abs(kn), kd) !== 1) return null;
      const p = kd * R.nz(-4, 4), q = kn * p / kd; const r = kd * R.nz(-5, 5); if (r === p) return null; const s = kn * r / kd;
      const e0 = `${num(q)} = ${a} × ${paren(p)} → ${a} = ${frac(kn, kd)}, ${yk(kn, kd)}`;
      if (L <= 3) return { q: `${y}가 ${x}에 정비례하고, ${x} = ${num(p)}일 때 ${y} = ${num(q)}이다. ${x} = ${num(r)}일 때, ${y}의 값은?`, a: num(s), n: s, d: [num(-s), num(q * r), num(s + kn), num(q + r - p)], e: `${e0}<br>${x} = ${num(r)} → ${y} = ${num(s)}` };
      if (L === 4) return { q: `${y}가 ${x}에 정비례하고, ${x} = ${num(p)}일 때 ${y} = ${num(q)}이다. ${y} = ${num(s)}일 때, ${x}의 값은?`, a: num(r), n: r, d: [num(-r), num(s), num(r + kd), num(p + s - q)], e: `${e0}<br>${y} = ${num(s)} → ${x} = ${num(r)}` };
      const r2 = kd * R.nz(-5, 5); const s2 = kn * r2 / kd; if (r2 === r || r2 === p) return null;
      return { q: `${y}가 ${x}에 정비례하고, ${x} = ${num(p)}일 때 ${y} = ${num(q)}이다. ${x} = ${num(r)}일 때 ${y} = ${a}, ${x} = ${b}일 때 ${y} = ${num(s2)}이다. ${a} + ${b}의 값은?`, a: num(s + r2), n: s + r2, d: [num(s - r2), num(s + s2), num(r + r2), num(-(s + r2))], e: `${num(q)} ÷ ${paren(p)} = ${frac(kn, kd)} → ${yk(kn, kd)}<br>${a} = ${num(s)}, ${b} = ${num(r2)}<br>${a} + ${b} = ${num(s + r2)}` };
    } },
    // 반비례 값
    { t: `반비례 ${y} = ${fr(a, x)}: ${x} × ${y} = ${a} (일정)`, f: (R, L) => {
      const k = R.pick([6, 8, 12, 18, 24, 30, 36, 48, 60]) * (L >= 3 ? R.sign() : 1);
      const divs = []; for (let i = 1; i <= Math.abs(k); i++) if (k % i === 0) divs.push(i, -i);
      const pool = L <= 2 ? divs.filter(v => v > 0) : divs;
      const [p, r, r2] = R.sample(pool.filter(v => Math.abs(v) !== 1 || L >= 3), 3);
      const e0 = `${x}${y} = ${num(p)} × ${paren(k / p)} = ${num(k)} → ${yi(k)}`;
      if (L === 1) return { q: `반비례 관계 ${yi(k)}에서 ${x} = ${p}일 때, ${y}의 값은?`, a: num(k / p), n: k / p, d: [num(k * p), num(k - p), num(k + p), num(p)], e: `${y} = ${k} ÷ ${p} = ${num(k / p)}` };
      if (L <= 3) return { q: `${y}가 ${x}에 반비례하고, ${x} = ${num(p)}일 때 ${y} = ${num(k / p)}이다. ${x} = ${num(r)}일 때, ${y}의 값은?`, a: num(k / r), n: k / r, d: [num(-k / r), num(k / p * r / p), num(r * (k / p) / p), num(k), num(k / r + 1)].filter(s => !/\./.test(s)), e: `${e0}<br>${y} = ${num(k)} ÷ ${paren(r)} = ${num(k / r)}` };
      if (L === 4) return { q: `${y}가 ${x}에 반비례하고, ${x} = ${num(p)}일 때 ${y} = ${num(k / p)}이다. ${y} = ${num(k / r)}일 때, ${x}의 값은?`, a: num(r), n: r, d: [num(-r), num(k / r), num(k), num(r + 1)], e: `${e0}<br>${x} = ${num(k)} ÷ ${paren(k / r)} = ${num(r)}` };
      return { q: `${y}가 ${x}에 반비례하고, ${x} = ${num(p)}일 때 ${y} = ${num(k / p)}이다. ${x} = ${num(r)}일 때 ${y} = ${a}, ${x} = ${num(r2)}일 때 ${y} = ${b}이다. ${a} + ${b}의 값은?`, a: num(k / r + k / r2), n: k / r + k / r2, d: [num(k / r - k / r2), num(-(k / r + k / r2)), num(r + r2), num(k / r * k / r2)].filter(s => !/\./.test(s)), e: `${e0}<br>${a} = ${num(k)} ÷ ${paren(r)} = ${num(k / r)}, ${b} = ${num(k)} ÷ ${paren(r2)} = ${num(k / r2)}<br>${a} + ${b} = ${num(k / r + k / r2)}` };
    } },
    // 그래프 보고 식
    { min: 2, max: 5, t: '그래프가 지나는 점의 좌표를 대입: 직선(원점 지남) → <i>y</i> = <i>ax</i>, 곡선 → <i>y</i> = <i>a</i>/<i>x</i>', f: (R, L) => {
      if (L <= 3) {
        const p = R.nz(-4, 4), q = R.nz(-4, 4); if (Math.abs(p) === Math.abs(q) && L === 3) return null;
        const g = plane({ xmin: -5, xmax: 5, ymin: -5, ymax: 5, unit: 17, fns: [t => q / p * t], pts: [[p, q, pt(p, q)]], ticks: 1 });
        return { q: `다음 그래프가 나타내는 식은?<br>${g}`, a: yk(q, p), d: [yk(p, q), yk(-q, p), yk(-p, q), yi(p * q), yk(q * p, 1), yk(q + p, 1)], order: false, e: `원점을 지나는 직선 → ${y} = ${a}${x}, 점 ${pt(p, q)} 대입: ${num(q)} = ${a} × ${paren(p)}<br>${a} = ${frac(q, p)} → ${yk(q, p)}` };
      }
      const k = R.pick([2, 3, 4, 6, 8, 9, 12]) * R.sign(); const divs = []; for (let i = 1; i <= 5; i++) if (Math.abs(k) % i === 0 && Math.abs(k) / i <= 5) divs.push(i);
      if (!divs.length) return null;
      const p = R.pick(divs) * R.sign(); const q = k / p;
      const g = plane({ xmin: -6, xmax: 6, ymin: -6, ymax: 6, unit: 15, fns: [t => k / t], pts: [[p, q, pt(p, q)]], ticks: 2 });
      return { q: `다음 그래프가 나타내는 식은?<br>${g}`, a: yi(k), d: [yi(-k), yk(k, 1), yk(q, p), yi(k * 2), yi(p + q || k + 1)], order: false, e: `한 쌍의 곡선 → ${y} = ${fr(a, x)}, ${a} = ${num(p)} × ${paren(q)} = ${num(k)}<br>→ ${yi(k)}` };
    } },
    // 표
    { min: 1, max: 3, t: `${y} ÷ ${x}가 일정 → 정비례 / ${x} × ${y}가 일정 → 반비례`, f: (R, L) => {
      const xs = [1, 2, 3, 4, 6];
      if (R.chance(.5)) { const k = R.int(2, 6) * (L === 3 ? R.sign() : 1); return { q: `다음 표에서 ${y}를 ${x}에 대한 식으로 나타내면?<br>${tbl([[x, ...xs.slice(0, 4)], [y, ...xs.slice(0, 4).map(v => num(k * v))]])}`, a: yk(k, 1), d: [yi(k), yk(1, k), `${y} = ${polyX([1, k - 1])}`, yk(-k, 1), yk(k + 1, 1)], order: false, e: `${y} ÷ ${x} = ${num(k)} (일정)<br>→ ${yk(k, 1)}` }; }
      const k = R.pick([12, 24]) * (L === 3 ? R.sign() : 1);
      return { q: `다음 표에서 ${y}를 ${x}에 대한 식으로 나타내면?<br>${tbl([[x, ...xs.slice(0, 4)], [y, ...xs.slice(0, 4).map(v => num(k / v))]])}`, a: yi(k), d: [yk(k, 1), yi(-k), yi(k / 2), `${y} = ${polyX([-1, k + 1])}`, yk(1, k)], order: false, e: `${x} × ${y} = ${num(k)} (일정)<br>→ ${yi(k)}` };
    } },
    // 그래프의 성질
    { min: 2, max: 4, t: `${y} = ${a}${x}: 원점을 지나는 직선 / ${y} = ${fr(a, x)}: 좌표축에 가까워지는 한 쌍의 곡선 (${a} &gt; 0 → 제1·3사분면, ${a} &lt; 0 → 제2·4사분면)`, f: (R) => {
      const T = [`정비례 관계 ${y} = ${a}${x}의 그래프는 원점을 지나는 직선이다.`, `${a} &gt; 0일 때, ${y} = ${a}${x}의 그래프는 제1사분면과 제3사분면을 지난다.`, `${y} = ${a}${x}의 그래프는 ${a}의 절댓값이 클수록 ${y}축에 가깝다.`, `반비례 관계 ${y} = ${fr(a, x)}의 그래프는 좌표축에 한없이 가까워지는 한 쌍의 곡선이다.`, `${a} &lt; 0일 때, ${y} = ${fr(a, x)}의 그래프는 제2사분면과 제4사분면을 지난다.`];
      const F = [[`${a} &lt; 0일 때, ${y} = ${a}${x}의 그래프는 오른쪽 위로 향한다.`, `${a} &lt; 0이면 오른쪽 아래로 향한다.`], [`${y} = ${fr(a, x)}의 그래프는 원점을 지난다.`, '반비례 그래프는 원점을 지나지 않는다.'], [`${y} = ${a}${x}의 그래프는 ${a}의 절댓값이 작을수록 ${y}축에 가깝다.`, `${a}의 절댓값이 클수록 ${y}축에 가깝다.`], [`${a} &gt; 0일 때, ${y} = ${fr(a, x)}의 그래프는 제2사분면과 제4사분면을 지난다.`, `${a} &gt; 0이면 제1사분면과 제3사분면을 지난다.`], [`${y} = ${fr(a, x)}의 그래프는 ${x}축과 만난다.`, '반비례 그래프는 좌표축과 만나지 않는다.']];
      return tf(R, T, F, ' (단, <i>a</i> ≠ 0)');
    } },
    // 활용
    { min: 3, max: 5, f: (R, L) => {
      const t = L === 3 ? R.int(0, 1) : L === 4 ? R.int(1, 2) : 2;
      if (t === 0) { const p = R.int(2, 6), m = R.int(5, 20); const V = p * m; return { q: `빈 물통에 1분에 ${p} L씩 물을 넣는다. ${x}분 후 물의 양을 ${y} L라 할 때, ${V} L의 물이 차는 데 걸리는 시간은?`, a: m + '분', n: m, fmt: v => v + '분', d: [V * p, V - p, m + p, m * 2].filter(v => v !== m).map(v => v + '분'), t: '일정하게 늘어나는 양 → 정비례 <i>y</i> = <i>ax</i>', e: `${y} = ${p}${x}에 ${y} = ${V} 대입<br>${x} = ${V} ÷ ${p} = ${m} → ${m}분` }; }
      if (t === 1) { const S = R.pick([24, 36, 48, 60, 72]); const ds = []; for (let i = 2; i < S; i++) if (S % i === 0) ds.push(i); const w = R.pick(ds); return { q: `넓이가 ${S} cm<sup>2</sup>인 직사각형의 가로의 길이를 ${x} cm, 세로의 길이를 ${y} cm라 할 때, 가로의 길이가 ${w} cm이면 세로의 길이는?`, a: S / w + ' cm', n: S / w, fmt: v => v + ' cm', d: [S - w, S * w, S / 2 - w, S / w + 2].filter(v => v > 0 && v !== S / w).map(v => v + ' cm'), t: '곱이 일정한 두 양 → 반비례 <i>xy</i> = <i>a</i>', e: `${x}${y} = ${S} → ${y} = ${fr(S, x)}<br>${y} = ${S} ÷ ${w} = ${S / w} cm` }; }
      const A = R.pick([20, 24, 30, 36, 40]), r = R.int(2, 6); const T = A * r; const ds = []; for (let i = 10; i <= 60; i++) if (T % i === 0 && i !== A) ds.push(i); const B = R.pick(ds);
      return { q: `서로 맞물려 도는 두 톱니바퀴 A, B가 있다. A는 톱니가 ${A}개이고 1분에 ${r}바퀴 돈다. B의 톱니가 ${B}개일 때, B는 1분에 몇 바퀴 도는가?`, a: T / B + '바퀴', n: T / B, fmt: v => v + '바퀴', d: [B * r / A, r, T / B + 1, A / r, T / B * 2].filter(v => Number.isInteger(v) && v > 0 && v !== T / B).map(v => v + '바퀴'), t: '맞물린 톱니바퀴: (톱니 수) × (회전 수)가 같다 → 반비례', e: `${A} × ${r} = ${B} × (B의 회전 수)<br>${T} ÷ ${B} = ${T / B}바퀴` };
    } },
    // 교점 / 정수 좌표
    { min: 4, max: 5, f: (R, L) => {
      if (L === 5 && R.chance(.5)) { const k = R.pick([6, 8, 10, 12, 18, 20]); let c = 0; for (let i = 1; i <= k; i++) if (k % i === 0) c++; c *= 2; return { q: `반비례 관계 ${yi(k)}의 그래프 위의 점 중에서 ${x}좌표와 ${y}좌표가 모두 정수인 점의 개수는?`, a: String(c), n: c, d: [c / 2, c - 2, c + 2, k].map(String), t: `${y} = ${fr(a, x)} 위의 정수 좌표 점: ${x}가 ${a}의 약수(양수, 음수)일 때`, e: `${x}가 ${k}의 약수일 때: 양수 ${c / 2}개, 음수 ${c / 2}개<br>${c / 2} × 2 = ${c}` }; }
      const m = R.nz(-3, 3), p = R.nz(-3, 3); const kk = m * p; const B = p * kk;
      return { q: `정비례 관계 ${y} = ${co(m, x)}의 그래프와 반비례 관계 ${y} = ${fr(a, x)}의 그래프가 점 (${num(p)}, ${b})에서 만날 때, ${a} + ${b}의 값은? (단, ${a}는 상수)`, a: num(B + kk), n: B + kk, d: [num(B - kk), num(kk), num(B), num(m * p + p)], t: '두 그래프의 교점은 두 식을 모두 만족 → 차례로 대입', e: `${y} = ${co(m, x)}에 대입: ${b} = ${num(m)} × ${paren(p)} = ${num(kk)}<br>${a} = ${num(p)} × ${paren(kk)} = ${num(B)}<br>${a} + ${b} = ${num(B + kk)}` };
    } },
    // 지나는 점
    { min: 1, max: 2, t: '그래프가 점 (<i>p</i>, <i>q</i>)를 지난다 → 식에 <i>x</i> = <i>p</i>, <i>y</i> = <i>q</i>를 대입하면 성립', f: (R, L) => {
      if (R.chance(.5)) { const k = R.nz(-4, 5), p = R.nz(-4, 5); const v = k * p; return { q: `정비례 관계 ${y} = ${co(k, x)}의 그래프가 점 (${num(p)}, ${a})를 지날 때, ${a}의 값은?`, a: num(v), n: v, d: [num(-v), num(k + p), num(p), num(v + 1)], e: `${x} = ${num(p)} 대입<br>${a} = ${num(k)} × ${paren(p)} = ${num(v)}` }; }
      const p = R.int(1, 5) * (L === 2 ? R.sign() : 1), q = R.int(2, 6) * (L === 2 ? R.sign() : 1); const v = p * q;
      return { q: `반비례 관계 ${y} = ${fr(a, x)}의 그래프가 점 ${pt(p, q)}${jo(q, '을를')} 지날 때, 상수 ${a}의 값은?`, a: num(v), n: v, d: [num(-v), num(p + q), num(q - p), num(v + 1)], e: `${num(q)} = ${fr(a, paren(p))}<br>${a} = ${num(p)} × ${paren(q)} = ${num(v)}` };
    } },
  ];

  CM.register('g07', { name: '중1', label: '예비중1 (중1 1학기 예습)', units: [
    { name: '소인수분해', gens: wrap(U1) },
    { name: '정수와 유리수', gens: wrap(U2) },
    { name: '문자와 식', gens: wrap(U3) },
    { name: '일차방정식', gens: wrap(U4) },
    { name: '좌표평면과 그래프', gens: wrap(U5) },
    { name: '정비례와 반비례', gens: wrap(U6) },
  ] });
})();
