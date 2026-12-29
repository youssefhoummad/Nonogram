# 15x15 puzzle work — state

## Done
- Level 3 (صعب): 50/50 gated green (unique, logic-solvable, no empty line, asymmetric, fill 30-66%).
- Level 4 (خبير): 50/50 gated green, all full-colour (sky #8CCBF0 background).
- All 100 appended to app/src/main/assets/packs.txt, each new line ending in `|logic`.
  New lines are the LAST 100 lines of the file. 9 name collisions got a " ٢" suffix.
- EngineTest: pictureRulesAndSolvability now asserts every level<4 picture AND every `|logic`
  picture is logic-solvable (asserts exactly 100 promises, and all are present in the parse).
  fullColourPicturesColourEveryCell: size>=110, colours>=4 (was 5; برج تلفزيون has 4 incl. sky).
- Version bumped 0.2.6 / versionCode 6, pushed to branch puzzles-15 (commit 60b911d).

## Released (round 1 done)
- CI run 52405979143: build success, screenshots (emulator) success.
- Merged to main (062273e), tag v6, release https://github.com/youssefhoummad/Nonogram/releases/tag/v6
  assets: nonogram-0.2.6.apk (sha256 e9dcd39c19dfc9ae28656c2648abf631026612c154e7303197ee9328406d8f4b),
  nonogram-0.2.6-source.zip (sha256 d7ee481e9cd300cf263d68062d86b8f32cca1a8e6c47ffcc4ccc64eb60552eec),
  sheet_animals5.png, sheet_scenes6.png, sheet_scenes7.png. APK re-downloaded and hashed: same bytes.
- Parent reported.

## 0.2.7 (new badge)
- «جديد» badge beside the help (💡) button on the puzzle screen, only for the 100 `|logic` pictures.
  Picture.isNew = field 9 == "logic". No done-condition, so it stays after solving.
- Harness extra `--es pic <cat/name/size>` opens a known picture (debug only; normal launches unaffected).
- CI gate Stage8 in ci/check.py: opens a 0.2.6 puzzle and an old level-4 puzzle, asserts badge_new
  present / absent. Run 52441379793 green (build + screenshots).
- Released: https://github.com/youssefhoummad/Nonogram/releases/tag/v7 (tag v7 = 62066e6)
  apk sha256 d1f3132c5897cadcf64f664fdff9197edd807c93bc1328a430eeb176b737e223,
  source sha256 331d6f89bb8452aaf6478fef1c95e0563be818d015f9f6f0b79cb4659cdb5672. Both re-downloaded and hashed.

## 0.2.8 — difficulty rework of صعب (in progress)
His verdict on 0.2.7: every new puzzle is far too easy. Measured and confirmed:
- grade.py grades any pack line: LINE / PROBE1 / PROBE2 / DEEP, plus line_pct and probe count.
- All 100 puzzles added in 0.2.6 are LINE (line solving finishes them). The 70 legacy expert ones
  are 44 PROBE1 / 20 PROBE2 / 6 DEEP, so the old tier is genuinely harder.
- Style gap measured over rows/columns: my new pictures average 1.68 runs per line, 0.43 single-cell
  runs, max run 15 (full rows); legacy expert averages 3.61 runs, 1.84 single-cell runs, max run 9.6.

Scope now (settled by him): only صعب. 15×15, non-LINE, unique solution, readable picture, badge
unchanged, خبير untouched (legacy 70 and the 50 added), no 20×20 anywhere.

Tooling built and kept:
- tools/grade.py  graded solver + Board(n,cells) + unique(n,cells,node_cap) bounded uniqueness.
- tools/harden.py flip/rules_ok/to_cells helpers; tools/harden2.py resumable 2-cell search.
- tools/harden3.py hill-climb search seeded from a drawing (2-cell mutations).
- tools/figs/hard1.py first batch drawn in the detailed style (قطة سمكة فراشة مفتاح).

What the experiments show (all measured, not guessed):
- Single-cell changes almost never keep the solution unique; 2-cell search finds a valid version for
  roughly 1 picture in 4 of the OLD drawings, and none of the hard1 drawings yet.
- Outlines/hatching make a picture non-LINE at once, but they drop fill below the 30% floor and lose
  uniqueness (symmetric compositions give 2 solutions).
- Conclusion: the pictures must be drawn asymmetric and detail-rich from the start, with the grader
  in the loop while drawing. That is the work left for 0.2.8.

Generator built: tools/gen.py (resumable). For each picture it tries the drawing as-is, then seven
style transforms (lattices, diagonal and stripe detail), then a one-cell repair on each, accepting only
unique + rules + PROBE1/PROBE2. Yield measured: 21 of 50 accepted, ~2.6 s per picture, results in
/workspace/out/gen/L3_<name>.json, contact sheet /workspace/out/sheet_hard3.png.
Problem with that yield: the transforms are what makes them hard, and the sheet shows they also degrade
the art (stippled/dotted versions, a few unrecognisable). Not shippable as-is.

Decision for the next runs: draw the replacements by hand in the dotted style his legacy pictures use
(asymmetric, ~3.5 runs per line, fill 35-45%), checking each with tools/figcheck.py while drawing.
Recipe helpers: figcheck.check(name, rows) takes 15 ASCII rows (letters = art15 palette, '.' empty).

BREAKTHROUGH (works): tools/specks.py adds 3-7 isolated detail cells to a drawing. Isolated cells give
rows/columns "1 1"-style clues that line solving cannot place, and the columns then force them, so the
picture becomes PROBE1/PROBE2 while staying unique and keeping its shape. Resumable per picture in
/workspace/out/specks/. 49 of 50 done (48 PROBE1 + PROBE2 mix); أرنب resists every search so far (70 s of tries), it needs a redraw, line_pct median 92.9 (legacy PROBE1 median
82.7, max 95.1). Added cells are recoloured to sky #8CCBF0 so they read as dust/stars, not confetti:
tools/figs/specks_ready.json, sheet /workspace/out/sheet_specks_sky.png.

## 0.2.10 — readability pass (shipping)
Method that keeps the picture readable AND hard: thin only the INTERIOR, keep the outline whole
(tools/outline_run.py). 42 of 50 figures redrawn this way, 8 kept from 0.2.9 (no in-band candidate with
the outline intact). Selected set tools/figs/final_sab3c.json.
Numbers from packs.txt: median stall 74.2% (legacy 75.1%), min 30.2, max 89.8, 36 PROBE1 / 14 PROBE2,
none LINE. Sheet /workspace/out/sheet_0210.png, chart /workspace/out/chart_difficulty_0210.png.
Still imperfect: the eight kept from 0.2.9 (ثعلب ديك كأس شاي مقص هاتف سلة كرسي سطل) plus حمار (connectivity
0.56) and خنزير. Targeted search (fix8.py: outline whole, big>=0.95, cov>=0.75, in band, unique) found
NOTHING for any of the eight — it is the objects, not the method. Proposal sent to main: swap those slots
for objects with one strong silhouette (جزمة، مفتاح، ساعة، مظلة، إبريق، فنجان، قفص، ذئب), each drawn and
gated; alternative is 42 puzzles, not recommended. 0.2.10 is published on GitHub but HELD from the user
until he reports on 0.2.9 or an emulator run is attached.

## 0.2.9 — rebuild صعب against the legacy tier
His verdict on 0.2.8: still easy, «تعلم من الألغاز القديمة». My error: a HIGHER line_pct means EASIER,
so my 93% median was worse than the legacy tier (overall median 75.1, PROBE1 subset 82.7).
Legacy profile, measured over the 70: 44 PROBE1, 20 PROBE2, 6 DEEP, line_pct min ~9, median 75.1, max ~95.

Method that works (tools/thin.py): randomly thin the solid drawing (p 0.5-0.9). That reproduces the
legacy properties (separate small parts, gaps inside the shape, nothing filled end to end, ~3.5 runs
per line) and it drops line_pct hard. Candidates kept only if rules pass, solution unique, line_pct <= 92.
Results in /workspace/out/thin/<name>.json (many candidates per picture).

State: all 50 have candidates inside the target band (cov >= 0.60, line_pct 18-90, PROBE1/2). Selected set
tools/figs/thin_picked.json: median line_pct 71.6 (legacy 75.1), min 19.6, max 89.8, 38 PROBE1 / 12 PROBE2.
Sheet /workspace/out/sheet_thin4.png.
Open: readability. Some thinned versions are blobs (grey and green ones). Main's rule: unreadable = failure,
redraw rather than thin. Next run: readability pass over the 50 (drop/redraw the blobs), then the swap.

OLD (41 of 50) state: the selected set (tools/figs/thin_picked.json) has
median line_pct 60.0 vs legacy 75.1, 27 PROBE1 / 9 PROBE2 / 5 DEEP. Contact sheet
/workspace/out/sheet_thin.png.
Stuck (no candidate after ~20 s each): بطريق، بومة، جمل، حذاء، رجل، سلة، طبيب، كرسي، مقص — these need a
redrawn figure in the sparse style, which is what the next run does.

## 0.2.8 (shipped, superseded) — https://github.com/youssefhoummad/Nonogram/releases/tag/v8 (tag v8, commit 04ce9be).
- 50/50 صعب replaced: 45 PROBE1 + 5 PROBE2, none LINE, all unique, line_pct median 93.3.
- CI run 52449153230 green: build (unit tests + difficulty gate + APKs) and screenshots.
- apk sha256 52482135eaef691337e4dfa541432235c2e95c475dbfd30e38405603456c956b,
  source sha256 fdc51bc647282001a66d45c4837de7ede92b844aa899b0bf354be6b03b918bc9.
- أرنب: its three full-width ground rows were replaced by a broken ground line before it hardened.
- Tools: specks.py (the winning method), swap_packs.py, grade.py --check (now a CI step).

Remaining for 0.2.8 (historical):
1. Finish the other 14 (rerun `python3 tools/specks.py 95` a few times, it resumes).
2. Write the 50 grids into packs.txt in place of the current level-3 lines, keeping name/category and
   the |logic marker, and record the measured band (e.g. |logic|p1) so CI can check it.
3. EngineTest: propagation-solvability must no longer be required for the |logic pictures (they are
   PROBE1/2); assert instead that every |logic line carries a recorded band and that the count is 50.
   Add a CI step running tools/grade.py to re-measure and fail on a LINE picture.
4. Bump to 0.2.8 / versionCode 8, push, watch CI, then tag + release with the numbers.

## Next (later round he asked for)
- سهل and متوسط: 50 puzzles each, same rules (coloured, logic-solvable, unique, no empty line,
  asymmetric, fill 30-66%). Same pipeline: tools/figs/*.py + build_new15.py + append_new15.py
  (add the new modules to MODULES, mark new lines with |logic, bump the promised count in EngineTest).

## Notes
- Rebuild numbers: `cd tools && python3 build_new15.py` -> by_level 3:50, 4:50.
- Append is idempotent-ish: run append_new15.py ONCE on a clean packs.txt (git checkout first).
