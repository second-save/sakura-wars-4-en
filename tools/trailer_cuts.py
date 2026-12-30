"""Which seconds of which recordings make the screenshots, the GIF and the trailer of each game (see tools/trailer.py)"""
W, GOLD, SOFT = (255, 255, 255), (255, 214, 120), (232, 226, 238)
M = 'work/media/'


def first(title, sub, line='Complete English translation'): return ('card', 4, [('SEGA DREAMCAST', 40, SOFT), (title, 130, W)] + ([(sub, 64, GOLD)] if sub else []) + [(line, 46, SOFT)])
def last(slug, what): return ('card', 6, [('English patch v1.0', 100, W), (what, 44, SOFT), ('github.com/second-save/' + slug, 50, GOLD), ('Free fan translation. You need your own Japanese disc.', 36, SOFT)])


ALL = 'Story, menus, film subtitles, lettering and staff roll'
G = {
 'sw1': dict(slug='sakura-wars-1-en', back=(58, 18, 40), edge=(222, 120, 160), song=(M + 'sw1_MOVIE000.wav', 0), film=('sw1_op', 29.0),
   trailer=[first('Sakura Wars', ''), ('song', 13), ('sw1_a', 2, 5), ('sw1_a', 10, 5), ('sw1_f', 22, 5), ('sw1_f', 46, 5), ('sw1_MOVIE002', 10, 5), ('sw1_c', 9, 4), ('sw1_d', 21, 4), ('song', 62), ('sw1_e', 8, 3), ('sw1_e', 30, 4), last('sakura-wars-1-en', ALL)],
   shots=[('episode', 'sw1_a', 5), ('black-nest', 'sw1_a', 14), ('dialogue', 'sw1_a', 54), ('rescue', 'sw1_f', 25), ('duel', 'sw1_f', 48), ('film', 'sw1_MOVIE002', 12.5), ('cooking', 'sw1_d', 25), ('koi-koi', 'sw1_e', 9), ('save', 'sw1_b', 5)],
   gif=[('sw1_a', 4, 2), ('sw1_f', 22.5, 3.5), ('sw1_f', 46, 3), ('sw1_d', 22, 2)]),
 'sw2': dict(slug='sakura-wars-2-en', back=(40, 22, 60), edge=(190, 120, 200), song=(M + 'sw2_SK2MV_00.wav', 9), film=('sw2_op', -8.8),
   trailer=[first('Sakura Wars 2', 'Thou Shalt Not Die'), ('song', 26), ('sw2_a', 27, 4), ('sw2_a', 53, 5), ('sw2_a', 65, 4), ('sw2_a', 92, 5), ('sw2_SK2MV_11', 7.5, 4), ('sw2_b', 12, 4), ('sw2_d', 26, 6), ('sw2_c', 35, 4), ('song', 74), last('sakura-wars-2-en', ALL)],
   shots=[('program', 'sw2_a', 1), ('oni-oh', 'sw2_a', 29.5), ('villains', 'sw2_a', 57), ('strategist', 'sw2_a', 73.5), ('film', 'sw2_SK2MV_11', 11), ('minigame', 'sw2_d', 15), ('three', 'sw2_d', 44.8), ('card-game', 'sw2_c', 38.8), ('save', 'sw2_b', 22)],
   gif=[('sw2_a', 55, 3), ('sw2_a', 71, 2), ('sw2_d', 42, 3.5)]),
 'sw3': dict(slug='sakura-wars-3-en', back=(20, 28, 62), edge=(178, 146, 84), song=(M + 'sw3_OP1.wav', 0), film=('sw3_OP1', 0),
   trailer=[first('Sakura Wars 3', 'Is Paris Burning?'), ('song', 26), ('sw3_a', 24, 4), ('sw3_a', 30, 4), ('sw3_a', 46, 4), ('sw3_H106', 5, 4), ('sw3_b', 32, 4), ('sw3_b', 45, 6), ('sw3_b', 63, 5), ('sw3_b', 84, 8), ('sw3_b', 100, 5), ('sw3_c', 41, 5), ('sw3_H115', 58, 5), last('sakura-wars-3-en', ALL)],
   shots=[('theater', 'sw3_a', 26.5), ('blue-eye', 'sw3_a', 47), ('lord-laurence', 'sw3_a', 79), ('inspector', 'sw3_b', 34), ('ciseaux', 'sw3_b', 73), ('paris-combat-revue', 'sw3_b', 104), ('film', 'sw3_H106', 49), ('minigame', 'sw3_c', 42.5), ('menu', 'sw3_c', 13)],
   gif=[('sw3_a', 25, 2.5), ('sw3_b', 71, 3), ('sw3_b', 102, 3)]),
 'sw4': dict(slug='sakura-wars-4-en', back=(34, 24, 58), edge=(196, 120, 150), song=(M + 'sw4_OP2.wav', 0), film=('sw4_OP2', 0),
   trailer=[first('Sakura Wars 4', 'Fall in Love, Maiden'), ('song', 24), ('sw4_a', 48, 4), ('sw4_a', 68.5, 3), ('sw4_M1', 18, 6), ('sw4_d', 46, 4), ('sw4_d', 62, 3), ('sw4_d', 74, 6), ('sw4_d', 85, 5), ('sw4_M2', 36, 6), last('sakura-wars-4-en', ALL)],
   shots=[('title', 'sw4_t', 6), ('menu', 'sw4_a', 27.1), ('poem', 'sw4_a', 58), ('system-file', 'sw4_a', 16), ('film', 'sw4_M1', 21), ('reinforcements', 'sw4_d', 80), ('kohran', 'sw4_d', 96), ('demon-automaton', 'sw4_d', 63.3), ('staff-roll', 'sw4_a', 98)],
   gif=[('sw4_a', 56, 3), ('sw4_d', 61, 2.5), ('sw4_d', 78, 3)]),
 'og': dict(slug='struggles-of-ichiro-ogami-en', back=(52, 16, 30), edge=(206, 70, 84), song=(M + 'og_M0101.wav', 60), film=('og_M0101', 0),
   trailer=[first('The Struggles of Ichiro Ogami', ''), ('song', 84), ('og_a', 36, 5), ('og_a', 80, 4), ('og_a', 86, 5), ('og_M0106', 57, 6), ('og_b', 23, 4), ('og_f', 47, 4), ('og_d', 11, 3), ('og_d', 24, 5), ('og_M0104', 13, 6), last('struggles-of-ichiro-ogami-en', 'Script, minigames, extras and the filmed stage show')],
   shots=[('title', 'og_a', 0.5), ('plans', 'og_a', 6.5), ('lots', 'og_a', 38.5), ('star', 'og_a', 99.5), ('stage-song', 'og_M0101', 80), ('stage-show', 'og_M0106', 60), ('script-reader', 'og_s', 13), ('flyers', 'og_f', 50), ('card-wars', 'og_d', 25)],
   gif=[('og_a', 80, 3), ('og_a', 97, 3), ('og_d', 23.5, 3)]),
 'on': dict(slug='sakura-wars-online-en', back=(24, 40, 70), edge=(120, 170, 210), song=(M + 'on_3510.wav', 0), film=('ont_g0', 0),
   trailer=[first('Sakura Wars Online', 'Imperial Capital & Paris', 'Both games in English'), ('ont_t', 1, 5), ('ont_g0', 9, 4), ('ont_g0', 26, 5), ('ont_g0', 58, 5), ('ont_g1', 47, 7), ('onp_t', 1, 5), ('ont_g2', 14, 7), ('ont_g3', 26, 6), ('ont_g3', 42, 5), last('sakura-wars-online-en', 'Offline card games and mahjong playable without a server')],
   shots=[('imperial-capital', 'ont_t', 3), ('paris', 'onp_t', 5), ('games', 'ont_g0', 1), ('koi-koi', 'ont_g0', 60.5), ('pair-koi-koi', 'ont_g1', 50), ('rules', 'ont_g2', 12.5), ('daifugo', 'ont_g2', 28), ('poker', 'ont_g3', 44.5), ('poker-call', 'ont_g3', 56)],
   gif=[('ont_g0', 0, 1.5), ('ont_g1', 49, 3), ('ont_g3', 43, 4)]),
 'kn': dict(slug='sakura-wars-kinematron-en', back=(66, 36, 18), edge=(196, 142, 70), song=(M + 'kn_dorip002.adx', 0), film=('kn_a', 0),
   trailer=[first('Sakura Wars Kinematron', 'Flower Division Mail'), ('kn_a', 0, 2.5), ('kn_c', 7, 4), ('kn_c', 20, 5), ('kn_c', 32, 3), ('kn_c', 40.2, 2.5), ('kn_e', 6.5, 6), ('kn_e', 17, 3), ('kn_e', 58, 5), ('kn_e', 66, 3), ('kn_e', 74, 3), last('sakura-wars-kinematron-en', 'All menus, messages and lettering')],
   shots=[('title', 'kn_a', 0.5), ('dial', 'kn_c', 24.5), ('write-mail', 'kn_c', 41), ('editor', 'kn_d', 23), ('letter-menu', 'kn_e', 0.3), ('letter-paper', 'kn_e', 8.5), ('letter', 'kn_e', 75), ('stamps', 'kn_e', 59), ('network', 'kn_a', 31)],
   gif=[('kn_c', 22, 3), ('kn_e', 8, 3), ('kn_e', 66, 1.5), ('kn_e', 74, 1.5)]),
}


