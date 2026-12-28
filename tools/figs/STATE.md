# 15x15 puzzle batches: state

Goal: 50 صعب (level 3) + 50 خبير (level 4) new 15x15 pictures, coloured, each with a
unique solution reachable by pure logic. Existing 200 pictures untouched.

## Tool
- `tools/art15.py` draws, gates (unique, logic-solvable, no empty row/column,
  asymmetric, fill 30-66%) and renders contact sheets with the sky behind the
  expert ones so they are judged as they will look.
- `tools/check_figs.py figs.<module> /workspace/out/sheet.png` draws one batch and
  writes its sheet; look at every sheet before trusting a figure.
- `tools/build_new15.py` runs every module, nudges a figure by a few cells when that
  makes it logic-solvable, applies all the app's rules, and prints the counts per
  level plus the failures. Writes /workspace/out/new15.json.

## Where the numbers stand (Dec 28)
- 58 of 66 figures pass everything: level 3 = 50 (target reached), level 4 = 8 of 50.
- Failing and needing a redraw: ديك (empty line after the nudge), ساعة منبه and مصباح
  (symmetric), مفتاح and مطرقة (fill too low, 27-28%), قفل، إبريق شاي، حقيبة (empty line).
- Weak but passing, worth replacing if time allows: قنفذ، سلة، جرة، فيل (weak trunk).

## Next
- 42 more level-4 scenes, in batches of 8, with the template that works:
  sky rows 0-3 (filled cells, with clouds and a sun), subject rows 4-12, ground rows
  13-14 (one solid row plus tufts). Keep the fill at or under 66%.
- Then: append to packs.txt (level 3 full=0, level 4 full=1 with the sky colour),
  add the test that every picture except the 70 legacy expert ones is logic-solvable,
  build via CI, publish 0.2.6 with APK + source + contact sheets.
