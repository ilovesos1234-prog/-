// 네이버 블로그 자동화: 글에 동영상(릴스) 넣기
//  - 검토 화면 사진 자리마다 [🎬 이 아래에 동영상 추가] 버튼
//  - 발행할 때 네이버 에디터의 [동영상] 버튼으로 올림 (제목도 넣음)
// 사용법: 프로그램 폴더(server.js 가 있는 곳)에서  node patch-video.js  (patch-map2.js 다음)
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

const read = (f) => {
  const raw = fs.readFileSync(f, 'utf8');
  return { raw, crlf: raw.includes('\r\n'), s: raw.replace(/\r\n/g, '\n') };
};
const plan = {};
const swap = (key, a, b, where) => {
  if (!plan[key].s.includes(a)) fail(`파일 모양이 예상과 달라요. (${where})`);
  plan[key].s = plan[key].s.replace(a, b);
};
for (const k of Object.keys(files)) plan[k] = read(files[k]);
if (plan.editor.s.includes('// [video]') && plan.server.s.includes('// [video]') && plan.app.s.includes('// [video]')) {
  console.log('\n[완료] 이미 고쳐진 파일이에요.\n');
  process.exit(0);
}
if (!plan.editor.s.includes('async closeLeftoverPopups()')) fail('먼저 patch-map2.js 를 실행해야 해요.');

// ---------- server.js: 동영상 올리기 ----------
if (!plan.server.s.includes('// [video]')) {
  swap(
    'server',
    `app.post('/api/posts/:id/select-image', (req, res) => {`,
    `// [video] 글에 동영상(릴스) 넣기 (?index=블록번호&name=파일명) — 그 블록 바로 아래에 넣는다
app.post('/api/posts/:id/videos/upload', express.raw({ type: () => true, limit: '800mb' }), (req, res) => {
  const p = store.findPost(req.params.id);
  if (!p) return res.status(404).json({ error: '글을 찾을 수 없습니다.' });
  if (p.status === 'published') return res.status(400).json({ error: '발행된 글입니다. [고쳐서 다시 올리기]로 복사본을 만든 뒤 넣어주세요.' });
  const name = path.basename(String(req.query.name || 'video.mp4'));
  const ext = (path.extname(name) || '.mp4').toLowerCase();
  if (!/^\\.(mp4|mov|m4v|avi|wmv|webm|mkv)$/.test(ext)) return res.status(400).json({ error: 'mp4, mov 같은 동영상 파일만 올릴 수 있어요.' });
  if (!req.body?.length) return res.status(400).json({ error: '빈 파일입니다.' });
  const dir = path.join(paths.IMAGES_DIR, p.id);
  fs.mkdirSync(dir, { recursive: true });
  const file = \`vid_\${Date.now()}\${ext}\`;
  fs.writeFileSync(path.join(dir, file), req.body);
  const index = Number(req.query.index);
  const title = (path.basename(name, path.extname(name)).replace(/[_-]+/g, ' ').trim() || p.title).slice(0, 60);
  store.update(() => {
    p.blocks.splice(Number.isFinite(index) ? index + 1 : p.blocks.length, 0, { type: 'video', file, title, description: '선생님이 올린 동영상' });
    if (p.status === 'approved') p.status = 'draft';
    p.seo = seoCheck(p, p.target || {});
  });
  res.json(p);
});

app.post('/api/posts/:id/select-image', (req, res) => {`,
    'server.js 사진 선택 부분'
  );
}

