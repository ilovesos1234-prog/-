/* 예비초4 → 초4-1 (2022 개정) */
(function () {
  const { svg } = CM;
  const comma = v => { const t = String(Math.round(v)); return v >= 10000 ? t.replace(/\B(?=(\d{3})+(?!\d))/g, ',') : t; };
  const S = v => String(v);
  const D = (...xs) => xs.filter(v => Number.isFinite(v) && v >= 0).map(v => String(CM.round(v)));
  const Dp = (...xs) => D(...xs.filter(v => v > 0));
  const DC = (...xs) => xs.filter(v => Number.isSafeInteger(v) && v >= 0).map(v => comma(v));
  const C1 = '#5E7D1B', FILL = '#cfe3a0';
  /* 수 뒤 조사 */
  const lastD = n => +String(n).replace(/[^0-9]/g, '').slice(-1);
  const hasBN = n => [0, 1, 3, 6, 7, 8].includes(lastD(n));
  const jN = (n, a, b) => n + (hasBN(n) ? a : b);
  const ro = n => n + ([0, 3, 6].includes(lastD(n)) ? '으로' : '로');
  /* 한글 낱말 뒤 조사 */
  const hasBK = s => { const c = s.charCodeAt(s.length - 1); return c >= 0xAC00 && c <= 0xD7A3 && (c - 0xAC00) % 28 !== 0; };
  const jK = (s, a, b) => s + (hasBK(s) ? a : b);
  const card = v => `<span style="display:inline-block;border:1.5px solid #333;border-radius:4px;padding:0 7px;margin:0 2px">${v}</span>`;

  /* ---------- 큰 수 도구 ---------- */
  const DG = ['', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'];
  function read4(n) { let s = ''; const u = ['천', '백', '십', '']; const d = String(n).padStart(4, '0'); for (let i = 0; i < 4; i++) { const k = +d[i]; if (!k) continue; s += (k === 1 && i < 3 ? '' : DG[k]) + u[i]; } return s; }
  function korNum(n) { if (n === 0) return '영'; const units = ['', '만', '억', '조']; const parts = []; let i = 0; while (n > 0) { const g = n % 10000; if (g) { let r = read4(g); if (i === 1 && g === 1) r = ''; parts.unshift(r + units[i]); } n = Math.floor(n / 10000); i++; } return parts.join(' '); }
  /* 만 단위로 끊어 쓰기: 325000000 → 3억 2500만 */
  function mixKo(n) { const parts = []; const units = ['', '만', '억', '조']; let i = 0; while (n > 0) { const g = n % 10000; if (g) parts.unshift(g + units[i]); n = Math.floor(n / 10000); i++; } return parts.join(' '); }
  const PLACE = ['일', '십', '백', '천', '만', '십만', '백만', '천만', '억', '십억', '백억', '천억', '조', '십조', '백조', '천조'];
  function randNum(R, len, zeroP = 0.3) { let s = String(R.int(1, 9)); for (let i = 1; i < len; i++) s += R.chance(zeroP) ? '0' : String(R.int(1, 9)); return s; }
  const lenOf = (R, L) => R.lv(L, [5, R.int(6, 7), 8, R.int(9, 12), R.int(13, 14)]);
  /* 자리를 잘못 쓴 수: 0 하나 넣기/빼기, 이웃 숫자 바꾸기 */
  function variants(R, s) {
    const out = new Set();
    for (let t = 0; t < 60 && out.size < 6; t++) {
      const k = R.int(0, 2); let v = s;
      if (k === 0) { const p = R.int(1, s.length - 1); v = s.slice(0, p) + '0' + s.slice(p); }
      if (k === 1) { const zs = [...s].map((c, i) => (c === '0' && i > 0 ? i : -1)).filter(i => i > 0); if (!zs.length) continue; const p = R.pick(zs); v = s.slice(0, p) + s.slice(p + 1); }
      if (k === 2) { const p = R.int(1, s.length - 2); if (s[p] === s[p + 1]) continue; v = s.slice(0, p) + s[p + 1] + s[p] + s.slice(p + 2); }
      if (v !== s && v[0] !== '0') out.add(v);
    }
    return [...out];
  }

  /* ===== 1. 큰 수 ===== */
  const U1 = [
    // 만 알기
    { min: 1, max: 2, f: (R) => {
      const T = R.pick([['1000이 10개인 수는?', 10000, '1000 × 10 = 10000'], ['9000보다 1000만큼 더 큰 수는?', 10000, '9000 + 1000 = 10000'], ['9990보다 10만큼 더 큰 수는?', 10000, '9990 + 10 = 10000'], ['9999보다 1만큼 더 큰 수는?', 10000, '9999 + 1 = 10000'], ['10000은 9000보다 얼마만큼 더 큰 수입니까?', 1000, '10000 − 9000 = 1000'], ['10000은 9900보다 얼마만큼 더 큰 수입니까?', 100, '10000 − 9900 = 100'], ['10000은 9990보다 얼마만큼 더 큰 수입니까?', 10, '10000 − 9990 = 10'], ['10000이 10개인 수는?', 100000, '10000 × 10 = 100000 (십만)'], ['1000이 100개인 수는?', 100000, '1000 × 100 = 100000 (십만)']]);
      const v = T[1];
      return { q: T[0], a: comma(v), n: v, d: [1, 10, 100, 1000, 10000, 100000, 1000000].filter(x => x !== v).map(comma), e: T[2] };
    } },
    // 자릿값
    (R, L) => {
      const len = lenOf(R, L); const s = randNum(R, len, 0.15);
      const cnt = {}; [...s].forEach(c => cnt[c] = (cnt[c] || 0) + 1);
      const ps = [...Array(len).keys()].filter(p => { const c = s[len - 1 - p]; return c !== '0' && cnt[c] === 1 && p >= 2; });
      if (!ps.length) return U1[1](R, L);
      const p = R.pick(ps); const d = +s[len - 1 - p];
      const n = Number(s);
      if (R.chance(.35)) {
        const others = [...new Set([...s].map(Number).filter(x => x !== d))];
        const extra = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].filter(x => x !== d && !others.includes(x));
        return { q: `<b>${comma(n)}</b>에서 ${PLACE[p]}의 자리 숫자는?`, a: S(d), d: R.shuffle(others).concat(R.shuffle(extra)).map(S), order: false, e: `오른쪽에서 ${p + 1}번째 자리가 ${PLACE[p]}의 자리<br>→ ${d}` };
      }
      const v = d * 10 ** p;
      return { q: `<b>${comma(n)}</b>에서 숫자 ${jN(d, '이', '가')} 나타내는 값은?`, a: comma(v), n: v, fmt: comma, d: DC(v * 10, v / 10, v * 100, v / 100, d, v * 1000), e: `${jN(d, "은", "는")} ${PLACE[p]}의 자리 숫자<br>→ ${comma(v)}` };
    },
    // 수로 쓰기 / 읽기
    (R, L) => {
      const len = lenOf(R, L); const s = randNum(R, len, 0.35); const n = Number(s);
      const vs = variants(R, s);
      if (vs.length < 4) return U1[2](R, L);
      const k = korNum(n);
      const e = `만 단위로 끊어 읽기<br>${mixKo(n)} → ${comma(n)}`;
      if (R.chance(.5)) return { q: `<b>${k}</b>${hasBK(k) ? '을' : '를'} 수로 바르게 나타낸 것은?`, a: comma(n), d: vs.map(v => comma(Number(v))), order: false, e };
      return { q: `<b>${comma(n)}</b>${hasBN(n) ? '을' : '를'} 바르게 읽은 것은?`, a: k, d: vs.map(v => korNum(Number(v))), order: false, e: `만 단위로 끊기: ${mixKo(n)}<br>→ ${k}` };
    },
    // 뛰어 세기
    (R, L) => {
      const STEP = { 1000: '1000', 10000: '10000', 100000: '10만', 1000000: '100만', 10000000: '1000만', 100000000: '1억', 1000000000: '10억', 10000000000: '100억', 100000000000: '1000억', 1000000000000: '1조', 10000000000000: '10조' };
      if (L === 5 && R.chance(.4)) { const b = R.int(2, 9) * 10 ** R.int(4, 7); const kk = R.int(2, 3); const v = b * 10 ** kk; return { q: `${comma(b)}에서 10배씩 ${kk}번 뛰어 센 수는?`, a: comma(v), n: v, fmt: comma, d: DC(v * 10, v / 10, b + 10 * kk, b * 10 * kk, v * 100), e: `10배씩 ${kk}번 → 뒤에 0을 ${kk}개 붙임<br>${comma(b)} → ${comma(v)}` }; }
      const step = R.pick(R.lv(L, [[1000, 10000], [10000, 100000], [100000, 1000000, 10000000], [100000000, 1000000000, 10000000000], [100000000000, 1000000000000, 10000000000000]]));
      const k = R.int(2, L <= 2 ? 4 : 6); const st = Number(randNum(R, String(step).length + 1, 0.3));
      const v = st + k * step;
      return { q: `${comma(st)}에서 ${STEP[step]}씩 ${k}번 뛰어 센 수는?`, a: comma(v), n: v, fmt: comma, d: DC(st + (k + 1) * step, st + (k - 1) * step, st + k * step / 10, st + k * step * 10, v + step * 2), e: `${STEP[step]} × ${k} = ${comma(k * step)}<br>${comma(st)} + ${comma(k * step)} = ${comma(v)}` };
    },
    // 크기 비교
    (R, L) => {
      const len = lenOf(R, L); const base = randNum(R, len, 0.2); const vals = new Set();
      const zero4 = L >= 4 && R.chance(.6);
      while (vals.size < 5) { const p = R.int(1, Math.min(4, len - 5)); const arr = [...base]; arr[p] = String(R.int(0, 9)); if (R.chance(.5)) arr[R.int(p, len - 1)] = String(R.int(0, 9)); if (zero4) { for (let i = len - 4; i < len; i++) arr[i] = '0'; } vals.add(Number(arr.join(''))); }
      const sorted = [...vals].sort((p, q) => p - q); const big = R.chance(.5); const ans = big ? sorted[4] : sorted[0];
      const mixed = new Set(zero4 ? R.sample(sorted, 2) : []);
      const show = v => (mixed.has(v) ? mixKo(v) : comma(v));
      return { q: `가장 ${big ? '큰' : '작은'} 수는?`, a: show(ans), d: sorted.filter(v => v !== ans).map(show), order: false, e: `자리 수가 같으면 높은 자리부터 비교<br>가장 ${big ? '큰' : '작은'} 수: ${comma(ans)}` };
    },
    // 수의 구성
    (R, L) => {
      if (L <= 2) {
        const c = [R.int(1, 9), R.int(0, 9), R.int(0, 9), R.int(0, 9), R.int(1, 9)]; if (!c[1] && !c[2] && !c[3]) c[2] = R.int(1, 9);
        const v = c[0] * 10000 + c[1] * 1000 + c[2] * 100 + c[3] * 10 + c[4];
        const parts = [['10000', c[0], 10000], ['1000', c[1], 1000], ['100', c[2], 100], ['10', c[3], 10], ['1', c[4], 1]].filter(t => t[1]);
        const txt = parts.map(t => `${t[0]}이 ${t[1]}개`).join(', ');
        const skip = Number(c.filter(x => x).join(''));
        return { q: `${txt}인 수는?`, a: comma(v), n: v, fmt: comma, d: DC(skip === v ? v + 10000 : skip, v + 1000, v * 10, v - 1000, v + 100), e: `${parts.map(t => comma(t[1] * t[2])).join(' + ')}<br>= ${comma(v)}` };
      }
      if (L === 3) {
        const N = R.int(1001, 9999); const v = N * 10000;
        return { q: `만이 ${N}개인 수는?`, a: comma(v), n: v, fmt: comma, d: DC(v / 10, v * 10, v / 100, N * 100000 + 10000, v + 10000), e: `${N}만 = ${N} 뒤에 0을 4개<br>= ${comma(v)}` };
      }
      const five = L === 5;
      const bigU = five ? 1e12 : 1e8, bigN = five ? '1조가' : '1억이';
      const mid = five ? ['1억', 1e8] : ['만', 1e4], lo = five ? ['만', 1e4] : ['1', 1];
      const a = R.int(2, 9), b = R.int(100, 9999), c = R.int(1, 9999);
      const v = a * bigU + b * mid[1] + c * lo[1];
      return { q: `${bigN} ${a}개, ${mid[0]}이 ${b}개, ${lo[0]}이 ${c}개인 수는?`, a: comma(v), n: v, fmt: comma, d: DC(a * bigU * 10 + b * mid[1] + c * lo[1], a * bigU + b * mid[1] * 10 + c * lo[1], a * bigU + b * mid[1] + c * lo[1] * 10, a * bigU / 10 + b * mid[1] + c * lo[1], v + mid[1]), e: `${mixKo(v)}<br>= ${comma(v)}` };
    },
    // □ 안에 들어갈 수 있는 숫자
    { min: 3, max: 5, f: (R, L) => {
      const len = L === 3 ? 6 : L === 4 ? 8 : 10;
      for (let tries = 0; tries < 80; tries++) {
        const A = [...randNum(R, len, 0.2)]; const p = R.int(1, Math.min(3, len - 2)); const B = A.slice();
        B[p] = String(R.int(1, 8)); for (let i = p + 1; i < len; i++) B[i] = String(R.int(0, 9));
        const big = R.chance(.5); let c = 0; const ok = [];
        for (let x = 0; x <= 9; x++) { const AA = A.slice(); AA[p] = String(x); const va = Number(AA.join('')), vb = Number(B.join('')); if (big ? va > vb : va < vb) { c++; ok.push(x); } }
        if (c < 2 || c > 8) continue;
        const As = A.slice(); As[p] = '□';
        const fmt = arr => arr.join('').replace(/\B(?=([0-9□]{3})+(?![0-9□]))/g, ',');
        return { q: `0부터 9까지의 숫자 중 □ 안에 들어갈 수 있는 숫자는 모두 몇 개입니까?<br><b>${fmt(As)} ${big ? '&gt;' : '&lt;'} ${fmt(B)}</b>`, a: S(c), n: c, d: D(c + 1, c - 1, 10 - c, c + 2, c - 2), e: `□ 자리를 ${jN(B[p], '과', '와')} 비교, 같을 때는 아랫자리 비교<br>□ = ${ok.join(', ')} → ${c}개` };
      }
      return U1[1](R, L);
    } },
    // 돈 세기
    { min: 1, max: 3, f: (R, L) => {
      const a = R.int(1, 9), b = R.int(1, L === 3 ? 25 : 9), c = R.int(1, L === 1 ? 9 : 30); const v = a * 10000 + b * 1000 + c * 100;
      return { q: `만 원짜리 지폐 ${a}장, 천 원짜리 지폐 ${b}장, 백 원짜리 동전 ${c}개는 모두 얼마입니까? (단위: 원)`, a: comma(v), n: v, fmt: comma, d: DC(a * 10000 + b * 100 + c * 1000, a * 1000 + b * 10000 + c * 100, v + 1000, v + 10000, v + 100), e: `${comma(a * 10000)} + ${comma(b * 1000)} + ${comma(c * 100)}<br>= ${comma(v)}(원)` };
    } },
    // 수 카드로 가장 큰 수 / 작은 수
    { min: 4, max: 5, f: (R, L) => {
      const k = L === 4 ? 6 : 8; let ds; do { ds = R.sample([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], k); } while (!ds.includes(0));
      const desc = ds.slice().sort((p, q) => q - p), asc = ds.slice().sort((p, q) => p - q);
      const big = R.chance(.5);
      const arr = big ? desc : (() => { const a2 = asc.slice(); a2[0] = asc[1]; a2[1] = 0; return a2; })();
      const v = Number(arr.join(''));
      const sw = []; for (let i = 0; i < k - 1; i++) { const b2 = arr.slice(); [b2[i], b2[i + 1]] = [b2[i + 1], b2[i]]; if (b2[0] !== 0) sw.push(Number(b2.join(''))); }
      if (!big) sw.push(Number(asc.slice(1).join('')) * 10);
      const dds = DC(...R.shuffle(sw.filter(x => x !== v)).slice(0, 6));
      return { q: `다음 수 카드 ${k}장을 한 번씩만 사용하여 만들 수 있는 ${k === 6 ? '여섯' : '여덟'} 자리 수 중에서 가장 ${big ? '큰' : '작은'} 수는?<br>${ds.map(card).join('')}`, a: comma(v), d: dds, order: false, e: big ? `큰 숫자부터 차례로 놓기<br>→ ${comma(v)}` : `0은 맨 앞에 올 수 없으므로 둘째 자리에<br>→ ${comma(v)}` };
    } },
  ];

  /* ===== 2. 각도 ===== */
  const deg = v => `${v}°`;
  function protractor(th, flip) {
    const cx = 135, cy = 128, r = 112; let s = `<path d="M${cx - r} ${cy} A${r} ${r} 0 0 1 ${cx + r} ${cy} Z" fill="#f6f9ee" stroke="#555"/>`;
    for (let t = 0; t <= 180; t += 5) {
      const a = t * Math.PI / 180, c = Math.cos(a), sn = Math.sin(a); const r1 = t % 10 ? r - 6 : r - 11;
      s += `<line x1="${(cx + r * c).toFixed(1)}" y1="${(cy - r * sn).toFixed(1)}" x2="${(cx + r1 * c).toFixed(1)}" y2="${(cy - r1 * sn).toFixed(1)}" stroke="#555"/>`;
      if (t % 20 === 0) { s += `<text x="${(cx + (r - 21) * c).toFixed(1)}" y="${(cy - (r - 21) * sn + 3).toFixed(1)}" font-size="8" text-anchor="middle" fill="#333">${180 - t}</text>`; s += `<text x="${(cx + (r - 36) * c).toFixed(1)}" y="${(cy - (r - 36) * sn + 3).toFixed(1)}" font-size="8" text-anchor="middle" fill="#c0392b">${t}</text>`; }
    }
    const ray = a => { const t = a * Math.PI / 180; return `<line x1="${cx}" y1="${cy}" x2="${(cx + 128 * Math.cos(t)).toFixed(1)}" y2="${(cy - 128 * Math.sin(t)).toFixed(1)}" stroke="${C1}" stroke-width="2.5"/>`; };
    s += flip ? ray(180) + ray(180 - th) : ray(0) + ray(th);
    s += `<circle cx="${cx}" cy="${cy}" r="3" fill="#222"/>`;
    return svg(270, 140, s);
  }
  function triSvg(A, B, labels, ext) {
    const a = A * Math.PI / 180, b = B * Math.PI / 180; const ac = Math.sin(b) / Math.sin(a + b);
    let P = [[0, 0], [1, 0], [ac * Math.cos(a), ac * Math.sin(a)]];
    if (ext) P.push([1.45, 0]);
    const xs = P.map(p => p[0]), ys = P.map(p => p[1]); const mnx = Math.min(...xs), mxx = Math.max(...xs), mxy = Math.max(...ys);
    const sc = Math.min(220 / (mxx - mnx), 110 / mxy);
    P = P.map(([x, y]) => [20 + (x - mnx) * sc, 135 - y * sc]);
    const g = [(P[0][0] + P[1][0] + P[2][0]) / 3, (P[0][1] + P[1][1] + P[2][1]) / 3];
    let s = `<polygon points="${P.slice(0, 3).map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}" fill="${FILL}" stroke="#333" stroke-width="2"/>`;
    if (ext) s += `<line x1="${P[1][0].toFixed(1)}" y1="${P[1][1].toFixed(1)}" x2="${P[3][0].toFixed(1)}" y2="${P[3][1].toFixed(1)}" stroke="#333" stroke-width="2"/><text x="${(P[1][0] + 12).toFixed(1)}" y="${(P[1][1] - 6).toFixed(1)}" font-size="13">□</text>`;
    P.slice(0, 3).forEach((p, i) => { if (!labels[i]) return; const dx = g[0] - p[0], dy = g[1] - p[1], L = Math.hypot(dx, dy); s += `<text x="${(p[0] + dx / L * 30 - 10).toFixed(1)}" y="${(p[1] + dy / L * 30 + 4).toFixed(1)}" font-size="12">${labels[i]}</text>`; });
    return svg(262, 145, s);
  }
  function lineAngles(parts, ask) {
    const cx = 130, cy = 95; let s = `<line x1="10" y1="${cy}" x2="250" y2="${cy}" stroke="#333" stroke-width="2"/>`;
    let acc = 0;
    parts.forEach((p, i) => {
      if (i < parts.length - 1) { const t = (acc + p) * Math.PI / 180; s += `<line x1="${cx}" y1="${cy}" x2="${(cx + 95 * Math.cos(t)).toFixed(1)}" y2="${(cy - 95 * Math.sin(t)).toFixed(1)}" stroke="${C1}" stroke-width="2"/>`; }
      const m = (acc + p / 2) * Math.PI / 180; const rr = p < 40 ? 66 : 42;
      s += `<text x="${(cx + rr * Math.cos(m) - 10).toFixed(1)}" y="${(cy - rr * Math.sin(m) + 4).toFixed(1)}" font-size="12">${i === ask ? '□' : p + '°'}</text>`;
      acc += p;
    });
    s += `<circle cx="${cx}" cy="${cy}" r="3" fill="#222"/>`;
    return svg(260, 105, s);
  }
  function clock(h, m) {
    let t = `<circle cx="60" cy="60" r="54" fill="#fff" stroke="#333" stroke-width="2.5"/>`;
    for (let i = 0; i < 60; i++) { const a = i * Math.PI / 30, r1 = i % 5 ? 50 : 46; t += `<line x1="${(60 + 53 * Math.sin(a)).toFixed(1)}" y1="${(60 - 53 * Math.cos(a)).toFixed(1)}" x2="${(60 + r1 * Math.sin(a)).toFixed(1)}" y2="${(60 - r1 * Math.cos(a)).toFixed(1)}" stroke="#333" stroke-width="${i % 5 ? 1 : 2}"/>`; }
    for (let i = 1; i <= 12; i++) { const a = i * Math.PI / 6; t += `<text x="${(60 + 37 * Math.sin(a)).toFixed(1)}" y="${(64 - 37 * Math.cos(a)).toFixed(1)}" font-size="11" text-anchor="middle">${i}</text>`; }
    const hand = (dg, len, w) => { const a = dg * Math.PI / 180; return `<line x1="60" y1="60" x2="${(60 + len * Math.sin(a)).toFixed(1)}" y2="${(60 - len * Math.cos(a)).toFixed(1)}" stroke="#222" stroke-width="${w}" stroke-linecap="round"/>`; };
    t += hand(((h % 12) + m / 60) * 30, 26, 4.5) + hand(m * 6, 42, 3) + `<circle cx="60" cy="60" r="3" fill="#222"/>`;
    return svg(120, 120, t);
  }
  const degD = (ans, ...xs) => [...new Set(xs.filter(v => Number.isInteger(v) && v > 0 && v !== ans && v <= 360))].map(deg);
  const U2 = [
    // 예각·둔각
    (R, L) => {
      const kind = R.pick(['예각', '둔각']);
      const ac = () => R.int(1, 17) * 5, ob = () => R.int(19, 35) * 5;
      if (L >= 3 && R.chance(.5)) {
        const list = new Set(); while (list.size < 6) list.add(R.chance(.5) ? ac() : ob()); list.add(90); list.add(180);
        const arr = R.shuffle([...list]); const hit = arr.filter(v => kind === '예각' ? v < 90 : v > 90 && v < 180); const c = hit.length;
        return { q: `다음 각 중에서 ${kind}은 모두 몇 개입니까?<br><b>${arr.map(deg).join(', ')}</b>`, a: S(c), n: c, d: D(c + 1, c - 1, c + 2, arr.length - c, c - 2), e: `${kind === '예각' ? '0°보다 크고 90°보다 작은 각' : '90°보다 크고 180°보다 작은 각'}<br>${hit.map(deg).join(', ')} → ${c}개` };
      }
      const ans = kind === '예각' ? ac() : ob();
      const pool = new Set([90, 180]); while (pool.size < 6) pool.add(kind === '예각' ? ob() : ac());
      return { q: `다음 중 ${kind}인 것은?`, a: deg(ans), d: [...pool].filter(v => v !== ans).map(deg), order: false, e: `${kind === '예각' ? '0° &lt; 예각 &lt; 90°' : '90° &lt; 둔각 &lt; 180°'}<br>→ ${deg(ans)}` };
    },
    // 각도기로 재기
    { min: 1, max: 3, f: (R, L) => {
      let th; do { th = L === 1 ? R.int(2, 16) * 10 : R.int(4, 32) * 5; } while (th === 90);
      const flip = R.chance(.5);
      return { q: `각도기로 잰 각의 크기는 몇 도입니까?<br>${protractor(th, flip)}`, a: deg(th), d: degD(th, 180 - th, th + 10, th - 10, th + 5, th - 5, th + 20), order: false, e: `${flip ? '왼쪽' : '오른쪽'} 변이 0°에 맞춰진 ${flip ? '바깥쪽(검은)' : '안쪽(빨간)'} 눈금을 읽음<br>→ ${deg(th)} (${th < 90 ? '예각' : '둔각'})` };
    } },
    // 각도의 합과 차
    (R, L) => {
      const st = L === 1 ? 10 : L === 2 ? 5 : 1;
      const a = R.int(Math.ceil(25 / st), Math.floor(150 / st)) * st; let b = R.int(Math.ceil(15 / st), Math.floor(120 / st)) * st;
      if (L >= 4) { const c = R.int(15, 70); const v = a + b - c; if (v <= 0) return U2[2](R, L); return { q: `<b>${deg(a)} + ${deg(b)} − ${deg(c)}</b>는 몇 도입니까?`, a: deg(v), d: degD(v, a + b + c, a - b + c, v + 10, v - 10, v + 1, v - 1), e: `${a} + ${b} = ${a + b}<br>${a + b} − ${c} = ${v} → ${deg(v)}` }; }
      if (R.chance(.5)) { const v = a + b; return { q: `<b>${deg(a)} + ${deg(b)}</b>는 몇 도입니까?`, a: deg(v), d: degD(v, Math.abs(a - b), v + 10, v - 10, v + 100, v - 100, v + 5), e: `${a} + ${b} = ${v}<br>→ ${deg(v)}` }; }
      if (b === a) b = a - st; const [x, y] = a > b ? [a, b] : [b, a]; const v = x - y;
      return { q: `<b>${deg(x)} − ${deg(y)}</b>는 몇 도입니까?`, a: deg(v), d: degD(v, x + y, v + 10, v - 10, v + 20, v + 100, v + 5), e: `${x} − ${y} = ${v}<br>→ ${deg(v)}` };
    },
    // 삼각형의 세 각
    (R, L) => {
      const st = L <= 2 ? 5 : 1; let A, B;
      do { A = R.int(25 / st, 110 / st) * st; B = R.int(25 / st, 110 / st) * st; } while (A + B > 160 || A + B < 50);
      const C = 180 - A - B;
      if (L >= 4 && R.chance(.6)) {
        const ext = 180 - B;
        return { q: `삼각형의 한 변을 늘였습니다. □ 안에 알맞은 각도는 몇 도입니까?<br>${triSvg(A, B, [deg(A), '', deg(C)], true)}`, a: deg(ext), d: degD(ext, B, A + B, ext + 10, ext - 10, 180 - A, C + 90), e: `삼각형의 나머지 한 각 = 180° − ${A}° − ${C}° = ${B}°<br>□ = 180° − ${B}° = ${deg(ext)}` };
      }
      return { q: `삼각형에서 □ 안에 알맞은 각도는 몇 도입니까?<br>${triSvg(A, B, [deg(A), deg(B), '□'])}`, a: deg(C), d: degD(C, 360 - A - B, A + B, C + 10, C - 10, 180 - A, C + 5), e: `삼각형의 세 각의 합 = 180°<br>180° − ${A}° − ${B}° = ${deg(C)}` };
    },
    // 사각형의 네 각
    (R, L) => {
      const st = L <= 2 ? 5 : 1; let A, B, C, Dd;
      do { A = R.int(50 / st, 140 / st) * st; B = R.int(50 / st, 140 / st) * st; C = R.int(50 / st, 140 / st) * st; Dd = 360 - A - B - C; } while (Dd < 40 || Dd > 170);
      if (L >= 4 && R.chance(.5)) {
        const ext = 180 - Dd;
        return { q: `사각형의 세 각의 크기가 ${deg(A)}, ${deg(B)}, ${deg(C)}입니다. 나머지 한 각의 이웃한 변을 늘였을 때 바깥쪽에 생기는 각의 크기는 몇 도입니까?`, a: deg(ext), d: degD(ext, Dd, ext + 10, ext - 10, 360 - ext, A + B + C - 180 === ext ? ext + 20 : A + B + C - 180), e: `나머지 한 각 = 360° − ${A}° − ${B}° − ${C}° = ${Dd}°<br>180° − ${Dd}° = ${deg(ext)}` };
      }
      return { q: `사각형의 세 각의 크기가 ${deg(A)}, ${deg(B)}, ${deg(C)}입니다. 나머지 한 각의 크기는 몇 도입니까?`, a: deg(Dd), d: degD(Dd, 180 - Dd, Dd + 10, Dd - 10, Dd + 20, Dd + 5, Dd - 5), e: `사각형의 네 각의 합 = 360°<br>360° − ${A}° − ${B}° − ${C}° = ${deg(Dd)}` };
    },
    // 직선 위의 각
    (R, L) => {
      if (L >= 4) {
        let a, b; do { a = R.int(4, 14) * 5; b = R.int(4, 14) * 5; } while (a + b > 150);
        const m = 180 - a - b; const ask = R.int(0, 2); const parts = [a, m, b]; const v = parts[ask];
        const kn = parts.filter((_, i) => i !== ask);
        return { q: `□ 안에 알맞은 각도는 몇 도입니까?<br>${lineAngles(parts, ask)}`, a: deg(v), d: degD(v, 180 - kn[0], 180 - kn[1], v + 10, v - 10, v + 20, 360 - kn[0] - kn[1]), e: `한 직선이 이루는 각 = 180°<br>180° − ${kn[0]}° − ${kn[1]}° = ${deg(v)}` };
      }
      let a; do { a = L === 1 ? R.int(3, 15) * 10 : R.int(7, 31) * 5; } while (a === 90);
      const ask = R.int(0, 1); const parts = [a, 180 - a]; const v = parts[ask]; const k = parts[1 - ask];
      return { q: `□ 안에 알맞은 각도는 몇 도입니까?<br>${lineAngles(parts, ask)}`, a: deg(v), d: degD(v, 360 - v, v + 10, v - 10, 180 + v, v + 20, Math.abs(90 - k)), e: `한 직선이 이루는 각 = 180°<br>180° − ${k}° = ${deg(v)}` };
    },
    // 시계 바늘이 이루는 각
    { min: 2, max: 5, f: (R, L) => {
      let h, m, v;
      do {
        if (L <= 3) { h = R.pick([1, 2, 4, 5, 7, 8, 10, 11]); m = 0; } else if (L === 4) { h = R.int(1, 11); m = 30; } else { h = R.int(1, 11); m = R.pick([10, 20, 40, 50]); }
        v = Math.abs(30 * h - 5.5 * m); if (v > 180) v = 360 - v;
      } while (!Number.isInteger(v) || v === 0 || v === 180);
      const e = m === 0 ? `숫자 한 칸 = 30°<br>${Math.min(h, 12 - h)}칸 × 30° = ${deg(v)}` : `짧은바늘: ${h}에서 ${m}분 동안 ${m / 2}° 더 움직임<br>숫자 한 칸 30°로 계산 → ${deg(v)}`;
      return { q: `시계가 ${h}시${m ? ' ' + m + '분' : ''}${m ? '을' : '를'} 가리킬 때, 긴바늘과 짧은바늘이 이루는 작은 쪽의 각은 몇 도입니까?<br>${clock(h, m)}`, a: deg(v), d: degD(v, 360 - v, 30 * h, (Math.abs(30 * h - 6 * m) % 360) || 15, v + 30, v - 30, v + 15, v - 15), order: false, e };
    } },
    // 삼각자 두 개로 만든 각
    { min: 3, max: 5, f: (R, L) => {
      const ang = [30, 45, 60, 90]; const [a, b] = R.sample(ang, 2);
      const sum = L === 3 || R.chance(.5); const v = sum ? a + b : Math.abs(a - b);
      const all = new Set(); ang.forEach(x => ang.forEach(y => { if (x !== y) { all.add(x + y); all.add(Math.abs(x - y)); } }));
      return { q: `두 삼각자의 ${deg(a)}인 각과 ${deg(b)}인 각을 ${sum ? '맞닿게 이어 붙여' : '한 변이 겹치도록 포개어 놓아'} 만든 ${sum ? '' : '두 각의 차만큼의 '}각의 크기는 몇 도입니까?`, a: deg(v), d: R.shuffle([...all].filter(x => x !== v)).slice(0, 6).map(deg), order: false, e: sum ? `${a}° + ${b}° = ${deg(v)}` : `${Math.max(a, b)}° − ${Math.min(a, b)}° = ${deg(v)}` };
    } },
  ];

  /* ===== 3. 곱셈과 나눗셈 ===== */
  const mulAB = (R, L) => {
    if (L === 1) return R.chance(.5) ? [R.int(1, 9) * 100, R.int(1, 9) * 10] : [R.int(101, 499), R.int(2, 9) * 10];
    if (L === 2) return [R.int(101, 399), R.int(11, 29)];
    if (L === 3) return [R.int(120, 699), R.int(12, 59)];
    return [R.int(250, 999), R.int(23, 99)];
  };
  const mulE = (a, b) => { const t = Math.floor(b / 10) * 10, o = b % 10; if (!o) return `${a} × ${b / 10} = ${comma(a * b / 10)}<br>뒤에 0을 붙이면 ${comma(a * b)}`; return `${a} × ${o} = ${comma(a * o)}<br>${a} × ${t} = ${comma(a * t)}<br>${comma(a * o)} + ${comma(a * t)} = ${comma(a * b)}`; };
  const divQR = (R, L) => {
    let b, q, r;
    if (L === 1) { b = R.int(2, 9) * 10; q = R.int(2, 9); return [b * q, b, q, 0]; }
    if (L === 2) { b = R.int(12, 39); q = R.int(2, 9); r = R.int(1, b - 1); return [b * q + r, b, q, r]; }
    do { b = R.int(12, L === 3 ? 39 : 79); q = R.int(L === 3 ? 4 : 11, L === 3 ? 9 : 45); r = R.int(1, b - 1); } while (b * q + r > 999 || b * q + r < 100);
    return [b * q + r, b, q, r];
  };
  const divE = (a, b, q, r) => `${b} × ${q} = ${b * q}<br>${a} − ${b * q} = ${r} (${r} &lt; ${b})<br>몫 ${q}, 나머지 ${r}`;
  const qr = (q, r) => `몫: ${q}, 나머지: ${r}`;
  const qrWrong = (b, q, r) => [qr(q - 1, r + b), qr(q + 1, r), qr(q, r + 1), qr(q, b - r === r ? r + 2 : b - r), qr(q * 10, r), qr(q + 1, Math.abs(r - 1)), qr(q - 1, r)].filter(s => s !== qr(q, r));
  const U3 = [
    // (세 자리 수)×(두 자리 수)
    (R, L) => {
      const [a, b] = mulAB(R, L); const v = a * b; const t = Math.floor(b / 10), o = b % 10;
      if (L === 5 && R.chance(.4)) { const [c, d] = mulAB(R, 3); const w = v + c * d; return { q: `<b>${a} × ${b} + ${c} × ${d}</b> 의 값은?`, a: comma(w), n: w, fmt: comma, d: DC(w + 1000, w - 1000, w + 100, w - 10, w + 10, v + c), e: `${a} × ${b} = ${comma(v)}<br>${c} × ${d} = ${comma(c * d)}<br>${comma(v)} + ${comma(c * d)} = ${comma(w)}` }; }
      return { q: `<b>${a} × ${b}</b> 의 값은?`, a: comma(v), n: v, fmt: comma, d: DC(a * t + a * o, v / 10, v * 10, v + 1000, v - 1000, v + 100, v - 100).filter(x => x !== comma(v)), e: mulE(a, b) };
    },
    // 나눗셈 몫과 나머지
    (R, L) => {
      const [a, b, q, r] = divQR(R, L);
      if (L === 1) return { q: `<b>${a} ÷ ${b}</b> 의 몫은?`, a: S(q), n: q, d: D(q + 1, q - 1, q * 10, a / 10, q + 2), e: `${b} × ${q} = ${a}<br>몫 ${q}` };
      return { q: `<b>${a} ÷ ${b}</b> 의 몫과 나머지는?`, a: qr(q, r), d: qrWrong(b, q, r), order: false, e: divE(a, b, q, r) };
    },
    // 나누어지는 수 구하기
    { min: 2, max: 5, f: (R, L) => {
      const [a, b, q, r] = divQR(R, L);
      return { q: `□ ÷ ${b} = ${q} ⋯ ${r} 에서 □ 안에 알맞은 수는?`, a: S(a), n: a, d: D(b * q, b * q - r, b * (q + 1) + r, b + q + r, a + b, a + 10), e: `□ = ${b} × ${q} + ${r}<br>= ${b * q} + ${r} = ${a}` };
    } },
    // 곱셈 문장제
    (R, L) => {
      const [a, b] = mulAB(R, L); const v = a * b;
      const T = R.pick([[`한 상자에 ${a}개씩 들어 있는 귤이 ${b}상자 있습니다. 귤은 모두 몇 개입니까?`, '개'], [`하루에 장난감을 ${a}개씩 만드는 공장에서 ${b}일 동안 만든 장난감은 모두 몇 개입니까?`, '개'], [`한 권에 ${a}쪽인 책이 ${b}권 있습니다. 책은 모두 몇 쪽입니까?`, '쪽']]);
      return { q: T[0], a: comma(v), n: v, fmt: comma, d: DC(a * Math.floor(b / 10) + a * (b % 10), v + 1000, v - 1000, v * 10, v + 100, v - 100).filter(x => x !== comma(v)), e: `${a} × ${b} = ${comma(v)}(${T[1]})` };
    },
    // 나눗셈 문장제
    (R, L) => {
      const [a, b, q, r] = divQR(R, L);
      if (L <= 1) return { q: `구슬 ${a}개를 한 봉지에 ${b}개씩 담으면 몇 봉지가 됩니까?`, a: S(q), n: q, d: D(q + 1, q - 1, q * 10, q + 2), e: `${a} ÷ ${b} = ${q}(봉지)` };
      const t = R.int(0, L >= 3 ? 2 : 1);
      const e = `${a} ÷ ${b} = ${q} ⋯ ${r}`;
      if (t === 0) return { q: `사탕 ${a}개를 한 명에게 ${b}개씩 나누어 주려고 합니다. 몇 명에게 나누어 줄 수 있고, 남는 사탕은 몇 개입니까?`, a: `${q}명, ${r}개`, d: [`${q + 1}명, ${r}개`, `${q - 1}명, ${r + b}개`, `${q}명, ${r + 1}개`, `${q + 1}명, ${b - r}개`, `${q * 10}명, ${r}개`].filter(s => s !== `${q}명, ${r}개`), order: false, e: `${e}<br>${q}명, 남는 사탕 ${r}개` };
      if (t === 1) return { q: `학생 ${a}명이 한 대에 ${b}명씩 탈 수 있는 차를 타려고 합니다. 학생이 모두 타려면 차는 적어도 몇 대 필요합니까?`, a: S(q + 1), n: q + 1, d: D(q, q + 2, q - 1, r, q + 3), e: `${e}<br>남은 ${r}명도 타야 하므로 ${q} + 1 = ${q + 1}(대)` };
      return { q: `색 테이프 ${a} cm를 ${b} cm씩 자르면 ${b} cm짜리 도막은 몇 개가 되고, 남는 길이는 몇 cm입니까?`, a: `${q}개, ${r} cm`, d: [`${q + 1}개, ${r} cm`, `${q - 1}개, ${r + b} cm`, `${q}개, ${r + 1} cm`, `${q + 1}개, ${b - r} cm`, `${q * 10}개, ${r} cm`].filter(s => s !== `${q}개, ${r} cm`), order: false, e: `${e}<br>${q}개, 남는 길이 ${r} cm` };
    },
    // 나머지가 될 수 없는 수
    { min: 2, max: 4, f: (R) => {
      const b = R.int(12, 40); const ans = R.pick([b, b + 1, b + 3]);
      return { q: `어떤 수를 ${ro(b)} 나누었을 때, 나머지가 될 수 <u>없는</u> 수는?`, a: S(ans), d: R.sample([...Array(b - 1).keys()].map(v => v + 1).filter(v => v > 2), 4).map(S), e: `나머지는 나누는 수 ${b}보다 작아야 함<br>${ans} ≥ ${b} → ${ans}` };
    } },
    // 곱이 가장 큰 것
    (R, L) => {
      const items = []; const seen = new Set();
      while (items.length < 5) { const [a, b] = mulAB(R, L); const v = a * b; if (seen.has(v)) continue; seen.add(v); items.push([`${a} × ${b}`, v]); }
      items.sort((p, q) => q[1] - p[1]); const big = R.chance(.5); if (!big) items.reverse();
      return { q: `곱이 가장 ${big ? '큰' : '작은'} 것은?`, a: items[0][0], d: items.slice(1).map(p => p[0]), order: false, e: `${items[0][0]} = ${comma(items[0][1])}<br>${items[1][0]} = ${comma(items[1][1])} …<br>가장 ${big ? '큰' : '작은'} 곱: ${items[0][0]}` };
    },
    // 잘못 계산한 문제
    { min: 4, max: 5, f: (R, L) => {
      const [x, b, q, r] = divQR(R, L); const P = x * b;
      return { q: `어떤 수를 ${ro(b)} 나누어야 할 것을 잘못하여 ${jN(b, '을', '를')} 곱했더니 ${jN(comma(P), '이', '가')} 되었습니다. 바르게 계산했을 때의 몫과 나머지는?`, a: qr(q, r), d: qrWrong(b, q, r), order: false, e: `어떤 수 = ${comma(P)} ÷ ${b} = ${x}<br>${x} ÷ ${b} = ${q} ⋯ ${r}` };
    } },
  ];

  /* ===== 4. 평면도형의 이동 ===== */
  const SHAPES = [
    [[0, 0], [0, 1], [0, 2], [1, 2]], [[1, 0], [2, 0], [0, 1], [1, 1], [1, 2]], [[0, 0], [1, 0], [0, 1], [1, 1], [0, 2]],
    [[0, 0], [0, 1], [1, 1], [1, 2], [1, 3]], [[1, 0], [0, 1], [1, 1], [1, 2], [1, 3]], [[0, 0], [0, 1], [0, 2], [0, 3], [1, 3]],
  ];
  const norm = cs => { const mx = Math.min(...cs.map(c => c[0])), my = Math.min(...cs.map(c => c[1])); return cs.map(([x, y]) => [x - mx, y - my]).sort((a, b) => a[1] - b[1] || a[0] - b[0]); };
  const key = cs => norm(cs).map(c => c.join('')).join('.');
  const T = { cw: cs => norm(cs.map(([x, y]) => [-y, x])), ccw: cs => norm(cs.map(([x, y]) => [y, -x])), h: cs => norm(cs.map(([x, y]) => [-x, y])), v: cs => norm(cs.map(([x, y]) => [x, -y])), id: cs => norm(cs) };
  const apply = (cs, ops) => ops.reduce((c, o) => T[o](c), norm(cs));
  function allOri(cs) { const m = new Map(); let c = norm(cs); for (let f = 0; f < 2; f++) { for (let r = 0; r < 4; r++) { m.set(key(c), c); c = T.cw(c); } c = T.h(c); } return [...m.values()]; }
  function shapeSvg(cs, col = '#9cc54a') {
    const u = 14, N = 4; let s = '';
    for (let i = 0; i <= N; i++) s += `<line x1="${2 + i * u}" y1="2" x2="${2 + i * u}" y2="${2 + N * u}" stroke="#ddd"/><line x1="2" y1="${2 + i * u}" x2="${2 + N * u}" y2="${2 + i * u}" stroke="#ddd"/>`;
    const c = norm(cs); const w = Math.max(...c.map(p => p[0])) + 1, h = Math.max(...c.map(p => p[1])) + 1; const ox = Math.floor((N - w) / 2), oy = Math.floor((N - h) / 2);
    c.forEach(([x, y]) => s += `<rect x="${2 + (x + ox) * u}" y="${2 + (y + oy) * u}" width="${u}" height="${u}" fill="${col}" stroke="#333"/>`);
    /* desc: 보기 구분용(화면에는 보이지 않음) */
    return `<svg class="fig" width="${N * u + 4}" height="${N * u + 4}" viewBox="0 0 ${N * u + 4} ${N * u + 4}"><desc>${key(cs)}</desc>${s}</svg>`;
  }
  function moveQ(R, ops, text, e) {
    const base = R.pick(SHAPES); const st = apply(base, [R.pick(['id', 'cw', 'h', 'v', 'ccw'])]);
    const ans = apply(st, ops); const ak = key(ans);
    const ds = R.shuffle(allOri(st).filter(c => key(c) !== ak)).slice(0, 5);
    return { q: `다음 도형을 ${text} 도형은?<br>${shapeSvg(st, '#f5b041')}`, a: shapeSvg(ans), d: ds.map(c => shapeSvg(c)), order: false, e };
  }
  const LB = ['ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ'];
  function gridPts(pts, labels, W = 9, H = 6) {
    const u = 22, ox = 10, oy = 18; let s = '';
    for (let i = 0; i <= W; i++) s += `<line x1="${ox + i * u}" y1="${oy}" x2="${ox + i * u}" y2="${oy + H * u}" stroke="#ddd"/>`;
    for (let j = 0; j <= H; j++) s += `<line x1="${ox}" y1="${oy + j * u}" x2="${ox + W * u}" y2="${oy + j * u}" stroke="#ddd"/>`;
    pts.forEach(([x, y], i) => s += `<circle cx="${ox + x * u}" cy="${oy + y * u}" r="4" fill="${i === 0 ? '#c0392b' : '#222'}"/><text x="${ox + 4 + x * u}" y="${oy - 5 + y * u}" font-size="12" font-weight="bold">${labels[i]}</text>`);
    return svg(ox * 2 + W * u + 8, oy + H * u + 6, s);
  }
  const dirTxt = (dx, dy) => [dx ? `${dx > 0 ? '오른쪽' : '왼쪽'}으로 ${Math.abs(dx)}칸` : '', dy ? `${dy > 0 ? '아래쪽' : '위쪽'}으로 ${Math.abs(dy)}칸` : ''].filter(Boolean).join(', ');
  const U4 = [
    // 밀기·뒤집기
    { min: 1, max: 3, f: (R, L) => {
      const op = R.pick(L === 1 ? ['slide', 'h', 'v'] : ['h', 'v', 'h3', 'v3']);
      if (op === 'slide') { const dr = R.pick(['오른쪽', '왼쪽', '위쪽', '아래쪽']); return moveQ(R, ['id'], `${dr}으로 ${R.int(3, 8)} cm만큼 밀었을 때의`, '밀기: 모양은 그대로, 위치만 바뀜'); }
      if (op === 'h') { const dr = R.pick(['오른쪽', '왼쪽']); return moveQ(R, ['h'], dr + '으로 뒤집은', `${dr}으로 뒤집기<br>→ 왼쪽과 오른쪽이 서로 바뀜`); }
      if (op === 'v') { const dr = R.pick(['위쪽', '아래쪽']); return moveQ(R, ['v'], dr + '으로 뒤집은', `${dr}으로 뒤집기<br>→ 위쪽과 아래쪽이 서로 바뀜`); }
      if (op === 'h3') return moveQ(R, ['h', 'h', 'h'], '오른쪽으로 3번 뒤집은', '2번 뒤집으면 처음과 같음<br>3번 = 오른쪽으로 1번 뒤집기');
      return moveQ(R, ['v', 'v', 'v'], '아래쪽으로 3번 뒤집은', '2번 뒤집으면 처음과 같음<br>3번 = 아래쪽으로 1번 뒤집기');
    } },
    // 돌리기
    (R, L) => {
      const pool = [[['cw'], '시계 방향으로 90°만큼 돌린', '위쪽 → 오른쪽으로 돌아감'], [['cw', 'cw'], '시계 방향으로 180°만큼 돌린', '위쪽 ↔ 아래쪽, 왼쪽 ↔ 오른쪽']];
      if (L >= 2) pool.push([['ccw'], '시계 반대 방향으로 90°만큼 돌린', '위쪽 → 왼쪽으로 돌아감']);
      if (L >= 3) pool.push([['ccw'], '시계 방향으로 270°만큼 돌린', '시계 방향 270° = 시계 반대 방향 90°'], [['cw', 'cw'], '시계 반대 방향으로 180°만큼 돌린', '180°는 어느 방향이든 같음<br>위쪽 ↔ 아래쪽, 왼쪽 ↔ 오른쪽']);
      if (L >= 4) pool.push([['cw', 'cw', 'cw'], '시계 방향으로 90°만큼 3번 돌린', '90° × 3 = 270°<br>= 시계 반대 방향으로 90°'], [['cw'], '시계 반대 방향으로 90°만큼 3번 돌린', '반대 방향 270°<br>= 시계 방향으로 90°'], [['cw', 'cw'], '시계 방향으로 90°만큼 6번 돌린', '90° × 6 = 540° = 360° + 180°<br>= 180° 돌리기']);
      const [ops, text, e] = R.pick(pool);
      return moveQ(R, ops, text, e);
    },
    // 뒤집고 돌리기
    { min: 3, max: 5, f: (R, L) => {
      const f = R.pick(['h', 'v']), r = R.pick(['cw', 'ccw', 'cw2']); const rops = r === 'cw2' ? ['cw', 'cw'] : [r];
      const rt = r === 'cw' ? '시계 방향으로 90°만큼' : r === 'ccw' ? '시계 반대 방향으로 90°만큼' : '시계 방향으로 180°만큼';
      const ft = f === 'h' ? '오른쪽으로' : '위쪽으로';
      if (L === 5 && R.chance(.5)) return moveQ(R, [...rops, f], `${rt} 돌린 다음 ${ft} 뒤집은`, `① ${rt} 돌리기<br>② 그 도형을 ${ft} 뒤집기`);
      return moveQ(R, [f, ...rops], `${ft} 뒤집은 다음 ${rt} 돌린`, `① ${ft} 뒤집기<br>② 그 도형을 ${rt} 돌리기`);
    } },
    // 점의 이동
    (R, L) => {
      let x0, y0, dx, dy, cand;
      for (let t = 0; t < 200; t++) {
        x0 = R.int(1, 8); y0 = R.int(1, 5); dx = R.nz(-4, 4); dy = L === 1 ? 0 : R.nz(-3, 3);
        if (L === 1 && R.chance(.5)) { dy = R.nz(-3, 3); dx = 0; }
        const tgt = [x0 + dx, y0 + dy];
        const w = [[x0 - dx, y0 + dy], [x0 + dx, y0 - dy], [x0 + dy, y0 + dx], [x0 - dx, y0 - dy], [x0 + dx + 1, y0 + dy], [x0 + dx, y0 + dy + 1], [x0 + dx - 1, y0 + dy], [x0 + dx, y0 + dy - 1]];
        const inside = p => p[0] >= 0 && p[0] <= 9 && p[1] >= 0 && p[1] <= 6 && !(p[0] === x0 && p[1] === y0);
        if (!inside(tgt)) continue;
        const ks = new Set([tgt.join()]); cand = [tgt];
        for (const p of w) if (inside(p) && !ks.has(p.join())) { ks.add(p.join()); cand.push(p); if (cand.length === 5) break; }
        if (cand.length === 5) break;
      }
      const labs = R.shuffle(LB); const pts = [[x0, y0], ...cand];
      let txt = dirTxt(dx, dy) + ' 이동한';
      if (L >= 4 && Math.abs(dx) >= 2) { const sx = (dx > 0 ? 1 : -1) * R.int(1, Math.abs(dx) - 1); txt = `${dirTxt(sx, 0)} 이동하고, 다시 ${dirTxt(dx - sx, dy)} 이동한`; }
      return { q: `점 ㄱ을 ${txt} 위치에 있는 점은?<br>${gridPts(pts, ['ㄱ', ...labs])}`, a: '점 ' + labs[0], d: labs.slice(1).map(l => '점 ' + l), order: false, e: `모두 합하면 ${dirTxt(dx, dy)} 이동<br>→ 점 ${labs[0]}` };
    },
    // 어떻게 이동했는지
    { min: 2, max: 5, f: (R, L) => {
      let x0, y0, dx, dy; do { x0 = R.int(0, 9); y0 = R.int(0, 6); dx = R.nz(-5, 5); dy = R.nz(-3, 3); } while (x0 + dx < 0 || x0 + dx > 9 || y0 + dy < 0 || y0 + dy > 6 || Math.abs(dx) === Math.abs(dy));
      const fig = gridPts([[x0, y0], [x0 + dx, y0 + dy]], ['ㄱ', 'ㄴ']);
      if (L >= 4) {
        const back = dirTxt(-dx, -dy) + ' 이동';
        return { q: `점 ㄴ을 점 ㄱ의 위치로 옮기려면 어떻게 이동해야 합니까?<br>${fig}`, a: back, d: [dirTxt(dx, dy), dirTxt(dx, -dy), dirTxt(-dx, dy), dirTxt(-dy, -dx), dirTxt(-dx, -dy - (dy > 0 ? 1 : -1))].map(t => t + ' 이동'), order: false, e: `ㄴ에서 ㄱ까지 칸 수 세기<br>→ ${back}` };
      }
      const ans = dirTxt(dx, dy) + ' 이동';
      return { q: `점 ㄱ을 점 ㄴ의 위치로 옮기려면 어떻게 이동해야 합니까?<br>${fig}`, a: ans, d: [dirTxt(-dx, dy), dirTxt(dx, -dy), dirTxt(dy, dx), dirTxt(-dx, -dy), dirTxt(dx + (dx > 0 ? 1 : -1), dy)].map(t => t + ' 이동'), order: false, e: `ㄱ에서 ㄴ까지 칸 수 세기<br>→ ${ans}` };
    } },
    // 수 카드 돌리기
    { min: 3, max: 5, f: (R, L) => {
      const MAP = { 0: 0, 1: 1, 6: 9, 8: 8, 9: 6 }; let s, t;
      do { s = [R.pick([1, 6, 8, 9]), R.pick([0, 1, 6, 8, 9]), R.pick([1, 6, 8, 9])]; t = s.slice().reverse().map(d => MAP[d]); } while (s.join('') === t.join(''));
      const n = Number(s.join('')), m = Number(t.join(''));
      const onlyMap = Number(s.map(d => MAP[d]).join('')), onlyRev = Number(s.slice().reverse().join(''));
      const e = `180° 돌리면 순서가 거꾸로, 6 ↔ 9<br>${n} → ${m}`;
      if (L === 5) { const v = Math.abs(n - m); return { q: `수 카드 3장으로 만든 세 자리 수를 시계 방향으로 180°만큼 돌렸습니다. 돌리기 전의 수와 돌린 후의 수의 차는?<br>${s.map(card).join('')}`, a: S(v), n: v, d: D(Math.abs(n - onlyMap), Math.abs(n - onlyRev), v + 10, v + 100, Math.abs(v - 100), n + m), e: `${e}<br>${Math.max(n, m)} − ${Math.min(n, m)} = ${v}` }; }
      return { q: `수 카드 3장으로 만든 세 자리 수를 시계 방향으로 180°만큼 돌렸을 때 만들어지는 수는?<br>${s.map(card).join('')}`, a: S(m), n: m, d: D(onlyMap, onlyRev, n, Number(t.slice().reverse().join('')), m + 100, m + 10), order: false, e };
    } },
    // 옳은 것 / 옳지 않은 것
    (R, L) => {
      const TT = ['도형을 밀면 모양은 변하지 않고 위치만 바뀝니다.', '도형을 오른쪽으로 뒤집으면 도형의 왼쪽과 오른쪽이 서로 바뀝니다.', '도형을 위쪽으로 뒤집으면 도형의 위쪽과 아래쪽이 서로 바뀝니다.', '도형을 시계 방향으로 360°만큼 돌리면 처음 도형과 같습니다.', '도형을 시계 방향으로 90°만큼 돌린 도형은 시계 반대 방향으로 270°만큼 돌린 도형과 같습니다.', '도형을 같은 방향으로 두 번 뒤집으면 처음 도형과 같습니다.', '도형을 오른쪽으로 뒤집은 도형과 왼쪽으로 뒤집은 도형은 같습니다.', '도형을 시계 방향으로 180°만큼 돌린 도형과 시계 반대 방향으로 180°만큼 돌린 도형은 같습니다.'];
      const FF = ['도형을 밀면 모양이 바뀝니다.', '도형을 오른쪽으로 뒤집으면 도형의 위쪽과 아래쪽이 서로 바뀝니다.', '도형을 위쪽으로 뒤집으면 도형의 왼쪽과 오른쪽이 서로 바뀝니다.', '도형을 시계 방향으로 90°만큼 돌린 도형과 시계 반대 방향으로 90°만큼 돌린 도형은 항상 같습니다.', '도형을 시계 방향으로 180°만큼 돌리면 항상 처음 도형과 같습니다.', '도형을 위쪽으로 뒤집은 도형과 아래쪽으로 뒤집은 도형은 서로 다릅니다.', '도형을 시계 방향으로 270°만큼 돌린 도형은 시계 방향으로 90°만큼 돌린 도형과 같습니다.', '도형을 같은 방향으로 두 번 뒤집으면 처음 도형과 다릅니다.'];
      if (L >= 3 && R.chance(.5)) { const a = R.pick(FF); return { q: '다음 중 옳지 <u>않은</u> 것은?', a, d: R.sample(TT, 4), order: false, e: `틀린 문장: ${a}` }; }
      const a = R.pick(TT);
      return { q: '다음 중 옳은 것은?', a, d: R.sample(FF, 4), order: false, e: `옳은 문장: ${a}` };
    },
    // 같은 결과가 되는 이동
    { min: 2, max: 5, f: (R, L) => {
      const Q = [
        ['시계 방향으로 90°만큼 돌린 도형은 시계 반대 방향으로 몇 도만큼 돌린 도형과 같습니까?', '270°', ['90°', '180°', '360°', '45°', '120°'], '360° − 90° = 270°'],
        ['시계 방향으로 270°만큼 돌린 도형은 시계 반대 방향으로 몇 도만큼 돌린 도형과 같습니까?', '90°', ['180°', '270°', '360°', '45°', '135°'], '360° − 270° = 90°'],
        ['시계 반대 방향으로 180°만큼 돌린 도형은 시계 방향으로 몇 도만큼 돌린 도형과 같습니까?', '180°', ['90°', '270°', '360°', '45°', '120°'], '360° − 180° = 180°'],
      ];
      if (L >= 3) Q.push(
        ['시계 방향으로 90°만큼 5번 돌린 도형은 시계 방향으로 몇 도만큼 돌린 도형과 같습니까?', '90°', ['180°', '270°', '360°', '45°', '30°'], '90° × 5 = 450°<br>450° − 360° = 90°'],
        ['시계 방향으로 90°만큼 6번 돌린 도형은 시계 방향으로 몇 도만큼 돌린 도형과 같습니까?', '180°', ['90°', '270°', '360°', '45°', '30°'], '90° × 6 = 540°<br>540° − 360° = 180°'],
        ['시계 반대 방향으로 90°만큼 3번 돌린 도형은 시계 방향으로 몇 도만큼 돌린 도형과 같습니까?', '90°', ['180°', '270°', '360°', '45°', '30°'], '반대 방향 90° × 3 = 270°<br>360° − 270° = 90°'],
      );
      if (L >= 4) Q.push(
        ['도형을 오른쪽으로 5번 뒤집은 도형은 어떻게 움직인 도형과 같습니까?', '오른쪽으로 1번 뒤집은 도형', ['처음 도형', '위쪽으로 1번 뒤집은 도형', '시계 방향으로 180°만큼 돌린 도형', '시계 방향으로 90°만큼 돌린 도형', '아래쪽으로 1번 뒤집은 도형'], '2번 뒤집으면 처음과 같음<br>5번 = 4번 + 1번 → 1번 뒤집기'],
        ['도형을 위쪽으로 4번 뒤집은 도형은 어떻게 움직인 도형과 같습니까?', '처음 도형', ['위쪽으로 1번 뒤집은 도형', '오른쪽으로 1번 뒤집은 도형', '시계 방향으로 180°만큼 돌린 도형', '시계 방향으로 90°만큼 돌린 도형', '왼쪽으로 1번 뒤집은 도형'], '2번 뒤집으면 처음과 같음<br>4번 = 2번 × 2 → 처음 도형'],
        ['도형을 오른쪽으로 뒤집고 다시 위쪽으로 뒤집은 도형은 어떻게 움직인 도형과 같습니까?', '시계 방향으로 180°만큼 돌린 도형', ['처음 도형', '시계 방향으로 90°만큼 돌린 도형', '시계 반대 방향으로 90°만큼 돌린 도형', '오른쪽으로 1번 뒤집은 도형', '위쪽으로 1번 뒤집은 도형'], '좌우도 바뀌고 위아래도 바뀜<br>= 180° 돌리기'],
      );
      const [q, a, ds, e] = R.pick(Q);
      return { q, a, d: ds.filter(x => x !== a), order: false, e };
    } },
  ];

  /* ===== 5. 막대그래프 ===== */
  /* [제목, 가로 이름, 항목, 단위, 항목 c의 대상 이름] */
  const THEMES = [
    ['좋아하는 과일별 학생 수', '과일', ['사과', '배', '포도', '귤', '딸기', '수박'], '명', c => `${jK(c, '을', '를')} 좋아하는 학생`],
    ['좋아하는 운동별 학생 수', '운동', ['축구', '야구', '농구', '수영', '배구', '줄넘기'], '명', c => `${jK(c, '을', '를')} 좋아하는 학생`],
    ['반별 안경을 쓴 학생 수', '반', ['1반', '2반', '3반', '4반', '5반', '6반'], '명', c => `${c}의 안경을 쓴 학생`],
    ['마을별 기르는 소의 수', '마을', ['가 마을', '나 마을', '다 마을', '라 마을', '마 마을'], '마리', c => `${c}에서 기르는 소`],
    ['요일별 도서관 방문자 수', '요일', ['월요일', '화요일', '수요일', '목요일', '금요일'], '명', c => `${c}의 방문자`],
  ];
  function barData(R, L) {
    const th = R.pick(THEMES); const cats = R.sample(th[2], 5).sort((a, b) => th[2].indexOf(a) - th[2].indexOf(b));
    const tick = R.lv(L, [1, R.pick([1, 2]), R.pick([2, 5]), R.pick([5, 10]), R.pick([10, 20, 50])]);
    let vals; do { vals = cats.map(() => R.int(1, 10) * tick); } while (new Set(vals).size < 4 || vals.filter(v => v === Math.max(...vals)).length > 1 || vals.filter(v => v === Math.min(...vals)).length > 1);
    return { th, cats, vals, tick, nm: th[4], u: th[3] };
  }
  function barSvg(dt, opt = {}) {
    const { th, cats, vals, tick } = dt; const nT = Math.max(Math.max(...vals) / tick + 1, 6);
    const H = 150, u = H / nT, bw = 30, gap = 52, x0 = 42, y0 = 18 + H, W = x0 + cats.length * gap + 14;
    let s = `<text x="${W / 2}" y="11" font-size="12" text-anchor="middle" font-weight="bold">${th[0]}</text><text x="4" y="${y0 - nT * u - 4}" font-size="10">(${th[3]})</text>`;
    const every = opt.every || (nT > 10 ? 2 : 1);
    for (let i = 0; i <= nT; i++) {
      const y = y0 - i * u; const major = i % every === 0;
      s += `<line x1="${x0}" y1="${y.toFixed(1)}" x2="${x0 + cats.length * gap + 6}" y2="${y.toFixed(1)}" stroke="${opt.every && major ? '#aaa' : '#e3e3e3'}"/>`;
      if (major) s += `<text x="${x0 - 5}" y="${(y + 4).toFixed(1)}" font-size="10" text-anchor="end">${i * tick}</text>`;
    }
    s += `<line x1="${x0}" y1="${y0}" x2="${x0}" y2="${(y0 - nT * u).toFixed(1)}" stroke="#333"/><line x1="${x0}" y1="${y0}" x2="${x0 + cats.length * gap + 6}" y2="${y0}" stroke="#333"/>`;
    cats.forEach((c, i) => { const x = x0 + 11 + i * gap; if (opt.missing !== i) s += `<rect x="${x}" y="${(y0 - vals[i] / tick * u).toFixed(1)}" width="${bw}" height="${(vals[i] / tick * u).toFixed(1)}" fill="#9cc54a" stroke="#333"/>`; s += `<text x="${x + bw / 2}" y="${y0 + 15}" font-size="11" text-anchor="middle">${c}</text>`; });
    s += `<text x="${W - 4}" y="${y0 + 30}" font-size="10" text-anchor="end">(${th[1]})</text>`;
    return svg(W, y0 + 34, s);
  }
  const U5 = [
    // 가장 많은 / 적은 항목
    (R, L) => {
      const dt = barData(R, L); const big = R.chance(.5); const mx = big ? Math.max(...dt.vals) : Math.min(...dt.vals); const i = dt.vals.indexOf(mx);
      const q = { 과일: `가장 ${big ? '많은' : '적은'} 학생이 좋아하는 과일은?`, 운동: `가장 ${big ? '많은' : '적은'} 학생이 좋아하는 운동은?`, 반: `안경을 쓴 학생이 가장 ${big ? '많은' : '적은'} 반은?`, 마을: `소를 가장 ${big ? '많이' : '적게'} 기르는 마을은?`, 요일: `방문자가 가장 ${big ? '많은' : '적은'} 요일은?` }[dt.th[1]];
      return { q: `${q}<br>${barSvg(dt)}`, a: dt.cats[i], d: dt.cats.filter((_, k) => k !== i), order: false, e: `막대가 가장 ${big ? '긴' : '짧은'} 것 → ${dt.cats[i]} (${mx}${dt.u})` };
    },
    // 항목의 값 읽기
    (R, L) => {
      const dt = barData(R, L); const i = R.int(0, 4); const v = dt.vals[i];
      const sj = dt.nm(dt.cats[i]);
      return { q: `${sj}${dt.u === '마리' ? '는' : '은'} 몇 ${dt.u}입니까?<br>${barSvg(dt)}`, a: S(v), n: v, d: Dp(v + dt.tick, v - dt.tick, v / dt.tick === v ? v + 3 * dt.tick : v / dt.tick, v + 2 * dt.tick, v * 2, v - 2 * dt.tick), e: `눈금 한 칸 = ${dt.tick}${dt.u}<br>${v / dt.tick}칸 × ${dt.tick} = ${v}(${dt.u})` };
    },
    // 합계와 차
    (R, L) => {
      const dt = barData(R, L);
      if (L >= 2 && R.chance(.5)) { const s = dt.vals.reduce((a, b) => a + b, 0); return { q: `조사한 ${dt.u === '마리' ? '소는' : '사람은'} 모두 몇 ${dt.u}입니까?<br>${barSvg(dt)}`, a: S(s), n: s, d: Dp(s + dt.tick, s - dt.tick, s / dt.tick === s ? s + 3 : s / dt.tick, s + 2 * dt.tick, s - 2 * dt.tick), e: `${dt.vals.join(' + ')}<br>= ${s}(${dt.u})` }; }
      const mx = Math.max(...dt.vals), mn = Math.min(...dt.vals); const v = mx - mn;
      const lab = { 과일: '가장 많은 학생이 좋아하는 과일과 가장 적은 학생이 좋아하는 과일의 학생 수의 차', 운동: '가장 많은 학생이 좋아하는 운동과 가장 적은 학생이 좋아하는 운동의 학생 수의 차', 반: '안경을 쓴 학생이 가장 많은 반과 가장 적은 반의 학생 수의 차', 마을: '소를 가장 많이 기르는 마을과 가장 적게 기르는 마을의 소의 수의 차', 요일: '방문자가 가장 많은 요일과 가장 적은 요일의 방문자 수의 차' }[dt.th[1]];
      return { q: `${lab}는 몇 ${dt.u}입니까?<br>${barSvg(dt)}`, a: S(v), n: v, d: Dp(v + dt.tick, v - dt.tick, mx + mn, mx, v + 2 * dt.tick, mn), e: `가장 많은 것 ${mx}, 가장 적은 것 ${mn}<br>${mx} − ${mn} = ${v}(${dt.u})` };
    },
    // 눈금 한 칸의 크기
    { min: 3, max: 5, f: (R, L) => {
      const dt = barData(R, L); const v = dt.tick;
      return { q: `세로 눈금 한 칸은 몇 ${dt.u}${dt.u === '명' ? '을' : '를'} 나타냅니까?<br>${barSvg(dt, { every: 5 })}`, a: S(v), n: v, d: Dp(v * 5, v * 2, v * 10, v + 1, v === 1 ? 3 : 1, v + 3), e: `큰 눈금 한 칸 ${jK(v * 5 + dt.u, "이", "가")} 작은 눈금 5칸으로 나뉨<br>${v * 5} ÷ 5 = ${v}(${dt.u})` };
    } },
    // 지워진 막대 (합계 이용)
    { min: 3, max: 5, f: (R, L) => {
      const dt = barData(R, L); const i = R.int(0, 4); const s = dt.vals.reduce((a, b) => a + b, 0); const v = dt.vals[i];
      const rest = dt.vals.filter((_, k) => k !== i);
      return { q: `조사한 ${dt.u === '마리' ? '소는' : '사람은'} 모두 ${s}${dt.u}입니다. ${dt.cats[i]}의 막대가 지워졌을 때, ${dt.nm(dt.cats[i])}${dt.u === '마리' ? '는' : '은'} 몇 ${dt.u}입니까?<br>${barSvg(dt, { missing: i })}`, a: S(v), n: v, d: Dp(v + dt.tick, v - dt.tick, s - v, v + 2 * dt.tick, v * 2), e: `${rest.join(' + ')} = ${s - v}<br>${s} − ${s - v} = ${v}(${dt.u})` };
    } },
    // 몇 배
    { min: 4, max: 5, f: (R, L) => {
      for (let tries = 0; tries < 300; tries++) {
        const dt = barData(R, L); const i = R.int(0, 4), j = R.int(0, 4); const k = dt.vals[i] / dt.vals[j];
        if (i === j || !Number.isInteger(k) || k < 2) continue;
        return { q: `${dt.nm(dt.cats[i])} 수는 ${dt.nm(dt.cats[j])} 수의 몇 배입니까?<br>${barSvg(dt)}`, a: `${k}배`, d: [k + 1, k - 1, k + 2, k * 2, (dt.vals[i] - dt.vals[j]) / dt.tick].filter(x => x > 0 && x !== k).map(x => `${x}배`), order: false, e: `${dt.vals[i]} ÷ ${dt.vals[j]} = ${k}<br>→ ${k}배` };
      }
      return U5[1](R, L);
    } },
    // 그래프 내용으로 옳은 것
    { min: 2, max: 5, f: (R, L) => {
      const dt = barData(R, L); let i, j; do { [i, j] = R.sample([0, 1, 2, 3, 4], 2); } while (dt.vals[i] === dt.vals[j]);
      const d = dt.vals[i] - dt.vals[j]; const n = dt.nm;
      const st = dd => `${jK(n(dt.cats[i]), '은', '는')} ${n(dt.cats[j])}보다 ${Math.abs(dd)}${dt.u} 더 ${dd > 0 ? '많습니다' : '적습니다'}.`;
      const bi = dt.vals.indexOf(Math.max(...dt.vals)), si = dt.vals.indexOf(Math.min(...dt.vals));
      const F = [st(-d), st(d > 0 ? d + dt.tick : d - dt.tick), st(d > 0 ? d + 2 * dt.tick : d - 2 * dt.tick), `${n(dt.cats[bi])} 수와 ${n(dt.cats[si])} 수는 같습니다.`, `막대가 가장 긴 것은 ${dt.cats[si]}입니다.`];
      return { q: `막대그래프를 보고 알 수 있는 내용으로 옳은 것은?<br>${barSvg(dt)}`, a: st(d), d: F, order: false, e: `${dt.cats[i]} ${dt.vals[i]}, ${dt.cats[j]} ${dt.vals[j]}<br>${Math.max(dt.vals[i], dt.vals[j])} − ${Math.min(dt.vals[i], dt.vals[j])} = ${Math.abs(d)}(${dt.u})` };
    } },
    // 눈금을 바꾸어 다시 그리기
    { min: 4, max: 5, f: (R, L) => {
      for (let tries = 0; tries < 200; tries++) {
        const dt = barData(R, L); const i = R.int(0, 4); const nt = R.pick([2, 5, 10, 20, 25].filter(x => x !== dt.tick));
        if (dt.vals[i] % nt) continue;
        const v = dt.vals[i] / nt;
        return { q: `세로 눈금 한 칸을 ${nt}${dt.u}${dt.u === '명' ? '으로' : '로'} 하여 막대그래프를 다시 그린다면, ${dt.cats[i]}의 막대는 몇 칸으로 그려야 합니까?<br>${barSvg(dt)}`, a: S(v), n: v, d: Dp(dt.vals[i] / dt.tick, v + 1, v * 2, v - 1, dt.vals[i], v + 2), e: `${dt.cats[i]}: ${dt.vals[i]}${dt.u}<br>${dt.vals[i]} ÷ ${nt} = ${v}(칸)` };
      }
      return U5[1](R, L);
    } },
  ];

  /* ===== 6. 규칙 찾기 ===== */
  const table = rows => `<table style="border-collapse:collapse;margin:4px 0">${rows.map(r => `<tr>${r.map(c => `<td style="border:1px solid #555;padding:2px 8px;text-align:center;min-width:40px">${c}</td>`).join('')}</tr>`).join('')}</table>`;
  const ORD = { 5: '다섯째', 6: '여섯째', 7: '일곱째', 8: '여덟째', 10: '열째', 12: '열두째', 15: '열다섯째' };
  const U6 = [
    // 다음에 올 수
    (R, L) => {
      const t = R.lv(L, [0, R.pick([0, 1]), R.pick([1, 2]), R.pick([2, 3]), R.pick([3, 4])]); let seq, nx, d1, e;
      if (t === 0) { const d = R.pick([2, 5, 10, 100, 1000]); const a = R.int(1, 9) * d + R.int(0, 9); seq = [0, 1, 2, 3, 4].map(i => a + i * d); nx = a + 5 * d; d1 = [nx + d, nx - 1, nx - d + 1, nx + 10]; e = `${d}씩 커지는 규칙<br>${comma(seq[4])} + ${d} = ${comma(nx)}`; }
      else if (t === 1) { const d = R.pick([3, 11, 25, 101, 110, 1001]); const a = R.int(6000, 9000); seq = [0, 1, 2, 3, 4].map(i => a - i * d); nx = a - 5 * d; d1 = [nx - d, nx + 2 * d, nx + 1, nx - 1, nx + 10]; e = `${d}씩 작아지는 규칙<br>${comma(seq[4])} − ${d} = ${comma(nx)}`; }
      else if (t === 2) { const r = R.pick([2, 3, 5, 10]); const a = R.int(1, r === 10 ? 9 : 5); seq = [0, 1, 2, 3].map(i => a * r ** i); nx = a * r ** 4; d1 = [seq[3] + (seq[3] - seq[2]), nx * r, nx + r, nx - 1, nx + a]; e = `${r}배씩 커지는 규칙<br>${comma(seq[3])} × ${r} = ${comma(nx)}`; }
      else if (t === 3) { const a = R.int(1, 20), s = R.int(1, 4); seq = [a]; for (let i = 0; i < 4; i++) seq.push(seq[i] + s + i); nx = seq[4] + s + 4; d1 = [seq[4] + s + 3, seq[4] + s + 5, nx + 2, nx - 2]; e = `${s}, ${s + 1}, ${s + 2}, ${s + 3}씩 커지는 규칙<br>${seq[4]} + ${s + 4} = ${nx}`; }
      else { const m = R.pick([2, 3]), p = R.int(1, 3); seq = [R.int(1, 4)]; for (let i = 0; i < 4; i++) seq.push(seq[i] * m + p); nx = seq[4] * m + p; d1 = [seq[4] * m, seq[4] + (seq[4] - seq[3]), nx + p, seq[4] * m - p]; e = `앞의 수에 ${m}을(를) 곱하고 ${p}를 더함`.replace(`${m}을(를)`, jN(m, '을', '를')).replace(`${p}를`, jN(p, '을', '를')) + `<br>${seq[4]} × ${m} + ${p} = ${nx}`; }
      return { q: `규칙에 따라 □ 안에 알맞은 수는?<br><b>${seq.map(comma).join(', ')}, □</b>`, a: comma(nx), n: nx, fmt: comma, d: DC(...d1, nx + 1, nx - 1).filter(x => x !== comma(nx)), e };
    },
    // 수 배열표
    (R, L) => {
      const [cs, rs] = R.lv(L, [[1, 10], [10, 100], [R.pick([100, 101, 11]), R.pick([1000, 1100])], [R.pick([1001, 110, 1010]), R.pick([10000, 2000, 1100])], [R.pick([2002, 1101, 1010]), R.pick([10010, 20000, 11000])]]);
      const base = R.int(1, 9) * R.lv(L, [10, 100, 1000, 10000, 10000]) + R.int(0, 9) * R.lv(L, [1, 1, 10, 10, 1]);
      const nr = 3, nc = 5; const qi = R.int(0, nr - 1), qj = R.int(1, nc - 1);
      const rows = []; for (let i = 0; i < nr; i++) { const r = []; for (let j = 0; j < nc; j++) r.push(i === qi && j === qj ? '□' : comma(base + i * rs + j * cs)); rows.push(r); }
      if (L >= 4) { const hi = (qi + 1) % nr, hj = (qj + 2) % nc; if (!(hi === qi && hj === qj) && hj !== 0) rows[hi][hj] = ''; }
      const v = base + qi * rs + qj * cs;
      const left = base + qi * rs + (qj - 1) * cs;
      return { q: `수 배열표의 규칙에 따라 □ 안에 알맞은 수는?${table(rows)}`, a: comma(v), n: v, fmt: comma, d: DC(v + cs, v - cs, v + rs, v - rs, v + cs + rs, v - cs + rs), e: `오른쪽으로 ${cs}씩, 아래쪽으로 ${rs}씩 커짐<br>${comma(left)} + ${cs} = ${comma(v)}` };
    },
    // 바둑돌 배열
    (R, L) => {
      const kind = R.lv(L, [0, R.pick([0, 1]), R.pick([1, 2]), R.pick([2, 3]), 3]);
      const F = [n => 2 * n - 1, n => 3 * n - 2, n => n * (n + 1) / 2, n => n * n][kind];
      const P = [n => { const p = []; for (let i = 0; i < n; i++) p.push([i, n - 1]); for (let i = 0; i < n - 1; i++) p.push([0, i]); return p; },
        n => { const p = []; for (let i = 0; i < 2 * n - 1; i++) p.push([i, 0]); for (let i = 1; i < n; i++) p.push([n - 1, i]); return p; },
        n => { const p = []; for (let r = 0; r < n; r++) for (let c = 0; c <= r; c++) p.push([c, r]); return p; },
        n => { const p = []; for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) p.push([c, r]); return p; }][kind];
      let s = '', x = 6; const u = 10;
      for (let n = 1; n <= 4; n++) { const pts = P(n); const w = Math.max(...pts.map(p => p[0])) + 1; pts.forEach(([a, b]) => s += `<circle cx="${x + a * u + 4}" cy="${9 + b * u}" r="4" fill="#333"/>`); s += `<text x="${x + (w * u) / 2 - 10}" y="${9 + 7 * u + 4}" font-size="10">${['첫째', '둘째', '셋째', '넷째'][n - 1]}</text>`; x += Math.max(w * u, 26) + 18; }
      const k = L <= 2 ? R.pick([5, 6]) : L === 3 ? R.pick([6, 7, 8]) : R.pick([8, 10, 12, 15]);
      const v = F(k);
      const e = [`1, 3, 5, 7, …: 2개씩 늘어남<br>${ORD[k]}: ${k} × 2 − 1 = ${v}`, `1, 4, 7, 10, …: 3개씩 늘어남<br>${ORD[k]}: 1 + 3 × ${k - 1} = ${v}`, `1, 3, 6, 10, …: 2, 3, 4, …개씩 늘어남<br>${ORD[k]}: 1 + 2 + … + ${k} = ${v}`, `1, 4, 9, 16, …: 한 줄 개수 × 한 줄 개수<br>${ORD[k]}: ${k} × ${k} = ${v}`][kind];
      return { q: `바둑돌을 규칙에 따라 늘어놓았습니다. ${ORD[k]}에 놓일 바둑돌은 몇 개입니까?<br>${svg(x, 9 + 7 * u + 10, s)}`, a: S(v), n: v, d: D(F(k - 1), F(k + 1), v + 1, v - 1, F(4) + (k - 4), v + k), e };
    },
    // 계산식의 규칙
    (R, L) => {
      const t = R.lv(L, [0, R.pick([0, 1]), R.pick([1, 2]), R.pick([2, 3]), R.pick([3, 4])]);
      let lines, ask, v, wr, e;
      if (t === 0) { const a = R.int(1, 5) * 100, d = R.pick([100, 200]); const k = R.int(5, 6); lines = [1, 2, 3, 4].map(i => `${a + (i - 1) * 100} + ${a + d + (i - 1) * 100} = ${2 * a + d + (i - 1) * 200}`); v = 2 * a + d + (k - 1) * 200; ask = `${ORD[k]} 계산식의 계산 결과는?`; wr = [v + 100, v - 100, v + 200, v - 200]; e = `계산 결과가 200씩 커짐<br>${ORD[k]}: ${a + (k - 1) * 100} + ${a + d + (k - 1) * 100} = ${v}`; }
      else if (t === 1) { const k = R.int(5, 9); lines = [1, 2, 3, 4].map(i => `${i}0${i} × 11 = ${String(i).repeat(4)}`); v = Number(String(k).repeat(4)); ask = `□ 안에 알맞은 수는? <b>${k}0${k} × 11 = □</b>`; wr = [Number(String(k).repeat(3)), Number(`${k}0${k}0`), Number(String(k).repeat(4) + '0'), Number(`${k}${k}${k}${(k + 1) % 10}`)]; e = `□0□ × 11 = □□□□ 규칙<br>${k}0${k} × 11 = ${v}`; }
      else if (t === 2) { const k = R.int(5, 9); lines = [1, 2, 3, 4].map(i => `12345679 × ${9 * i} = ${String(i).repeat(9)}`); v = Number(String(k).repeat(9)); ask = `□ 안에 알맞은 수는? <b>12345679 × ${9 * k} = □</b>`; wr = [Number(String(k).repeat(8)), Number(String(k === 9 ? 1 : k + 1).repeat(9)), Number(String(k).repeat(9) + '0'), Number(String(k - 1).repeat(9))]; e = `곱하는 수 9 × □ → 결과는 □가 9개<br>${9 * k} = 9 × ${k} → ${comma(v)}`; }
      else if (t === 3) { const k = R.int(5, 6); lines = [1, 2, 3, 4].map(i => `${'1'.repeat(i)} × ${'1'.repeat(i)} = ${Number('1'.repeat(i)) ** 2}`); v = Number('1'.repeat(k)) ** 2; ask = `${ORD[k]} 계산식의 계산 결과는?`; wr = [Number('1'.repeat(k - 1)) ** 2, Number('1'.repeat(k + 1)) ** 2, v + 10 ** (k - 1), v * 10, Number(Array.from({ length: k }, (_, i) => i + 1).join('') + Array.from({ length: k }, (_, i) => k - i).join(''))]; e = `1부터 ${k}까지 올라갔다가 1까지 내려옴<br>${'1'.repeat(k)} × ${'1'.repeat(k)} = ${comma(v)}`; }
      else { const k = R.int(7, 12); lines = [1, 2, 3, 4].map(i => `${Array.from({ length: i + 1 }, (_, j) => 2 * j + 1).join(' + ')} = ${(i + 1) ** 2}`); v = k; const N = (k + 1) ** 2; ask = `계산 결과가 ${N}인 계산식은 몇째입니까? (수로 답하시오.)`; wr = [k + 1, k - 1, k + 2, k - 2]; e = `□째 결과 = (□ + 1) × (□ + 1)<br>${N} = ${k + 1} × ${k + 1} → ${k}째`; }
      return { q: `계산식의 규칙을 찾아 물음에 답하시오.<br>${lines.join('<br>')}<br>${ask}`, a: comma(v), n: v, fmt: comma, d: DC(...wr, v + 1, v - 1).filter(x => x !== comma(v)), e };
    },
    // 규칙 설명 고르기
    { min: 1, max: 3, f: (R, L) => {
      let cs, rs; do { cs = R.pick(L === 1 ? [1, 2, 5, 10] : [10, 100, 11, 101]); rs = R.pick(L === 1 ? [10, 100] : [100, 1000, 1001]); } while (cs === rs);
      const base = R.int(1, 9) * 1000 + R.int(0, 9) * 10;
      const rows = []; for (let i = 0; i < 3; i++) { const r = []; for (let j = 0; j < 4; j++) r.push(comma(base + i * rs + j * cs)); rows.push(r); }
      const k = R.int(0, 2);
      const T = [`오른쪽으로 한 칸 갈 때마다 ${cs}씩 커집니다.`, `아래쪽으로 한 칸 갈 때마다 ${rs}씩 커집니다.`, `↘ 방향으로 한 칸 갈 때마다 ${cs + rs}씩 커집니다.`][k];
      const F = [`오른쪽으로 한 칸 갈 때마다 ${rs}씩 커집니다.`, `아래쪽으로 한 칸 갈 때마다 ${cs}씩 커집니다.`, `오른쪽으로 한 칸 갈 때마다 ${cs}씩 작아집니다.`, `아래쪽으로 한 칸 갈 때마다 ${rs}씩 작아집니다.`, `↘ 방향으로 한 칸 갈 때마다 ${Math.abs(rs - cs)}씩 커집니다.`, `↘ 방향으로 한 칸 갈 때마다 ${cs + rs}씩 작아집니다.`];
      const e = [`${comma(base + cs)} − ${comma(base)} = ${cs}`, `${comma(base + rs)} − ${comma(base)} = ${rs}`, `${comma(base + rs + cs)} − ${comma(base)} = ${cs + rs}`][k] + '<br>→ ' + T;
      return { q: `수 배열표를 보고 찾은 규칙으로 옳은 것은?${table(rows)}`, a: T, d: R.shuffle(F), order: false, e };
    } },
    // 몇째 수
    { min: 3, max: 5, f: (R, L) => {
      const a = R.int(1, 20), d = R.int(2, 9), k = R.lv(L, [10, 10, 10, 20, R.pick([30, 50])]); const v = a + (k - 1) * d;
      return { q: `규칙에 따라 수를 늘어놓았습니다. ${k}째 수는?<br><b>${a}, ${a + d}, ${a + 2 * d}, ${a + 3 * d}, ${a + 4 * d}, …</b>`, a: S(v), n: v, d: D(a + k * d, k * d, a + (k - 2) * d, v + 1, a * k, v - 1), e: `${d}씩 커짐, ${k}째는 첫째에서 ${d}를 ${k - 1}번 더함<br>${a} + ${d} × ${k - 1} = ${v}`.replace(`${d}를`, jN(d, '을', '를')) };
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
    '1000이 10개 = 10000 = 1만',
    '자리: 일·십·백·천·만·십만·백만·천만·억 … (오른쪽에서부터)',
    '만 단위(네 자리씩)로 끊어 읽고 쓰기',
    '■씩 ●번 뛰어 세기 → ■ × ●만큼 커짐',
    '자리 수가 많을수록 큼, 같으면 높은 자리부터 비교',
    '(각 자리 단위) × (개수)를 모두 더하기',
    '□ 앞자리까지 같으면 □ 자리, 그다음 아랫자리 순서로 비교',
    '(만 원 × 장수) + (천 원 × 장수) + (백 원 × 개수)',
    '가장 큰 수: 큰 숫자부터 / 가장 작은 수: 0은 맨 앞에 못 옴',
  ]);
  addTips(U2, [
    '예각: 0°와 90° 사이 / 직각: 90° / 둔각: 90°와 180° 사이',
    '0°에 맞춘 변 쪽의 눈금부터 읽기',
    '각도는 자연수처럼 더하고 빼고 °를 붙임',
    '(삼각형의 세 각의 합) = 180°',
    '(사각형의 네 각의 합) = 360°',
    '(한 직선이 이루는 각) = 180°',
    '시계 숫자 한 칸 = 30°, 짧은바늘은 1분에 0.5°',
    '삼각자 각: 30°, 60°, 90° / 45°, 45°, 90°',
  ]);
  addTips(U3, [
    '(세 자리) × (두 자리) = (세 자리) × (일의 자리) + (세 자리) × (몇십)',
    '나눗셈 확인: (나누는 수) × (몫) + (나머지) = (나뉠 수)',
    '(나뉠 수) = (나누는 수) × (몫) + (나머지)',
    '"■씩 ●묶음" → ■ × ●',
    it => (it.q.includes('적어도') ? '남는 것이 있으면 몫 + 1' : '(전체) ÷ (한 묶음) = 몫 ⋯ 나머지'),
    '(나머지) &lt; (나누는 수)',
    '각각 곱을 구한 뒤 비교',
    '잘못 계산한 식을 거꾸로 풀어 어떤 수부터 구하기',
  ]);
  addTips(U4, [
    '밀기: 모양 그대로 / 좌우 뒤집기: 왼쪽 ↔ 오른쪽 / 상하 뒤집기: 위 ↔ 아래',
    '시계 방향 90° = 시계 반대 방향 270°, 360° 돌리면 처음과 같음',
    '순서대로 한 번씩 움직인 모양을 그려 보기',
    '가로 칸 수, 세로 칸 수를 따로 세기',
    '되돌아갈 때는 방향을 반대로',
    '180° 돌리기: 순서가 거꾸로, 6 ↔ 9, 0·1·8은 그대로',
    '같은 방향으로 2번 뒤집으면 처음 도형과 같음',
    '90° × 4 = 360° (처음과 같음), 2번 뒤집기 = 처음과 같음',
  ]);
  addTips(U5, [
    '막대가 길수록 수량이 많음',
    '(값) = (눈금 칸 수) × (눈금 한 칸의 크기)',
    it => (it.q.includes('차') ? '(차) = (가장 긴 막대) − (가장 짧은 막대)' : '(합계) = 모든 항목의 합'),
    '(눈금 한 칸) = (큰 눈금 값) ÷ (작은 칸 수)',
    '(지워진 값) = (합계) − (나머지 항목의 합)',
    '(몇 배) = (큰 값) ÷ (작은 값)',
    '두 항목의 값을 읽어 차를 구한 뒤 문장과 비교',
    '(칸 수) = (값) ÷ (새 눈금 한 칸의 크기)',
  ]);
  addTips(U6, [
    '이웃한 두 수의 차(또는 몇 배)를 먼저 구하기',
    '가로(→)로 몇씩, 세로(↓)로 몇씩 변하는지 찾기',
    '첫째, 둘째, 셋째 … 늘어나는 개수의 규칙 찾기',
    '계산식에서 바뀌는 부분과 결과의 규칙을 연결',
    '→, ↓, ↘ 방향으로 각각 몇씩 변하는지 확인',
    '(■째 수) = (첫째 수) + (커지는 수) × (■ − 1)',
  ]);

  CM.register('g04', { name: '초4', label: '예비초4 (4-1 예습)', units: [
    { name: '큰 수', gens: U1 },
    { name: '각도', gens: U2 },
    { name: '곱셈과 나눗셈', gens: U3 },
    { name: '평면도형의 이동', gens: U4 },
    { name: '막대그래프', gens: U5 },
    { name: '규칙 찾기', gens: U6 },
  ] });
})();
