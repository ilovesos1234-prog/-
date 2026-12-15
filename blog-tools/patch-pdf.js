// 네이버 블로그 자동화: 글에 PDF(학습지·안내문) 파일 첨부하기
//  - 검토 화면 사진 아래 [📎 이 아래에 PDF 추가] 버튼
//  - 발행할 때 네이버 에디터의 [파일] 버튼으로 첨부 (읽는 사람이 내려받을 수 있음)
// 사용법: 프로그램 폴더에서  node patch-pdf.js  (patch-video.js 다음)
const fs = require('fs');
const path = require('path');

const cwd = process.cwd();
const fail = (msg) => {
  console.log('\n[실패] ' + msg + ' (원본은 그대로예요)\n이 화면을 캡처해서 Claude에게 보여주세요.\n');
  process.exit(1);
};
const files = {
  server: path.join(cwd, 'server.js'),
  app: path.join(cwd, 'public', 'app.js'),
  editor: path.join(cwd, 'src', 'publisher', 'naverEditor.js'),
};
for (const f of Object.values(files)) if (!fs.existsSync(f)) fail(path.relative(cwd, f) + ' 를 찾지 못했어요. server.js 가 있는 폴더에서 실행해 주세요.');
const plan = {};
for (const [k, f] of Object.entries(files)) {
  const raw = fs.readFileSync(f, 'utf8');
  plan[k] = { raw, crlf: raw.includes('\r\n'), s: raw.replace(/\r\n/g, '\n') };
}
if (['server', 'app', 'editor'].every((k) => plan[k].s.includes('// [pdf]'))) {
  console.log('\n[완료] 이미 고쳐진 파일이에요.\n');
  process.exit(0);
}
if (!plan.editor.s.includes('// [video]') || !plan.app.s.includes('// [video]')) fail('먼저 patch-video.js 를 실행해야 해요.');
const swap = (key, a, b, where) => {
  if (!plan[key].s.includes(a)) fail(`파일 모양이 예상과 달라요. (${where})`);
  plan[key].s = plan[key].s.replace(a, b);
};

// ---------- server.js ----------
if (!plan.server.s.includes('// [pdf]')) {
  swap(
    'server',
    `// [video] 글에 동영상(릴스) 넣기`,
    `// [pdf] 글에 PDF 파일 첨부 (?index=블록번호&name=파일명)
app.post('/api/posts/:id/files/upload', express.raw({ type: () => true, limit: '100mb' }), (req, res) => {
  const p = store.findPost(req.params.id);
  if (!p) return res.status(404).json({ error: '글을 찾을 수 없습니다.' });
  if (p.status === 'published') return res.status(400).json({ error: '발행된 글입니다. [고쳐서 다시 올리기]로 복사본을 만든 뒤 넣어주세요.' });
  const name = path.basename(String(req.query.name || 'file.pdf'));
  if (!/\\.(pdf|hwp|hwpx|docx|xlsx|pptx)$/i.test(name)) return res.status(400).json({ error: 'PDF 파일만 올릴 수 있어요. (한글·워드·엑셀 파일도 돼요)' });
  if (!req.body?.length) return res.status(400).json({ error: '빈 파일입니다.' });
  const dir = path.join(paths.IMAGES_DIR, p.id, 'files', String(Date.now()));
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, name), req.body); // 내려받는 사람이 보는 이름 그대로
  const file = path.relative(path.join(paths.IMAGES_DIR, p.id), path.join(dir, name)).replace(/\\\\/g, '/');
  const index = Number(req.query.index);
  store.update(() => {
    p.blocks.splice(Number.isFinite(index) ? index + 1 : p.blocks.length, 0, { type: 'file', file, name, description: '첨부 파일' });
    if (p.status === 'approved') p.status = 'draft';
  });
  res.json(p);
});

// [video] 글에 동영상(릴스) 넣기`,
    'server.js 동영상 부분'
  );
}