// ---------- app.js: 버튼 + 미리보기 ----------
if (!plan.app.s.includes('// [video]')) {
  swap(
    'app',
    `    const input = e.target.closest('input[data-upload-slot]');
    if (!input || !input.files.length) return;`,
    `    // [video] 동영상 올리기
    const vInput = e.target.closest('input[data-upload-video]');
    if (vInput && vInput.files.length) {
      let vIndex = Number(vInput.dataset.uploadVideo);
      try {
        for (const [n, f] of [...vInput.files].entries()) {
          toast(\`동영상 올리는 중... \${n + 1}/\${vInput.files.length} (용량이 크면 조금 걸려요)\`);
          const r = await fetch(\`/api/posts/\${post.id}/videos/upload?index=\${vIndex}&name=\${encodeURIComponent(f.name)}\`, { method: 'POST', body: f });
          const data = await r.json().catch(() => ({}));
          if (!r.ok) throw new Error(data.error || '동영상 올리기 실패');
          vIndex += 1;
        }
        toast('동영상을 넣었어요. 발행할 때 네이버에 함께 올라가요.');
        reload();
      } catch (err) {
        toast(err.message, 'error');
      }
      return;
    }
    const input = e.target.closest('input[data-upload-slot]');
    if (!input || !input.files.length) return;`,
    'app.js 사진 올리기 부분'
  );
  swap(
    'app',
    `        case 'image':
          return \`<div class="edit-block">\${tag('사진 자리')}\${del}<div class="muted">\${esc(b.description || '')}</div></div>\`;`,
    `        case 'image':
          return \`<div class="edit-block">\${tag('사진 자리')}\${del}<div class="muted">\${esc(b.description || '')}</div></div>\`;
        case 'video': // [video]
          return \`<div class="edit-block">\${tag('동영상')}\${del}<input data-i="\${i}" data-f="title" value="\${esc(b.title || '')}" placeholder="동영상 제목 (네이버에 함께 올라가요)"></div>\`;`,
    'app.js 수정 화면'
  );
  swap(
    'app',
    `      case 'image': {
        const im = b.image || {};`,
    `      case 'video': // [video]
        return \`<figure class="imgslot"><div class="slot-desc">🎬 동영상 · \${esc(b.title || '')}</div><video class="main" src="\${img(b.file)}" controls preload="metadata" style="max-height:480px;background:#000"></video><div class="reason">발행할 때 네이버 동영상으로 올라가요. 지우려면 [수정] → 블록 삭제</div></figure>\`;
      case 'image': {
        const im = b.image || {};`,
    'app.js 미리보기'
  );
  swap(
    'app',
    `                  <button class="mini ghost" data-act="refindSlot" data-slot="slot\${i}">무료 사진 다시 찾기</button>`,
    `                  <label class="upload-btn ghost">🎬 이 아래에 동영상 추가<input type="file" accept="video/*" multiple hidden data-upload-video="\${i}"></label>
                  <button class="mini ghost" data-act="refindSlot" data-slot="slot\${i}">무료 사진 다시 찾기</button>`,
    'app.js 사진 버튼'
  );
  swap(
    'app',
    `    if (el.dataset.f === 'items') b.items = el.value.split('\\n').map((s) => s.trim()).filter(Boolean);`,
    `    if (el.dataset.f === 'items') b.items = el.value.split('\\n').map((s) => s.trim()).filter(Boolean);
    if (el.dataset.f === 'title') b.title = el.value; // [video]`,
    'app.js 수정 저장'
  );
}

