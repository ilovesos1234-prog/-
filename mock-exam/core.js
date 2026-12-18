/* 채수학 토요 누적 모의고사 - 문제 생성 엔진
   - 같은 (학년, 주차, 단계, 세트)는 언제나 같은 시험지가 나온다 (정답 재현 가능).
   - 학년 파일(units/gXX.js)은 CM.register(key, {name, label, units:[{name, gens:[...]}]}) 로 등록한다.
   - 문제 만들기 함수: gen(R, L) → { q: 'HTML', a: '정답 HTML', d: ['오답', ...], n: 정답숫자(선택) }
     R = 난수 도구, L = 단계(1 하 ~ 5 최상). gens 항목은 함수 또는 {f, min, max} (단계 범위).
*/
(function (G) {
  const CM = G.CM = { grades: {}, order: [] };
  CM.LEVELS = { 1: '하', 2: '중하', 3: '중', 4: '상', 5: '최상' };
  CM.SETS = ['A', 'B', 'C'];
  CM.QN = 25; CM.MIN = 50;

  CM.register = function (key, def) { def.key = key; CM.grades[key] = def; if (!CM.order.includes(key)) CM.order.push(key); };

  /* ---------- 난수 ---------- */
  function hash(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
  CM.rng = function (seed) {
    let s = typeof seed === 'number' ? seed >>> 0 : hash(String(seed));
    const next = () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    const R = {
      next,
      int: (a, b) => a + Math.floor(next() * (b - a + 1)),
      nz: (a, b) => { let v; do { v = R.int(a, b); } while (v === 0); return v; },
      pick: arr => arr[Math.floor(next() * arr.length)],
      chance: p => next() < p,
      sign: () => (next() < 0.5 ? -1 : 1),
      shuffle: arr => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(next() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; },
      sample: (arr, k) => R.shuffle(arr).slice(0, k),
      /* 단계별 범위: R.lv(L, [1단계 최대, ..., 5단계 최대]) */
      lv: (L, arr) => arr[Math.max(0, Math.min(arr.length - 1, L - 1))],
    };
    return R;
  };

  /* ---------- 수학 도구 ---------- */
  const gcd = CM.gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; };
  CM.lcm = (a, b) => Math.abs(a * b) / gcd(a, b);
  CM.reduce = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d) || 1; return [n / g, d / g]; };
  CM.round = (x, k = 6) => Math.round(x * 10 ** k) / 10 ** k;
  /* 수 표기: 음수는 진짜 빼기 기호 */
  CM.num = x => { x = CM.round(x); return x < 0 ? '−' + String(-x) : String(x); };
  CM.comma = x => CM.num(x).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  CM.paren = x => (x < 0 ? '(' + CM.num(x) + ')' : CM.num(x));
  CM.signed = x => (x < 0 ? '−' + CM.num(-x) : '+' + CM.num(x));
  /* 분수 HTML (세로 분수) */
  CM.frac = (n, d, opt = {}) => {
    if (opt.reduce !== false) [n, d] = CM.reduce(n, d);
    if (d === 1 && !opt.keep) return CM.num(n);
    const neg = n < 0 ? '−' : '';
    return `${neg}<span class="fr"><span>${Math.abs(n)}</span><span>${d}</span></span>`;
  };
  /* 글자 분수: CM.fr('a+b','2') */
  CM.fr = (top, bot) => `<span class="fr"><span>${top}</span><span>${bot}</span></span>`;
  CM.mixed = (n, d) => { [n, d] = CM.reduce(n, d); const neg = n < 0; n = Math.abs(n); const w = Math.floor(n / d), r = n % d; if (!r) return (neg ? '−' : '') + w; return (neg ? '−' : '') + (w ? w : '') + CM.fr(r, d); };
  CM.sqrt = x => `√<span class="ov">${x}</span>`;
  /* a√b 간단히: k√m 형태 [k, m] */
  CM.simpSqrt = n => { let k = 1, m = n; for (let i = 2; i * i <= m; i++) while (m % (i * i) === 0) { m /= i * i; k *= i; } return [k, m]; };
  CM.rootStr = (k, m) => { if (m === 1) return CM.num(k); const s = k === 1 ? '' : k === -1 ? '−' : CM.num(k); return s + CM.sqrt(m); };
  CM.sup = (b, e) => `${b}<sup>${e}</sup>`;
  CM.v = s => `<i>${s}</i>`; // 변수 기울임

  /* 다항식 문자열: terms = [[계수, '문자부분'], ...]  예) [[3,'x<sup>2</sup>'],[-2,'x'],[5,'']] */
  CM.poly = (terms, opt = {}) => {
    let out = '';
    terms.forEach(([c, v]) => {
      if (Math.abs(c) < 1e-12) return;
      const neg = c < 0; const a = Math.abs(c);
      let body;
      if (v === '' || v == null) body = CM.num(a);
      else body = (a === 1 ? '' : (Number.isInteger(a) ? a : CM.num(a))) + v;
      if (out === '') out = (neg ? '−' : '') + body; else out += (neg ? ' − ' : ' + ') + body;
    });
    return out === '' ? '0' : out;
  };
  /* ax+b 형태 계수 배열(높은 차수부터) → 다항식 */
  CM.polyX = (coefs, x = '<i>x</i>') => {
    const deg = coefs.length - 1;
    return CM.poly(coefs.map((c, i) => { const p = deg - i; return [c, p === 0 ? '' : p === 1 ? x : `${x}<sup>${p}</sup>`]; }));
  };

  /* ---------- 그림(SVG) 도구 ---------- */
  /* 좌표평면: CM.plane({xmin,xmax,ymin,ymax, unit, fns:[f], pts:[[x,y,'A']], lines:[[x1,y1,x2,y2]], w}) */
  CM.plane = (o) => {
    const xmin = o.xmin ?? -5, xmax = o.xmax ?? 5, ymin = o.ymin ?? -5, ymax = o.ymax ?? 5;
    const u = o.unit ?? 22, W = (xmax - xmin) * u, H = (ymax - ymin) * u;
    const X = x => (x - xmin) * u, Y = y => (ymax - y) * u;
    let s = `<svg class="fig" width="${W + 10}" height="${H + 10}" viewBox="-5 -5 ${W + 10} ${H + 10}">`;
    if (o.grid !== false) { for (let x = Math.ceil(xmin); x <= xmax; x++) s += `<line x1="${X(x)}" y1="0" x2="${X(x)}" y2="${H}" stroke="#eee"/>`; for (let y = Math.ceil(ymin); y <= ymax; y++) s += `<line x1="0" y1="${Y(y)}" x2="${W}" y2="${Y(y)}" stroke="#eee"/>`; }
    s += `<line x1="0" y1="${Y(0)}" x2="${W}" y2="${Y(0)}" stroke="#333"/><line x1="${X(0)}" y1="0" x2="${X(0)}" y2="${H}" stroke="#333"/>`;
    s += `<text x="${W - 8}" y="${Y(0) - 4}" font-size="12" font-style="italic">x</text><text x="${X(0) + 4}" y="10" font-size="12" font-style="italic">y</text><text x="${X(0) - 11}" y="${Y(0) + 13}" font-size="11">O</text>`;
    if (o.ticks) { for (let x = Math.ceil(xmin); x <= xmax; x++) if (x && x % o.ticks === 0) s += `<text x="${X(x) - 3}" y="${Y(0) + 13}" font-size="10">${x}</text>`; for (let y = Math.ceil(ymin); y <= ymax; y++) if (y && y % o.ticks === 0) s += `<text x="${X(0) - 15}" y="${Y(y) + 4}" font-size="10">${y}</text>`; }
    (o.fns || []).forEach(f => { let d = ''; let pen = false; const N = 240; for (let i = 0; i <= N; i++) { const x = xmin + (xmax - xmin) * i / N; const y = f(x); if (!isFinite(y) || y < ymin - 1 || y > ymax + 1) { pen = false; continue; } d += (pen ? 'L' : 'M') + X(x).toFixed(1) + ' ' + Y(y).toFixed(1); pen = true; } s += `<path d="${d}" fill="none" stroke="#5E7D1B" stroke-width="2"/>`; });
    (o.lines || []).forEach(([a, b, c, d]) => s += `<line x1="${X(a)}" y1="${Y(b)}" x2="${X(c)}" y2="${Y(d)}" stroke="#5E7D1B" stroke-width="2"/>`);
    (o.pts || []).forEach(([x, y, t]) => s += `<circle cx="${X(x)}" cy="${Y(y)}" r="3" fill="#222"/>` + (t ? `<text x="${X(x) + 5}" y="${Y(y) - 5}" font-size="12">${t}</text>` : ''));
    return s + '</svg>';
  };
  /* 자유 SVG 감싸기 */
  CM.svg = (w, h, inner) => `<svg class="fig" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${inner}</svg>`;

  /* ---------- 보기 만들기 ---------- */
  const CIRC = ['①', '②', '③', '④', '⑤'];
  CM.CIRC = CIRC;
  function plain(h) { return String(h).replace(/<[^>]+>/g, '').replace(/\s+/g, ''); }
  function makeChoices(R, item) {
    const a = String(item.a);
    const seen = new Set([plain(a)]);
    const ds = [];
    for (const d of item.d || []) { const k = plain(d); if (!seen.has(k) && k !== '') { seen.add(k); ds.push(String(d)); } if (ds.length === 4) break; }
    /* 오답이 모자라면 정답 숫자 주변 값으로 채움 */
    if (ds.length < 4 && typeof item.n === 'number') {
      const n = item.n; const step = Number.isInteger(n) ? 1 : 0.1; let tries = 0;
      while (ds.length < 4 && tries++ < 200) {
        const cand = CM.round(n + R.pick([-3, -2, -1, 1, 2, 3, 4, 5, -4, 10, -10]) * step * R.int(1, 3));
        const s = item.fmt ? item.fmt(cand) : CM.num(cand); const k = plain(s);
        if (!seen.has(k)) { seen.add(k); ds.push(s); }
      }
    }
    if (ds.length < 4) throw new Error('보기 부족: ' + plain(item.q).slice(0, 40));
    let all = [a, ...ds];
    const vals = all.map(x => Number(plain(x).replace('−', '-').replace(/,/g, '')));
    if (item.order !== false && vals.every(v => !isNaN(v))) all = all.map((x, i) => [x, vals[i]]).sort((p, q) => p[1] - q[1]).map(p => p[0]);
    else if (item.order === 'keep') { /* 그대로 */ } else all = R.shuffle(all);
    return { choices: all, ans: all.indexOf(a) + 1 };
  }
  CM.makeChoices = makeChoices;

  /* ---------- 주차별 범위·문항 배분 ---------- */
  CM.WEEKS = 8;
  CM.weekInfo = function (def, week) {
    const U = def.units.length;
    if (week >= 7 || week > U) return { units: [...Array(U).keys()], fresh: -1, label: '총정리 (1~' + U + '단원)' };
    const units = [...Array(week).keys()];
    return { units, fresh: week - 1, label: week === 1 ? '1단원' : `1~${week}단원` };
  };
  CM.distribute = function (def, week) {
    const info = CM.weekInfo(def, week); const n = CM.QN; const cnt = {};
    if (info.units.length === 1) { cnt[info.units[0]] = n; return { info, cnt }; }
    let rest = n, pool = info.units;
    if (info.fresh >= 0) { cnt[info.fresh] = 10; rest -= 10; pool = info.units.filter(u => u !== info.fresh); }
    const base = Math.floor(rest / pool.length); let extra = rest - base * pool.length;
    pool.forEach(u => { cnt[u] = (cnt[u] || 0) + base + (extra > 0 ? 1 : 0); extra--; });
    return { info, cnt };
  };

  /* ---------- 시험지 만들기 ---------- */
  const cache = {};
  CM.build = function (gradeKey, week, level, set) {
    const id = `${gradeKey}-${week}-${level}-${set}`;
    if (cache[id]) return cache[id];
    const def = CM.grades[gradeKey]; if (!def) throw new Error('학년 없음: ' + gradeKey);
    const R = CM.rng('chaemath2027|' + id);
    const { info, cnt } = CM.distribute(def, week);
    const items = []; const seenQ = new Set();
    Object.keys(cnt).map(Number).sort((a, b) => a - b).forEach(u => {
      const unit = def.units[u];
      const gens = unit.gens.map(g => (typeof g === 'function' ? { f: g, min: 1, max: 5 } : { min: 1, max: 5, ...g })).filter(g => level >= g.min && level <= g.max);
      if (!gens.length) throw new Error(`${def.name} ${unit.name}: ${level}단계 문제 없음`);
      let order = R.shuffle(gens); let k = 0;
      const local = [];
      for (let i = 0; i < cnt[u]; i++) {
        let item, ch, tries = 0, lastErr;
        while (true) {
          const g = order[k % order.length]; k++; if (k % order.length === 0) order = R.shuffle(gens);
          try { item = g.f(R, level); ch = makeChoices(R, item); } catch (e) { lastErr = e; if (tries++ > 60) throw lastErr; continue; }
          const key = plain(item.q) + '|' + plain(item.a);
          if (!seenQ.has(key) || tries++ > 30) { seenQ.add(key); break; }
        }
        local.push({ unit: u, unitName: unit.name, q: item.q, choices: ch.choices, ans: ch.ans, e: item.e || '', t: item.t || unit.tip || '', lvl: item.lvl || level });
      }
      items.push(...local);
    });
    items.forEach((it, i) => it.no = i + 1);
    const test = { id, grade: gradeKey, gradeName: def.name, week, level, set, range: info.label, units: def.units.map(u => u.name), items, key: items.map(i => i.ans) };
    cache[id] = test; return test;
  };

  /* ---------- 채점 ---------- */
  CM.grade = function (test, answers) {
    const res = test.items.map((it, i) => ({ no: it.no, unit: it.unit, ok: Number(answers[i]) === it.ans, mark: Number(answers[i]) || 0, ans: it.ans }));
    const correct = res.filter(r => r.ok).length;
    const byUnit = {};
    res.forEach(r => { byUnit[r.unit] = byUnit[r.unit] || { n: 0, ok: 0 }; byUnit[r.unit].n++; if (r.ok) byUnit[r.unit].ok++; });
    return { res, correct, score: correct * 4, byUnit };
  };
})(typeof window !== 'undefined' ? window : globalThis);
