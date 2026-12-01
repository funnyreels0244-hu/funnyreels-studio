"""Bonus episodes made from viewer comments."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

# Reply to the top comment on the coffee Short: "Neither! It's from Africa!"
EPS['coffee2'] = dict(
 slug='who-gave-the-world-coffee-ethiopia-or-yemen', bpm=104,
 CAST={'nar': NAR, 'kaldi': ('am_puck', 1.12), 'sufi': ('am_onyx', .98), 'dutch': ('bm_lewis', 1.06)},
 LINES=[
  ('nar', "You said coffee is from Africa. Okay. So who gave the world coffee? Ethiopia, or Yemen?", 0, 1.02),
  ('nar', "Start with the plant. Wild coffee grows in the forests of southwest Ethiopia. That's where Arabica comes from.", .25, 1.04),
  ('nar', "The famous story: a goat herder named Kaldi sees his goats dancing after eating red berries.", .25, 1.04),
  ('kaldi', "Why are my goats partying?", .15, 1.1),
  ('nar', "Small problem. That story first shows up in a book from 1671. Historians call it a legend.", .25, 1.04),
  ('nar', "The first real proof of people drinking coffee? Yemen, in the 1400s. Sufis brew it to stay awake for night prayers, and they call it qahwa.", .3, 1.04),
  ('sufi', "One more cup, then prayers.", .15, .98),
  ('nar', "From the port of Mocha, Yemen ships coffee to the world. For about two hundred years, most of the world's coffee comes through Yemen.", .3, 1.04),
  ('nar', "Then smugglers sneak the plants out, to India, and to Dutch farms on Java. Yemen loses the monopoly.", .3, 1.04),
  ('dutch', "Thanks for the beans.", .15, 1.06),
  ('nar', "So the plant is from Ethiopia. The drink started in Yemen. Who gets the credit? Ethiopia, or Yemen?", .3, 1.0)],
 scenes=dict(proj=[44, 12], bbox=[25, 115, -10, 30],
  layers={'eth': ['world_1500.geojson', ['Ethiopia']], 'yem': ['world_1500.geojson', ['Yemen']],
          'ind': ['world_2000.geojson', ['India']], 'indo': ['world_2000.geojson', ['Indonesia']]},
  cities={'Kaffa': [36.2, 7.3], 'Mocha': [43.25, 13.32], 'Java': [110.4, -7.3], 'Mysore': [76.6, 12.3]},
  cast={'kaldi': dict(hat='kufi', cap='#e8e8e8', robe='#c0302a', skin='#8a5a3a', pan=-.2),
        'sufi': dict(hat='sufi', robe='#2f7a4a', beard='#2a1a0a', skin='#b07a50', pan=.1),
        'dutch': dict(hat='hat', robe='#e07a1a', pan=.2)},
  cam=[[42, 11, 40], [36.5, 8, 90], [36.5, 8, 100], [36.5, 8, 110], [36.5, 8, 90], [44, 14, 90], [43.5, 14, 110], [43.3, 13.3, 80], [70, 8, 22], [70, 8, 24], [42, 11, 34]],
  amb=['wind', 'wind', 'wind', 'crowd', 'wind', 'night', 'night', 'shore', 'shore', 'crowd', None],
  lines=[
   [dict(type='title', l1='WHO GAVE THE WORLD COFFEE?', l2='ETHIOPIA OR YEMEN?'), EM('eth', '#2f7a4a'), EM('yem', '#c0302a'),
    T('kaldi', [38, 9], 1.4, screen=[330, 1050], face='smug'), T('sufi', [45, 15], 1.4, screen=[750, 1050], face='smug')],
   [RB('ETHIOPIA', color='#2f7a4a'), EM('eth', '#2f7a4a'), CI('Kaffa', dy=70), IC('tent', 'Kaffa', 1.3, dy=140, at_word='wild'), ST('ARABICA', 'arabica', 1250, color='#2f7a4a', size=100)],
   [LB('THE STORY GOES', 'Kaffa', dy=-200, size=50), T('kaldi', 'Kaffa', 1.5, screen=[540, 1080], at_word='kaldi', name='KALDI'), ST('DANCING GOATS', 'dancing', 1250, color='#a07a1a', size=90)],
   [T('kaldi', 'Kaffa', 2.0, screen=[540, 1080], face='wide', sweat=True), BU('WHY ARE MY GOATS\nPARTYING?', 520, size=80)],
   [dict(type='dim', a=.25), dict(type='card', title='FIRST WRITTEN DOWN', icon='book', big='1671', bigy=170, bcolor='#7a2a1e'), ST('LEGEND', 'legend', 1350, color='#7a2a1e', size=110)],
   [RB('YEMEN · 1400s', color='#c0302a'), EM('yem', '#c0302a'), dict(type='night'), IC('cup', 'Mocha', 1.3, dy=140, at_word='drinking'),
    T('sufi', 'Mocha', 1.5, screen=[540, 1080], at_word='sufis', name='SUFIS'), ST('QAHWA', 'qahwa', 1300, color='#a07a1a', size=110)],
   [dict(type='night'), T('sufi', 'Mocha', 2.0, screen=[540, 1080], face='smug', prop='cup'), BU('ONE MORE CUP,\nTHEN PRAYERS.', 520, size=84)],
   [CI('Mocha', dy=70), IC('coffeehouse', 'Mocha', 1.3, dy=150), RB('MOCHA', color='#c0302a'), ST('~200 YEARS', 'two', 560, color='#c0302a', size=100),
    ST('MOST OF THE WORLD\'S COFFEE', 'most', 1300, color='#a07a1a', size=70)],
   [EM('ind', '#2a5aa0', at_word='india'), EM('indo', '#e07a1a', at_word='java'), CI('Mysore', at_word='india'), CI('Java', dy=60, at_word='java'),
    dict(type='route', **{'from': 'Mocha', 'to': 'Mysore'}, dur=1.5, color='#2a5aa0', at_word='smugglers'),
    dict(type='route', **{'from': 'Mocha', 'to': 'Java'}, dur=2, color='#e07a1a', icon='ship', s=.6, at_word='dutch'),
    ST('MONOPOLY OVER', 'monopoly', 1300, color='#7a2a1e', size=90)],
   [T('dutch', 'Java', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('THANKS FOR\nTHE BEANS.', 520, size=96)],
   [VS('WHO GETS COFFEE?', dict(label='ETHIOPIA', color='#2f7a4a', who='kaldi'), dict(label='YEMEN', color='#c0302a', who='sufi'), 'ethiopia', 'yemen')]]))

if __name__ == '__main__':
    only = sys.argv[1:] or list(EPS)
    for name in only:
        e = EPS[name]
        d = W + 'h_' + name; os.makedirs(d, exist_ok=True)
        with open(d + '/spec.py', 'w') as f:
            f.write('CAST=' + repr(e['CAST']) + '\nLINES=[\n')
            for l in e['LINES']: f.write(repr((l[0], l[1], l[2], l[3], None)) + ',\n')
            f.write(']\nHUMAN=["nar"]\n')
        sc = dict(e['scenes']); sc['slug'] = e['slug']; sc['bpm'] = e['bpm']
        assert len(sc['lines']) == len(e['LINES']) == len(sc['cam']) == len(sc['amb']), (name, len(sc['lines']), len(e['LINES']), len(sc['cam']), len(sc['amb']))
        json.dump(sc, open(d + '/scenes.json', 'w'), indent=0)
        print(name, len(e['LINES']), 'lines', sum(len(l[1].split()) for l in e['LINES']), 'words')