// ---------- naverEditor.js: 네이버에 동영상 올리기 ----------
if (!plan.editor.s.includes('// [video]')) {
  swap(
    'editor',
    `        case 'image':
          if (b.image?.file && fs.existsSync(path.join(dir, b.image.file))) {`,
    `        case 'video': // [video]
          if (b.file && fs.existsSync(path.join(dir, b.file))) {
            this.log(\`동영상 올리는 중: \${b.title || b.file}\`);
            await this.insertVideo(path.join(dir, b.file), b.title || post.title).catch((e) => this.log('동영상을 넣지 못했습니다: ' + e.message.split('\\n')[0]));
            await this.closeLeftoverPopups();
          }
          break;

        case 'image':
          if (b.image?.file && fs.existsSync(path.join(dir, b.image.file))) {`,
    'naverEditor.js 사진 넣기 부분'
  );
  swap(
    'editor',
    `  async saveDraft() {`,
    `  // [video] 네이버 에디터 [동영상] 버튼으로 올리기 — 단계마다 사진을 남겨 문제를 찾기 쉽게 한다
  async insertVideo(file, title) {
    const V = '.se-component.se-video, .se-component[class*="video"]';
    const before = await this.frame.locator(V).count().catch(() => 0);
    const btn = this.frame.locator('button.se-video-toolbar-button, button[class*="video-toolbar-button"]').first();
    if (!(await btn.isVisible().catch(() => false))) {
      this.log('⚠️ 에디터에서 [동영상] 버튼을 찾지 못해 동영상을 건너뜁니다.');
      return false;
    }
    // 버튼을 누르면 바로 파일 창이 뜨는 경우와, 동영상 창이 먼저 뜨는 경우가 있다
    let chooser = await Promise.all([this.page.waitForEvent('filechooser', { timeout: 6000 }), btn.click()]).then(([c]) => c).catch(() => null);
    await sleep(1500);
    if (!chooser) {
      await this.shot('video-popup');
      const input = this.frame.locator('input[type="file"][accept*="video"], .se-popup input[type="file"]').first();
      if (await input.count().catch(() => 0)) {
        await input.setInputFiles(file);
      } else {
        const add = this.frame.locator('.se-popup button:has-text("동영상"), .se-popup button:has-text("추가"), .se-popup [class*="upload"] button, .se-popup [class*="add"] button').first();
        chooser = await Promise.all([this.page.waitForEvent('filechooser', { timeout: 10000 }), add.click()]).then(([c]) => c).catch(() => null);
        if (!chooser) {
          this.log('⚠️ 동영상 파일 고르는 칸을 찾지 못했어요. (스크린샷: video-popup)');
          return false;
        }
      }
    }
    if (chooser) await chooser.setFiles(file);
    this.log('동영상 업로드 중... (길이에 따라 몇 분 걸려요)');

    // 제목 칸이 있으면 채운다 (네이버는 동영상 제목이 필요)
    const titleIn = this.frame.locator('.se-popup input[placeholder*="제목"], .se-popup textarea[placeholder*="제목"], .se-popup input[class*="title"]').first();
    for (let i = 0; i < 30 && !(await titleIn.isVisible().catch(() => false)); i++) await sleep(1000);
    if (await titleIn.isVisible().catch(() => false)) {
      await titleIn.click().catch(() => {});
      await titleIn.fill('').catch(() => {});
      await this.typeText(String(title || '채수학 수업 영상').slice(0, 60));
    }
    await sleep(3000);
    await this.shot('video-uploading');

    // 업로드가 끝나 [완료/확인] 버튼이 눌릴 때까지 기다린다 (최대 10분)
    const done = this.frame.locator('.se-popup button.se-popup-button-confirm, .se-popup button:has-text("완료"), .se-popup button:has-text("확인")');
    let target = null;
    for (let i = 0; i < 300 && !target; i++) {
      const n = await done.count().catch(() => 0);
      for (let k = 0; k < n; k++) {
        const b = done.nth(k);
        if ((await b.isVisible().catch(() => false)) && (await b.isEnabled().catch(() => false))) {
          target = b;
          break;
        }
      }
      if (!target) {
        if ((await this.frame.locator(V).count().catch(() => 0)) > before) break; // 창 없이 바로 들어간 경우
        await sleep(2000);
      }
    }
    if (target) {
      await target.click().catch(() => {});
      await sleep(2500);
    }
    await this.frame.locator(V).nth(before).waitFor({ timeout: 120000 }).catch(() => {});
    const ok = (await this.frame.locator(V).count().catch(() => 0)) > before;
    await this.shot(ok ? 'video-done' : 'video-failed');
    this.log(ok ? '✅ 동영상을 넣었어요.' : '⚠️ 동영상이 본문에 들어가지 않았어요. (스크린샷: video-failed)');
    await this.gotoEnd();
    return ok;
  }

  async saveDraft() {`,
    'naverEditor.js 임시저장 부분'
  );
}

for (const k of Object.keys(files)) {
  if (plan[k].s === plan[k].raw.replace(/\r\n/g, '\n')) continue;
  const bak = files[k].replace(/\.js$/, '.backup-video.js');
  if (!fs.existsSync(bak)) fs.writeFileSync(bak, plan[k].raw, 'utf8');
  fs.writeFileSync(files[k], plan[k].crlf ? plan[k].s.replace(/\n/g, '\r\n') : plan[k].s, 'utf8');
}
console.log('\n[성공] 글에 동영상(릴스)을 넣을 수 있게 했어요!');
console.log('  - 검토 화면 사진 아래 [🎬 이 아래에 동영상 추가] 버튼으로 넣어요.');
console.log('  - 원래 파일은 *.backup-video.js 로 보관했어요.\n');
