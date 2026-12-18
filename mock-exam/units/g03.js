/* 예비초3 → 초3-1 (2022 개정) */
(function () {
  const { frac, svg } = CM;
  const S = v => String(v);
  /* 음수·비정상 값을 뺀 숫자 오답 목록 */
  const D = (...xs) => xs.filter(v => Number.isFinite(v) && v >= 0).map(v => String(CM.round(v)));
  /* 약분하지 않는 분수 */
  const fz = (n, d) => frac(n, d, { reduce: false, keep: true });
  const C1 = '#5E7D1B', FILL = '#cfe3a0';
  /* 수 뒤 조사: jN(7, '을', '를') → '7을', ro(3) → '3으로' */
  const lastD = n => +String(n).replace(/[^0-9]/g, '').slice(-1);
  const hasB = n => [0, 1, 3, 6, 7, 8].includes(lastD(n));
  const jN = (n, a, b) => n + (hasB(n) ? a : b);
  const ro = n => n + ([0, 3, 6].includes(lastD(n)) ? '으로' : '로');

  /* ---------- 받아올림·받아내림 도구 ---------- */
  function carries(a, b) { let c = 0, k = 0; while (a || b) { const s = a % 10 + b % 10 + c; c = s >= 10 ? 1 : 0; k += c; a = Math.floor(a / 10); b = Math.floor(b / 10); } return k; }
  function borrows(a, b) { let br = 0, k = 0; while (a || b) { const d = a % 10 - b % 10 - br; br = d < 0 ? 1 : 0; k += br; a = Math.floor(a / 10); b = Math.floor(b / 10); } return k; }
  /* 받아올림을 잊은 덧셈 (각 자리 합의 일의 자리만) */
  function noCarry(a, b) { let r = 0, p = 1; while (a || b) { r += ((a % 10 + b % 10) % 10) * p; p *= 10; a = Math.floor(a / 10); b = Math.floor(b / 10); } return r; }
  /* 큰 수에서 작은 수를 빼는 실수 */
  function absDig(a, b) { let r = 0, p = 1; while (a || b) { r += Math.abs(a % 10 - b % 10) * p; p *= 10; a = Math.floor(a / 10); b = Math.floor(b / 10); } return r; }
  /* 풀이 도우미 */
  const addE = (a, b) => { const H = n => Math.floor(n / 100) * 100, T = n => Math.floor(n / 10) % 10 * 10, O = n => n % 10; return `${a} + ${b}<br>= ${H(a) + H(b)} + ${T(a) + T(b)} + ${O(a) + O(b)}<br>= ${a + b}`; };
  const subE = (a, b) => `${a} − ${b} = ${a - b}<br>(확인: ${a - b} + ${b} = ${a})`;
  function pairAdd(R, L) {
    const want = R.lv(L, [0, 1, 2, 3, 3]); let a, b;
    do { a = R.int(101, 899); b = R.int(101, 899); } while (carries(a, b) !== want || a % 10 === 0 || b % 10 === 0);
    return [a, b];
  }
  function pairSub(R, L) {
    const want = R.lv(L, [0, 1, 1, 2, 2]); let a, b;
    const zero = L >= 4 && R.chance(.5);
    do { a = R.int(200, 999); if (zero) a = Math.floor(a / 100) * 100 + a % 10; b = R.int(101, a - 1); } while (borrows(a, b) !== want || b % 10 === 0 || a - b < 10);
    return [a, b];
  }

  /* ===== 1. 덧셈과 뺄셈 ===== */
  const U1 = [
    // 세 자리 수 덧셈
    (R, L) => {
      if (L === 5 && R.chance(.5)) {
        const a = R.int(120, 480), b = R.int(120, 480), c = R.int(120, 480); const s = a + b + c;
        return { e: `${a} + ${b} = ${a + b}<br>${a + b} + ${c} = ${s}`, q: `<b>${a} + ${b} + ${c}</b> 의 값은?`, a: S(s), n: s, d: D(s + 10, s - 10, s + 100, s - 100, noCarry(noCarry(a, b), c), a + b, s + 1) };
      }
      const [a, b] = pairAdd(R, L); const s = a + b;
      return { e: addE(a, b), q: `<b>${a} + ${b}</b> 의 값은?`, a: S(s), n: s, d: D(noCarry(a, b), s + 10, s - 10, s + 100, s - 100, s + 1) };
    },
    // 세 자리 수 뺄셈
    (R, L) => {
      if (L === 5 && R.chance(.5)) {
        const a = R.int(700, 999), b = R.int(105, 299), c = R.int(105, 299); const v = a - b - c;
        return { e: `${a} − ${b} = ${a - b}<br>${a - b} − ${c} = ${v}`, q: `<b>${a} − ${b} − ${c}</b> 의 값은?`, a: S(v), n: v, d: D(v + 10, v - 10, v + 100, a - b + c, v + 1, v - 100) };
      }
      const [a, b] = pairSub(R, L); const v = a - b;
      return { e: subE(a, b), q: `<b>${a} − ${b}</b> 의 값은?`, a: S(v), n: v, d: D(absDig(a, b), v + 10, v - 10, v + 100, v - 100, v + 1) };
    },
    // 문장제
    (R, L) => {
      const add = R.chance(.5);
      if (add) {
        const [a, b] = pairAdd(R, L); const s = a + b;
        const T = R.pick([
          [`도서관에 동화책이 ${a}권, 위인전이 ${b}권 있습니다. 동화책과 위인전은 모두 몇 권입니까?`],
          [`줄넘기를 어제는 ${a}번, 오늘은 ${b}번 했습니다. 어제와 오늘 줄넘기를 모두 몇 번 했습니까?`],
          [`과수원에서 사과를 ${a}개, 배를 ${b}개 땄습니다. 딴 사과와 배는 모두 몇 개입니까?`],
          [`운동장에 남학생이 ${a}명, 여학생이 ${b}명 있습니다. 운동장에 있는 학생은 모두 몇 명입니까?`],
        ]);
        return { e: `${a} + ${b} = ${s}`, q: T[0], a: S(s), n: s, d: D(noCarry(a, b), s + 10, s - 10, s + 100, Math.abs(a - b), s - 100) };
      }
      const [a, b] = pairSub(R, L); const v = a - b;
      const T = R.pick([
        `색종이가 ${a}장 있었습니다. 그중에서 ${b}장을 사용했습니다. 남은 색종이는 몇 장입니까?`,
        `민호네 학교 학생은 ${a}명이고, 지우네 학교 학생은 ${b}명입니다. 민호네 학교 학생은 지우네 학교 학생보다 몇 명 더 많습니까?`,
        `구슬이 ${a}개 있었는데 동생에게 ${b}개를 주었습니다. 남은 구슬은 몇 개입니까?`,
        `기차에 ${a}명이 타고 있었습니다. 이번 역에서 ${b}명이 내렸습니다. 기차에 남은 사람은 몇 명입니까?`,
      ]);
      return { e: `${a} − ${b} = ${v}`, q: T, a: S(v), n: v, d: D(absDig(a, b), v + 10, v - 10, v + 100, a + b, v - 100) };
    },
    // 몇백·몇십 덧셈 뺄셈 (쉬움)
    { min: 1, max: 2, f: (R, L) => {
      const h1 = R.int(1, 5), h2 = R.int(1, 3), t1 = R.int(1, 4) * 10, t2 = L === 1 ? 0 : R.int(1, 4) * 10;
      const a = h1 * 100 + t1, b = h2 * 100 + t2;
      if (R.chance(.5)) { const s = a + b; return { e: `${a} + ${b} = ${s}`, q: `<b>${a} + ${b}</b> 의 값은?`, a: S(s), n: s, d: D(s + 100, s - 100, s + 10, s - 10, h1 + h2 + t1 + t2) }; }
      const big = a + b; const v = big - b;
      return { e: `${big} − ${b} = ${v}`, q: `<b>${big} − ${b}</b> 의 값은?`, a: S(v), n: v, d: D(v + 100, v - 100, v + 10, v - 10, big + b) };
    } },
    // 계산 결과가 가장 큰 것
    { min: 2, max: 5, f: (R, L) => {
      const items = []; const vals = new Set();
      while (items.length < 5) {
        let e, v;
        if (R.chance(.5)) { const [a, b] = pairAdd(R, Math.min(L, 3)); e = `${a} + ${b}`; v = a + b; }
        else { const [a, b] = pairSub(R, L); e = `${a} − ${b}`; v = a - b; }
        if (vals.has(v)) continue; vals.add(v); items.push([e, v]);
      }
      items.sort((p, q) => q[1] - p[1]);
      const big = R.chance(.5);
      if (!big) items.reverse();
      return { e: `${items[0][0]} = ${items[0][1]}<br>${items[1][0]} = ${items[1][1]} …<br>가장 ${big ? '큰' : '작은'} 것: ${items[0][0]}`, q: `계산 결과가 가장 ${big ? '큰' : '작은'} 것은?`, a: items[0][0], d: items.slice(1).map(p => p[0]), order: false };
    } },
    // □ 구하기
    { min: 2, max: 5, f: (R, L) => {
      const t = R.int(0, 2);
      if (t === 0) { const [a, b] = pairAdd(R, L); const c = a + b; return { e: `□ = ${c} − ${b}<br>= ${a}`, q: `□ + ${b} = ${c} 에서 □ 안에 알맞은 수는?`, a: S(a), n: a, d: D(c + b, a + 10, a - 10, a + 100, absDig(c, b)) }; }
      if (t === 1) { const [a, b] = pairSub(R, L); const c = a - b; return { e: `□ = ${a} − ${c}<br>= ${b}`, q: `${a} − □ = ${c} 에서 □ 안에 알맞은 수는?`, a: S(b), n: b, d: D(a + c, b + 10, b - 10, b + 100, absDig(a, c)) }; }
      const [a, b] = pairSub(R, L); const c = a - b; return { e: `□ = ${c} + ${b}<br>= ${a}`, q: `□ − ${b} = ${c} 에서 □ 안에 알맞은 수는?`, a: S(a), n: a, d: D(c - b, a + 10, a - 10, a - 100, noCarry(c, b)) };
    } },
    // 수 카드로 가장 큰 수와 가장 작은 수
    { min: 3, max: 5, f: (R, L) => {
      let ds; const zero = L >= 4 && R.chance(.6);
      do { ds = R.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 3); if (zero) ds[2] = 0; } while (new Set(ds).size < 3);
      const srt = ds.slice().sort((p, q) => q - p);
      const big = srt[0] * 100 + srt[1] * 10 + srt[2];
      const asc = ds.slice().sort((p, q) => p - q);
      let small; if (asc[0] === 0) small = asc[1] * 100 + asc[2]; else small = asc[0] * 100 + asc[1] * 10 + asc[2];
      const wrongSmall = asc[0] === 0 ? asc[1] * 10 + asc[2] : asc[0] * 100 + asc[2] * 10 + asc[1];
      const cards = ds.map(v => `<span class="card" style="display:inline-block;border:1.5px solid #333;border-radius:4px;padding:0 7px;margin:0 2px">${v}</span>`).join('');
      if (R.chance(.5) || L === 3) { const s = big + small; return { e: `가장 큰 수 ${big}, 가장 작은 수 ${small}<br>${big} + ${small} = ${s}`, q: `다음 수 카드를 한 번씩만 사용하여 만들 수 있는 세 자리 수 중 가장 큰 수와 가장 작은 수의 합은?<br>${cards}`, a: S(s), n: s, d: D(big - small, big + wrongSmall, s + 10, s - 100, big * 2) }; }
      const v = big - small; return { e: `가장 큰 수 ${big}, 가장 작은 수 ${small}<br>${big} − ${small} = ${v}`, q: `다음 수 카드를 한 번씩만 사용하여 만들 수 있는 세 자리 수 중 가장 큰 수와 가장 작은 수의 차는?<br>${cards}`, a: S(v), n: v, d: D(big + small, big - wrongSmall, v + 10, v - 100, absDig(big, small)) };
    } },
    // 잘못 계산한 문제
    { min: 4, max: 5, f: (R, L) => {
      const b = R.int(120, L === 5 ? 480 : 350), x = R.int(b + 50, 520); const c = x - b;
      if (R.chance(.5)) { const right = x + b; return { e: `어떤 수 = ${c} + ${b} = ${x}<br>${x} + ${b} = ${right}`, q: `어떤 수에 ${jN(b, '을', '를')} 더해야 할 것을 잘못하여 뺐더니 ${jN(c, '이', '가')} 되었습니다. 바르게 계산한 값은?`, a: S(right), n: right, d: D(x, c, c + b, right + b, right - 10) }; }
      const y = R.int(120, 400), z = x + y; const right = x - y;
      if (right < 10) return U1[7].f(R, L);
      return { e: `어떤 수 = ${z} − ${y} = ${x}<br>${x} − ${y} = ${right}`, q: `어떤 수에서 ${jN(y, '을', '를')} 빼야 할 것을 잘못하여 더했더니 ${jN(z, '이', '가')} 되었습니다. 바르게 계산한 값은?`, a: S(right), n: right, d: D(x, z + y, right + 10, right + 100, z - y + 100, right - 10) };
    } },
  ];

  /* ===== 2. 평면도형 ===== */
  const LET = [['ㄱ', 'ㄴ'], ['ㄷ', 'ㄹ'], ['ㅁ', 'ㅂ'], ['ㅅ', 'ㅇ'], ['ㄴ', 'ㄷ'], ['ㄹ', 'ㅁ']];
  const dot = (x, y) => `<circle cx="${x}" cy="${y}" r="3.5" fill="#222"/>`;
  const arrowR = (x, y) => `<polygon points="${x},${y} ${x - 10},${y - 5} ${x - 10},${y + 5}" fill="#222"/>`;
  const arrowL = (x, y) => `<polygon points="${x},${y} ${x + 10},${y - 5} ${x + 10},${y + 5}" fill="#222"/>`;
  function polygonSvg(n, cx, cy, r, rot) {
    const p = []; for (let i = 0; i < n; i++) { const t = rot + i * 2 * Math.PI / n; p.push(`${(cx + r * Math.cos(t)).toFixed(1)},${(cy + r * Math.sin(t)).toFixed(1)}`); }
    return `<polygon points="${p.join(' ')}" fill="${FILL}" stroke="#333" stroke-width="2"/>`;
  }
  function rectSvg(w, h, top, side) {
    const sc = Math.min(150 / w, 80 / h); const W = w * sc, H = h * sc;
    return svg(W + 90, H + 40, `<rect x="40" y="10" width="${W}" height="${H}" fill="${FILL}" stroke="#333" stroke-width="2"/><text x="${40 + W / 2 - 14}" y="${H + 30}" font-size="13">${top}</text><text x="${46 + W}" y="${10 + H / 2 + 4}" font-size="13">${side}</text>`);
  }
  const U2 = [
    // 선분·반직선·직선 이름
    { min: 1, max: 3, f: (R) => {
      const [A, B] = R.pick(LET); const kind = R.int(0, 3);
      let s = '';
      if (kind === 0) s = `<line x1="40" y1="25" x2="180" y2="25" stroke="#222" stroke-width="2"/>`;
      if (kind === 1) s = `<line x1="40" y1="25" x2="210" y2="25" stroke="#222" stroke-width="2"/>${arrowR(215, 25)}`;
      if (kind === 2) s = `<line x1="10" y1="25" x2="180" y2="25" stroke="#222" stroke-width="2"/>${arrowL(5, 25)}`;
      if (kind === 3) s = `<line x1="10" y1="25" x2="210" y2="25" stroke="#222" stroke-width="2"/>${arrowL(5, 25)}${arrowR(215, 25)}`;
      s += dot(40, 25) + dot(180, 25) + `<text x="34" y="48" font-size="14">${A}</text><text x="174" y="48" font-size="14">${B}</text>`;
      const all = [['선분', A + B, 0], ['선분', B + A, 0], ['반직선', A + B, 1], ['반직선', B + A, 2], ['직선', A + B, 3], ['직선', B + A, 3]];
      const good = all.filter(t => t[2] === kind); const ans = R.pick(good);
      return { e: ['양 끝이 있는 곧은 선 → 선분', `${A}에서 시작해 ${B} 쪽으로 끝없이 → 반직선 ${A + B}`, `${B}에서 시작해 ${A} 쪽으로 끝없이 → 반직선 ${B + A}`, '양쪽으로 끝없이 늘인 곧은 선 → 직선'][kind] + `<br>→ ${ans[0]} ${ans[1]}`, q: `다음 도형의 이름으로 알맞은 것은?<br>${svg(222, 54, s)}`, a: `${ans[0]} ${ans[1]}`, d: all.filter(t => t[2] !== kind).map(t => `${t[0]} ${t[1]}`), order: false };
    } },
    // 꼭짓점·변·각의 수
    (R, L) => {
      const what = R.pick(['꼭짓점', '변', '각']);
      if (L <= 1) {
        const n = R.int(3, 6);
        return { e: `${what}을 하나씩 세기<br>→ ${n}개`, q: `다음 도형에서 ${what}은 모두 몇 개입니까?<br>${svg(120, 110, polygonSvg(n, 60, 56, 48, -Math.PI / 2 + R.int(0, 3) * 0.2))}`, a: S(n), n, d: D(n - 1, n + 1, n + 2, n - 2, n * 2) };
      }
      if (L <= 3) {
        const n1 = R.int(3, 6), n2 = R.int(3, 6); const s = n1 + n2;
        return { e: `${n1} + ${n2} = ${s}(개)`, q: `두 도형의 ${what}의 수를 모두 더하면 몇 개입니까?<br>${svg(240, 110, polygonSvg(n1, 60, 56, 46, -Math.PI / 2) + polygonSvg(n2, 180, 56, 46, -Math.PI / 4))}`, a: S(s), n: s, d: D(s - 1, s + 1, s + 2, s - 2, n1 * n2, s * 2) };
      }
      const a = R.int(2, 6), b = R.int(2, 6); const s = 3 * a + 4 * b;
      if (L === 5 && R.chance(.5)) { const v = Math.abs(3 * a - 4 * b) || 0; if (v === 0) return U2[1](R, 4); return { e: `삼각형: 3 × ${a} = ${3 * a}, 사각형: 4 × ${b} = ${4 * b}<br>${Math.max(3 * a, 4 * b)} − ${Math.min(3 * a, 4 * b)} = ${v}(개)`, q: `삼각형 ${a}개의 ${what}의 수와 사각형 ${b}개의 ${what}의 수의 차는 몇 개입니까?`, a: S(v), n: v, d: D(v + 1, v + 3, v + 4, 3 * a + 4 * b, Math.abs(a - b), v + 2) }; }
      return { e: `3 × ${a} = ${3 * a}, 4 × ${b} = ${4 * b}<br>${3 * a} + ${4 * b} = ${s}(개)`, q: `삼각형 ${a}개와 사각형 ${b}개가 있습니다. ${what}은 모두 몇 개입니까?`, a: S(s), n: s, d: D(s - 1, s + 1, 4 * a + 3 * b === s ? s + 3 : 4 * a + 3 * b, 3 * (a + b), 4 * (a + b), a + b) };
    },
    // 직각의 수
    (R, L) => {
      if (L === 1) { const a = R.int(2, 5); const s = 4 * a; return { e: `직사각형 1개에 직각 4개<br>4 × ${a} = ${s}(개)`, q: `직사각형 ${a}개에 있는 직각은 모두 몇 개입니까?`, a: S(s), n: s, d: D(a, 3 * a, s + 1, s - 1, s + 4, 2 * a) }; }
      if (L === 2) { const a = R.int(2, 4), b = R.int(2, 5); const s = 4 * a + b; return { e: `4 × ${a} + 1 × ${b}<br>= ${4 * a} + ${b} = ${s}(개)`, q: `직사각형 ${a}개와 직각삼각형 ${b}개에 있는 직각은 모두 몇 개입니까?`, a: S(s), n: s, d: D(a + b, 4 * a + 3 * b, 4 * (a + b), s + 1, s - 1, 3 * a + b) }; }
      if (L === 3) { const a = R.int(2, 4), b = R.int(2, 4), c = R.int(2, 5); const s = 4 * a + 4 * b + c; return { e: `4 × ${a} + 4 × ${b} + 1 × ${c}<br>= ${s}(개)`, q: `직사각형 ${a}개, 정사각형 ${b}개, 직각삼각형 ${c}개에 있는 직각은 모두 몇 개입니까?`, a: S(s), n: s, d: D(4 * a + b + c, a + b + c, 4 * (a + b + c), s + 4, s - 1, 4 * a + 4 * b + 3 * c) }; }
      const a = R.int(3, 7), b = R.int(2, 6); const tot = 4 * a + b;
      return { e: `${tot} − ${b} = ${tot - b}<br>${tot - b} ÷ 4 = ${a}(개)`, q: `직사각형 몇 개와 직각삼각형 ${b}개에 있는 직각을 세었더니 모두 ${tot}개였습니다. 직사각형은 몇 개입니까?`, a: S(a), n: a, d: D(a + 1, a - 1, tot - b, Math.floor(tot / 4), a + 2, b) };
    },
    // 네 변의 길이의 합
    (R, L) => {
      if (L === 1) { const k = R.int(2, 9); const s = 4 * k; return { e: `${k} × 4 = ${s}(cm)`, q: `한 변의 길이가 ${k} cm인 정사각형입니다. 네 변의 길이의 합은 몇 cm입니까?<br>${rectSvg(1, 1, k + ' cm', k + ' cm')}`, a: S(s), n: s, d: D(2 * k, 3 * k, k * k, s + 4, s - 4, k + 4) }; }
      if (L <= 3) { let w = R.int(L === 2 ? 4 : 10, L === 2 ? 12 : 25), h = R.int(L === 2 ? 2 : 5, w - 1); const s = 2 * (w + h); return { e: `${w} + ${h} + ${w} + ${h}<br>= ${s}(cm)`, q: `다음 직사각형의 네 변의 길이의 합은 몇 cm입니까?<br>${rectSvg(w, h, w + ' cm', h + ' cm')}`, a: S(s), n: s, d: D(w + h, 2 * w + h, w + 2 * h, w * h, 4 * w, s + 2) }; }
      if (L === 4 && R.chance(.5)) { const k = R.int(6, 25); const s = 4 * k; return { e: `${s} ÷ 4 = ${k}(cm)`, q: `네 변의 길이의 합이 ${s} cm인 정사각형이 있습니다. 이 정사각형의 한 변의 길이는 몇 cm입니까?`, a: S(k), n: k, d: D(s / 2, k + 1, k - 1, k * 2, s - 4, k + 4) }; }
      const w = R.int(8, 30), h = R.int(3, w - 2); const s = 2 * (w + h);
      return { e: `가로 + 세로 = ${s} ÷ 2 = ${s / 2}<br>세로 = ${s / 2} − ${w} = ${h}(cm)`, q: `네 변의 길이의 합이 ${s} cm인 직사각형이 있습니다. 가로가 ${w} cm일 때, 세로는 몇 cm입니까?`, a: S(h), n: h, d: D(s - w, s / 2, s - 2 * w, (s - w) / 2 | 0, h + 1, h - 1) };
    },
    // 시계의 직각
    { min: 1, max: 3, f: (R) => {
      const ans = R.pick([3, 9]); const others = R.sample([1, 2, 4, 5, 6, 7, 8, 10, 11, 12], 4);
      return { e: `긴바늘이 12, 짧은바늘이 ${jN(ans, '을', '를')} 가리키면 직각<br>→ ${ans}시`, q: '시계의 긴바늘과 짧은바늘이 이루는 각이 직각인 시각은?', a: ans + '시', d: others.map(h => h + '시'), order: false };
    } },
    // 옳은 것 / 옳지 않은 것
    (R, L) => {
      const T = ['직사각형은 네 각이 모두 직각입니다.', '정사각형은 네 변의 길이가 모두 같습니다.', '정사각형은 직사각형이라고 할 수 있습니다.', '직각삼각형에는 직각이 1개 있습니다.', '선분은 두 점을 곧게 이은 선입니다.', '직선은 양쪽으로 끝없이 늘인 곧은 선입니다.', '각은 한 점에서 그은 두 반직선으로 이루어진 도형입니다.', '직사각형은 마주 보는 두 변의 길이가 같습니다.', '선분 ㄱㄴ과 선분 ㄴㄱ은 같습니다.'];
      const F = ['직사각형은 네 변의 길이가 항상 모두 같습니다.', '직사각형은 모두 정사각형이라고 할 수 있습니다.', '직각삼각형에는 직각이 2개 있습니다.', '반직선 ㄱㄴ과 반직선 ㄴㄱ은 같습니다.', '선분은 양쪽으로 끝없이 늘인 곧은 선입니다.', '삼각형에는 각이 4개 있습니다.', '정사각형에는 직각이 2개 있습니다.', '반직선은 양쪽으로 끝없이 늘인 곧은 선입니다.', '직선 ㄱㄴ과 직선 ㄴㄱ은 다릅니다.'];
      if (L >= 3 && R.chance(.5)) { const a = R.pick(F); return { e: `틀린 문장: ${a}`, q: '다음 중 옳지 <u>않은</u> 것은?', a, d: R.sample(T, 4), order: false }; }
      const a = R.pick(T);
      return { e: `옳은 문장: ${a}`, q: '다음 중 옳은 것은?', a, d: R.sample(F, 4), order: false };
    },
    // 점을 이어 그을 수 있는 선분·반직선
    { min: 3, max: 5, f: (R, L) => {
      const n = R.int(4, L === 3 ? 5 : 6); let s = '';
      const L2 = ['ㄱ', 'ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ'];
      for (let i = 0; i < n; i++) { const t = -Math.PI / 2 + i * 2 * Math.PI / n; const x = 70 + 50 * Math.cos(t), y = 65 + 50 * Math.sin(t); s += dot(x, y) + `<text x="${x + (Math.cos(t) >= 0 ? 6 : -18)}" y="${y + (Math.sin(t) > 0.3 ? 14 : -4)}" font-size="13">${L2[i]}</text>`; }
      const seg = n * (n - 1) / 2;
      if (L === 5 && R.chance(.5)) { const ray = n * (n - 1); return { e: `점 1개에서 ${n - 1}개씩<br>${n} × ${n - 1} = ${ray}(개)`, q: `다음 ${n}개의 점 중 2개의 점을 이어 그을 수 있는 반직선은 모두 몇 개입니까?<br>${svg(150, 135, s)}`, a: S(ray), n: ray, d: D(seg, ray + 2, ray - 2, n * n, 2 * n, ray + n) }; }
      return { e: `점 1개에서 ${n - 1}개씩, 두 번씩 세어짐<br>${n} × ${n - 1} ÷ 2 = ${seg}(개)`, q: `다음 ${n}개의 점 중 2개의 점을 이어 그을 수 있는 선분은 모두 몇 개입니까?<br>${svg(150, 135, s)}`, a: S(seg), n: seg, d: D(n * (n - 1), n, seg + 1, seg - 1, 2 * n, seg + 2) };
    } },
    // 크고 작은 직사각형 세기
    { min: 3, max: 5, f: (R, L) => {
      const r = L === 3 ? 1 : R.int(1, 2), k = R.int(2, L === 5 ? 4 : 3);
      const cs = 30; let s = '';
      for (let i = 0; i < r; i++) for (let j = 0; j < k; j++) s += `<rect x="${10 + j * cs * 1.4}" y="${10 + i * cs}" width="${cs * 1.4}" height="${cs}" fill="#fff" stroke="#333" stroke-width="2"/>`;
      const cnt = (r * (r + 1) / 2) * (k * (k + 1) / 2);
      return { e: r === 1 ? `1칸 ${k}개` + (k >= 2 ? `, 2칸 ${k - 1}개` : '') + (k >= 3 ? `, 3칸 ${k - 2}개` : '') + (k >= 4 ? `, 4칸 1개` : '') + `<br>→ ${cnt}개` : `한 줄: ${k * (k + 1) / 2}개, 줄 고르는 방법 3가지<br>${k * (k + 1) / 2} × 3 = ${cnt}(개)`, q: `다음 그림에서 찾을 수 있는 크고 작은 직사각형은 모두 몇 개입니까?<br>${svg(20 + k * cs * 1.4, 20 + r * cs, s)}`, a: S(cnt), n: cnt, d: D(r * k, cnt - 1, cnt + 1, cnt - r * k, r * k + 1, cnt + 2) };
    } },
    // 정사각형을 이어 붙이거나 잘라 낸 도형
    { min: 3, max: 5, f: (R, L) => {
      if (L === 5 && R.chance(.6)) {
        const b = R.int(5, 15), a = R.int(b + 2, 2 * b - 1);
        return { e: `남은 직사각형: 가로 ${a - b} cm, 세로 ${b} cm<br>(${a - b} + ${b}) × 2 = ${2 * a}(cm)`, q: `가로 ${a} cm, 세로 ${b} cm인 직사각형 모양 종이에서 가장 큰 정사각형을 1개 잘라 냈습니다. 남은 직사각형의 네 변의 길이의 합은 몇 cm입니까?`, a: S(2 * a), n: 2 * a, d: D(2 * (a + b), 4 * b, 2 * (a - b), 2 * b, 4 * (a - b), 2 * a + 2) };
      }
      const k = R.int(2, L === 3 ? 4 : 6), sd = R.int(3, 9); const P = 2 * (k * sd + sd);
      let s = ''; const cs = Math.min(36, 200 / k);
      for (let j = 0; j < k; j++) s += `<rect x="${10 + j * cs}" y="10" width="${cs}" height="${cs}" fill="${FILL}" stroke="#333" stroke-width="2"/>`;
      return { e: `가로 ${sd} × ${k} = ${k * sd}, 세로 ${sd}<br>(${k * sd} + ${sd}) × 2 = ${P}(cm)`, q: `한 변의 길이가 ${sd} cm인 정사각형 ${k}개를 겹치지 않게 이어 붙여 직사각형을 만들었습니다. 만든 직사각형의 네 변의 길이의 합은 몇 cm입니까?<br>${svg(20 + k * cs, 20 + cs, s)}`, a: S(P), n: P, d: D(4 * sd * k, 2 * k * sd, k * sd + sd, P + 2 * sd, P - sd, 4 * sd) };
    } },
  ];

  /* ===== 3. 나눗셈 ===== */
  function dots(n, per, r = 7) {
    const cols = Math.min(n, 10); let s = '';
    for (let i = 0; i < n; i++) { const x = 14 + (i % cols) * 22, y = 14 + Math.floor(i / cols) * 22; s += `<circle cx="${x}" cy="${y}" r="${r}" fill="${FILL}" stroke="#333"/>`; }
    return svg(14 + cols * 22, 14 + Math.ceil(n / cols) * 22, s);
  }
  const qd = (R, L) => { const b = R.int(2, R.lv(L, [5, 9, 9, 9, 9])), q = R.int(2, R.lv(L, [5, 7, 9, 9, 9])); return [b * q, b, q]; };
  const U3 = [
    // 나눗셈의 몫
    (R, L) => {
      if (L >= 4) {
        const [a1, b1, q1] = qd(R, L), [a2, b2, q2] = qd(R, L); const v = q1 + q2;
        return { e: `${a1} ÷ ${b1} = ${q1}, ${a2} ÷ ${b2} = ${q2}<br>${q1} + ${q2} = ${v}`, q: `<b>${a1} ÷ ${b1}</b> 의 몫과 <b>${a2} ÷ ${b2}</b> 의 몫의 합은?`, a: S(v), n: v, d: D(v + 1, v - 1, q1 * q2, Math.abs(q1 - q2), b1 + b2, v + 2) };
      }
      const [a, b, q] = qd(R, L);
      return { e: `${b} × ${q} = ${a}<br>${a} ÷ ${b} = ${q}`, q: `<b>${a} ÷ ${b}</b> 의 몫은?`, a: S(q), n: q, d: D(q + 1, q - 1, a - b, b, q + 2, a + b) };
    },
    // □ 안에 알맞은 수
    (R, L) => {
      const [a, b, q] = qd(R, L); const t = L <= 1 ? 0 : R.int(0, 2);
      if (t === 0) return { e: `□ = ${a} ÷ ${b}<br>= ${q}`, q: `${b} × □ = ${a} 에서 □ 안에 알맞은 수는?`, a: S(q), n: q, d: D(q + 1, q - 1, a - b, a + b, b, q + 2) };
      if (t === 1) return { e: `□ = ${a} ÷ ${q}<br>= ${b}`, q: `${a} ÷ □ = ${q} 에서 □ 안에 알맞은 수는?`, a: S(b), n: b, d: D(b + 1, b - 1, a - q, a * q, q === b ? b + 2 : q, a + q) };
      return { e: `□ = ${b} × ${q}<br>= ${a}`, q: `□ ÷ ${b} = ${q} 에서 □ 안에 알맞은 수는?`, a: S(a), n: a, d: D(a + b, a - b, b + q, a + q, a + 1, a - 1) };
    },
    // 똑같이 나누기 (등분제)
    (R, L) => {
      const [a, b, q] = qd(R, L);
      const T = R.pick([`사탕 ${a}개를 ${b}명에게 똑같이 나누어 주려고 합니다. 한 명에게 몇 개씩 줄 수 있습니까?`, `연필 ${a}자루를 ${b}개의 필통에 똑같이 나누어 담으려고 합니다. 필통 한 개에 몇 자루씩 담을 수 있습니까?`, `쿠키 ${a}개를 접시 ${b}개에 똑같이 나누어 놓으려고 합니다. 접시 한 개에 몇 개씩 놓을 수 있습니까?`]);
      return { e: `${a} ÷ ${b} = ${q}`, q: T, a: S(q), n: q, d: D(q + 1, q - 1, a - b, a + b, q + 2, b === q ? b + 3 : b) };
    },
    // 묶어 담기 (포함제)
    (R, L) => {
      if (L >= 4) {
        const c = R.int(2, 5), q = R.int(2, 5), b = R.int(2, 4); const a = b * c * q;
        return { e: `${a} ÷ ${b} = ${a / b}(한 사람)<br>${a / b} ÷ ${c} = ${q}(봉지)`, q: `구슬 ${a}개를 ${b}명이 똑같이 나누어 가진 다음, 각자 받은 구슬을 한 봉지에 ${c}개씩 담았습니다. 한 사람이 담은 봉지는 몇 개입니까?`, a: S(q), n: q, d: D(a / b, a / c, q + 1, q * b, q - 1, c * q) };
      }
      const [a, b, q] = qd(R, L);
      const T = R.pick([`귤 ${a}개를 한 봉지에 ${b}개씩 담으려고 합니다. 봉지는 몇 개 필요합니까?`, `학생 ${a}명이 한 모둠에 ${b}명씩 모둠을 만들었습니다. 모둠은 몇 개입니까?`, `색종이 ${a}장을 한 사람에게 ${b}장씩 나누어 주었습니다. 몇 명에게 나누어 줄 수 있습니까?`]);
      return { e: `${a} ÷ ${b} = ${q}`, q: T, a: S(q), n: q, d: D(q + 1, q - 1, a - b, a + b, q + 2, b === q ? b + 3 : b) };
    },
    // 그림을 보고 나누기
    { min: 1, max: 3, f: (R, L) => {
      const b = R.int(2, L === 1 ? 4 : 6), q = R.int(2, L === 1 ? 5 : 6); const a = b * q;
      if (R.chance(.5)) return { e: `${a} ÷ ${b} = ${q}(묶음)`, q: `구슬 ${a}개를 ${b}개씩 묶으면 몇 묶음이 됩니까?<br>${dots(a)}`, a: S(q), n: q, d: D(q + 1, q - 1, a - b, a + b, q + 2) };
      return { e: `${a} ÷ ${b} = ${q}(개)`, q: `구슬 ${a}개를 ${b}명에게 똑같이 나누어 주면 한 명에게 몇 개씩 줄 수 있습니까?<br>${dots(a)}`, a: S(q), n: q, d: D(q + 1, q - 1, a - b, a + b, q + 2) };
    } },
    // 나눗셈식 ↔ 곱셈식
    { min: 1, max: 3, f: (R, L) => {
      let [a, b, q] = qd(R, L); if (b === q) { b++; a = b * q; }
      const ans = R.chance(.5) ? `${b} × ${q} = ${a}` : `${q} × ${b} = ${a}`;
      return { e: `${a} ÷ ${b} = ${q} → ${b} × ${q} = ${a}<br>(${q} × ${b} = ${a}도 같음)`, q: `나눗셈식 <b>${a} ÷ ${b} = ${q}</b> 를 곱셈식으로 바르게 나타낸 것은?`, a: ans, d: [`${a} × ${b} = ${q}`, `${b} × ${a} = ${q}`, `${q} × ${a} = ${b}`, `${b} + ${q} = ${a}`, `${a} × ${q} = ${b}`], order: false };
    } },
    // 몫의 크기 비교
    { min: 2, max: 5, f: (R, L) => {
      const items = []; const seen = new Set();
      while (items.length < 5) { const [a, b, q] = qd(R, Math.max(L, 2)); if (seen.has(q)) continue; seen.add(q); items.push([`${a} ÷ ${b}`, q]); }
      items.sort((p, r) => r[1] - p[1]); const big = R.chance(.5); if (!big) items.reverse();
      return { e: `${items[0][0]} = ${items[0][1]}, ${items[1][0]} = ${items[1][1]} …<br>가장 ${big ? '큰' : '작은'} 것: ${items[0][0]}`, q: `몫이 가장 ${big ? '큰' : '작은'} 것은?`, a: items[0][0], d: items.slice(1).map(p => p[0]), order: false };
    } },
    // 잘못 계산한 나눗셈
    { min: 4, max: 5, f: (R) => {
      let b, c, x;
      do { b = R.int(2, 9); c = R.int(2, 9); const l = CM.lcm(b, c); x = l * R.int(1, 4); } while (b === c || x / b > 9 || x / c > 9 || x / b < 2 || x / c < 2);
      const q = x / c, right = x / b;
      return { e: `어떤 수 = ${c} × ${q} = ${x}<br>${x} ÷ ${b} = ${right}`, q: `어떤 수를 ${ro(b)} 나누어야 할 것을 잘못하여 ${ro(c)} 나누었더니 몫이 ${jN(q, '이', '가')} 되었습니다. 바르게 계산한 몫은?`, a: S(right), n: right, d: D(x, x * b, q * b, right + 1, right - 1, q) };
    } },
    // 두 단계 문장제
    { min: 3, max: 5, f: (R, L) => {
      let a, b, c;
      do { a = R.int(2, 9); b = R.int(2, 9); c = R.int(2, 9); } while ((a * b) % c !== 0 || a * b / c > 9 || a * b / c < 2 || c === a || c === b || a * b > 81);
      const v = a * b / c;
      return { e: `${a} × ${b} = ${a * b}(개)<br>${a * b} ÷ ${c} = ${v}(개)`, q: `한 상자에 ${a}개씩 들어 있는 과자 ${b}상자를 ${c}명이 똑같이 나누어 먹으려고 합니다. 한 명이 몇 개씩 먹을 수 있습니까?`, a: S(v), n: v, d: D(a * b, v + 1, v - 1, v + 3, a * b - c, v + 2) };
    } },
  ];

  /* ===== 4. 곱셈 ===== */
  const mulPair = (R, L) => {
    let a, b;
    if (L === 1) { if (R.chance(.5)) { a = R.int(1, 9) * 10; b = R.int(2, 9); } else { do { a = R.int(11, 44); b = R.int(2, 3); } while ((a % 10) * b >= 10 || Math.floor(a / 10) * b >= 10); } return [a, b]; }
    if (L === 2) { do { a = R.int(21, 94); b = R.int(2, 6); } while ((a % 10) * b >= 10 || Math.floor(a / 10) * b < 10 || a % 10 === 0); return [a, b]; }
    if (L === 3) { do { a = R.int(12, 49); b = R.int(2, 6); } while ((a % 10) * b < 10 || Math.floor(a / 10) * b + Math.floor((a % 10) * b / 10) >= 10); return [a, b]; }
    do { a = R.int(23, 99); b = R.int(3, 9); } while ((a % 10) * b < 10 || Math.floor(a / 10) * b < 10);
    return [a, b];
  };
  /* 받아올림을 무시하고 자리별 곱을 이어 쓴 실수 */
  const glue = (a, b) => Number(String(Math.floor(a / 10) * b) + String((a % 10) * b));
  const mulE = (a, b) => { const t = Math.floor(a / 10) * 10, o = a % 10; if (!o) return `${t / 10} × ${b} = ${t / 10 * b}<br>${a} × ${b} = ${a * b}`; return `${t} × ${b} = ${t * b}, ${o} × ${b} = ${o * b}<br>${t * b} + ${o * b} = ${a * b}`; };
  const forgotCarry = (a, b) => Math.floor(a / 10) * b * 10 + ((a % 10) * b) % 10;
  const U4 = [
    // (두 자리 수)×(한 자리 수)
    (R, L) => {
      if (L === 5 && R.chance(.5)) {
        const [a, b] = mulPair(R, 4), [c, d] = mulPair(R, 3); const v = a * b + c * d;
        return { e: `${a} × ${b} = ${a * b}, ${c} × ${d} = ${c * d}<br>${a * b} + ${c * d} = ${v}`, q: `<b>${a} × ${b} + ${c} × ${d}</b> 의 값은?`, a: S(v), n: v, d: D(v + 10, v - 10, forgotCarry(a, b) + c * d, a * b + forgotCarry(c, d), (a * b + c) * d, v + 100) };
      }
      const [a, b] = mulPair(R, L); const v = a * b;
      return { e: mulE(a, b), q: `<b>${a} × ${b}</b> 의 값은?`, a: S(v), n: v, d: D(glue(a, b), forgotCarry(a, b), v + 10, v - 10, a + b, v + b, v - b) };
    },
    // 문장제
    (R, L) => {
      const [a, b] = mulPair(R, L); const v = a * b;
      const T = R.pick([`한 상자에 사과가 ${a}개씩 들어 있습니다. ${b}상자에 들어 있는 사과는 모두 몇 개입니까?`, `한 묶음에 ${a}장씩 있는 색종이가 ${b}묶음 있습니다. 색종이는 모두 몇 장입니까?`, `한 대에 ${a}명씩 탈 수 있는 버스가 ${b}대 있습니다. 버스에 탈 수 있는 사람은 모두 몇 명입니까?`, `하루에 줄넘기를 ${a}번씩 ${b}일 동안 했습니다. 줄넘기를 모두 몇 번 했습니까?`]);
      return { e: `${a} × ${b} = ${v}`, q: T, a: S(v), n: v, d: D(glue(a, b), forgotCarry(a, b), v + 10, v - 10, a + b, v + a) };
    },
    // 뛰어 세기 수직선
    { min: 1, max: 2, f: (R, L) => {
      const a = L === 1 ? R.pick([10, 20, 30, 40]) : R.int(11, 25), n = R.int(2, L === 1 ? 4 : 5); const v = a * n;
      const W = 260, X = t => 15 + t * (W - 30) / (a * n + a);
      let s = `<line x1="5" y1="50" x2="${W}" y2="50" stroke="#333"/>`;
      for (let i = 0; i <= n + 1; i++) s += `<line x1="${X(i * a)}" y1="45" x2="${X(i * a)}" y2="55" stroke="#333"/>`;
      s += `<text x="${X(0) - 4}" y="70" font-size="12">0</text>`;
      for (let i = 0; i < n; i++) { const x1 = X(i * a), x2 = X((i + 1) * a); s += `<path d="M${x1} 45 Q ${(x1 + x2) / 2} 15 ${x2} 45" fill="none" stroke="${C1}" stroke-width="2"/>`; }
      s += `<text x="${X(v) - 6}" y="70" font-size="13">□</text>`;
      return { e: `${a} × ${n} = ${v}`, q: `수직선에서 ${a}씩 ${n}번 뛰어 센 수입니다. □ 안에 알맞은 수는?<br>${svg(W + 5, 78, s)}`, a: S(v), n: v, d: D(a + n, v + a, v - a, v + 10, v - 10) };
    } },
    // 곱이 가장 큰 것 / 작은 것
    (R, L) => {
      const items = []; const seen = new Set();
      while (items.length < 5) { const [a, b] = mulPair(R, L); const v = a * b; if (seen.has(v)) continue; seen.add(v); items.push([`${a} × ${b}`, v]); }
      items.sort((p, q) => q[1] - p[1]); const big = R.chance(.5); if (!big) items.reverse();
      return { e: `${items[0][0]} = ${items[0][1]}, ${items[1][0]} = ${items[1][1]} …<br>가장 ${big ? '큰' : '작은'} 것: ${items[0][0]}`, q: `곱이 가장 ${big ? '큰' : '작은'} 것은?`, a: items[0][0], d: items.slice(1).map(p => p[0]), order: false };
    },
    // □ 안에 알맞은 수
    { min: 3, max: 5, f: (R, L) => {
      const [a, b] = mulPair(R, L); const v = a * b;
      if (R.chance(.5)) return { e: `□ = ${v} ÷ ${a}<br>= ${b}`, q: `${a} × □ = ${v} 에서 □ 안에 알맞은 수는?`, a: S(b), n: b, d: D(b + 1, b - 1, v - a, b + 2, b - 2) };
      return { e: `□ = ${v} ÷ ${b}<br>= ${a}`, q: `□ × ${b} = ${v} 에서 □ 안에 알맞은 수는?`, a: S(a), n: a, d: D(a + 1, a - 1, v - b, a + 10, a - 10, v + b) };
    } },
    // 가장 큰 곱 만들기
    { min: 4, max: 5, f: (R, L) => {
      const ds = R.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 3); let best = 0, worst = 1e9, wrong = 0, bestE = '', worstE = '';
      for (const [p, q, r] of [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]]) { const v = (ds[p] * 10 + ds[q]) * ds[r]; const ex = `${ds[p]}${ds[q]} × ${ds[r]} = ${v}`; if (v > best) { best = v; bestE = ex; } if (v < worst) { worst = v; worstE = ex; } }
      const srt = ds.slice().sort((p, q) => q - p); wrong = (srt[0] * 10 + srt[1]) * srt[2];
      const cards = ds.map(v => `<span style="display:inline-block;border:1.5px solid #333;border-radius:4px;padding:0 7px;margin:0 2px">${v}</span>`).join('');
      const big = L === 4 || R.chance(.6);
      const ans = big ? best : worst;
      return { e: big ? `여러 경우를 계산해 비교<br>${bestE}` : `여러 경우를 계산해 비교<br>${worstE}`, q: `다음 수 카드를 한 번씩만 사용하여 (두 자리 수) × (한 자리 수)를 만들려고 합니다. 만들 수 있는 가장 ${big ? '큰' : '작은'} 곱은?<br>${cards}`, a: S(ans), n: ans, d: D(big ? wrong : (srt[2] * 10 + srt[1]) * srt[0], big ? worst : best, ans + 10, ans - 10, big ? (srt[1] * 10 + srt[2]) * srt[0] : (srt[2] * 10 + srt[0]) * srt[1]) };
    } },
    // 잘못 계산한 곱셈
    { min: 4, max: 5, f: (R, L) => {
      const [x, b] = mulPair(R, L); const c = x + b; const v = x * b;
      return { e: `어떤 수 = ${c} − ${b} = ${x}<br>${x} × ${b} = ${v}`, q: `어떤 수에 ${jN(b, '을', '를')} 곱해야 할 것을 잘못하여 더했더니 ${jN(c, '이', '가')} 되었습니다. 바르게 계산한 값은?`, a: S(v), n: v, d: D(c * b, x, glue(x, b), v + b, v - b, forgotCarry(x, b)) };
    } },
    // □ 안에 들어갈 수 있는 가장 큰 수
    { min: 3, max: 5, f: (R, L) => {
      const a = R.int(12, L === 3 ? 30 : 60), k = R.int(3, 8), lim = a * k + R.int(1, a - 1); const v = Math.floor((lim - 1) / a);
      return { e: `${a} × ${v} = ${a * v} &lt; ${lim}<br>${a} × ${v + 1} = ${a * (v + 1)} &gt; ${lim} → ${v}`, q: `${a} × □ &lt; ${lim} 에서 □ 안에 들어갈 수 있는 가장 큰 한 자리 수는?`, a: S(v), n: v, d: D(v + 1, v - 1, v + 2, v - 2) };
    } },
  ];

  /* ===== 5. 길이와 시간 ===== */
  function clock(h, m, s) {
    let t = `<circle cx="60" cy="60" r="54" fill="#fff" stroke="#333" stroke-width="2.5"/>`;
    for (let i = 0; i < 60; i++) { const a = i * Math.PI / 30, r1 = i % 5 ? 50 : 46; t += `<line x1="${(60 + 53 * Math.sin(a)).toFixed(1)}" y1="${(60 - 53 * Math.cos(a)).toFixed(1)}" x2="${(60 + r1 * Math.sin(a)).toFixed(1)}" y2="${(60 - r1 * Math.cos(a)).toFixed(1)}" stroke="#333" stroke-width="${i % 5 ? 1 : 2}"/>`; }
    for (let i = 1; i <= 12; i++) { const a = i * Math.PI / 6; t += `<text x="${(60 + 37 * Math.sin(a)).toFixed(1)}" y="${(64 - 37 * Math.cos(a)).toFixed(1)}" font-size="11" text-anchor="middle">${i}</text>`; }
    const hand = (deg, len, w, col) => { const a = deg * Math.PI / 180; return `<line x1="60" y1="60" x2="${(60 + len * Math.sin(a)).toFixed(1)}" y2="${(60 - len * Math.cos(a)).toFixed(1)}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/>`; };
    t += hand(((h % 12) + m / 60) * 30, 26, 4.5, '#222') + hand((m + (s || 0) / 60) * 6, 42, 3, '#222');
    if (s != null) t += hand(s * 6, 47, 1.2, '#c0392b');
    t += `<circle cx="60" cy="60" r="3" fill="#222"/>`;
    return svg(120, 120, t);
  }
  const hms = (h, m, s) => `${h}시 ${m}분` + (s != null ? ` ${s}초` : '');
  const tStr = t => { const h = Math.floor(t / 3600), m = Math.floor(t / 60) % 60, s = t % 60; return `${h}시 ${m}분 ${s}초`; };
  const dStr = t => { const h = Math.floor(t / 3600), m = Math.floor(t / 60) % 60, s = t % 60; return (h ? `${h}시간 ` : '') + `${m}분 ${s}초`; };
  const U5 = [
    // cm와 mm
    { min: 1, max: 3, f: (R, L) => {
      const a = R.int(1, L === 1 ? 9 : 30), b = R.int(1, 9); const v = a * 10 + b;
      if (L === 1 || R.chance(.5)) return { e: `${a} cm = ${a * 10} mm<br>${a * 10} + ${b} = ${v}(mm)`, q: `<b>${a} cm ${b} mm</b>는 몇 mm입니까?`, a: S(v), n: v, d: D(a + b, a * 100 + b, Number(`${a}0${b}`) === v ? v + 10 : Number(`${a}0${b}`), v + 1, v - 1, b * 10 + a) };
      const ans = `${a} cm ${b} mm`;
      return { e: `${v} mm = ${a * 10} mm + ${b} mm<br>= ${a} cm ${b} mm`, q: `<b>${v} mm</b>는 몇 cm 몇 mm입니까?`, a: ans, d: [`${v} cm ${b} mm`, `${b} cm ${a} mm`, `${a + 1} cm ${b} mm`, `${Math.floor(v / 100)} cm ${v % 100} mm`, `${a} cm ${b + 1 > 9 ? b - 1 : b + 1} mm`].filter(x => x !== ans), order: false };
    } },
    // km와 m
    { min: 2, max: 5, f: (R, L) => {
      const a = R.int(1, 9), b = L <= 3 ? R.int(1, 9) * 100 + R.int(1, 9) * 10 : R.pick([R.int(1, 99), R.int(101, 999), R.int(1, 9) * 10]); const v = a * 1000 + b;
      const pad = String(b).padStart(3, '0');
      if (R.chance(.5)) return { e: `${a} km = ${a * 1000} m<br>${a * 1000} + ${b} = ${v}(m)`, q: `<b>${a} km ${b} m</b>는 몇 m입니까?`, a: S(v), n: v, d: D(a * 100 + b, Number(`${a}${b}`) === v ? v + 1000 : Number(`${a}${b}`), v + 100, v + 1000, a * 10000 + b, v - 100) };
      const ans = `${a} km ${b} m`;
      return { e: `${v} m = ${a * 1000} m + ${b} m<br>= ${a} km ${b} m`, q: `<b>${a}${pad} m</b>는 몇 km 몇 m입니까?`, a: ans, d: [`${a * 10} km ${b} m`, `${a} km ${b * 10} m`, `${a + 1} km ${b} m`, `${Math.floor(v / 100)} km ${v % 100} m`, `${a} km ${b + 100} m`].filter(x => x !== ans), order: false };
    } },
    // 길이의 덧셈과 뺄셈
    { min: 2, max: 5, f: (R, L) => {
      const km = L >= 4; const big = km ? 1000 : 10, u1 = km ? 'km' : 'cm', u2 = km ? 'm' : 'mm';
      const sub = L >= 3 && R.chance(.5); const regroup = L >= 3;
      let a1, b1, a2, b2;
      do { a1 = R.int(2, 9); a2 = R.int(1, a1 - 1); b1 = R.int(1, big - 1); b2 = R.int(1, big - 1); if (km) { b1 = R.int(1, 99) * 10; b2 = R.int(1, 99) * 10; } }
      while (sub ? ((b1 < b2) !== regroup || b1 === b2) : ((b1 + b2 >= big) !== regroup || b1 + b2 === big));
      const A = a1 * big + b1, B = a2 * big + b2, V = sub ? A - B : A + B;
      const f = v => `${Math.floor(v / big)} ${u1} ${v % big} ${u2}`;
      const op = sub ? '−' : '+';
      const wrong1 = sub ? `${a1 - a2} ${u1} ${Math.abs(b1 - b2)} ${u2}` : `${a1 + a2} ${u1} ${b1 + b2} ${u2}`;
      const wrong2 = sub ? f(V + big) : f(V - big);
      const ans = f(V);
      const lenE = sub ? (regroup ? `1 ${u1} = ${big} ${u2} 받아내림<br>${b1 + big} − ${b2} = ${b1 + big - b2}, ${a1 - 1} − ${a2} = ${a1 - 1 - a2}<br>→ ${ans}` : `${b1} − ${b2} = ${b1 - b2}, ${a1} − ${a2} = ${a1 - a2}<br>→ ${ans}`)
        : (regroup ? `${b1} + ${b2} = ${b1 + b2} ${u2} → 1 ${u1} ${b1 + b2 - big} ${u2}<br>${a1} + ${a2} + 1 = ${a1 + a2 + 1}<br>→ ${ans}` : `${b1} + ${b2} = ${b1 + b2}, ${a1} + ${a2} = ${a1 + a2}<br>→ ${ans}`);
      return { e: lenE, q: `<b>${a1} ${u1} ${b1} ${u2} ${op} ${a2} ${u1} ${b2} ${u2}</b> 의 값은?`, a: ans, d: [wrong1, wrong2, f(V + (km ? 100 : 1)), f(Math.max(0, V - (km ? 100 : 1))), f(sub ? A + B : Math.abs(A - B)), f(V + 2 * big)].filter(x => x !== ans), order: false };
    } },
    // 시계 읽기
    (R, L) => {
      const h = R.int(1, 11); let m = L === 1 ? R.int(1, 11) * 5 : R.int(1, 58); if (L === 2 && m % 5 === 0) m += 2;
      const s = L >= 3 ? R.int(1, 11) * 5 : null;
      const ans = hms(h, m, s); const ds = [hms(h + 1, m, s), hms(h, m + 1 > 59 ? m - 2 : m + 1, s), hms(h, (m + 5) % 60 || 3, s), hms(h - 1 || 12, m, s)];
      if (m % 5 === 0) ds.push(hms(h, m / 5, s)); else ds.push(hms(h, m - 1, s));
      if (s != null) ds.push(hms(h, m, s / 5)), ds.push(hms(h, s, m));
      return { e: `짧은바늘: ${jN(h, '과', '와')} ${h + 1} 사이 → ${h}시<br>긴바늘: ${m}분` + (s != null ? `, 초바늘: ${s}초` : '') + `<br>→ ${ans}`, q: `시계가 나타내는 시각은?<br>${clock(h, m, s)}`, a: ans, d: ds.filter(x => x !== ans), order: false };
    },
    // 분과 초
    (R, L) => {
      if (L === 1) { const a = R.int(2, 5); const v = 60 * a; return { e: `1분 = 60초<br>60 × ${a} = ${v}(초)`, q: `<b>${a}분</b>은 몇 초입니까?`, a: S(v), n: v, d: D(a * 100, a * 10, v + 60, v - 60, a * 6) }; }
      const a = R.int(1, L <= 2 ? 4 : 9), b = R.int(5, 55); const v = 60 * a + b;
      if (L === 2 || R.chance(.5)) return { e: `${a}분 = ${60 * a}초<br>${60 * a} + ${b} = ${v}(초)`, q: `<b>${a}분 ${b}초</b>는 몇 초입니까?`, a: S(v), n: v, d: D(a * 100 + b, a + b, v + 60, v - 60, a * 10 + b, v + 10) };
      if (L >= 4 && R.chance(.5)) { const H = R.int(1, 3), M = R.int(5, 55); const w = 60 * H + M; return { e: `${H}시간 = ${60 * H}분<br>${60 * H} + ${M} = ${w}(분)`, q: `<b>${H}시간 ${M}분</b>은 몇 분입니까?`, a: S(w), n: w, d: D(H * 100 + M, H + M, w + 60, w - 60, H * 10 + M, w + 10) }; }
      const ans = `${a}분 ${b}초`;
      return { e: `${v}초 = ${60 * a}초 + ${b}초<br>= ${a}분 ${b}초`, q: `<b>${v}초</b>는 몇 분 몇 초입니까?`, a: ans, d: [`${Math.floor(v / 100)}분 ${v % 100}초`, `${a + 1}분 ${b}초`, `${a}분 ${b + 10 < 60 ? b + 10 : b - 10}초`, `${a - 1 > 0 ? a - 1 : a + 2}분 ${b}초`, `${a}분 ${60 - b}초`].filter(x => x !== ans), order: false };
    },
    // 시간의 덧셈과 뺄셈
    { min: 2, max: 5, f: (R, L) => {
      const sub = L === 5 && R.chance(.6);
      let h, m, s, dm, ds;
      const ok = () => { if (L === 2) return s + ds < 60 && m + dm < 60; if (L === 3) return s + ds >= 60 && m + dm + 1 < 60; return s + ds >= 60 && m + dm + 1 >= 60; };
      const okSub = () => s < ds && m - 1 < dm && m >= 0;
      do { h = R.int(2, 9); m = R.int(5, 55); s = R.int(5, 55); dm = R.int(5, 50); ds = R.int(5, 55); } while (sub ? !okSub() : !ok());
      const T = 3600 * h + 60 * m + s, dT = 60 * dm + ds;
      if (sub) {
        const V = T - dT; const ans = tStr(V);
        return { e: `초: ${s} − ${ds} → 1분 받아내림, ${s + 60} − ${ds} = ${s + 60 - ds}<br>분: ${m - 1} − ${dm} → ${m - 1 - dm >= 0 ? m - 1 - dm : '1시간 받아내림, ' + (m + 59 - dm)}<br>→ ${ans}`, q: `<b>${tStr(T)} − ${dm}분 ${ds}초</b>는 몇 시 몇 분 몇 초입니까?`, a: ans, d: [tStr(V + 60), tStr(V - 60), `${h}시 ${Math.abs(m - dm)}분 ${ds - s}초`, tStr(T + dT), tStr(V + 3600), tStr(V + 600)].filter(x => x !== ans), order: false };
      }
      const V = T + dT; const ans = tStr(V);
      return { e: `초: ${s} + ${ds} = ${s + ds}` + (s + ds >= 60 ? ` → 1분 ${s + ds - 60}초` : '') + `<br>분: ${m} + ${dm}` + (s + ds >= 60 ? ' + 1' : '') + ` = ${m + dm + (s + ds >= 60 ? 1 : 0)}` + (m + dm + (s + ds >= 60 ? 1 : 0) >= 60 ? ' → 1시간 올림' : '') + `<br>→ ${ans}`, q: `<b>${tStr(T)} + ${dm}분 ${ds}초</b>는 몇 시 몇 분 몇 초입니까?`, a: ans, d: [`${h}시 ${m + dm}분 ${s + ds}초`, tStr(V - 60), tStr(V + 60), tStr(V - 3600) === ans ? tStr(V + 600) : (V >= 3600 * (h + 1) ? tStr(V - 3600) : tStr(V + 3600)), tStr(V + 10), tStr(Math.abs(T - dT))].filter(x => x !== ans), order: false };
    } },
    // 걸린 시간
    { min: 3, max: 5, f: (R, L) => {
      let h1, m1, s1, dur;
      h1 = R.int(1, 9); m1 = R.int(5, 55); s1 = R.int(5, 55); dur = R.int(L === 3 ? 300 : 900, L === 5 ? 5400 : 3000);
      const T1 = 3600 * h1 + 60 * m1 + s1, T2 = T1 + dur;
      const [w1, w2] = R.pick([['책 읽기를', '책을 읽은'], ['숙제를', '숙제를 한'], ['피아노 연습을', '피아노 연습을 한'], ['운동을', '운동을 한']]);
      const ans = dStr(dur);
      const naive = (() => { const m2 = Math.floor(T2 / 60) % 60, s2 = T2 % 60; return `${Math.abs(m2 - m1)}분 ${Math.abs(s2 - s1)}초`; })();
      return { e: `${tStr(T2)} − ${tStr(T1)}<br>= ${ans}`, q: `${w1} 시작한 시각은 <b>${tStr(T1)}</b>이고, 끝낸 시각은 <b>${tStr(T2)}</b>입니다. ${w2} 시간은?`, a: ans, d: [naive, dStr(dur + 60), dStr(Math.max(60, dur - 60)), dStr(dur + 3600), dStr(dur + 40), dStr(dur > 600 ? dur - 600 : dur + 600)].filter(x => x !== ans), order: false };
    } },
    // 알맞은 단위
    { min: 1, max: 3, f: (R) => {
    const T = [['연필의 길이', 15, 'cm'], ['개미의 몸길이', 5, 'mm'], ['교실 문의 높이', 2, 'm'], ['서울에서 부산까지의 거리', 400, 'km'], ['운동장 한 바퀴의 길이', 200, 'm'], ['손톱의 길이', 9, 'mm'], ['책상의 가로', 60, 'cm'], ['마라톤 경기에서 달리는 거리', 42, 'km']];
    const [what, v, u] = R.pick(T); const units = ['mm', 'cm', 'm', 'km'];
    const ds = units.filter(x => x !== u).map(x => `약 ${v} ${x}`); ds.push(`약 ${v * 1000} ${u}`);
    return { e: `${what} → 약 ${v} ${u}가 알맞음`, q: `<b>${what}</b>로 알맞은 것은?`, a: `약 ${v} ${u}`, d: ds, order: false };
  } },
  ];

  /* ===== 6. 분수와 소수 ===== */
  function barFrac(n, k) {
    const W = 240, w = W / n; let s = '';
    for (let i = 0; i < n; i++) s += `<rect x="${5 + i * w}" y="5" width="${w}" height="36" fill="${i < k ? FILL : '#fff'}" stroke="#333" stroke-width="1.5"/>`;
    return svg(W + 10, 46, s);
  }
  function pieFrac(n, k) {
    const c = 55, r = 48; let s = '';
    for (let i = 0; i < n; i++) {
      const t1 = -Math.PI / 2 + i * 2 * Math.PI / n, t2 = t1 + 2 * Math.PI / n;
      s += `<path d="M${c} ${c} L${(c + r * Math.cos(t1)).toFixed(1)} ${(c + r * Math.sin(t1)).toFixed(1)} A${r} ${r} 0 0 1 ${(c + r * Math.cos(t2)).toFixed(1)} ${(c + r * Math.sin(t2)).toFixed(1)} Z" fill="${i < k ? FILL : '#fff'}" stroke="#333" stroke-width="1.5"/>`;
    }
    return svg(110, 110, s);
  }
  const dec = v => CM.num(CM.round(v, 4));
  /* 분수 오답: 진분수만 */
  const fracWrong = (t, n) => { const o = [[n - t, n], [t, n + 1], [t + 1, n], [t - 1, n], [1, n], [t, n - 1], [n - t, n + 1]]; return o.filter(([a, b]) => a >= 1 && a < b && !(a === t && b === n)).map(([a, b]) => fz(a, b)); };
  const U6 = [
    // 색칠한 부분을 분수로
    (R, L) => {
      const n = R.int(L === 1 ? 2 : 3, R.lv(L, [6, 8, 10, 10, 12])); const k = R.int(1, n - 1);
      const pic = (L >= 3 && R.chance(.5)) ? pieFrac(n, k) : barFrac(n, k);
      const not = L >= 3 && R.chance(.5); const t = not ? n - k : k;
      return { e: `전체 ${n}칸 중 색칠${not ? '하지 않은' : '한'} 부분 ${t}칸<br>→ ${fz(t, n)}`, q: `전체를 똑같이 ${ro(n)} 나눈 것입니다. 색칠${not ? '하지 않은' : '한'} 부분을 분수로 나타내면?<br>${pic}`, a: fz(t, n), d: fracWrong(t, n), order: false };
    },
    // 문장제로 분수 나타내기
    { min: 1, max: 3, f: (R, L) => {
      const n = R.int(3, L === 1 ? 6 : 12), k = R.int(1, n - 1); const left = L >= 2 && R.chance(.5);
      const [obj, piece, verb, done] = R.pick([['피자를', '조각', '먹었습니다', '먹은'], ['케이크를', '조각', '먹었습니다', '먹은'], ['색 테이프를', '도막', '사용했습니다', '사용한'], ['초콜릿을', '칸', '먹었습니다', '먹은']]);
      const t = left ? n - k : k;
      return { e: `전체 ${n}${piece} 중 ${left ? `남은 것 ${n} − ${k} = ${t}` : k}${piece}<br>→ ${fz(t, n)}`, q: `${obj} 똑같이 ${n}${piece}으로 나누어 그중 ${k}${piece}을 ${verb}. ${left ? '남은' : done} 부분은 전체의 얼마입니까?`, a: fz(t, n), d: fracWrong(t, n), order: false };
    } },
    // 단위분수의 크기 비교
    (R, L) => {
      const ds = R.sample(L <= 2 ? [2, 3, 4, 5, 6, 7, 8, 9] : [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 20], 5).sort((p, q) => p - q);
      const big = R.chance(.5); const ans = big ? ds[0] : ds[4];
      return { e: `단위분수는 분모가 ${big ? '작을수록 큼' : '클수록 작음'}<br>→ ${fz(1, ans)}`, q: `가장 ${big ? '큰' : '작은'} 분수는?`, a: fz(1, ans), d: ds.filter(v => v !== ans).map(v => fz(1, v)), order: false };
    },
    // 분모가 같은 분수의 크기 비교
    (R, L) => {
      if (L >= 4) {
        const d = R.int(8, 15), lo = R.int(1, d - 6), hi = R.int(lo + 3, d - 1); const c = hi - lo - 1;
        return { e: `${lo} &lt; □ &lt; ${hi}<br>□ = ${lo + 1}, …, ${hi - 1} → ${c}개`, q: `${fz(lo, d)} &lt; ${CM.fr('□', d)} &lt; ${fz(hi, d)} 에서 □ 안에 들어갈 수 있는 자연수는 모두 몇 개입니까?`, a: S(c), n: c, d: D(c + 1, c + 2, c - 1, hi - lo + 1, d - hi) };
      }
      const d = R.int(6, L === 1 ? 9 : 15); const ns = R.sample([...Array(d - 1).keys()].map(v => v + 1), 5).sort((p, q) => p - q);
      const big = R.chance(.5); const ans = big ? ns[4] : ns[0];
      return { e: `분모가 같으면 분자가 ${big ? '클' : '작을'}수록 ${big ? '큼' : '작음'}<br>→ ${fz(ans, d)}`, q: `가장 ${big ? '큰' : '작은'} 분수는?`, a: fz(ans, d), d: ns.filter(v => v !== ans).map(v => fz(v, d)), order: false };
    },
    // 소수 알기
    (R, L) => {
      const t = R.lv(L, [0, 1, 2, 3, 3]) - (R.chance(.3) ? 1 : 0);
      if (t <= 0) { const k = R.int(1, 9); const v = k / 10; return { e: `0.1이 ${k}개 → 0.${k}`, q: `0.1이 ${k}개인 수는?`, a: dec(v), n: v, d: D(k, k * 10, CM.round(v + 0.1), CM.round(v - 0.1), k / 100) }; }
      if (t === 1) { const a = R.int(1, 9), b = R.int(1, 9); const v = a + b / 10; return { e: `${a} + 0.${b} = ${dec(v)}`, q: `${jN(a, '과', '와')} 0.${b}만큼인 수는?`, a: dec(v), n: v, d: D(b + a / 10, a + b / 100, a * 10 + b, CM.round(v + 1), CM.round(v + 0.1)) }; }
      if (t === 2) { const a = R.int(1, 9), b = R.int(1, 9); const v = a * 10 + b; return { e: `${a} → 0.1이 ${a * 10}개, 0.${b} → 0.1이 ${b}개<br>${a * 10} + ${b} = ${v}(개)`, q: `<b>${a}.${b}</b>는 0.1이 몇 개인 수입니까?`, a: S(v), n: v, d: D(a + b, a * 100 + b, b * 10 + a, v + 1, v - 10) }; }
      const a = R.int(1, 15), b = R.int(1, 9); const v = a + b / 10;
      return { e: `1 mm = 0.1 cm, ${b} mm = 0.${b} cm<br>${a} + 0.${b} = ${dec(v)}(cm)`, q: `<b>${a} cm ${b} mm</b>는 몇 cm입니까?`, a: dec(v), n: v, d: D(a * 10 + b, a + b / 100, b + a / 10, CM.round(v + 1), CM.round(v - 0.1)) };
    },
    // 소수의 크기 비교
    { min: 2, max: 5, f: (R, L) => {
      const vals = new Set();
      while (vals.size < 5) { const a = R.int(0, L <= 2 ? 3 : 9), b = R.int(L <= 2 ? 1 : 0, 9); vals.add(a * 10 + b); }
      const arr = [...vals].sort((p, q) => p - q); const big = R.chance(.5); const ans = big ? arr[4] : arr[0];
      if (L >= 4) {
        const ans2 = big ? arr[4] : arr[0];
        return { e: `모두 소수로 바꾸어 비교<br>가장 ${big ? '큰' : '작은'} 수: ${dec(ans2 / 10)}`, q: `다음 중 가장 ${big ? '큰' : '작은'} 수는?`, a: R.chance(.4) && ans2 % 10 ? `0.1이 ${ans2}개인 수` : dec(ans2 / 10), d: arr.filter(v => v !== ans2).map(v => R.chance(.5) && v % 10 ? `0.1이 ${v}개인 수` : dec(v / 10)), order: false };
      }
      return { e: `자연수 부분부터 비교, 같으면 소수 첫째 자리 비교<br>→ ${dec(ans / 10)}`, q: `가장 ${big ? '큰' : '작은'} 소수는?`, a: dec(ans / 10), d: arr.filter(v => v !== ans).map(v => dec(v / 10)), order: false };
    } },
    // 수직선의 소수
    { min: 2, max: 5, f: (R, L) => {
      const a = L <= 3 ? 0 : R.int(1, 8), k = R.int(1, 9); const v = a + k / 10;
      const W = 270, X = t => 15 + t * 24; let s = `<line x1="5" y1="40" x2="${W}" y2="40" stroke="#333"/>`;
      for (let i = 0; i <= 10; i++) s += `<line x1="${X(i)}" y1="${i % 5 ? 35 : 31}" x2="${X(i)}" y2="${i % 5 ? 45 : 49}" stroke="#333"/>`;
      s += `<text x="${X(0) - 4}" y="64" font-size="13">${a}</text><text x="${X(10) - 4}" y="64" font-size="13">${a + 1}</text>`;
      s += `<polygon points="${X(k)},34 ${X(k) - 6},20 ${X(k) + 6},20" fill="#c0392b"/>`;
      return { e: `${jN(a, '과', '와')} ${a + 1} 사이를 10칸 → 한 칸 0.1<br>${a}에서 ${k}칸 → ${dec(v)}`, q: `수직선에서 ▼가 나타내는 수는?<br>${svg(W + 5, 70, s)}`, a: dec(v), n: v, d: D(a + k, CM.round(a + (10 - k) / 10), CM.round(v + 0.1), CM.round(v - 0.1), a + k / 100, CM.round(v + 1)) };
    } },
    // 단위분수 □ 문제
    { min: 4, max: 5, f: (R, L) => {
      if (L === 5 && R.chance(.5)) { const m = R.int(2, 6), k = R.int(m + 3, 14); const c = k - m - 1; return { e: `분자가 1이면 분모가 작을수록 큼<br>${m} &lt; □ &lt; ${k} → ${c}개`, q: `${fz(1, k)} &lt; ${CM.fr(1, '□')} &lt; ${fz(1, m)} 에서 □ 안에 들어갈 수 있는 자연수는 모두 몇 개입니까?`, a: S(c), n: c, d: D(c + 1, c + 2, c - 1, k - m + 1, k) }; }
      const k = R.int(4, 12); const c = k - 2;
      return { e: `분모가 ${k}보다 작아야 함<br>□ = 2, …, ${k - 1} → ${c}개`, q: `${CM.fr(1, '□')} &gt; ${fz(1, k)} 에서 □ 안에 들어갈 수 있는 자연수 중 1보다 큰 수는 모두 몇 개입니까?`, a: S(c), n: c, d: D(c + 1, c - 1, k, c + 2, 12 - k + 1 === c ? c + 3 : 12 - k + 1) };
    } },
  ];

  /* 💡 팁(t): 생성 함수마다 핵심 공식·요령 (문제 종류에 따라 함수로 고를 수 있음) */
  function addTips(U, tips) {
    if (tips.length !== U.length) throw new Error('팁 개수 불일치');
    U.forEach((g, i) => {
      const tp = tips[i]; const f0 = typeof g === 'function' ? g : g.f;
      const nf = (R, L) => { const it = f0(R, L); if (!it.t) it.t = typeof tp === 'function' ? tp(it, L) : tp; return it; };
      U[i] = typeof g === 'function' ? nf : { ...g, f: nf };
    });
  }
  const FR = CM.fr;
  addTips(U1, [
    '같은 자리끼리 더하고, 합이 10이 넘으면 윗자리로 받아올림',
    '같은 자리끼리 빼고, 모자라면 윗자리에서 10을 받아내림',
    it => (it.q.includes('모두') ? '"모두 몇" → 덧셈' : '"남은 수, 더 많은 수" → 뺄셈'),
    '몇백은 몇백끼리, 몇십은 몇십끼리 계산',
    '각각 계산한 뒤 크기를 비교',
    it => (it.q.startsWith('□ −') ? '□ − ● = ▲ → □ = ▲ + ●' : it.q.startsWith('□') ? '□ + ● = ▲ → □ = ▲ − ●' : '▲ − □ = ● → □ = ▲ − ●'),
    '가장 큰 수: 큰 숫자부터 / 가장 작은 수: 작은 숫자부터 (0은 맨 앞에 못 옴)',
    '거꾸로 계산해 어떤 수를 먼저 구한 뒤 바르게 계산',
  ]);
  addTips(U2, [
    '선분: 양 끝이 있음 / 반직선: 한쪽으로 끝없음 / 직선: 양쪽으로 끝없음',
    '삼각형: 변·꼭짓점·각 3개씩 / 사각형: 4개씩',
    '직사각형·정사각형: 직각 4개 / 직각삼각형: 직각 1개',
    it => (it.q.includes('정사각형') ? '(정사각형 네 변의 합) = (한 변) × 4' : '(직사각형 네 변의 합) = ((가로) + (세로)) × 2'),
    '긴바늘이 12를 가리킬 때 3시, 9시가 직각',
    '정사각형은 직사각형이지만, 직사각형이 모두 정사각형은 아님',
    it => (it.q.includes('반직선') ? '(반직선 수) = (점 수) × (점 수 − 1)' : '(선분 수) = (점 수) × (점 수 − 1) ÷ 2'),
    '작은 칸 1개짜리, 2개짜리, 3개짜리 … 차례로 세기',
    '(직사각형 네 변의 합) = ((가로) + (세로)) × 2',
  ]);
  addTips(U3, [
    '몫은 곱셈구구로: (나누는 수) × □ = (나뉠 수)',
    '● × ■ = ▲ ↔ ▲ ÷ ● = ■, ▲ ÷ ■ = ●',
    '똑같이 나누기: (전체) ÷ (나누는 사람 수) = (한 명 몫)',
    '묶어 세기: (전체) ÷ (한 묶음의 수) = (묶음 수)',
    '그림을 묶음으로 나누어 세어 보기',
    '▲ ÷ ● = ■ → ● × ■ = ▲',
    '곱셈구구로 몫을 구한 뒤 비교',
    '잘못 계산한 식을 거꾸로 풀어 어떤 수부터 구하기',
    '전체 개수(곱셈) → 똑같이 나누기(나눗셈)',
  ]);
  addTips(U4, [
    '(몇십몇) × (몇) = (몇십) × (몇) + (몇) × (몇)',
    '"■씩 ●묶음" → ■ × ●',
    '■씩 ●번 뛰어 세기 = ■ × ●',
    '각각 곱을 구한 뒤 비교',
    '● × □ = ▲ → □ = ▲ ÷ ●',
    '큰 수를 어느 자리에 놓을지 여러 경우를 곱해 비교',
    '잘못 계산한 식을 거꾸로 풀어 어떤 수부터 구하기',
    '□에 수를 넣어 곱이 넘지 않는 가장 큰 수 찾기',
  ]);
  addTips(U5, [
    '1 cm = 10 mm',
    '1 km = 1000 m',
    it => (it.q.includes('km') ? '같은 단위끼리 계산, 1 km = 1000 m' : '같은 단위끼리 계산, 1 cm = 10 mm'),
    '짧은바늘 → 시, 긴바늘 → 분(작은 눈금 1칸 = 1분), 초바늘 → 초',
    '1분 = 60초, 1시간 = 60분',
    '시·분·초끼리 계산, 60초 = 1분, 60분 = 1시간',
    '(걸린 시간) = (끝난 시각) − (시작한 시각)',
    'mm &lt; cm &lt; m &lt; km 순으로 길어짐',
  ]);
  addTips(U6, [
    `(분수) = ${FR('(색칠한 부분 수)', '(전체 수)')}`,
    `(분수) = ${FR('(부분의 수)', '(전체의 수)')}`,
    `${FR(1, '■')}: 분모가 작을수록 큰 수`,
    '분모가 같으면 분자가 클수록 큰 수',
    '0.1이 ■개 = 0.■,  1 mm = 0.1 cm',
    '자연수 부분 → 소수 첫째 자리 순서로 비교',
    '먼저 수직선 한 칸의 크기를 구하기',
    `${FR(1, '■')}: 분모가 작을수록 큼`,
  ]);

  CM.register('g03', { name: '초3', label: '예비초3 (3-1 예습)', units: [
    { name: '덧셈과 뺄셈', gens: U1 },
    { name: '평면도형', gens: U2 },
    { name: '나눗셈', gens: U3 },
    { name: '곱셈', gens: U4 },
    { name: '길이와 시간', gens: U5 },
    { name: '분수와 소수', gens: U6 },
  ] });
})();
