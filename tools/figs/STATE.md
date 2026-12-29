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

## Next (later round he asked for)
- سهل and متوسط: 50 puzzles each, same rules (coloured, logic-solvable, unique, no empty line,
  asymmetric, fill 30-66%). Same pipeline: tools/figs/*.py + build_new15.py + append_new15.py
  (add the new modules to MODULES, mark new lines with |logic, bump the promised count in EngineTest).

## Notes
- Rebuild numbers: `cd tools && python3 build_new15.py` -> by_level 3:50, 4:50.
- Append is idempotent-ish: run append_new15.py ONCE on a clean packs.txt (git checkout first).
