"""Public pages of a game: pages.py sw1 -> README.md and work/pages/sw1-notes.md (text of the GitHub release). Hashes from dist/*-sha1.md, pictures in docs/media (tools/trailer.py)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
BASE = [('Dream Passport web browser on the disc', 'Japanese'), ('Shop signs, posters, seals and emblems inside the artwork', 'Japanese')]
NODC = 'Tested in the Flycast emulator only, not on a real Dreamcast.'
JUMP = 'It was checked by jumping to scenes and battles, not by playing from start to finish. If a line overflows, reads wrong or a scene misbehaves, please open an issue with a screenshot.'
SUBS = 'Movie dialogue was transcribed from the sound by machine; a few short lines are best guesses.'
STAFF = 'Staff and voice actor names were read from kanji; readings of less known people are guesses.'
SOFT = 'A few suggestive lines about underage characters were reworded. No story content was removed; the voices still say the original.'
SAVE = 'Saves from the Japanese version were not tested with the patch: start a new game.'
FILMS = '**New in 1.1:** the translated movies play at the right speed. In 1.0 they could stutter, run too fast and then freeze, because the re-encoded parts had lost the timing marks of the original. The rest of the game is as in 1.0, so saves of 1.0 should keep working. Apply the patch to the Japanese disc, not to a patched one.'
G = {
 'sw1': dict(slug='sakura-wars-1-en', zip='sakura-wars-1', title='Sakura Wars', jp='サクラ大戦', orig='*Sakura Taisen* (Sega / Red, Dreamcast, 2000)', disc='2 discs', track='track03.bin',
   lead='Ensign Ichiro Ogami is posted to the Imperial Theater in a steam-powered Tokyo, where the actresses of the Imperial Opera Revue are also the pilots who defend the city.',
   parts=[('Story, choices, free-roaming scenes, battles, "Long Day at the Theater"', 'English'), ('Menus, save screens, minigames, hanafuda, memory card screens', 'English'), ('Movies', 'Subtitles, redrawn title cards and previews, lyrics of the opening song'), ('Staff roll and end cards', 'English'), ('Other songs', 'Not subtitled'), ('Title logo', 'Japanese, with "Sakura Wars" beside it')],
   issues=['Not seen on screen: the item screen, team attacks, game over and many ordinary lines of the script.'], note='This is a new translation made from the Japanese text of the Dreamcast version. Nothing comes from the fan translations of the Saturn version.'),
 'sw2': dict(slug='sakura-wars-2-en', zip='sakura-wars-2', title='Sakura Wars 2: Thou Shalt Not Die', jp='サクラ大戦2 ～君、死にたもうことなかれ～', orig='*Sakura Taisen 2: Kimi, Shinitamou Koto Nakare* (Sega / Red / Overworks, Dreamcast, 2000)', disc='3 discs', track='track03.bin',
   lead='Ogami returns to the Imperial Theater, now with Orihime Soletta and Leni Milchstrasse in the troupe, as the Black Demon Society moves against the capital.',
   parts=[('Story, choices, battles, combat exercises, "A Long Day at the Theater"', 'English'), ('Menus, save screens, all nine minigames, card game, directories, memory card screens', 'English'), ('Movies', 'Subtitles, redrawn title cards, lyrics of the opening song'), ('Staff roll and end cards', 'English'), ('Other songs', 'Not subtitled'), ('Title and card game logos', 'Japanese')],
   issues=['Battles were watched at their start; the end of most of them was not seen, nor were the opened entries of the directories and the harder combat exercises.', 'The two page tabs of the picture list still carry the kanji for 1 and 2.'], note='This is a new translation made from the Japanese text of the Dreamcast version. Nothing comes from the fan translations of the Saturn version.'),
 'sw3': dict(slug='sakura-wars-3-en', zip='sakura-wars-3', title='Sakura Wars 3: Is Paris Burning?', jp='サクラ大戦3 ～巴里は燃えているか～', orig='*Sakura Taisen 3: Paris wa Moeteiru ka* (Sega / Red / Overworks, Dreamcast, 2001)', disc='3 discs', track='track03.bin',
   lead='Ogami is sent to Paris to lead the new Paris Combat Revue: Erica Fontaine, Glycine Bleumer, Coquelicot, Lobelia Carlini and Hanabi Kitaoji.',
   parts=[('Story, choices, battles, voiced lines, bonus mode', 'English'), ('Menus, save screens, minigames, item viewer, title logo', 'English'), ('Movies', 'Subtitles and title cards'), ('Staff roll', 'English'), ('Songs in movies', 'Not subtitled')],
   issues=['Battles 7, 9, 11, 12, 14 and 16 were never seen running; most others only at their opening.', 'The "Capt." and "Vice Capt." plates were only checked as pictures.']),
 'sw4': dict(slug='sakura-wars-4-en', zip='sakura-wars-4', title='Sakura Wars 4: Fall in Love, Maiden', jp='サクラ大戦4 ～恋せよ乙女～', orig='*Sakura Taisen 4: Koi Seyo Otome* (Sega / Red / Overworks, Dreamcast, 2002)', disc='1 disc', track='track03.bin',
   lead='The troupes of Tokyo and Paris share one stage in the last chapter of Ichiro Ogami\'s story.',
   parts=[('Story, choices, battles, voiced lines, bonus mode', 'English'), ('Menus, save screens, tile game, viewer, map', 'English'), ('Opening poem and brush titles', 'English, laid out from left to right'), ('Movies', 'Subtitles and title cards'), ('Staff roll', 'English'), ('Songs in movies', 'Not subtitled')],
   issues=['Battles were watched at their opening only.', 'Place plates, enemy name cards and machine names were only checked as pictures.', 'The title menu is now a normal list; Up and Down work as well as Left and Right.']),
 'og': dict(slug='struggles-of-ichiro-ogami-en', zip='struggles-of-ichiro-ogami', title='The Struggles of Ichiro Ogami', jp='大神一郎奮闘記', orig='*Oogami Ichirou Funtou-ki* (Sega / Red, Dreamcast, 2000)', disc='2 discs', track='track3.bin',
   lead='A comic side story around the stage show "The Scarlet Lizard": Ogami runs errands, tears tickets and hands out flyers at the Imperial Theater, with films of the real show and its cast.',
   parts=[('Story, choices, theater map, six minigames', 'English'), ('Menus, album, bromides, autographs, the whole printed play script', 'English'), ('Films of the stage show', 'Subtitles, songs included'), ('Credits', 'English')],
   issues=['The rematch choice of the Speed card game, the names on the bromide photos and the ticket stubs were only checked as pictures.', 'Jokes that depend on Japanese puns were replaced with English ones.', 'The script contents page was rebuilt as rows and is used with Up and Down.']),
 'kn': dict(slug='sakura-wars-kinematron-en', zip='sakura-wars-kinematron', title='Sakura Wars: Kinematron Flower Division Mail', jp='サクラ大戦 キネマトロン花組メール', orig='*Sakura Taisen Kinematron Hanagumi Mail* (Sega / Red, Dreamcast)', disc='1 disc', track='track3.bin',
   lead='The e-mail program of the series: write illustrated letters with stamps, stationery and pictures of the Flower Division.',
   parts=[('Menus, messages, help, address book, album', 'English'), ('Stamps, stationery and letter tools', 'English'), ('On-screen kana keyboard', 'Japanese kana, plus Latin letters and digits (keys in English)')],
   issues=['The mail service closed long ago: letters can be made and saved, but sending and receiving are gone and could not be tested.', 'Unused leftovers of other mail programs on the disc stay as they are.'], plain=1),
 'on': dict(slug='sakura-wars-online-en', zip='sakura-wars-online', title='Sakura Wars Online: Imperial Capital and Paris', jp='サクラ大戦オンライン ～帝都の長い日々～ / ～巴里の優雅な日々～', orig='*Sakura Taisen Online: Teito no Nagai Hibi* and *Paris no Yuuga na Hibi* (Sega / Red, Dreamcast, 2001)', disc='both games', track='track03.bin',
   lead='Two network games full of card games and mahjong with the casts of Tokyo and Paris. The servers are gone, but koi-koi, daifugo, poker and mahjong still work offline.',
   parts=[('Title, registration, menus, offline games, the characters\' lines', 'English'), ('Online park, notebook, shop, room, character editor', 'English, checked only as text and pictures'), ('Staff roll', 'English'), ('On-screen kana keyboard', 'Japanese kana, plus Latin letters and digits (keys in English)'), ('Posters, playing cards and tiles', 'Original artwork')],
   issues=['The servers closed long ago, so the online parts could not be tested in the game.', 'The Paris disc was only checked up to its menus; it shares its texts and pictures with the Tokyo disc.', 'Jokes that depend on Japanese puns were replaced with English ones.'], plain=1, names=('Imperial Capital (Teito)', 'Paris'))}


def page(k):
    ver = '1.0' if k in ('kn', 'on') else '1.1'; news = '' if ver == '1.0' else FILMS
    g = G[k]; slug = g['slug']; url = 'https://github.com/second-save/' + slug; raw = 'https://raw.githubusercontent.com/second-save/%s/main/docs/media/' % slug
    pics = sorted(f for f in os.listdir('docs/media') if f.endswith('.png')) if os.path.isdir('docs/media') else []; assert len(pics) >= 6, (k, pics)
    rows = [l.split('|')[1:-1] for l in open('dist/%s-sha1.md' % k)][2:]; n = len(rows); disc = lambda i: g.get('names', ('Disc 1', 'Disc 2', 'Disc 3'))[i]
    sha = '| %s | Japanese SHA-1 | patched SHA-1 |\n|---|---|---|\n' % g['track'] + ''.join('| %s |%s|%s|\n' % (disc(int(r[0]) - 1), r[2], r[3]) for r in rows)
    cmd = '\n'.join('xdelta3 -d -s %s disc%d-track03.xdelta %s   # %s' % (g['track'], i + 1, g['track'].replace('.bin', '.en.bin'), disc(i)) for i in range(n))
    issues = [NODC + ' ' + JUMP] + g['issues'] + ([] if g.get('plain') else [SUBS]) + ([] if k == 'kn' else [STAFF]) + ([] if g.get('plain') else [SOFT]) + [SAVE]
    grid = ''.join('| ' + ' | '.join('![](docs/media/%s)' % p for p in pics[i:i + 3]) + ' |\n' for i in range(0, len(pics) // 3 * 3, 3))
    others = ', '.join('[%s](https://github.com/second-save/%s)' % (o['title'].split(':')[0] if o['slug'] != 'sakura-wars-kinematron-en' else 'Kinematron', o['slug']) for q, o in G.items() if q != k)
    open('README.md', 'w').write(f'''# {g['title']} — English translation (Dreamcast)

A fan translation of {g['orig']}, {g['jp']}. **Version {ver}**, {g['disc']}.

{g['lead']}

![{g['title']} in English](docs/media/{slug}.gif)

| | | |
|---|---|---|
{grid}
## Translation status

| Part | Status |
|---|---|
''' + ''.join('| %s | %s |\n' % p for p in g['parts'] + (BASE[:1] if g.get('plain') else BASE)) + f'''
No honorifics. One glossary keeps names, places and terms the same in all eight Dreamcast games of the series.{' ' + g['note'] if 'note' in g else ''}

The other games: {others}.

## Applying the patch
You need your own copy of the game as GDI. On each disc only the last data track changes:

{sha}
Download the zip from the [Releases page]({url}/releases/latest) and apply it with [xdelta3](https://github.com/jmacd/xdelta) or [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher):

```
{cmd}
```

Put each new file in place of `{g['track']}`, under the same name, and keep the `.gdi` and the other tracks. A checksum error means your image is a different dump.

## Known issues
''' + ''.join('- %s\n' % i for i in issues) + f'''
## Building from source
This repository holds the shared source of all eight translations. Python 3 with `numpy` and `pillow`, ffmpeg, xdelta3 and your own discs; `AGENTS.md` lists the commands, `docs/status.md` what was checked, `docs/formats-*.md` the file formats, `glossary.md` the names.

Unofficial fan work, not affiliated with Sega or Red. No game data is distributed: do not ask for discs or pre-patched images. Translated with AI assistance (Claude) and checked in the emulator.

If you enjoy it: [ko-fi.com/second_save](https://ko-fi.com/second_save)
''')
    os.makedirs('work/pages', exist_ok=True)
    open('work/pages/%s-notes.md' % k, 'w').write(f'''English fan translation of {g['orig']}, {g['jp']}, {g['disc']}.

{news}

**Translated:** {'; '.join(p[0][0].lower() + p[0][1:] if p[0].split()[0] in ('Story,', 'Menus,', 'Movies') else p[0] for p in g['parts'] if p[1].startswith(('English', 'Sub')))}. No honorifics.

![{g['title']} in English]({raw}{slug}.gif)

{' '.join('![](%s%s)' % (raw, p) for p in pics[:4])}

### Patching
The zip holds {'one xdelta patch' if n == 1 else '%d xdelta patches' % n} for `{g['track']}` of the Japanese GDI and a README. Bring your own copy of the game.

{sha}
### Known issues
''' + ''.join('- %s\n' % i for i in issues) + '\nNo game data is included. Support: [ko-fi.com/second_save](https://ko-fi.com/second_save)\n')


if __name__ == '__main__': page(sys.argv[1])
