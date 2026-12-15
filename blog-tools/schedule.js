// 채수학 블로그 자동화: 예약 발행
// 승인한 글(✅ 이 글 승인하기)을 정해 둔 요일·시간에 한 편씩 자동으로 발행한다.
// 컴퓨터가 켜져 있어야 한다. (컴퓨터를 켜면 자동으로 같이 켜지게 make-autostart.js 가 설정한다)
//
//   node schedule.js          → 예약 발행 시작 (창을 닫으면 멈춤)
//   node schedule.js 확인     → 지금 설정과 다음 발행 순서만 보여주기
//
// 요일·시간은 같은 폴더의 schedule.json 을 메모장으로 열어 바꾼다. (처음 실행하면 저절로 생긴다)
const fs = require('fs');
const path = require('path');

const URL = process.env.BATCH_URL || 'http://localhost:3777';
const CONF = path.join(process.cwd(), 'schedule.json');
const STATE = path.join(process.cwd(), 'schedule-state.json');
const LOG = path.join(process.cwd(), 'schedule-log.txt');
const DAYS = ['일', '월', '화', '수', '목', '금', '토'];
const CATCH_UP_MIN = 180; // 컴퓨터가 늦게 켜져도 3시간 안이면 발행한다
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const now = () => (process.env.SCHED_NOW ? new Date(process.env.SCHED_NOW) : new Date());
const pad = (n) => String(n).padStart(2, '0');
const stamp = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;

function log(msg) {
  const line = `[${stamp(now())}] ${msg}`;
  console.log(line);
  try {
    fs.appendFileSync(LOG, line + '\r\n', 'utf8');
  } catch {}
}

function loadConf() {
  if (!fs.existsSync(CONF)) {
    const def = { 요일: ['월', '화', '수', '목', '금'], 시간: ['09:30'], 한번에: 1, 설명: '요일은 일~토, 시간은 24시간제(예: 14:00). 한번에 = 그 시간에 올릴 글 수' };
    fs.writeFileSync(CONF, JSON.stringify(def, null, 2), 'utf8');
  }
  const c = JSON.parse(fs.readFileSync(CONF, 'utf8').replace(/^﻿/, ''));
  const days = (c.요일 || []).map((d) => DAYS.indexOf(String(d).trim()[0])).filter((i) => i >= 0);
  const times = (c.시간 || [])
    .map((t) => String(t).trim().match(/^(\d{1,2}):(\d{2})$/))
    .filter(Boolean)
    .map((m) => ({ h: Number(m[1]), m: Number(m[2]), text: `${pad(m[1])}:${m[2]}` }));
  return { days, times, perSlot: Math.max(1, Number(c.한번에) || 1), raw: c };
}

const loadState = () => {
  try {
    return JSON.parse(fs.readFileSync(STATE, 'utf8'));
  } catch {
    return { done: {} };
  }
};
const saveState = (s) => fs.writeFileSync(STATE, JSON.stringify(s, null, 2), 'utf8');

const api = async (p, opt = {}) => {
  const res = await fetch(URL + p, { headers: { 'Content-Type': 'application/json' }, ...opt });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || `${res.status}`);
  return data;
};

async function serverUp() {
  try {
    await api('/api/status');
    return true;
  } catch {
    return false;
  }
}

async function waitIdle() {
  for (;;) {
    const st = await api('/api/status');
    if (!st.job) return;
    await sleep(10000);
  }
}

async function publishOne(post) {
  await waitIdle();
  const { jobId } = await api(`/api/posts/${post.id}/publish`, { method: 'POST', body: JSON.stringify({ mode: 'publish' }) });
  for (;;) {
    await sleep(5000);
    const j = await api(`/api/jobs/${jobId}`);
    if (j.status && j.status !== 'running' && j.status !== 'queued') {
      const ok = !j.error && !/error|fail|cancel|interrupt/i.test(j.status);
      return { ok, error: j.error || (ok ? '' : j.status) };
    }
  }
}

/** 발행할 차례인 글: 승인된 글 중 먼저 쓴 글부터 */
async function queue() {
  const posts = await api('/api/posts');
  return posts.filter((p) => p.status === 'approved').sort((a, b) => String(a.createdAt).localeCompare(String(b.createdAt)));
}

