# Sakura Wars 4: Fall in Love, Maiden — English translation (Dreamcast)

A fan translation of *Sakura Taisen 4: Koi Seyo Otome* (Sega / Red / Overworks, Dreamcast, 2002), サクラ大戦4 ～恋せよ乙女～. **Version 1.0**, 1 disc.

The troupes of Tokyo and Paris share one stage in the last chapter of Ichiro Ogami's story.

![Sakura Wars 4: Fall in Love, Maiden in English](docs/media/sakura-wars-4-en.gif)

| | | |
|---|---|---|
| ![](docs/media/01_title.png) | ![](docs/media/02_menu.png) | ![](docs/media/03_poem.png) |
| ![](docs/media/04_system-file.png) | ![](docs/media/05_film.png) | ![](docs/media/06_reinforcements.png) |
| ![](docs/media/07_kohran.png) | ![](docs/media/08_demon-automaton.png) | ![](docs/media/09_staff-roll.png) |

## Translation status

| Part | Status |
|---|---|
| Story, choices, battles, voiced lines, bonus mode | English |
| Menus, save screens, tile game, viewer, map | English |
| Opening poem and brush titles | English, laid out from left to right |
| Movies | Subtitles and title cards |
| Staff roll | English |
| Songs in movies | Not subtitled |
| Dream Passport web browser on the disc | Japanese |
| Shop signs, posters, seals and emblems inside the artwork | Japanese |

No honorifics. One glossary keeps names, places and terms the same in all eight Dreamcast games of the series.

The other games: [Sakura Wars](https://github.com/second-save/sakura-wars-1-en), [Sakura Wars 2](https://github.com/second-save/sakura-wars-2-en), [Sakura Wars 3](https://github.com/second-save/sakura-wars-3-en), [The Struggles of Ichiro Ogami](https://github.com/second-save/struggles-of-ichiro-ogami-en), [Kinematron](https://github.com/second-save/sakura-wars-kinematron-en), [Sakura Wars Online](https://github.com/second-save/sakura-wars-online-en).

## Applying the patch
You need your own copy of the game as GDI. On each disc only the last data track changes:

| track03.bin | Japanese SHA-1 | patched SHA-1 |
|---|---|---|
| Disc 1 | `48e41a3d4e1472fd027f4a39970dca67ebea43e7` | `aeb36efc858efe7f4a86919676970b110c011d19` |

Download the zip from the [Releases page](https://github.com/second-save/sakura-wars-4-en/releases/latest) and apply it with [xdelta3](https://github.com/jmacd/xdelta) or [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher):

```
xdelta3 -d -s track03.bin disc1-track03.xdelta track03.en.bin   # Disc 1
```

Put each new file in place of `track03.bin`, under the same name, and keep the `.gdi` and the other tracks. A checksum error means your image is a different dump.

## Known issues
- Tested in the Flycast emulator only, not on a real Dreamcast. It was checked by jumping to scenes and battles, not by playing from start to finish. If a line overflows, reads wrong or a scene misbehaves, please open an issue with a screenshot.
- Battles were watched at their opening only.
- Place plates, enemy name cards and machine names were only checked as pictures.
- The title menu is now a normal list; Up and Down work as well as Left and Right.
- Movie dialogue was transcribed from the sound by machine; a few short lines are best guesses.
- Staff and voice actor names were read from kanji; readings of less known people are guesses.
- A few suggestive lines about underage characters were reworded. No story content was removed; the voices still say the original.
- Saves from the Japanese version were not tested with the patch: start a new game.

## Building from source
This repository holds the shared source of all eight translations. Python 3 with `numpy` and `pillow`, ffmpeg, xdelta3 and your own discs; `AGENTS.md` lists the commands, `docs/status.md` what was checked, `docs/formats-*.md` the file formats, `glossary.md` the names.

Unofficial fan work, not affiliated with Sega or Red. No game data is distributed: do not ask for discs or pre-patched images. Translated with AI assistance (Claude) and checked in the emulator.

If you enjoy it: [ko-fi.com/second_save](https://ko-fi.com/second_save)
