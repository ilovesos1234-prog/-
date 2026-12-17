/* 사용법: node test/validate.js [g08 ...]  — 모든 학년·주차·단계·세트 시험지를 만들어 오류를 검사 */
const fs = require('fs'), path = require('path'), vm = require('vm');
const dir = path.join(__dirname, '..');
const ctx = { console }; ctx.globalThis = ctx; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(dir, 'core.js'), 'utf8'), ctx);
const files = fs.readdirSync(path.join(dir, 'units')).filter(f => f.endsWith('.js')).sort();
for (const f of files) vm.runInContext(fs.readFileSync(path.join(dir, 'units', f), 'utf8'), ctx, { filename: f });
const CM = ctx.CM; const only = process.argv.slice(2);
let errors = 0, tests = 0; const strip = s => String(s).replace(/<[^>]+>/g, '');
for (const g of CM.order) {
  if (only.length && !only.includes(g)) continue;
  const def = CM.grades[g]; let dupMax = 0;
  for (let w = 1; w <= 8; w++) for (let L = 1; L <= 5; L++) for (const s of CM.SETS) {
    try {
      const t = CM.build(g, w, L, s); tests++;
      if (t.items.length !== 25) throw new Error('문항 수 ' + t.items.length);
      const qs = new Set();
      t.items.forEach(it => {
        const all = [it.q, ...it.choices].map(strip).join(' ');
        if (/undefined|NaN|Infinity|null|\[object/.test(all)) throw new Error(`이상한 값 (${it.unitName}): ${all.slice(0, 120)}`);
        if (it.choices.length !== 5) throw new Error('보기 수');
        if (new Set(it.choices.map(strip).map(c => c.replace(/\s/g, ''))).size !== 5) throw new Error(`같은 보기 (${it.unitName}): ${it.choices.map(strip).join(' | ')}`);
        if (!(it.ans >= 1 && it.ans <= 5)) throw new Error('정답 번호');
        qs.add(strip(it.q) + strip(it.choices[it.ans - 1]));
      });
      dupMax = Math.max(dupMax, 25 - qs.size);
    } catch (e) { errors++; if (errors < 40) console.log(`✗ ${g} ${w}주 ${L}단계 ${s}: ${e.message}`); }
  }
  console.log(`${g} ${def.label}: 단원 ${def.units.length}개, 같은 문제 최대 ${dupMax}개`);
}
console.log(`시험지 ${tests}개 검사, 오류 ${errors}개`);
process.exit(errors ? 1 : 0);