/** 지금 해야 할 예약 칸 (오늘 날짜 + 시간) — 이미 한 칸은 빼고 */
function dueSlot(conf, state) {
  const d = now();
  if (!conf.days.includes(d.getDay())) return null;
  const mins = d.getHours() * 60 + d.getMinutes();
  for (const t of conf.times) {
    const start = t.h * 60 + t.m;
    const key = `${stamp(d).slice(0, 10)} ${t.text}`;
    if (mins >= start && mins < start + CATCH_UP_MIN && !state.done[key]) return key;
  }
  return null;
}

function nextSlotText(conf) {
  const d = now();
  for (let add = 0; add < 8; add++) {
    const day = new Date(d.getFullYear(), d.getMonth(), d.getDate() + add);
    if (!conf.days.includes(day.getDay())) continue;
    for (const t of [...conf.times].sort((a, b) => a.h * 60 + a.m - (b.h * 60 + b.m))) {
      const at = new Date(day.getFullYear(), day.getMonth(), day.getDate(), t.h, t.m);
      if (at > d) return `${at.getMonth() + 1}월 ${at.getDate()}일(${DAYS[at.getDay()]}) ${t.text}`;
    }
  }
  return '없음 (schedule.json 의 요일·시간을 확인해 주세요)';
}

async function showPlan(conf) {
  console.log(`\n📅 예약 발행 설정 (schedule.json)`);
  console.log(`  요일: ${conf.days.map((i) => DAYS[i]).join(', ') || '(없음)'}`);
  console.log(`  시간: ${conf.times.map((t) => t.text).join(', ') || '(없음)'}   · 한 번에 ${conf.perSlot}편`);
  console.log(`  다음 발행: ${nextSlotText(conf)}`);
  if (await serverUp()) {
    const q = await queue();
    console.log(`\n  발행 대기(승인된 글) ${q.length}편 — 먼저 쓴 글부터 올라가요`);
    q.slice(0, 10).forEach((p, i) => console.log(`   ${i + 1}. ${p.title}`));
    if (!q.length) console.log('   (없음) 대시보드에서 [이 글 승인하기]를 눌러 주세요.');
  } else {
    console.log('\n  (프로그램이 꺼져 있어서 발행 대기 글은 못 봤어요)');
  }
  console.log('');
}

(async () => {
  let conf;
  try {
    conf = loadConf();
  } catch (e) {
    console.log('\n[실패] schedule.json 을 읽지 못했어요. 메모장으로 열어 따옴표·쉼표를 확인해 주세요.\n' + e.message + '\n');
    process.exit(1);
  }
  if ((process.argv[2] || '').includes('확인')) return showPlan(conf);

  await showPlan(conf);
  log('예약 발행을 시작했어요. 이 창을 닫으면 예약 발행도 멈춰요.');
  let warnedDown = false;
  for (;;) {
    try {
      conf = loadConf(); // 실행 중에 schedule.json 을 바꿔도 반영
      const state = loadState();
      const key = dueSlot(conf, state);
      if (key) {
        if (!(await serverUp())) {
          if (!warnedDown) log('프로그램(node server.js)이 꺼져 있어 기다리는 중...');
          warnedDown = true;
        } else {
          warnedDown = false;
          const q = await queue();
          if (!q.length) log(`${key} 예약 시간이지만 승인된 글이 없어 건너뜁니다.`);
          for (const p of q.slice(0, conf.perSlot)) {
            log(`${key} 예약 발행 시작: ${p.title}`);
            const r = await publishOne(p);
            log(r.ok ? `✅ 발행 완료: ${p.title}` : `❌ 발행 실패: ${p.title} — ${r.error}`);
            if (q.length > 1 && conf.perSlot > 1) await sleep(5 * 60000);
          }
          state.done[key] = true;
          saveState(state);
          log(`다음 발행: ${nextSlotText(conf)}`);
        }
      }
    } catch (e) {
      log('⚠️ ' + e.message);
    }
    if (process.env.SCHED_ONCE) break;
    await sleep(30000);
  }
})();
