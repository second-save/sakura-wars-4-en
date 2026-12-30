# Status (update at every step)
**v1.1 (2026-12-30), packaged in `dist/`, not published:** films of Sakura 1-4 and Oogami made again after a player's report (stutter, double speed, freeze in every translated film; measured in Flycast: "Next Time" of Sakura 1 at 1.8x, then stuck).
Cause: re-encoded GOPs only had the right total size; their time codes were 0, up to a quarter of the timestamps were lost and the picture types were others (Sakura 4 has up to 19 B pictures in a row). `tools/sfd.py` + `tools/mpgenc.c` now put each picture in the place of the one it replaces, with its type and number; headers and timestamps are not touched (asserted).
Made with `tools/refilm.py KEY 1.0` (released disc, only the films replaced), so the rest is v1.0. Hashes of v1.0: `dist/v1.0-sha1/`. Also: Japanese card no longer flashes for 9 pictures after "NEXT TIME" in Sakura 1.
Checks: `work/vfilm.py KEY` (every film decoded and compared with the Japanese one), `work/playany.py` (films in the place of the boot film, speed measured, several Flycasts at once). Seen at the right speed in Flycast: Sakura 1 films 002, 023, 026, Sakura 2 film 43, Sakura 3 H108, Sakura 4 END. Oogami: only checked as files (its films stay black in the boot slot, the Japanese ones too; look at M0101 in a new game).
Memory checked 2026-12-28: Sakura 3/4 scripts had outgrown their 0x48000 bytes (fixed, asserted, `docs/formats-sw3.md`); Sakura 1 and Oogami allocate texts by file size, so longer ones are fine. `tools/grown.py KEY=BUILD` lists files bigger than the originals.
All eight games are packaged in dist/ (zip + sha1 list) and published on 2026-12-28 under github.com/second-save (one repo per patch, both Online games in one): `tools/publish.sh KEY` makes the page on branch pub-KEY and the release, `tools/trailer.py` the pictures and trailers (footage: `tools/cap.sh`). Trailers (one per patch, one for the series) and their YouTube texts are in `dist/trailers/`, not uploaded. Run `tools/release.py` one game at a time. Close Flycast with `kill -TERM` and wait 4 s, or the memory card file is cut short.
Left-over scan for S8C games: `work/jpscan2.py DISC.gdi`; Sakura 1 is clean (rest: browser, developer notes, two unreachable test scenarios in DPWWW).
## Sakura 1: done, v1.0 published 2026-12-28
Script, exe, staff roll, lettering, movies, both discs; release zip made with `tools/release.py sw1 1.0`, patches re-applied and verified.
Seen in game: boot of both discs, menus, save/load, disc change, all 8 minigames' first screens, every battle's opening, story scenes of episodes 1-3, 8-10,
all 32 translated movies, whole staff roll, bonus mode. Not seen: item screen, team attacks, game over, every line of the script, real hardware.
Warping to 0202 (save unusable) and 0905 (empty box) misbehaves on the Japanese disc too: it is the warp, not the patch.
Unsure (from sound only): movies 008, 013-016, 021, 104, 113 (short lines), songs in 111, 112 (112 left without subtitles), 114, 115; movie 103 may have one unheard line.
Unsure (script): 0900:299b "Kinofuda", 0900:28c5 says February in March (as in the Japanese), 0801:c44d speaker.
## Sakura 2: done, v1.0 published 2026-12-28
Build: `tools/sw2_build.py` (4 min, 90 s without movies). Formats: `docs/formats-sw2.md`.
Seen in game: boot, openings with lyrics, menus, save/load, scenes, battles 0 to 20 at their start (battle 4 and the first exercise also in play), all 9 minigames, card game, farewell scene, title cards and staff roll, "A Long Day at the Theater" with its song, film and picture lists, both directories and the combat exercise.
Jump to a minigame: `tools/sw2_warp.py s2d1 code c000 c00N c001 840 1 7ffe`, New Game (N: 1 Sakura, 2 Sumire, 3 Maria, 4 Kanna, 5 Iris, 6 Kohran, 7 Orihime, 8 Leni, 9 cards). Staff roll: `work/s2r.sh` (script command `c001 c001 0850`, disc 3).
Not seen: the "The End" card (EDDATA.ALL 0x147800, checked as a picture), end of most battles, opened entries of the directories, intermediate to special exercises, every line of the script, real hardware. Left: page tabs of the picture list (kanji 1 and 2).

