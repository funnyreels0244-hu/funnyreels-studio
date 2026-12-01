"""Week of Dec 7: new episodes (Mon Dec 7 batch)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

# ---------------------------------------------------------------- Ibn Firnas vs Wright brothers
EPS['firnas'] = dict(
 slug='who-flew-first-ibn-firnas-or-wright-brothers', bpm=110,
 CAST={'nar': NAR, 'firnas': ('am_onyx', 1.0), 'wright': ('am_puck', 1.12)},
 LINES=[
  ('nar', "Who flew first? The Wright brothers, or a sixty five year old man in medieval Spain?", 0, 1.02),
  ('nar', "Córdoba, around 875. Abbas ibn Firnas is a poet, an inventor, and an astronomer. And he wants to fly.", .25, 1.04),
  ('nar', "He covers himself in feathers, straps on a pair of wings, and jumps from a high place.", .25, 1.04),
  ('firnas', "Watch this.", .15, 1.0),
  ('nar', "The story goes, he actually glides for a good distance. Then the landing goes very badly, and he hurts his back.", .3, 1.04),
  ('firnas', "Note to self. Birds have tails.", .15, 1.0),
  ('nar', "He said his mistake was forgetting a tail. Birds use theirs to slow down and land.", .25, 1.04),
  ('nar', "Careful though. This story was written down centuries later, so historians argue about the details.", .3, 1.04),
  ('nar', "1903, North Carolina. The Wright brothers make the first controlled, powered airplane flight. Twelve seconds.", .3, 1.04),
  ('wright', "Twelve seconds. With an engine. That counts.", .15, 1.1),
  ('nar', "Today there's a statue of Ibn Firnas at Baghdad's airport, and a crater on the moon with his name. So who flew first? Ibn Firnas, or the Wright brothers?", .3, 1.0)],
 scenes=dict(proj=[-4, 37], bbox=[-90, 50, 20, 55],
  layers={'spain': ['world_2000.geojson', ['Spain']], 'usa': ['world_2000.geojson', ['United States']], 'iraq': ['world_2000.geojson', ['Iraq']]},
  cities={'Córdoba': [-4.78, 37.88], 'Kitty Hawk': [-75.7, 36.0], 'Baghdad': [44.36, 33.31]},
  cast={'firnas': dict(hat='turban', robe='#2f7a4a', beard='#c8c8c8', skin='#c89a6a', pan=-.2),
        'wright': dict(hat='hat', robe='#2a5aa0', pan=.2)},
  cam=[[-4, 37, 40], [-4.8, 37.9, 90], [-4.8, 37.9, 100], [-4.8, 37.9, 110], [-4.8, 37.9, 90], [-4.8, 37.9, 110], [-4.8, 37.9, 90], [-4, 37, 40], [-75.7, 36, 90], [-75.7, 36, 110], [0, 36, 18]],
  amb=['wind', 'crowd', 'wind', 'wind', 'wind', 'crowd', 'wind', 'wind', 'shore', 'shore', None],
  lines=[
   [dict(type='title', l1='WHO FLEW FIRST?', l2='IBN FIRNAS OR THE WRIGHTS?'), T('firnas', [-4, 37], 1.4, screen=[330, 1050], face='smug'), T('wright', [-75, 36], 1.4, screen=[750, 1050], face='smug')],
   [RB('CÓRDOBA · ~875', color='#2f7a4a'), EM('spain', '#2f7a4a'), CI('Córdoba', dy=70), T('firnas', 'Córdoba', 1.5, screen=[540, 1080], at_word='abbas', name='ABBAS IBN FIRNAS'),
    ST('POET · INVENTOR · ASTRONOMER', 'poet', 1300, color='#2f7a4a', size=60)],
   [T('firnas', 'Córdoba', 1.6, screen=[540, 1000], face='wide', sparkle=True, at_word='feathers'), ST('FEATHERS + WINGS', 'feathers', 560, color='#a07a1a', size=90), ST('JUMP', 'jumps', 1300, color='#c0302a', size=120)],
   [T('firnas', 'Córdoba', 2.0, screen=[540, 1080], face='smug'), BU('WATCH THIS.', 520, size=120)],
   [LB('THE STORY GOES', 'Córdoba', dy=-200, size=50), ST('GLIDES', 'glides', 560, color='#2f7a4a', size=110), dict(type='shake', at_word='landing'),
    T('firnas', 'Córdoba', 1.6, screen=[540, 1080], face='sad', sweat=True, at_word='landing'), ST('BAD LANDING', 'badly', 1300, color='#c0302a', size=100)],
   [T('firnas', 'Córdoba', 2.0, screen=[540, 1080], face='sad', sweat=True), BU('NOTE TO SELF.\nBIRDS HAVE TAILS.', 520, size=78)],
   [ST('NO TAIL', 'tail', 560, color='#c0302a', size=120), ST('TAILS HELP YOU LAND', 'land', 1300, color='#2a5aa0', size=70)],
   [dict(type='dim', a=.25), dict(type='card', title='WRITTEN DOWN', icon='book', big='CENTURIES LATER', bigy=170, bcolor='#7a2a1e'), ST('DEBATED', 'argue', 1350, color='#7a2a1e', size=100)],
   [RB('1903', color='#2a5aa0'), EM('usa', '#2a5aa0'), CI('Kitty Hawk', dy=70), T('wright', 'Kitty Hawk', 1.5, screen=[540, 1080], at_word='wright', name='THE WRIGHT BROTHERS'),
    dict(type='count', **{'from': 0, 'to': 12}, suffix=' SECONDS', y=560, size=100, at_word='twelve', dur=1)],
   [T('wright', 'Kitty Hawk', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('TWELVE SECONDS.\nWITH AN ENGINE.', 520, size=80)],
   [VS('WHO FLEW FIRST?', dict(label='IBN FIRNAS', color='#2f7a4a', who='firnas'), dict(label='WRIGHT BROS', color='#2a5aa0', who='wright', size=52), 'so', 'wright')]]))

# ---------------------------------------------------------------- Arabic star names
EPS['stars'] = dict(
 slug='why-do-stars-have-arabic-names', bpm=100,
 CAST={'nar': NAR, 'alsufi': ('am_echo', 1.04), 'monk': ('bm_lewis', 1.06)},
 LINES=[
  ('nar', "Betelgeuse. Rigel. Aldebaran. Vega. Why do so many stars have Arabic names? Greeks, or Arabs?", 0, 1.02),
  ('nar', "Around 150 AD, in Alexandria, Ptolemy writes the big Greek book of the sky. About a thousand stars.", .25, 1.04),
  ('nar', "In the 800s, Baghdad translates it into Arabic. Even the title changes. It becomes the Almagest.", .25, 1.04),
  ('nar', "Then in 964, the Persian astronomer al-Sufi writes the Book of Fixed Stars, in Arabic, with drawings of every constellation.", .3, 1.04),
  ('alsufi', "Also, I found a little cloud.", .15, 1.04),
  ('nar', "That little cloud? The Andromeda galaxy. The first time anyone wrote it down.", .25, 1.04),
  ('nar', "In the 1100s, Europe translates these Arabic books into Latin, and keeps the Arabic star names. Sometimes badly.", .3, 1.04),
  ('nar', "Betelgeuse comes from yad al-jawza, the hand of the giant. A translator misread the first word, and it stuck.", .3, 1.04),
  ('monk', "Close enough.", .15, 1.06),
  ('nar', "Aldebaran means the follower. Rigel means the foot. Vega, the swooping eagle.", .25, 1.04),
  ('nar', "So who named the stars? The Greeks who mapped them, or the Arabic astronomers who named them?", .3, 1.0)],
 scenes=dict(proj=[25, 33], bbox=[-15, 60, 20, 50],
  layers={'egypt': ['world_2000.geojson', ['Egypt']], 'iraq': ['world_2000.geojson', ['Iraq']], 'iran': ['world_2000.geojson', ['Iran']], 'spain': ['world_2000.geojson', ['Spain']]},
  cities={'Alexandria': [29.9, 31.2], 'Baghdad': [44.36, 33.31], 'Shiraz': [52.53, 29.59], 'Toledo': [-4.02, 39.86]},
  cast={'alsufi': dict(hat='turban', robe='#2a5aa0', beard='#2a1a0a', skin='#c89a6a', pan=.1), 'monk': dict(hat='hood', robe='#7a4a22', pan=-.1),
        'ptolemy': dict(hat='scholar', robe='#e8e8e8', beard='#c8c8c8')},
  cam=[[25, 33, 26], [29.9, 31.2, 90], [44.4, 33.3, 90], [52.5, 29.6, 90], [52.5, 29.6, 110], [52.5, 29.6, 80], [-4, 39.9, 90], [-4, 39.9, 90], [-4, 39.9, 110], [25, 33, 30], [25, 33, 28]],
  amb=['night', 'shore', 'crowd', 'night', 'night', 'night', 'crowd', 'night', 'crowd', 'night', None],
  lines=[
   [dict(type='night'), dict(type='title', l1='WHY DO STARS HAVE', l2='ARABIC NAMES?'), ST('BETELGEUSE', 'betelgeuse', 560, color='#a07a1a', size=80, rot=.05), ST('RIGEL', 'rigel', 760, color='#2a5aa0', size=80),
    ST('ALDEBARAN', 'aldebaran', 960, color='#c0302a', size=80, rot=-.05), ST('VEGA', 'vega', 1160, color='#2f7a4a', size=80)],
   [RB('ALEXANDRIA · ~150 AD', color='#2a5aa0'), EM('egypt', '#2a5aa0'), CI('Alexandria', dy=70), T('ptolemy', 'Alexandria', 1.5, screen=[540, 1080], at_word='ptolemy', name='PTOLEMY'),
    dict(type='count', **{'from': 0, 'to': 1000}, prefix='~', suffix=' STARS', y=560, size=100, at_word='thousand', dur=1.2)],
   [RB('BAGHDAD · 800s', color='#2f7a4a'), EM('iraq', '#2f7a4a'), CI('Baghdad', dy=70), IC('book', 'Baghdad', 1.3, dy=140, at_word='translates'), ST('ALMAGEST', 'almagest', 1300, color='#2f7a4a', size=110)],
   [RB('964', color='#2a5aa0'), EM('iran', '#2a5aa0'), CI('Shiraz', dy=70), T('alsufi', 'Shiraz', 1.5, screen=[540, 1080], at_word='sufi', name='AL-SUFI'),
    dict(type='card', title='BOOK OF FIXED STARS', icon='book', at_word='book', upto='every', big='ALL 48', bigy=170, bcolor='#2a5aa0')],
   [dict(type='night'), T('alsufi', 'Shiraz', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('ALSO, I FOUND A\nLITTLE CLOUD.', 520, size=80)],
   [dict(type='night'), ST('ANDROMEDA GALAXY', 'andromeda', 560, color='#a07a1a', size=90), ST('FIRST RECORD', 'first', 1300, color='#2a5aa0', size=100)],
   [RB('TOLEDO · 1100s', color='#c0302a'), EM('spain', '#c0302a'), CI('Toledo', dy=70), dict(type='route', **{'from': 'Baghdad', 'to': 'Toledo'}, dur=2.5, color='#c0302a', at_word='translates'),
    ST('ARABIC → LATIN', 'latin', 560, color='#c0302a', size=90), ST('SOMETIMES BADLY', 'badly', 1300, color='#7a2a1e', size=90)],
   [dict(type='card', title='YAD AL-JAWZA', icon='book', items=[['THE HAND OF THE GIANT', 'hand'], ['→ BETELGEUSE', 'stuck']], iy=1100), ST('MISREAD', 'misread', 1400, color='#7a2a1e', size=100)],
   [T('monk', 'Toledo', 2.0, screen=[540, 1080], face='smug'), BU('CLOSE ENOUGH.', 520, size=110)],
   [dict(type='night'), ST('ALDEBARAN = THE FOLLOWER', 'aldebaran', 560, color='#c0302a', size=70), ST('RIGEL = FOOT', 'rigel', 860, color='#2a5aa0', size=80),
    ST('VEGA = SWOOPING EAGLE', 'vega', 1160, color='#2f7a4a', size=70)],
   [VS('WHO NAMED THE STARS?', dict(label='GREEKS', color='#2a5aa0', who='ptolemy'), dict(label='ARABIC', color='#2f7a4a', who='alsufi'), 'greeks', 'arabic')]]))

# ---------------------------------------------------------------- Saladin: Kurdish or Arab?
EPS['saladin'] = dict(
 slug='was-saladin-kurdish-or-arab', bpm=106,
 CAST={'nar': NAR, 'shirkuh': ('am_onyx', .98), 'saladin': ('bm_george', 1.0)},
 LINES=[
  ('nar', "Saladin. The man who took Jerusalem from the Crusaders. Was he Kurdish, or Arab?", 0, 1.02),
  ('nar', "He's born around 1137 in Tikrit, in Iraq. His name is Yusuf. Salah ad-Din is a title. It means righteousness of the faith.", .25, 1.04),
  ('nar', "His family? Kurdish. His father's people come from Dvin, in what's now Armenia.", .25, 1.04),
  ('nar', "The story goes, the same night he's born, the family gets kicked out of Tikrit, because his uncle Shirkuh killed a man.", .3, 1.04),
  ('shirkuh', "Bad timing. I know.", .15, .98),
  ('nar', "He grows up in Syria, speaking Arabic, serving Turkish rulers. Then he follows his uncle to Egypt.", .25, 1.04),
  ('nar', "By 1169 he's running Egypt. A few years later, Egypt and Syria are both his.", .25, 1.04),
  ('nar', "1187. At Hattin, he crushes the Crusader army. Months later, Jerusalem surrenders.", .3, 1.04),
  ('saladin', "Pay the ransom, and you can go.", .15, 1.0),
  ('nar', "Today, Kurds call him the most famous Kurd in history. Arabs see him as an Arab hero. Kurdish family, Arabic language and culture.", .3, 1.04),
  ('nar', "So what was Saladin? Kurdish, or Arab?", .3, 1.0)],
 scenes=dict(proj=[38, 33], bbox=[25, 50, 25, 42],
  layers={'iraq': ['world_2000.geojson', ['Iraq']], 'armenia': ['world_2000.geojson', ['Armenia']], 'egypt': ['world_2000.geojson', ['Egypt']], 'syria': ['world_2000.geojson', ['Syria']]},
  cities={'Tikrit': [43.68, 34.6], 'Dvin': [44.57, 40.0], 'Damascus': [36.29, 33.51], 'Cairo': [31.24, 30.04], 'Hattin': [35.45, 32.8], 'Jerusalem': [35.21, 31.77]},
  cast={'saladin': dict(hat='turban', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a', pan=.1), 'shirkuh': dict(hat='turban', robe='#7a2a2a', beard='#3a2414', skin='#c89a6a', pan=-.1),
        'crus': dict(hat='helmet', robe='#c8c8c8')},
  cam=[[38, 33, 40], [43.7, 34.6, 90], [44.5, 37.5, 60], [43.7, 34.6, 100], [43.7, 34.6, 110], [36.3, 33.5, 80], [33.5, 31.5, 50], [35.4, 32.3, 100], [35.2, 31.8, 110], [38, 33, 40], [38, 33, 36]],
  amb=['wind', 'crowd', 'wind', 'night', 'night', 'crowd', 'crowd', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='SALADIN:', l2='KURDISH OR ARAB?'), T('saladin', [38, 33], 1.6, screen=[540, 1050], face='smug', sparkle=True)],
   [RB('TIKRIT · ~1137', color='#2f7a4a'), EM('iraq', '#2f7a4a'), CI('Tikrit', dy=70), T('saladin', 'Tikrit', 1.4, screen=[540, 1080], at_word='yusuf', name='YUSUF'),
    dict(type='card', title='SALAH AD-DIN', icon='book', at_word='title', upto='faith', big='A TITLE', bigy=170, bcolor='#2f7a4a')],
   [EM('armenia', '#c0302a'), CI('Dvin', dy=70), dict(type='route', **{'from': 'Dvin', 'to': 'Tikrit'}, dur=2, color='#c0302a', at_word='come'), ST('KURDISH FAMILY', 'kurdish', 1300, color='#c0302a', size=100)],
   [dict(type='night'), LB('THE STORY GOES', 'Tikrit', dy=-200, size=50), T('shirkuh', 'Tikrit', 1.5, screen=[540, 1080], face='wide', at_word='shirkuh', name='SHIRKUH'), ST('KICKED OUT', 'kicked', 1300, color='#7a2a1e', size=110)],
   [dict(type='night'), T('shirkuh', 'Tikrit', 2.0, screen=[540, 1080], face='sad', sweat=True), BU('BAD TIMING.\nI KNOW.', 520, size=96)],
   [EM('syria', '#2f7a4a'), CI('Damascus', dy=70), T('saladin', 'Damascus', 1.4, screen=[540, 1080], at_word='grows'), ST('SPEAKS ARABIC', 'arabic', 560, color='#2f7a4a', size=90),
    dict(type='route', **{'from': 'Damascus', 'to': 'Cairo'}, dur=2, color='#2f7a4a', at_word='egypt')],
   [RB('1169', color='#2f7a4a'), EM('egypt', '#2f7a4a'), EM('syria', '#2f7a4a', at_word='syria'), CI('Cairo', dy=70), T('saladin', 'Cairo', 1.4, screen=[540, 1080], face='smug', at_word='running'),
    ST('EGYPT + SYRIA', 'both', 1300, color='#2f7a4a', size=100)],
   [RB('1187 · HATTIN', color='#c0302a'), CI('Hattin', dy=70), CI('Jerusalem', dy=60, at_word='jerusalem'), dict(type='shake', at_word='crushes'), T('crus', 'Hattin', 1.3, screen=[760, 1080], face='sad', sweat=True),
    T('saladin', 'Hattin', 1.4, screen=[320, 1080], face='smug'), ST('JERUSALEM SURRENDERS', 'surrenders', 560, color='#2f7a4a', size=80)],
   [T('saladin', 'Jerusalem', 2.0, screen=[540, 1080], face='smug'), BU('PAY THE RANSOM,\nAND YOU CAN GO.', 520, size=80)],
   [ST('KURDISH FAMILY', 'kurdish', 560, color='#c0302a', size=90), ST('ARABIC LANGUAGE + CULTURE', 'culture', 1300, color='#2f7a4a', size=70), T('saladin', [38, 33], 1.6, screen=[540, 960], face='wide')],
   [VS('WHAT WAS SALADIN?', dict(label='KURDISH', color='#c0302a', who='saladin'), dict(label='ARAB', color='#2f7a4a', who='saladin'), 'kurdish', 'arab')]]))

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
