# نونوغرام · Nonogram

An independent offline Arabic nonogram game for Android. No ads, tracking, or INTERNET permission.

Checkpoint 1: our own clue engine, line-constraint solver, unique/logical puzzle generator, 5x5 to 15x15 play, tap/drag fill or cross, 3 mistakes = loss, clue dimming, light/dark and victory screen. Rectangular puzzles are supported by the engine. Gameplay is original code; no third-party puzzle data or artwork is bundled.

The current debug build is a design checkpoint, not a release. Zoom/pan, history, save, hints, curated pictures, daily puzzle, stats, intro and final icon are next stages after review.

CI runs JVM solver/model tests, checks the offline manifest and exercises gameplay on an Android emulator.