// ---------- app.js ----------
if (!plan.app.s.includes('// [pdf]')) {
  swap(
    'app',
    `    // [video] 동영상 올리기`,
    `    // [pdf] PDF 첨부
    const fInput = e.target.closest('input[data-upload-file]');
    if (fInput && fInput.files.length) {
      let fIndex = Number(fInput.dataset.uploadFile);
      try {
        for (const f of fInput.files) {
          toast(\`파일 올리는 중... \${f.name}\`);
          const r = await fetch(\`/api/posts/\${post.id}/files/upload?index=\${fIndex}&name=\${encodeURIComponent(f.name)}\`, { method: 'POST', body: f });
          const data = await r.json().catch(() => ({}));
          if (!r.ok) throw new Error(data.error || '파일 올리기 실패');
          fIndex += 1;
        }
        toast('파일을 넣었어요. 발행할 때 네이버에 첨부돼요.');
        reload();
      } catch (err) {
        toast(err.message, 'error');
      }
      return;
    }
    // [video] 동영상 올리기`,
    'app.js 동영상 올리기 부분'
  );
  swap(
    'app',
    `        case 'video': // [video]
          return \`<div class="edit-block">`,
    `        case 'file': // [pdf]
          return \`<div class="edit-block">\${tag('첨부 파일')}\${del}<div class="muted">📎 \${esc(b.name || b.file)}</div></div>\`;
        case 'video': // [video]
          return \`<div class="edit-block">`,
    'app.js 수정 화면'
  );
  swap(
    'app',
    `      case 'video': // [video]
        return \`<figure class="imgslot">`,
    `      case 'file': // [pdf]
        return \`<figure class="imgslot"><div class="slot-desc">📎 첨부 파일</div><a href="\${img(b.file).replace(/%2F/g, '/')}" target="_blank" style="font-size:16px;font-weight:700">\${esc(b.name || b.file)}</a><div class="reason">발행할 때 네이버 글에 파일로 첨부돼요. 지우려면 [수정] → 블록 삭제</div></figure>\`;
      case 'video': // [video]
        return \`<figure class="imgslot">`,
    'app.js 미리보기'
  );
  swap(
    'app',
    `                  <label class="upload-btn ghost">🎬 이 아래에 동영상 추가`,
    `                  <label class="upload-btn ghost">📎 이 아래에 PDF 추가<input type="file" accept=".pdf,.hwp,.hwpx,.docx,.xlsx,.pptx" multiple hidden data-upload-file="\${i}"></label>
                  <label class="upload-btn ghost">🎬 이 아래에 동영상 추가`,
    'app.js 버튼'
  );
}

// ---------- naverEditor.js ----------
if (!plan.editor.s.includes('// [pdf]')) {
  swap(
    'editor',
    `        case 'video': // [video]`,
    `        case 'file': // [pdf]
          if (b.file && fs.existsSync(path.join(dir, b.file))) {
            this.log(\`파일 첨부 중: \${b.name || b.file}\`);
            await this.insertFile(path.join(dir, b.file)).catch((e) => this.log('파일을 첨부하지 못했습니다: ' + e.message.split('\\n')[0]));
            await this.closeLeftoverPopups();
          }
          break;

        case 'video': // [video]`,
    'naverEditor.js 동영상 부분'
  );
  swap(
    'editor',
    `  // [video] 네이버 에디터 [동영상] 버튼으로 올리기`,
    `  // [pdf] 네이버 에디터 [파일] 버튼으로 첨부 — 버튼을 누르면 "내 PC" 고르기가 먼저 나올 수 있다
  async insertFile(file) {
    const F = '.se-component.se-file, .se-component[class*="file"]';
    const before = await this.frame.locator(F).count().catch(() => 0);
    const btn = this.frame.locator('button.se-file-toolbar-button, button[class*="file-toolbar-button"]').first();
    if (!(await btn.isVisible().catch(() => false))) {
      this.log('⚠️ 에디터에서 [파일] 버튼을 찾지 못해 첨부를 건너뜁니다.');
      return false;
    }
    let chooser = await Promise.all([this.page.waitForEvent('filechooser', { timeout: 5000 }), btn.click()]).then(([c]) => c).catch(() => null);
    if (!chooser) {
      await this.shot('file-menu');
      const pc = this.frame.getByText(/내 ?PC|내 컴퓨터|PC에서/).first();
      if (await pc.isVisible().catch(() => false)) {
        chooser = await Promise.all([this.page.waitForEvent('filechooser', { timeout: 8000 }), pc.click()]).then(([c]) => c).catch(() => null);
      }
    }
    if (!chooser) {
      const input = this.frame.locator('input[type="file"]:not([accept*="image"]):not([accept*="video"])').first();
      if (await input.count().catch(() => 0)) await input.setInputFiles(file).catch(() => {});
      else {
        this.log('⚠️ 파일 고르는 칸을 찾지 못했어요. (스크린샷: file-menu)');
        return false;
      }
    } else await chooser.setFiles(file);
    await this.frame.locator(F).nth(before).waitFor({ timeout: 120000 }).catch(() => {});
    await sleep(1500);
    const ok = (await this.frame.locator(F).count().catch(() => 0)) > before;
    await this.shot(ok ? 'file-done' : 'file-failed');
    this.log(ok ? '✅ 파일을 첨부했어요.' : '⚠️ 파일이 본문에 들어가지 않았어요. (스크린샷: file-failed)');
    await this.gotoEnd();
    return ok;
  }

  // [video] 네이버 에디터 [동영상] 버튼으로 올리기`,
    'naverEditor.js 동영상 함수'
  );
}

for (const k of Object.keys(files)) {
  if (plan[k].s === plan[k].raw.replace(/\r\n/g, '\n')) continue;
  const bak = files[k].replace(/\.js$/, '.backup-pdf.js');
  if (!fs.existsSync(bak)) fs.writeFileSync(bak, plan[k].raw, 'utf8');
  fs.writeFileSync(files[k], plan[k].crlf ? plan[k].s.replace(/\n/g, '\r\n') : plan[k].s, 'utf8');
}
console.log('\n[성공] 글에 PDF 파일을 첨부할 수 있게 했어요!');
console.log('  - 검토 화면 사진 아래 [📎 이 아래에 PDF 추가] 버튼으로 넣어요.\n');
