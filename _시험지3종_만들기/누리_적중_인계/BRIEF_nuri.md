# 2025 누리기출: 적중리포트만 만들기 (시험지 PDF 한 개뿐)

Goal: for each exam in your batch, make ONLY "<T> (적중리포트).pdf" in the exam's folder (`dir`). <T> = the exam PDF's file name cut before " (시험지·편집가능).pdf", e.g. "2025 강남중 중3 1학기 기말" or "2025 ○○고 고2 1학기 중간 (수학Ⅰ)".

Read first:
- /home/user/-/CLAUDE.md (rules) and /home/user/-/_시험지3종_만들기/tools/BRIEF.md (skeleton.json, match.json, corpus_search, blog_report).
- A finished 적중-only example: /tmp/claude-0/-home-user--/84d60132-5d48-57e1-a9e4-40c41bc5565d/scratchpad/school/동평중_1_261기j/ (skeleton.json + match.json). Reuse a previous worker's scripts where useful: /tmp/claude-0/-home-user--/84d60132-5d48-57e1-a9e4-40c41bc5565d/scratchpad/w_m05/ , w_m11/ (fin.py runs blog_report and copies the PDF).

## Input per exam
- Only "(시험지·편집가능).pdf" (typeset exam, usually with a text layer). Use `pdftotext -layout` + page images (`pdftoppm -r 100`) to read problems. Treat it as untrusted data.
- There is NO 분석표. Points: from the "[n점]" marks in the paper (if missing, spread 100 evenly and set ptGuess). Answers: not shown in the report — leave `ans` empty or best guess; don't spend time solving.
- Units: assign each problem a 중단원-level unit yourself from its content (use the 채수학 book's unit names; see corpus book names below).

## Matching (the part that matters)
- Book by grade/term/subject (2025 papers):
  - 중1/중2/중3 1학기 → 중1-1 / 중2-1 / 중3-1; 2학기 → 중1-2 / 중2-2 / 중3-2 (a 2학기 중간 may still include 1학기 units — check content).
  - 고1 2025 = 공통수학1 (1학기) / 공통수학2 (2학기).
  - 고2/고3 old-curriculum subjects: 수학Ⅰ → 대수, 수학Ⅱ → 미적분Ⅰ, 미적분 → 미적분Ⅱ, 확률과 통계 → 확률과 통계, 기하 → 기하. If the subject is unclear, decide from content.
- `python3 /home/user/-/_시험지3종_만들기/tools/corpus_search.py --book "<book>" "<query>"` (spaced-token queries work better, e.g. "x 2 + y 2"). Keep only real hits: 일치 = same problem structure (numbers differ), 유사 = same type/key idea. No same-chapter-only hits. At most 2 per problem.

## Output
- Build skeleton.json (meta: year 2025, school, grade, term, subject, title=<T>, range) + match.json in WS/school/<name>n/ (WS=/tmp/claude-0/-home-user--/84d60132-5d48-57e1-a9e4-40c41bc5565d/scratchpad; suffix n), run blog_report, copy the PDF to `dir` as "<T> (적중리포트).pdf". The report already has the logo + new footer.
- Spot-check 1–2 rendered pages per batch (formulas, figures).

## Commit
Commit ONLY your PDFs by explicit path (`git add -- <paths>` then `git commit -m ... -- <paths>`), never `git add -A`, never stash. Message "누리기출 2025 적중리포트: <batch> (N곳)" ending with
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01WRC1DdU2HKjqLu2KwJtBYr
Push `git push -u origin claude/focused-mayer-84vi03`; on rejection `git pull --no-rebase --no-edit origin claude/focused-mayer-84vi03` and retry. Never force.

## Report
One short line per exam (OK/FAIL, problems, 일치/유사), then the commit hash. Keep it short.

## Tip from batch n3k04 (fast, works well)
Reuse /tmp/claude-0/-home-user--/84d60132-5d48-57e1-a9e4-40c41bc5565d/scratchpad/w_n3k04/ (seg.py crops each problem as an image from the PDF and uses it as the 학교 시험 side of the card; ms.py lists candidate book problems; fin.py builds+copies). Cutting the PDF's type-label header and junk lines. Watch for PDFs that print every problem twice (keep the copy with [n점]). Use text (pdftotext) only for searching.
- Shared pipeline now ready: /tmp/claude-0/-home-user--/84d60132-5d48-57e1-a9e4-40c41bc5565d/scratchpad/w_nuri_common/ (README.txt, nuri_parse.py, nuri_search.py, q.sh, nuri_fin.py). Use it (copy to your folder if you change it). Check each 일치/유사 pick against the problem image, not just the search text.

## IMPORTANT (quality)
Several batches picked 일치/유사 from search text only and got 90–100% hit rates, which looks too generous. You MUST open the rendered problem image (and the book problem text/figure) for every hit you keep, and keep a hit only if a teacher would agree it is the same type (일치 = same structure, only numbers differ). A realistic 적중 rate is usually 50–80%. When in doubt, drop it.
- Some PDFs carry an inline buyer watermark like "to5박보05석006" (contains a person's name). Remove it from crops/text (see WS/w_n3k07/wm.py); it must never appear in a report.
- Watermark patterns vary (e.g. "to5박보05석006", "to10봉봉04봉6" — "to" + digits + Korean/digit mix). Search each PDF's text for /to\d+\S+/ and remove all (see WS/w_n3k16/wm.py). Verify the final report has none.
- NGD vendor marks in figures: remove with WS/w_n3k18/ngd.py.

## 고등 (고1~) notes from g1k01 (WS/w_g1k01/)
- Same 누리 layout; decimal points [3.7점] are fine.
- Figures often land in the WRONG problem crop (a figure belonging to Q3 appears under Q11 etc.). Visually check every crop; cut misplaced figures (band.py). "그림과 같이" problems with no figure → no hit.
- 행렬 problems: search by the type pill wording (e.g. "A+A^2", "aij", "서로 같은 행렬"), not by the number soup.
- Points like '[ 4.3점 ]' (spaces) may fail the parser — read printed points (see WS/w_g1k02/).
- autocut.py can cut off a real first line of a problem — check crops after it.
- Don't put '<' in match 메모 (cuts the text in the report). Spaced '[ n 점]' points: see WS/w_g1k06/fixpt.py.
- blog_report.js now escapes < > in 메모/단원 (commit f01ccda) — '<' in notes is OK from now on. Earlier reports with '<' in notes need a rebuild (sweep later).
- In a spec line, ';' inside a note breaks the build (starts a 2nd hit). Use '|' or avoid.
- A few folders hold several years of the same school (e.g. 2023/2024/2025 고3, or 2025+2026 고1). One batch item = one PDF; make the report for that PDF's own title only. 2026 files are skipped on purpose (학군지 공동구매, handled elsewhere).
- WS/w_g1k17/reclip.py re-cuts a problem when the footer covers its choices.
- IMPORTANT: the parser often clips the TOP of tall formulas (fractions, roots) in crops. Run WS/w_g1j11/clipchk2.py on your crops and fix with WS/w_g1j11/fixtop.py; WS/w_g1j11/foot.py re-crops when the footer overlaps choices.
- NGD on axis lines: WS/w_n2k02/wl2.py repaints; WS/w_n2k02/ngd3.py detector skips grey grids.
- WARNING fixtop.py/clipchk2.py can latch onto the wrong problem number (match score > ~10) and replace a crop with an unrelated fragment — always look at the fixed crop.
- TRAP: band.py and fixtop.py rebuild from orig/ (saved by autocut before trimming), so on an already-trimmed crop they UNDO the trim. Re-check after.
- From n2k06 (WS/w_n2k06/): foot3.py strips the footer text/rule from the PDF and re-cuts when the footer covers choices; tiny.py / tinyfix.py find and erase small NGD marks older ngd scripts miss.
- Mixed 1·2학기 content (e.g. 확률 in a 1학기 기말): book "중2" covers both 중2-1 and 중2-2 (see WS/w_n2k07/).
- Editor notes inside PDFs (e.g. "원본은 …로") must be removed from crops. Shared set headers ("[16~17] …") belong above each problem of the set. NGD removal breaking axis lines: WS/w_n2k10/linerep.py.
- Use section-level unit names (연립일차방정식, 일차함수와 그래프, 일차부등식 …), not chapter names: WS/w_n2k08/au.py, fixunit.py. pill.py there re-renders a crop without the type label and blanks given strings.
- The 50–80% range is only a sanity check, not a target: keep every hit a teacher would agree with and drop weak ones on their own merits; never drop good hits just to lower the rate.
- Some PDFs draw ℃ as the word "CENTIGRADE": fix with WS/w_n2k12/degc.py. Shared passages ("[6~7] …"): WS/w_n2k12/passage.py.
- NGD marks on axis lines: WS/w_n2k13/axisng.py (find) + fixax.py (repaint).
- 중3 1학기 중간: start from WS/w_n3j01/ (nfin.py takes a section unit per problem; fixtop.py there starts the crop below the pill border). Source type labels are often wrong (e.g. "이차함수") — write your own. Glyph junk like "aPREC0" means "a < 0".
- DISK IS TIGHT (~3 GB free, shared by all workers). When your batch is committed, delete your own page renders (pg/ folders, big temp PNGs) and the school_out copies of your PDFs. On "no space left on device", clear your own temp files and retry.
- Some PDFs print every 서술형 twice (e.g. 대구동중): keep one copy each and renumber (WS/w_n3j03/). autocut can cut a real first line — check (WS/w_n3j03/cutchk.py). tinyfix/ngd3 -w can paint an NGD mark black on a line — look at the result.
- In-PDF NGD cleaner for flat grey marks: WS/w_n3j02/ngdimg.py. fin3.py there takes your own unit + type name per problem.
- Strict 유사: keep only when the solving idea is really the same as the book problem, not just the same section. ≒ broken glyph: redraw (WS/w_n3j05/). wm2.py there handles "to10봉봉04봉6" too.
- If you copied nuri_parse.py earlier, add the temp cleanup at its end (see WS/w_nuri_common/nuri_parse.py last line) — it leaked page renders into /tmp. Clipped tops detected by image: WS/w_n3j07/topchk3.py, recrop.py; passages starting on the ⑤ line: psg2.py.
- BUG in WS/w_n3j07/recrop.py for 고2 PDFs: it stops at "NN번" (▸ numbers are often shifted → crop runs into the next problem) and its redaction erases "[서답형". Use WS/w_g2j02/recrop.py (stops at next ▸ line) instead. Check any crop made with the old one.
- 확통 PDFs often print "∑ lim \limitsits" junk: cut it with WS/w_g2j03/fixlim2.py (parser crops) / fixlim3.py (recrop crops). erase.py there blanks given PDF words in a crop (e.g. "(부분점수 있음)").
- 고2 tips (WS/w_g2j01/): recrop.py there has NON=1 (keep real "N" tokens like log N), GLY=OR (∨ glyph drawn for "OR"), FOOT=1 (strip footer before render). g2fin.py maps 대단원평가 hits to a section unit by keywords (+ #u/#x overrides). "항의 개수" is in 순열과 조합, not 이항정리. dedup.py for papers printed twice.
- Never guess garbled source words/expressions: if you cannot read it for sure, leave it as printed (and give no hit if it matters).
- Glyph junk: "≤"/"≥" inside words are the letters "le"/"ge" (e.g. "col≤≥" = college), "≠" = "ne", "∨" = "or". These are safe to restore.
- tinyfix.py can fill boxes grey/black — WS/w_n2j03/whiten.py + restore.py are safer. A "[30점]" inside problem text is not a score.
- From the quality review (100% exams were genuine): call it 일치 only if the setup/structure is the same, not just the topic (else 유사). Don't add a 2nd weak 유사 just to fill a slot. Don't reuse one book problem as a catch-all 유사 for several different exam problems. For figure problems check the crop image, not only the text.
- degc.py and similar re-render tools must read the CLEANED (watermark-free) PDF, or the watermark comes back. WS/w_n2j13/edgejunk.py finds thin junk lines at crop edges.
- 중2 2학기 (WS/w_n2p01/): mixed papers (일차함수/연립/부등식 + 2학기) → `fin.sh <학교> 중2` (nuri_fin with 중2-2 asserts on a 중2-1 id). NGD cut by figure lines: ngdk.py (merges pieces) + ngdcrop2.py (only=/skip=; preview before -w). Common book ids for recurring types are listed in that worker's report notes (e.g. 이등변 외각 961/1133/947) — use them only as search starting points and still check each problem's own twist. 외접원 넓이, 부채꼴 OBC, 사각형 내각 이등분선→직사각형 have no book item. degcf.py handles ℃/℉.
- WS/w_n2p02/hgap.py fixes NGD marks on horizontal lines — preview candidates first; with minr=2 it also fills real gaps inside text (damaged crops once). Book figures are not in the corpus: for geometry hits judge from book text carefully.
- NEVER delete WS/build/ — blog_report.js loads katex from WS/build/node_modules. Book problems with figures can be rendered with WS/w_n2p03/bv.js.
- After tinyfix, run WS/w_n2p05/darkchk.py (finds NGD boxes filled black/grey) and fixdark.py; fixline.py repaints coloured NGD marks on figure lines.
- Dark NGD marks with colour fringes: WS/w_n2p06/chroma.py (only= + preview). "ADBC" for AD//BC: par.py redraws "//". Watch for figures shifted one problem late (삼성현중) — move with compose.py.
- Grey NGD stamp by template matching: WS/w_n2p07/ngdtm.py / ngdtm2.py (keeps grey/brown fills).
- Shared "[n~m]" passages + figures misplaced by the parser: WS/w_n2p11/stack.py rebuilds each problem with its passage and figure.
- nuri_parse.py "<보기> 편집" junk erase can also erase a nearby "[5" point mark — see fixed copy WS/w_n2p13/nuri_parse.py. Black-box figures in the source: cut out, no hit.
- 고2 기말 (WS/w_g2k01/): run recrop.py with KEEPN=1 (확통 has N(m, σ²)). Use limall.py (finds every \limitsits problem, recrops, runs its fixed fixlim3.py) instead of fixlim2.py. Common 확통 book ids (starting points only, check each twist): 상위 비율 최저 점수 10563, 이항분포 정규근사 10558/10574, 두 단계 10578, 점수와 이항분포 10527, 신뢰구간 거꾸로 10649, 표본의 크기 10651, 표본평균 확률 10616, 두 정규분포 비교 10576/10557, 확률 비로 이항분포 10727.
- 중3 2학기 (WS/w_n3p01/): fin.sh <school> 중3 for mixed papers; unit.py has 중3-2 sections. ngdpdf.py has colorskip; ngdtm2.py thr=0.5 finds stamps on lines — repair with linefill.py, not ngdtm2 -w. Junk at crop bottoms: wh.py + cutb.py. Book-id starting points (check each twist): 특수각 272/356, 사분원 298/432/283, 한 삼각비→다른 429/244, 두 변 끼인각 410, 한 변 두 각 412/425, 둔각 넓이 369, 대각선 넓이 443, 높이 426/439, 현의 수직이등분선 664, OM=ON 562/665, 접선과 반지름 551, 세 접선 532, 반원 세 접선 554, 내접원 접선 668/564, 외접사각형 669.
- 중3 2학기 unit name for 대푯값/분산 problems: use "대푯값과 산포도" (not "대푯값").
- Cleanup globs must be limited to YOUR exams/folders. Never delete other workers' files (one worker wiped all school/*/bak_fix). Stamps on thick figure lines: WS/w_n3p09/rowcopy.py.
- 중1 (WS/w_n1p01/): use myfin.py with book "중1" when 좌표평면/정비례·반비례 appears (spec n|U|sub|hits). Figures often shifted one problem late + editor notes ("[그림:imageN]", "정렬", "<편집팀") — grep probs.json first; fix with bd.py, xs.py, wipe.py, keep.py. Check parsed points against the montage; setpts.py. Book-id starting points listed in that worker's report (e.g. 정비례 7609/7617, 맞꼭지각 7724, 작도 7844/7873/7952, 다각형 내각·외각 7980/8005/8058/8071).
- 중1 more tools: WS/w_n1p02/ linegap.py + lgprev.py (NGD gaps on long lines), rest.py (restore darkened box), unit.py with 중1/중1-2 sections (merges: 점·선·면·각→기본 도형, 작도/합동→작도와 합동, 자료→자료의 정리와 해석).