## Oogami (og1, og2): done, v1.0 published 2026-12-28
Build: `tools/og_build.py og1 og2` -> `build/og/KEY`; text `text/og/en/*.tsv`, credits `text/og/credits.tsv`, printed play script `text/og/playscript.txt`, films `text/og/movies.tsv` (`tools/og_movie.py`); pictures `tools/og_art_*.py`. Formats: `docs/formats-og.md`.
Test: `SAVE=saveog tools/fc.sh $PWD/build/og/og1/disc.gdi` (delete `work/fc/saveog` after a run stopped while saving).
Seen: warnings, title, main menu, demo, first scenes, films with subtitles, theater map, flyer minigame and its result, saving. Also seen with `tools/og_extras.py og1 [end|end2]` (test disc `build/warpog`, everything in Extras open, credits on Edit Movies): options, extras, film menus, goods, bromides, album, autographs, script reader, all 6 minigames, both credit rolls, timed choices, disc 2's boot.

## Kinematron (kn): done, v1.0 published 2026-12-28
Build: `tools/kn_build.py` -> `build/kn/kn`. Texts `text/kn/`, pictures `tools/kn_art_*.py`. Leftovers of other mailers (Hello Kitty, Love Hina) stay.
Seen: start, system file, title, all menus, stamps, paper, album, address book, submenus (L/R triggers = `k3`/`k9` in `run.sh`), letter editor. Not reachable: sending, received mail. The system file saves and loads (the earlier failure was a card file cut short by `kill -9`).

## Online Teito, Online Paris (ont, onp): done, v1.0 published 2026-12-28
Build: `tools/on_build.py ont|onp` -> `build/on/KEY`. Texts `text/on/en`, pictures `tools/on_art_*.py`, briefs in `docs/`. Window lines are checked against the Japanese width per window type (`tools/on_windows.py`).
Test: `work/ontour.sh ont GAME SHEETS` (save folder `work/fc/saveont` holds a registered player). Seen (Teito): title, registration, memory card, menus, all offline games (koi-koi, daifugo, poker, mahjong, special mahjong) with bubbles and result boards. Not reachable without the servers: map, notebook, shop, orders, talk show (only checked as pictures and text).
Left Japanese: Dream Passport browser, kana keyboard, insult list, debug logs.

## Notes on Sakura 3 and 4 formats
SW3 fonts: `SKFONT.CG` 26x26, `SKFONT2` 24x24, `SKFONT3`, `4` 22x22; linear 4-bit, 3488 glyphs in the order of Sakura 2.
SW3 scripts `ADVDATA/SCRIPT/*.SBX` (battle `*.SBN` and minigames: `ASCR`, size, then the script unpacked): header `ASCR`, u32 packed area, u32 unpacked size, u32 PRS size, then PRS data (`tools/prs.py`); unpacked `BA AF 55 CC` script: u32 [1] = string area (u32 offsets from its start, then NUL-ended Shift-JIS strings), [2] = number of strings, [3] = 24, [4] = functions (16 bytes each); `//` = new line, function names kept.
Formats seen, nothing started: SW3/4 `ADVDATA/*.DAT`, `SKFONT.CG`, `.CBD/.BC/.GDO`; Oogami `.BIN/.PVX/.PVR/.SFD`; Kinematron `LH_MAILER` PVR; Online `.DAT/.PAK/.CNK/.CSD`.
SW3 text codes: `@fsW,H` letter size, `@fmX,Y` advance, `@tN,N` position; system messages and place names are in `1ST_READ.BIN` (0x20c000-0x224000).
SW3 script code (u16): `8xxx` = number or string index, a line ends with `0001`; `WHO a b c 0 1000` = face (who: 1 Ogami, 3 Glycine, 7 Grand Mere), `STRING 0 1200` = message (speaker = last 1000). Reader/writer `tools/sw3_db.py`.

