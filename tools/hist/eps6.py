"""Week of Nov 30 — Day 5 episodes."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

# ---------------------------------------------------------------- Al-Jazari vs Ada
EPS['jazari'] = dict(
 slug='first-programmer-ada-lovelace-or-al-jazari', bpm=108,
 CAST={'nar': NAR, 'jaz': ('am_echo', 1.06), 'ada': ('af_bella', 1.1)},
 LINES=[
  ('nar', "Who was the first programmer? Ada Lovelace, or al-Jazari?", 0, 1.02),
  ('nar', "London, 1843. Ada Lovelace writes notes on a machine that was never even finished, Charles Babbage's Analytical Engine.", .3, 1.04),
  ('nar', "In those notes, she writes a step by step method for the machine to calculate numbers. Many call it the first computer program.", .3, 1.04),
  ('ada', "It could do more than math, too.", .15, 1.05),
  ('nar', "But rewind about six hundred years. 1206, in what's now southeast Turkey, an engineer named Ismail al-Jazari writes a book of incredible machines.", .3, 1.04),
  ('nar', "Water clocks, a hand washing machine with a robot servant, and a boat with a robot band that plays music.", .25, 1.04),
  ('jaz', "My robots play drums.", .15, 1.05),
  ('nar', "And here's the thing. You could change the drum rhythm by moving pegs around on a spinning drum. Some engineers call that one of the earliest programmable machines.", .3, 1.04),
  ('nar', "Different kind of programming. Pegs, versus code. Both way ahead of their time.", .25, 1.04),
  ('nar', "So who gets the title? Ada Lovelace, or al-Jazari?", .3, 1.0)],
 scenes=dict(proj=[20, 45], bbox=[-12, 50, 30, 58],
  layers={'uk': ['world_1800.geojson', ['United Kingdom']], 'turkey': ['world_2000.geojson', ['Turkey']]},
  cities={'London': [-0.13, 51.51], 'Diyarbakir': [40.23, 37.91]},
  cast={'ada': dict(hat='queen', robe='#7a3a9a', skin='#f0c8a0', hair='#3a2414', pan=.2), 'jaz': dict(hat='scholar', robe='#2f7a4a', beard='#3a2414', skin='#c89a6a', pan=-.2),
        'robot': dict(hat='helmet', robe='#a0a8b0', pan=0)},
  cam=[[20, 45, 26], [-0.13, 51.5, 90], [-0.13, 51.5, 90], [-0.13, 51.5, 110], [40.2, 37.9, 90], [40.2, 37.9, 90], [40.2, 37.9, 110], [40.2, 37.9, 90], [20, 45, 30], [20, 45, 28]],
  amb=['wind', 'crowd', 'night', 'crowd', 'wind', 'shore', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='FIRST PROGRAMMER EVER?', l2='ADA LOVELACE OR AL-JAZARI?'), T('ada', [5, 47], 1.4, face='smug'), T('jaz', [35, 42], 1.4, face='smug')],
   [RB('LONDON · 1843', color='#7a3a9a'), EM('uk', '#7a3a9a'), CI('London', dy=70), T('ada', 'London', 1.5, dy=280, at_word='ada', name='ADA LOVELACE', prop='book'),
    dict(type='card', title='ANALYTICAL ENGINE', icon='box', at_word='machine', upto='engine', big='NEVER FINISHED', bigy=170, bcolor='#7a2a1e')],
   [EM('uk', '#7a3a9a'), ST('STEP BY STEP', 'step', 560, color='#7a3a9a', size=96), ST('"FIRST PROGRAM"', 'program', 1250, color='#2a5aa0', size=96), IC('scroll', 'London', 1.2, dy=100)],
   [T('ada', 'London', 2.0, dy=330, face='smug', sparkle=True), BU('IT COULD DO MORE\nTHAN MATH, TOO.', 520, size=74)],
   [RB('1206', color='#2f7a4a'), EM('turkey', '#2f7a4a'), CI('Diyarbakir', dy=70), T('jaz', 'Diyarbakir', 1.5, dy=280, at_word='jazari', name='AL-JAZARI', prop='book'),
    dict(type='count', **{'from': 0, 'to': 600}, prefix='~', suffix=' YEARS EARLIER', y=1250, size=80, at_word='hundred', dur=1.2)],
   [dict(type='card', title="AL-JAZARI'S MACHINES", at_word='water', upto='music', items=[['WATER CLOCKS', 'water'], ['ROBOT SERVANT', 'servant'], ['ROBOT BAND', 'band']], iy=1050),
    T('robot', 'Diyarbakir', 1.5, dy=380, at_word='robot', name='ROBOT', face='smug')],
   [T('jaz', 'Diyarbakir', 2.0, dy=330, face='smug', sparkle=True), BU('MY ROBOTS\nPLAY DRUMS.', 520, size=92)],
   [IC('box', 'Diyarbakir', 1.3, dy=100, at_word='pegs'), ST('MOVE THE PEGS', 'pegs', 560, color='#2f7a4a', size=96), ST('PROGRAMMABLE?', 'programmable', 1250, color='#2a5aa0', size=100)],
   [T('ada', [5, 47], 1.6, screen=[300, 1050], face='smug'), T('jaz', [35, 42], 1.6, screen=[780, 1050], face='smug'), ST('PEGS', 'pegs', 560, color='#2f7a4a', size=100, x=300), ST('CODE', 'code', 560, color='#7a3a9a', size=100, x=780)],
   [VS('FIRST PROGRAMMER?', dict(label='ADA', color='#7a3a9a', who='ada'), dict(label='AL-JAZARI', color='#2f7a4a', who='jaz', size=56), 'ada', 'jazari')]]))

# ---------------------------------------------------------------- Trojan horse
EPS['troy'] = dict(
 slug='was-the-trojan-horse-real', bpm=110,
 CAST={'nar': NAR, 'ody': ('bm_george', 1.0), 'troj': ('am_puck', 1.2), 'sch': ('bm_lewis', 1.06)},
 LINES=[
  ('nar', "Was the Trojan Horse real? Or just a story?", 0, 1.02),
  ('nar', "The legend. The Greeks fight the city of Troy for ten years. Then they build a giant wooden horse, hide soldiers inside, and pretend to sail home.", .3, 1.04),
  ('ody', "Trust me. They'll take it.", .15, 1.0),
  ('troj', "Free horse!", .15, 1.0),
  ('nar', "At night, the soldiers climb out, open the gates, and Troy falls.", .25, 1.04),
  ('nar', "Plot twist. Homer's Iliad, the famous poem about the war, ends before the horse even shows up. The horse is mentioned in the Odyssey, and told in full by later Roman poets.", .3, 1.04),
  ('nar', "But Troy itself? In the 1870s, a German businessman named Heinrich Schliemann dug at a hill in Turkey called Hisarlik, and found layer after layer of ancient cities.", .3, 1.04),
  ('sch', "I found Troy!", .15, 1.06),
  ('nar', "Most archaeologists now agree that's Troy. And one layer was destroyed around 1200 BC, around the time the war was supposed to happen.", .3, 1.04),
  ('nar', "But no giant wooden horse has ever been found. Some think it's a poetic way of describing a siege engine, or even an earthquake.", .3, 1.04),
  ('nar', "So the Trojan Horse. Real, or myth?", .3, 1.0)],
 scenes=dict(proj=[25, 39], bbox=[15, 35, 33, 45],
  layers={'greek': ['world_bc1000.geojson', ['Greek city-states']], 'hitt': ['world_bc1500.geojson', ['Hittites']], 'turkey': ['world_2000.geojson', ['Turkey']], 'greece': ['world_2000.geojson', ['Greece']]},
  cities={'Troy': [26.24, 39.96], 'Mycenae': [22.76, 37.73], 'Ithaca': [20.7, 38.4]},
  cast={'ody': dict(hat='helmet', robe='#2a5aa0', beard='#3a2414', pan=-.2), 'troj': dict(hat='helmet', robe='#c0302a', pan=.2), 'sch': dict(hat='hat', robe='#3a3a3a', beard='#7a4a22', pan=.1)},
  cam=[[25, 39, 70], [26.2, 39.96, 110], [26.2, 39.96, 120], [26.2, 39.96, 120], [26.2, 39.96, 110], [24, 39, 60], [26.2, 39.96, 100], [26.2, 39.96, 120], [26.2, 39.96, 100], [26.2, 39.96, 100], [25, 39, 70]],
  amb=['wind', 'shore', 'crowd', 'crowd', 'night', 'wind', 'wind', 'crowd', 'wind', 'wind', None],
  lines=[
   [dict(type='title', l1='WAS THE TROJAN HORSE', l2='REAL OR JUST A STORY?'), EM('greece', '#2a5aa0'), EM('turkey', '#c0302a'), IC('horse', [26, 39.5], 1.6)],
   [CI('Troy', dy=70), CI('Mycenae', dy=60), dict(type='route', **{'from': 'Mycenae', 'to': 'Troy'}, dur=2, color='#2a5aa0', icon='ship', s=.7), dict(type='count', **{'from': 0, 'to': 10}, suffix=' YEARS', y=560, size=110, at_word='ten', dur=.8),
    IC('horse', 'Troy', 1.6, dx=-120, dy=140, at_word='horse', sfx='whoosh_heavy'), LB('THE LEGEND', 'Troy', dy=-220, size=56)],
   [T('ody', 'Troy', 2.0, dy=330, face='smug', name='ODYSSEUS'), BU("TRUST ME.\nTHEY'LL TAKE IT.", 520, size=80)],
   [T('troj', 'Troy', 2.0, dy=330, face='wide', sparkle=True), BU('FREE HORSE!', 520, size=110)],
   [dict(type='night'), IC('horse', 'Troy', 1.6, dy=120), IC('fire', 'Troy', 1.2, dx=170, dy=60, at_word='falls', sfx='boom'), ST('TROY FALLS', 'falls', 600, color='#7a2a1e', size=110)],
   [dict(type='card', title="HOMER'S ILIAD", icon='book', at_word='iliad', upto='shows', big='NO HORSE', bigy=170, bcolor='#7a2a1e'), ST('ODYSSEY + ROMAN POETS', 'odyssey', 1250, color='#2a5aa0', size=70)],
   [RB('1870s', color='#3a3a3a'), EM('turkey', '#c0302a'), CI('Troy', dy=70), T('sch', 'Troy', 1.5, dy=280, at_word='heinrich', name='SCHLIEMANN'), LB('HISARLIK', 'Troy', dy=-160, size=56, at_word='hisarlik'),
    ST('LAYER AFTER LAYER', 'layer', 1250, color='#a07a1a', size=80)],
   [T('sch', 'Troy', 2.0, dy=330, face='wide', sparkle=True), BU('I FOUND TROY!', 520, size=100)],
   [ST('PROBABLY TROY', 'agree', 560, color='#2f7a4a', size=96), RB('~1200 BC', color='#7a2a1e'), IC('fire', 'Troy', 1.2, dy=100, at_word='destroyed'), ST('DESTROYED', 'destroyed', 1250, color='#7a2a1e', size=96)],
   [dict(type='dim', a=.3), ST('NO HORSE FOUND', 'found', 560, color='#7a2a1e', size=96), dict(type='card', title='THEORIES', at_word='poetic', upto='earthquake', items=[['SIEGE ENGINE', 'siege'], ['EARTHQUAKE', 'earthquake']], iy=1100)],
   [VS('THE TROJAN HORSE?', dict(label='REAL', color='#2f7a4a', who='troj'), dict(label='MYTH', color='#7a2a1e', who='ody'), 'real', 'myth')]]))

# ---------------------------------------------------------------- Viking horns
EPS['horns'] = dict(
 slug='did-vikings-wear-horned-helmets', bpm=112,
 CAST={'nar': NAR, 'vik': ('am_onyx', .96), 'opera': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Did Vikings wear horned helmets? Yes, or no?", 0, 1.02),
  ('nar', "Every cartoon, every Halloween costume, every sports logo. Vikings have horns.", .25, 1.04),
  ('vik', "Obviously.", .15, .96),
  ('nar', "Here's the problem. Archaeologists have found exactly one nearly complete helmet from the Viking Age. In Norway, in 1943. It's called the Gjermundbu helmet.", .3, 1.04),
  ('nar', "And it has no horns. Just a rounded iron cap, with guards around the eyes.", .25, 1.04),
  ('vik', "Wait. No horns?", .15, .96),
  ('nar', "Think about it. Horns in a sword fight? They'd give your enemy something to grab.", .25, 1.04),
  ('nar', "So where did the horns come from? 1876, Germany. Wagner's opera The Ring of the Nibelung. The costume designer gives the characters horned helmets. It looks cool, and it sticks.", .3, 1.04),
  ('opera', "Bigger horns. More drama.", .15, 1.08),
  ('nar', "Horned helmets did exist in Scandinavia, but in the Bronze Age, over a thousand years before the Vikings, probably for ceremonies.", .3, 1.04),
  ('nar', "So did Vikings wear horns? Yes, or no?", .3, 1.0)],
 scenes=dict(proj=[10, 58], bbox=[-10, 35, 50, 70],
  layers={'norway': ['world_900.geojson', ['Kingdom of Norway']], 'germany': ['world_2000.geojson', ['Germany']], 'nor2': ['world_2000.geojson', ['Norway']]},
  cities={'Gjermundbu': [10.1, 60.6], 'Bayreuth': [11.58, 49.95]},
  cast={'vik': dict(hat='helmet', robe='#4a5a3a', beard='#c08a3a', pan=-.1), 'opera': dict(hat='hat', robe='#2a2a2a', beard='#e8e8e8', pan=.2)},
  cam=[[10, 58, 40], [10, 58, 40], [10, 60, 110], [10.1, 60.6, 90], [10.1, 60.6, 110], [10.1, 60.6, 120], [10.1, 60.6, 100], [11.6, 50, 90], [11.6, 50, 110], [10, 58, 50], [10, 58, 40]],
  amb=['wind', 'crowd', 'crowd', 'wind', 'wind', 'wind', 'wind', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='DID VIKINGS WEAR', l2='HORNED HELMETS?'), EM('nor2', '#4a6ac0'), T('vik', [10, 60], 1.6, face='smug')],
   [ST('CARTOONS', 'cartoon', 560, color='#c0302a', size=96), ST('COSTUMES', 'costume', 860, color='#a07a1a', size=96), ST('SPORTS LOGOS', 'sports', 1160, color='#2a5aa0', size=96)],
   [T('vik', 'Gjermundbu', 2.0, dy=330, face='smug'), BU('OBVIOUSLY.', 520, size=110)],
   [RB('NORWAY · 1943', color='#4a6ac0'), EM('norway', '#4a6ac0'), CI('Gjermundbu', dy=70), dict(type='count', **{'from': 0, 'to': 1}, suffix=' HELMET', y=560, size=120, at_word='exactly', dur=.6),
    LB('GJERMUNDBU', 'Gjermundbu', dy=-160, size=56, at_word='gjermundbu')],
   [T('vik', 'Gjermundbu', 1.8, dy=330, face='smug'), ST('NO HORNS', 'horns', 560, color='#7a2a1e', size=120), ST('IRON CAP + EYE GUARDS', 'iron', 1250, color='#3a3a3a', size=70)],
   [T('vik', 'Gjermundbu', 2.0, dy=330, face='wide', sweat=True), BU('WAIT.\nNO HORNS?', 520, size=100)],
   [T('vik', 'Gjermundbu', 1.6, dx=-150, dy=340, face='wide'), IC('sword', 'Gjermundbu', 1.2, dx=170, dy=160, at_word='sword'), ST('EASY TO GRAB', 'grab', 600, color='#7a2a1e', size=96)],
   [RB('GERMANY · 1876', color='#2a2a2a'), EM('germany', '#7a7a7a'), CI('Bayreuth', dy=70), T('opera', 'Bayreuth', 1.5, dy=280, at_word='costume', name='COSTUME DESIGNER'),
    dict(type='card', title='WAGNER OPERA', icon='book', at_word='opera', upto='nibelung', big='THE RING', bigy=170, bcolor='#2a2a2a'), ST('IT STICKS', 'sticks', 1250, color='#c0302a', size=100)],
   [T('opera', 'Bayreuth', 2.0, dy=330, face='smug', sparkle=True), BU('BIGGER HORNS.\nMORE DRAMA.', 520, size=84)],
   [RB('BRONZE AGE', color='#a07a1a'), dict(type='count', **{'from': 0, 'to': 1000}, suffix='+ YEARS EARLIER', y=560, size=80, at_word='thousand', dur=1.2), ST('CEREMONIES', 'ceremonies', 1250, color='#a07a1a', size=100)],
   [VS('VIKING HORNS?', dict(label='YES', color='#c0302a', who='vik'), dict(label='NO', color='#2a5aa0', who='vik'), 'yes', 'no')]]))

# ---------------------------------------------------------------- Father of surgery
EPS['zahrawi'] = dict(
 slug='father-of-surgery-al-zahrawi-or-sushruta', bpm=100,
 CAST={'nar': NAR, 'zah': ('am_echo', 1.06), 'sus': ('am_onyx', .98)},
 LINES=[
  ('nar', "Who's the father of surgery? Al-Zahrawi, or Sushruta?", 0, 1.02),
  ('nar', "Ancient India. A text called the Sushruta Samhita describes over a hundred surgical tools, and operations like rebuilding a nose with skin from the cheek.", .3, 1.04),
  ('sus', "Hold still.", .15, .98),
  ('nar', "Nobody knows exactly when Sushruta lived. The text was written and added to over centuries, probably starting more than two thousand years ago.", .3, 1.04),
  ('nar', "Now jump to Córdoba, in Muslim Spain, around the year 1000. A doctor named al-Zahrawi writes a thirty volume medical encyclopedia.", .3, 1.04),
  ('nar', "The surgery section draws about two hundred instruments. Scalpels, hooks, forceps, and tools for setting bones.", .25, 1.04),
  ('zah', "Draw everything. Explain everything.", .15, 1.05),
  ('nar', "It was translated into Latin and taught in European medical schools for hundreds of years. In Europe they called him Albucasis.", .3, 1.04),
  ('nar', "So who's the real father of surgery? Al-Zahrawi, or Sushruta?", .3, 1.0)],
 scenes=dict(proj=[30, 32], bbox=[-15, 90, 5, 50],
  layers={'magadha': ['world_bc500.geojson', ['Magadha']], 'cordoba': ['world_1000.geojson', ['Caliphate of Córdoba']], 'india': ['world_2000.geojson', ['India']]},
  cities={'Varanasi': [83.0, 25.32], 'Cordoba': [-4.78, 37.88], 'Salerno': [14.77, 40.68]},
  cast={'zah': dict(hat='kufi', cap='#e8e8e8', robe='#2f7a4a', beard='#3a2414', skin='#c89a6a', pan=-.2), 'sus': dict(hat='scholar', robe='#d6a23a', beard='#e8e8e8', skin='#8a5a3a', pan=.2)},
  cam=[[35, 32, 18], [83, 25.3, 80], [83, 25.3, 110], [80, 25, 50], [-4.8, 37.9, 90], [-4.8, 37.9, 100], [-4.8, 37.9, 110], [5, 40, 50], [35, 32, 20]],
  amb=['wind', 'crowd', 'crowd', 'wind', 'crowd', 'crowd', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='FATHER OF SURGERY?', l2='AL-ZAHRAWI OR SUSHRUTA?'), T('zah', [10, 37], 1.4, face='smug'), T('sus', [70, 25], 1.4, face='smug')],
   [RB('ANCIENT INDIA', color='#d6a23a'), EM('india', '#d6a23a'), CI('Varanasi', dy=70), T('sus', 'Varanasi', 1.5, dy=280, at_word='sushruta', name='SUSHRUTA', prop='book'),
    dict(type='count', **{'from': 0, 'to': 100}, suffix='+ TOOLS', y=560, size=100, at_word='hundred', dur=1), ST('NOSE REBUILT', 'nose', 1250, color='#a07a1a', size=96)],
   [T('sus', 'Varanasi', 2.0, dy=330, face='smug', prop='sword'), BU('HOLD STILL.', 520, size=110)],
   [EM('magadha', '#d6a23a'), ST('DATE UNKNOWN', 'nobody', 560, color='#7a2a1e', size=96), dict(type='count', **{'from': 0, 'to': 2000}, suffix='+ YEARS AGO', y=1250, size=84, at_word='thousand', dur=1.2)],
   [RB('CÓRDOBA · ~1000', color='#2f7a4a'), EM('cordoba', '#2f7a4a'), CI('Cordoba', dy=70), T('zah', 'Cordoba', 1.5, dy=280, at_word='zahrawi', name='AL-ZAHRAWI', prop='book'),
    dict(type='count', **{'from': 0, 'to': 30}, suffix=' VOLUMES', y=1250, size=100, at_word='thirty', dur=.8)],
   [dict(type='card', title='THE SURGERY BOOK', icon='book', at_word='surgery', upto='bones', items=[['SCALPELS', 'scalpels'], ['HOOKS', 'hooks'], ['FORCEPS', 'forceps'], ['BONE TOOLS', 'bones']], iy=1050),
    dict(type='count', **{'from': 0, 'to': 200}, prefix='~', suffix=' INSTRUMENTS', y=560, size=84, at_word='two', dur=1.2)],
   [T('zah', 'Cordoba', 2.0, dy=330, face='smug', prop='book'), BU('DRAW EVERYTHING.\nEXPLAIN EVERYTHING.', 520, size=70)],
   [CI('Salerno', dy=60), dict(type='route', **{'from': 'Cordoba', 'to': 'Salerno'}, dur=2, color='#2f7a4a', at_word='translated'), ST('LATIN', 'latin', 560, color='#2a5aa0', size=110), ST('"ALBUCASIS"', 'albucasis', 1250, color='#2f7a4a', size=96)],
   [VS('FATHER OF SURGERY?', dict(label='AL-ZAHRAWI', color='#2f7a4a', who='zah', size=56), dict(label='SUSHRUTA', color='#d6a23a', who='sus'), 'zahrawi', 'sushruta')]]))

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
