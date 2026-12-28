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

## Next
1. Watch CI run 52405979143 on puzzles-15 (build + emulator). Fix ONLY test code if red.
2. Merge puzzles-15 into main, tag v6, release "نونوغرام 0.2.6 (versionCode 6)" with
   app-release.apk + source zip + the contact sheets (/workspace/out/sheet_scenes*.png,
   sheet_animals5.png) and per-level numbers (level3 50, level4 50, total 300 lines).
3. Verify published bytes: re-download APK + zip, hash, compare cert DER to keystore.
4. Report to parent: release link, per-level numbers, swaps (شلال dropped for نافورة; دكان and
   مكتب بريد thinned; name suffixes), honest limits (emulator only, keystore public by his choice).

## Notes
- Rebuild numbers: `cd tools && python3 build_new15.py` -> by_level 3:50, 4:50.
- Append is idempotent-ish: run append_new15.py ONCE on a clean packs.txt (git checkout first).