## Sakura 3: done, v1.0 published 2026-12-28
All on 3 discs (`tools/sw3_build.py`): script (32,404 lines), voiced lines (`text/sw3/lip.tsv`), program and overlay texts, pictures, movies (songs excepted), staff roll. Formats: `docs/formats-sw3.md`.
Test: `tools/sw3_warp.py s3d1 S0203|MGTEST|EBG_VIEWER|G05` (New Game starts that scene or battle), then `SAVE=save3 tools/fc.sh $PWD/build/warp3/disc.gdi`.
Seen in game: menus, options, save and Continue, minigames, viewer, title cards, staff roll, most battles at their opening. Not seen: battles G07, G09, G11, G12, G14, G16. Left as is: Dream Passport.

## Sakura 4: done, v1.0 published 2026-12-28
Same engine and tools as 3: `tools/sw3_build.py s4` -> `build/sw4/s4`; texts `text/sw4` (script, exe, staff, movies), `text/sw4m` (tile game, viewer, map); pictures `tools/sw4_art_*.py`; films named `S4_NAME`; voiced lines in LIPSYNC1-4 (`text/sw4/lip.tsv`). A module short of room gets blanks of one byte (`) (`tools/sw3_mod.py`).
Test: `tools/sw3_warp.py s4 S0210|G02`, `SAVE=save4 tools/fc.sh $PWD/build/warp3/disc.gdi`. Seen: menus, save and Continue, scenes, tile game, viewer, battles at their opening (4 and 5 only there), poem and staff roll.
Sideways lettering made level 2026-12-28 (rule in `docs/decisions.md`). Seen in game: title menu (Up/Down work too), opening poem, brush title. Only checked as pictures: place plates, enemy cards, machine names, "Back" of the save menu, and the Capt. / Vice Capt. plates of Sakura 3. The other games followed the same day. Seen in game: Sakura 1 loading screen and Koi-Koi name plate; Sakura 2 loading screen, card menu and rival plates; Oogami script contents (rows, Up/Down), page tabs L/R, bromides and autographs panels, Speed board and menu. Only checked as pictures: Sakura 2 battle loading strip, names on the Oogami bromides, the ladies' boards in Speed, ticket stubs, Online streamer and Onsen Card (online only). Upright letters one below the other: Online streamer and Onsen Card. Left turned in the texture because the game turns it upright: Online "GUIDE #0", "Double Four".

**CHD (2026-12-29):** `tools/chd.sh` makes one CHD per disc from `build/` into `dist/chd/` (ignored, whole games: never publish) and compares each, unpacked, with the build. All 14 match; one disc per game seen starting in Flycast.

**Clean-up (2026-12-29):** `build/`, the extracted game files, caches, test pictures and publishing worktrees were deleted to save space. To get them back:
- English discs, exactly as released: patches of `dist/*.zip` on `sakura-*` (all 14 checked against `dist/*-sha1.md` first). `tools/chd.sh` wants them at `build/GAME/DISC/`, or build from source.
- Before a build from source: `work/venv/bin/python tools/restore.py` (game files in `work/`); the first build redoes all films and pictures, so it is slow.
- Trailers: films `work/media/KEY_NAME.sfd` = file NAME.SFD of the English disc (`tools/gdi.py`). Recordings (`work/media/cap`), wav and adx are still there.
- Sakura 2 picture index `work/idx2.pkl` and `work/pub/KEY` are remade by the tools.
