# 15x15 puzzle batches: state

Goal: 50 صعب (level 3) + 50 خبير (level 4) new 15x15 pictures, coloured, each with a
unique solution that a player can reach by pure logic. Existing 200 pictures untouched.

## Tool
- `tools/art15.py` draws and gates (unique, logic-solvable, no empty row/column,
  asymmetric, fill in range) and renders contact sheets with Arabic names.
- `tools/check_figs.py figs.<module> /workspace/out/sheet.png` draws, repairs if
  needed (smallest nudges), prints the audit per figure and writes the sheet.
- Look at every sheet before trusting a figure.

## Done and good (all pass the gate, all read as their name)
animals.py: قطة كلب بومة ثعلب أسد حصان أرنب (فيل is weak: trunk too thin, redraw)
animals2.py: نمر دب ضفدع فأر بطريق زرافة

## Needs redraw
فيل (thin trunk), قرد (brown blob), ديك (red blob, empty row)

## Next
- Finish animal faces, then people (أنشطة), things (أشياء), scenes (مناظر).
- Level 4 pictures: full=1 with a background colour; shape still gated the same way.
- Then append to packs.txt, add the logic-solvability test for everything except the
  70 legacy expert puzzles, build via CI, publish 0.2.6 with APK + source + sheets.