def part(name): return ('card', 1.6, [(name, 110, W)])


G['series'] = dict(slug='sakura-wars-dreamcast-en', back=(58, 18, 40), edge=(222, 120, 160), song=(M + 'sw1_MOVIE000.wav', 0), film=('sw1_op', 29.0),
   trailer=[('card', 4, [('SEGA DREAMCAST', 40, SOFT), ('Sakura Wars', 130, W), ('Eight games in English', 64, GOLD)]), ('song', 11),
            part('Sakura Wars'), ('sw1_a', 10, 3.5), ('sw1_f', 46, 3.5), part('Sakura Wars 2'), ('sw2_a', 54, 3.5), ('sw2_d', 26, 3.5), part('Sakura Wars 3'), ('sw3_a', 46, 3.5), ('sw3_b', 101, 3.5),
            part('Sakura Wars 4'), ('sw4_a', 55, 3), ('sw4_d', 78, 4), part('The Struggles of Ichiro Ogami'), ('og_a', 97, 3), ('og_M0106', 57, 3.5), part('Sakura Wars Kinematron'), ('kn_e', 7, 3), ('kn_e', 74, 2.5),
            part('Sakura Wars Online'), ('ont_g0', 58, 3), ('ont_g3', 43, 3), ('card', 6, [('English patches v1.0', 100, W), ('Seven free patches, one shared glossary', 44, SOFT), ('github.com/second-save', 50, GOLD), ('Free fan translations. You need your own Japanese discs.', 36, SOFT)])])
