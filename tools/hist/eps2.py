"""Week of Nov 30 — Day 1 episodes (pick-a-side, based on Nov 29 test: 'X or Y?' titles win)."""
import json, os, sys
W = '/home/claude/studio/work/'
def T(who, at, s=1.2, **k): d = dict(type='token', who=who, at=at, s=s); d.update(k); return d
def RB(text, **k): d = dict(type='ribbon', text=text); d.update(k); return d
def BU(text, y=560, **k): d = dict(type='bubble', text=text, y=y); d.update(k); return d
def ST(text, at_word, y=600, **k): d = dict(type='stamp', text=text, at_word=at_word, y=y); d.update(k); return d
def CI(name, dy=-40, **k): d = dict(type='city', name=name, dy=dy); d.update(k); return d
def EM(layer, color, **k): d = dict(type='empire', layer=layer, color=color); d.update(k); return d
def IC(kind, at, s=1, **k): d = dict(type='icon', kind=kind, at=at, s=s); d.update(k); return d
def LB(text, at, **k): d = dict(type='label', text=text, at=at); d.update(k); return d
def VS(q, L, R, lt, rt): return dict(type='vs', q=q, left=L, right=R, lt=lt, rt=rt)
NAR = ('am_michael', 1.0)
EPS = {}

# ---------------------------------------------------------------- Cleopatra
EPS['cleo'] = dict(
 slug='was-cleopatra-egyptian-or-greek', bpm=100,
 CAST={'nar': NAR, 'cleo': ('af_bella', 1.1), 'ptol': ('bm_george', 1.0)},
 LINES=[
  ('nar', "Was Cleopatra Egyptian, or Greek?", 0, 1.02),
  ('nar', "Egypt, 51 BC. An eighteen year old becomes queen of the richest kingdom on the Mediterranean.", .25, 1.04),
  ('cleo', "Hi. I'm in charge now.", .15, 1.0),
  ('nar', "But here's the thing. Her family wasn't Egyptian. They were Macedonian Greeks.", .25, 1.04),
  ('nar', "Three hundred years earlier, Alexander the Great takes Egypt. When he dies, his general Ptolemy grabs it, and his family rules for three centuries.", .3, 1.04),
  ('ptol', "Mine now.", .15, 1.0),
  ('nar', "And they kept it in the family. Like, really in the family. Brothers married sisters.", .25, 1.04),
  ('nar', "They spoke Greek. Ancient writers say in almost three hundred years, none of them learned Egyptian. Until Cleopatra.", .3, 1.04),
  ('cleo', "Hello, Egypt. In your language.", .15, 1.0),
  ('nar', "She dressed as the goddess Isis and ruled like a pharaoh. And nobody knows for sure who her mother was.", .3, 1.04),
  ('nar', "So was Cleopatra Egyptian, or Greek?", .3, 1.0)],
 scenes=dict(proj=[25, 33], bbox=[5, 45, 22, 45],
  layers={'ptol': ['world_bc100.geojson', ['Ptolemaic Kingdom']], 'rome': ['world_bc100.geojson', ['Roman Republic']], 'alex': ['world_bc323.geojson', ['Empire of Alexander']],
          'egypt': ['world_2000.geojson', ['Egypt']], 'greece': ['world_2000.geojson', ['Greece']]},
  cities={'Alexandria': [29.92, 31.2], 'Pella': [22.52, 40.76], 'Memphis': [31.25, 29.85]},
  cast={'cleo': dict(hat='queen', robe='#d6a23a', skin='#c89a6a', hair='#120a06', pan=-.15), 'ptol': dict(hat='crown', robe='#2a5aa0', beard='#3a2414', pan=.2),
        'alexg': dict(hat='helmet', robe='#7a2a2a', pan=.1)},
  cam=[[26, 33, 40], [29.9, 31.2, 140], [29.9, 31.2, 160], [26, 36, 70], [30, 35, 35], [29.9, 31.2, 150], [29.9, 31.2, 140], [29.9, 31.2, 130], [29.9, 31.2, 160], [31, 30, 110], [26, 34, 50]],
  amb=['wind', 'shore', 'crowd', 'shore', 'wind', 'crowd', 'crowd', 'crowd', 'crowd', 'desert', None],
  lines=[
   [dict(type='title', l1='WAS CLEOPATRA', l2='EGYPTIAN OR GREEK?'), EM('egypt', '#d6a23a'), EM('greece', '#2a5aa0'), T('cleo', [26, 33], 1.5, face='smug')],
   [RB('51 BC'), EM('ptol', '#d6a23a'), CI('Alexandria', dy=70), T('cleo', 'Alexandria', 1.6, dy=300, at_word='queen', name='CLEOPATRA'), dict(type='count', **{'from': 0, 'to': 18}, suffix=' YEARS OLD', y=560, size=96, at_word='eighteen', dur=1.0)],
   [T('cleo', 'Alexandria', 2.0, dy=330, face='smug', sparkle=True), BU("HI. I'M IN\nCHARGE NOW.", 520, size=84)],
   [EM('greece', '#2a5aa0'), CI('Pella', dy=70), LB('MACEDONIA', [22, 41.5], size=56), ST('NOT EGYPTIAN?', 'wasn', 600, size=90), ST('GREEK', 'greeks', 1250, color='#2a5aa0', size=110, rot=.05)],
   [RB('332 BC', color='#7a2a2a'), EM('alex', '#7a2a2a', reveal=2.5, **{'from': 'Pella'}), T('alexg', 'Pella', 1.3, dy=250, name='ALEXANDER', at_word='alexander'),
    dict(type='route', **{'from': 'Pella', 'to': 'Alexandria'}, dur=2.5, color='#7a2a2a', at_word='takes', icon='horse', s=.7), T('ptol', 'Alexandria', 1.4, dy=260, at_word='ptolemy', name='PTOLEMY', face='smug')],
   [EM('ptol', '#d6a23a'), T('ptol', 'Alexandria', 2.0, dy=330, face='smug', vib=True), BU('MINE NOW.', 520, size=100)],
   [T('ptol', 'Alexandria', 1.5, dx=-170, dy=330, face='smug'), T('x', 'Alexandria', 1.5, dx=170, dy=330, hat='queen', robe='#7a3a9a', skin='#e0b890', face='wide'), ST('KEEP IT IN\nTHE FAMILY', 'family', 560, size=80, color='#7a2a2a')],
   [dict(type='card', title='THEY SPOKE', icon='scroll', big='GREEK', bigy=170, bcolor='#2a5aa0'), dict(type='count', **{'from': 0, 'to': 300}, prefix='~', suffix=' YEARS', y=1250, size=90, at_word='almost', dur=1.4),
    T('cleo', 'Alexandria', 1.7, dy=380, at_word='until', face='smug', sparkle=True)],
   [T('cleo', 'Alexandria', 2.0, dy=330, face='smug'), BU('HELLO, EGYPT.\nIN YOUR\nLANGUAGE.', 520, size=72)],
   [CI('Memphis', dy=70), T('cleo', 'Memphis', 1.8, dy=330, at_word='isis', hat='queen', robe='#e8d8a0', sparkle=True, name='ISIS'), IC('temple', 'Memphis', 1.1, dx=-190, dy=-60, at_word='pharaoh'),
    dict(type='card', title='HER MOTHER?', at_word='nobody', upto='nobody', big='UNKNOWN', bcolor='#c0302a')],
   [VS('WAS CLEOPATRA...', dict(label='EGYPTIAN', color='#d6a23a', who='cleo'), dict(label='GREEK', color='#2a5aa0', who='ptol'), 'egyptian', 'greek')]]))

# ---------------------------------------------------------------- Vikings vs Columbus
EPS['vinland'] = dict(
 slug='who-found-america-first-vikings-or-columbus', bpm=104,
 CAST={'nar': NAR, 'col': ('bm_lewis', 1.05), 'leif': ('am_onyx', .98)},
 LINES=[
  ('nar', "Who found America first? The Vikings, or Columbus?", 0, 1.02),
  ('nar', "1492. Columbus sails west from Spain, looking for a shortcut to Asia. He lands in the Bahamas.", .25, 1.04),
  ('col', "India! Definitely India.", .15, 1.0),
  ('nar', "It was not India. He called the people there Indians anyway, and he died still insisting he'd reached Asia.", .25, 1.04),
  ('nar', "Now rewind almost five hundred years. A Viking named Leif Erikson sails from Greenland and finds a land with grapes.", .3, 1.04),
  ('leif', "Nice. I'll call it Vinland.", .15, .98),
  ('nar', "For centuries, people said that was just a saga. A legend.", .2, 1.04),
  ('nar', "Then in 1960, in Newfoundland, Canada, two Norwegian explorers found the ruins of Viking houses.", .3, 1.04),
  ('nar', "And in 2021, scientists dated wood cut there with metal blades. To the exact year. Ten twenty one.", .3, 1.04),
  ('leif', "Told you.", .15, .98),
  ('nar', "Plot twist. Neither of them was first. Native Americans had been living there for over fifteen thousand years.", .3, 1.04),
  ('nar', "So who gets the credit? The Vikings, or Columbus?", .3, 1.0)],
 scenes=dict(proj=[-62, 40], bbox=[-90, 20, 10, 70],
  layers={'castile': ['world_1492.geojson', ['Castille']], 'taino': ['world_1492.geojson', ['Boriken Taino']], 'iceland': ['world_1000.geojson', ['Icelandic Commonwealth']],
          'greenland': ['world_2000.geojson', ['Greenland']], 'canada': ['world_2000.geojson', ['Canada']], 'bahamas': ['world_2000.geojson', ['Bahamas']], 'spain': ['world_2000.geojson', ['Spain']]},
  cities={'Palos': [-6.89, 37.23], 'San Salvador': [-74.5, 24.05], 'Brattahlid': [-45.5, 61.15], 'Newfoundland': [-55.53, 51.6]},
  cast={'col': dict(hat='hat', robe='#7a2a2a', pan=.2), 'leif': dict(hat='helmet', robe='#4a5a3a', beard='#c08a3a', pan=-.2)},
  cam=[[-45, 42, 22], [-45, 32, 28], [-74.5, 24, 110], [-74.5, 24, 100], [-52, 57, 40], [-55.5, 51.6, 110], [-55.5, 51.6, 90], [-55.5, 51.6, 100], [-55.5, 51.6, 110], [-55.5, 51.6, 110], [-80, 45, 22], [-45, 42, 26]],
  amb=['shore', 'shore', 'shore', 'shore', 'wind', 'wind', 'wind', 'wind', 'wind', 'wind', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO FOUND AMERICA FIRST?', l2='VIKINGS OR COLUMBUS?'), T('leif', [-55, 44], 1.4, face='smug'), T('col', [-25, 44], 1.4, face='smug')],
   [RB('1492', color='#7a2a2a'), EM('castile', '#c0302a'), CI('Palos'), dict(type='route', **{'from': 'Palos', 'to': 'San Salvador'}, dur=3.5, color='#7a2a2a', icon='ship', s=.8, at_word='sails'),
    EM('bahamas', '#3f9a5a', at_word='bahamas'), CI('San Salvador', dy=60, at_word='bahamas')],
   [T('col', 'San Salvador', 2.0, dy=330, face='wide', sparkle=True), BU('INDIA!\nDEFINITELY\nINDIA.', 520, size=80)],
   [EM('taino', '#3f9a5a'), ST('NOT INDIA', 'not', 560, size=100), T('col', 'San Salvador', 1.6, dy=380, face='smug', at_word='insisting'), LB('"ASIA"', 'San Salvador', dy=200, size=60, at_word='asia')],
   [RB('~1000 AD', color='#4a5a3a'), EM('iceland', '#4a6ac0'), EM('greenland', '#9ab8d0'), CI('Brattahlid', dy=60), T('leif', 'Brattahlid', 1.3, dy=240, at_word='leif', name='LEIF ERIKSON'),
    dict(type='route', **{'from': 'Brattahlid', 'to': 'Newfoundland'}, dur=2.5, color='#4a5a3a', icon='ship', s=.7, at_word='sails'), IC('beans', 'Newfoundland', 1, dx=150, dy=60, at_word='grapes')],
   [T('leif', 'Newfoundland', 2.0, dy=330, face='smug'), BU("NICE. I'LL CALL\nIT VINLAND.", 520, size=74)],
   [dict(type='card', title='THE SAGAS', icon='book', big='JUST A LEGEND?', bigy=170, bcolor='#7a2a2a')],
   [RB('1960', color='#2a5aa0'), EM('canada', '#c0302a'), CI('Newfoundland', dy=70), IC('tent', 'Newfoundland', 1.1, dx=-160, dy=120, at_word='ruins'), IC('tent', 'Newfoundland', .9, dx=120, dy=150, at_word='houses'),
    LB("L'ANSE AUX MEADOWS", 'Newfoundland', dy=-120, size=40, at_word='ruins')],
   [RB('2021', color='#2a5aa0'), IC('lens', 'Newfoundland', 1.2, dy=100, at_word='scientists'), dict(type='count', **{'from': 900, 'to': 1021}, y=560, size=130, at_word='exact', dur=1.4), ST('EXACT YEAR', 'year', 1250, color='#2f7a4a', size=90)],
   [T('leif', 'Newfoundland', 2.0, dy=330, face='smug', sparkle=True), BU('TOLD YOU.', 520, size=100)],
   [ST('PLOT TWIST', 'plot', 520, color='#7a2a1e'), ST('15,000+ YEARS', 'fifteen', 1250, color='#a0602a', size=96), T('x', [-90, 40], 1.8, screen=[540, 980], hat='hood', robe='#a0602a', skin='#b07a50', name='FIRST AMERICANS', at_word='native')],
   [VS('WHO GETS THE CREDIT?', dict(label='VIKINGS', color='#4a6ac0', who='leif'), dict(label='COLUMBUS', color='#c0302a', who='col'), 'vikings', 'columbus')]]))

# ---------------------------------------------------------------- Pyramids
EPS['pyramid'] = dict(
 slug='were-the-pyramids-built-by-slaves', bpm=96,
 CAST={'nar': NAR, 'khufu': ('am_onyx', .96), 'work': ('am_puck', 1.2), 'merer': ('am_echo', 1.1)},
 LINES=[
  ('nar', "Were the pyramids built by slaves? Or by paid workers?", 0, 1.02),
  ('nar', "Egypt, around 2560 BC. Pharaoh Khufu orders the biggest building on Earth. More than two million stone blocks.", .25, 1.04),
  ('khufu', "Make it big.", .15, .96),
  ('nar', "Movies love the slave version. Whips, chains, a hundred thousand men. That number comes from a Greek writer, Herodotus, who visited two thousand years later.", .3, 1.04),
  ('nar', "Then in 1990, the story goes, a horse tripped over a wall near Giza. Underneath were the workers' own tombs.", .3, 1.04),
  ('nar', "Slaves didn't get buried next to the king. These guys did. With bread and beer for the afterlife.", .25, 1.04),
  ('work', "Wait, we get beer?", .15, 1.0),
  ('nar', "Their bones show broken arms that healed. Someone was giving them medical care.", .25, 1.04),
  ('nar', "In 2013, archaeologists found the oldest written papyrus ever. A logbook from a man named Merer, shipping stone for the Great Pyramid.", .3, 1.04),
  ('merer', "Day twenty five. Moved more rocks.", .15, 1.0),
  ('nar', "Twist. They weren't slaves. But many weren't volunteers either. Farmers owed the pharaoh work, like a tax you pay with your back.", .3, 1.04),
  ('nar', "So who built the pyramids? Slaves, or workers?", .3, 1.0)],
 scenes=dict(proj=[31, 29], bbox=[20, 42, 20, 36],
  layers={'egypt': ['world_bc3000.geojson', ['Egypt']], 'egypt2': ['world_2000.geojson', ['Egypt']]},
  cities={'Giza': [31.13, 29.98], 'Tura': [31.28, 29.93], 'Wadi al-Jarf': [32.65, 29.0], 'Greece': [23.7, 38.0]},
  cast={'khufu': dict(hat='crown', robe='#d6a23a', skin='#a8724a', beard='#1a0c06', pan=.1), 'work': dict(hat='kufi', cap='#e8d8a0', robe='#c8b080', skin='#a8724a', pan=-.15),
        'merer': dict(hat='scholar', robe='#e8d8a0', skin='#a8724a', pan=.15), 'hero': dict(hat='hat', robe='#2a5aa0', beard='#e8e8e8', pan=0)},
  cam=[[31, 29, 60], [31.13, 29.98, 150], [31.13, 29.98, 160], [27, 33, 40], [31.13, 29.98, 150], [31.13, 29.98, 150], [31.13, 29.98, 160], [31.13, 29.98, 140], [32, 29.5, 90], [32.65, 29, 150], [31.13, 29.98, 120], [31, 29.5, 70]],
  amb=['desert', 'desert', 'crowd', 'wind', 'desert', 'desert', 'crowd', 'desert', 'shore', 'shore', 'desert', None],
  lines=[
   [dict(type='title', l1='WERE THE PYRAMIDS BUILT', l2='BY SLAVES OR WORKERS?'), EM('egypt2', '#d6a23a'), IC('temple', [31.1, 30], 1.5, screen=[330, 1000]), T('work', [31, 29], 1.6, screen=[760, 1080], face='wide')],
   [RB('~2560 BC', color='#a07a1a'), EM('egypt', '#d6a23a'), CI('Giza', dy=70), T('khufu', 'Giza', 1.5, dx=-170, dy=300, at_word='khufu', name='KHUFU', face='smug'), IC('temple', 'Giza', 1.4, dx=160, dy=-20, at_word='biggest'),
    dict(type='count', **{'from': 0, 'to': 2000000}, suffix='+ BLOCKS', y=1250, size=84, at_word='two', dur=1.6)],
   [T('khufu', 'Giza', 2.0, dy=330, face='smug', vib=True), BU('MAKE IT BIG.', 520, size=100)],
   [dict(type='dim', a=.3), CI('Greece', dy=60), T('hero', 'Greece', 1.4, dy=250, at_word='herodotus', name='HERODOTUS', prop='scroll'), ST('100,000 SLAVES?', 'hundred', 560, size=84),
    dict(type='count', **{'from': 0, 'to': 2000}, suffix=' YEARS LATER', y=1250, size=86, at_word='visited', dur=1.4)],
   [RB('1990', color='#2a5aa0'), CI('Giza', dy=70), IC('horse', 'Giza', 1.2, dx=-150, dy=150, at_word='horse', sfx='whoosh_heavy'), IC('skull', 'Giza', .9, dx=150, dy=170, at_word='tombs'), ST('WORKERS\' TOMBS', 'tombs', 1250, color='#2f7a4a', size=84)],
   [IC('temple', 'Giza', 1.3, dx=-160, dy=-30), T('work', 'Giza', 1.6, dx=150, dy=330, face='smug', at_word='these'), IC('cup', 'Giza', 1, dx=-120, dy=240, at_word='beer'), LB('BREAD + BEER', 'Giza', dy=-170, size=60, at_word='bread')],
   [T('work', 'Giza', 2.0, dy=330, face='wide', sparkle=True), BU('WAIT, WE\nGET BEER?', 520, size=92)],
   [T('work', 'Giza', 1.8, dy=330, face='sad', sweat=True), ST('HEALED', 'healed', 560, color='#2f7a4a', size=110), dict(type='card', title='SKELETONS SHOW', at_word='medical', upto='medical', big='MEDICAL CARE', bigy=170, bcolor='#2f7a4a')],
   [RB('2013', color='#2a5aa0'), CI('Wadi al-Jarf', dy=60), CI('Tura', dy=-50), dict(type='route', **{'from': 'Tura', 'to': 'Giza'}, dur=2, color='#2a5aa0', icon='ship', s=.6, at_word='shipping'),
    dict(type='card', title='DIARY OF MERER', icon='scroll', at_word='logbook', upto='merer', items=[['OLDEST PAPYRUS', 'oldest']])],
   [T('merer', 'Wadi al-Jarf', 2.0, dy=330, face='sad', prop='scroll'), BU('DAY 25.\nMOVED MORE\nROCKS.', 520, size=78)],
   [ST('NOT SLAVES', 'weren', 560, color='#2f7a4a', size=96), ST('NOT VOLUNTEERS\nEITHER', 'volunteers', 1250, color='#7a2a1e', size=76, rot=.05), T('work', 'Giza', 1.6, dy=380, face='sad', at_word='farmers', prop='scroll')],
   [VS('WHO BUILT THE PYRAMIDS?', dict(label='SLAVES', color='#7a2a1e', who='work'), dict(label='WORKERS', color='#2f7a4a', who='work'), 'slaves', 'workers')]]))

# ---------------------------------------------------------------- 300 / Thermopylae
EPS['300'] = dict(
 slug='300-spartans-did-they-win-or-lose', bpm=112,
 CAST={'nar': NAR, 'xer': ('am_onyx', .95), 'leo': ('bm_george', 1.0), 'eph': ('am_puck', 1.25)},
 LINES=[
  ('nar', "The three hundred Spartans. Did they win, or lose?", 0, 1.02),
  ('nar', "480 BC. The Persian king Xerxes invades Greece with one of the biggest armies the world had ever seen.", .25, 1.04),
  ('xer', "Just surrender.", .15, .95),
  ('nar', "At a narrow pass called Thermopylae, King Leonidas shows up with three hundred Spartans, plus a few thousand other Greeks. So, not just three hundred.", .3, 1.04),
  ('nar', "Xerxes tells them to hand over their weapons. Legend says Leonidas answered.", .2, 1.04),
  ('leo', "Come and take them.", .15, 1.0),
  ('nar', "For two days, the pass holds. Then a local guy named Ephialtes shows the Persians a secret path over the mountain.", .3, 1.04),
  ('eph', "Psst. There's a shortcut.", .15, 1.05),
  ('nar', "Surrounded, Leonidas sends most of the Greeks home. The Spartans, and a few hundred others, stay. They all die.", .3, 1.04),
  ('nar', "So the Persians won. They marched on and burned Athens.", .25, 1.04),
  ('nar', "But weeks later, at Salamis, the Greek navy smashes the Persian fleet. And Xerxes goes home.", .3, 1.04),
  ('nar', "So who really won? The Spartans, or the Persians?", .3, 1.0)],
 scenes=dict(proj=[30, 37], bbox=[15, 60, 25, 45],
  layers={'persia': ['world_bc500.geojson', ['Achaemenid Empire']], 'greek': ['world_bc500.geojson', ['Greek city-states']]},
  cities={'Thermopylae': [22.54, 38.8], 'Athens': [23.73, 37.98], 'Sparta': [22.43, 37.08], 'Salamis': [23.5, 37.95], 'Sardis': [28.04, 38.49]},
  cast={'xer': dict(hat='crown', robe='#7a3a9a', beard='#1a1a1a', pan=.2), 'leo': dict(hat='helmet', robe='#c0302a', beard='#3a2414', pan=-.2),
        'eph': dict(hat='hood', robe='#6a5a3a', pan=0)},
  cam=[[30, 38, 40], [33, 38, 50], [28, 38.5, 160], [22.5, 38.8, 150], [22.5, 38.8, 140], [22.5, 38.8, 160], [22.5, 38.8, 140], [22.5, 38.8, 160], [22.5, 38.8, 140], [23.7, 38, 140], [23.5, 37.95, 120], [26, 38, 50]],
  amb=['wind', 'crowd', 'crowd', 'wind', 'wind', 'crowd', 'wind', 'night', 'fire', 'fire', 'shore', None],
  lines=[
   [dict(type='title', l1='300 SPARTANS', l2='DID THEY WIN OR LOSE?'), EM('persia', '#7a3a9a'), EM('greek', '#c0302a'), T('leo', [23, 39], 1.5, face='angry')],
   [RB('480 BC', color='#7a3a9a'), EM('persia', '#7a3a9a'), CI('Sardis', dy=60), T('xer', 'Sardis', 1.4, dy=250, at_word='xerxes', name='XERXES', face='smug'),
    dict(type='route', **{'from': 'Sardis', 'to': 'Thermopylae'}, dur=3, color='#7a3a9a', icon='sword', s=.7, at_word='invades')],
   [T('xer', 'Sardis', 2.0, dy=330, face='smug'), BU('JUST\nSURRENDER.', 520, size=96)],
   [EM('greek', '#c0302a'), CI('Thermopylae', dy=70), CI('Sparta', dy=60), T('leo', 'Thermopylae', 1.5, dy=280, at_word='leonidas', name='LEONIDAS', face='angry'),
    dict(type='count', **{'from': 0, 'to': 300}, y=560, size=120, at_word='three', dur=1.0), ST('+ ~7,000 GREEKS', 'thousand', 1250, color='#2a5aa0', size=80)],
   [T('xer', 'Thermopylae', 1.5, dx=180, dy=330, face='smug'), T('leo', 'Thermopylae', 1.5, dx=-180, dy=330, face='angry'), IC('sword', 'Thermopylae', 1, dy=120, at_word='weapons'), LB('LEGEND SAYS', 'Thermopylae', dy=-140, size=50, at_word='legend')],
   [T('leo', 'Thermopylae', 2.1, dy=330, face='angry', vib=True), BU('COME AND\nTAKE THEM.', 520, size=96)],
   [dict(type='count', **{'from': 0, 'to': 2}, suffix=' DAYS', y=560, size=110, at_word='two', dur=.8), T('eph', 'Thermopylae', 1.5, dx=170, dy=320, at_word='ephialtes', name='EPHIALTES', face='smug')],
   [dict(type='night'), T('eph', 'Thermopylae', 2.0, dy=330, face='smug'), BU("PSST. THERE'S\nA SHORTCUT.", 520, size=78)],
   [T('leo', 'Thermopylae', 1.8, dy=330, face='sad'), dict(type='flash', at_word='surrounded'), ST('THEY ALL DIE', 'die', 560, size=96, color='#7a2a1e'), dict(type='shake', at_word='die')],
   [EM('persia', '#7a3a9a', reveal=2, **{'from': 'Thermopylae'}), CI('Athens', dy=70), IC('fire', 'Athens', 1.3, dy=60, at_word='burned', sfx='boom'), ST('PERSIA WINS', 'won', 560, color='#7a3a9a', size=96)],
   [RB('SALAMIS · 480 BC', color='#2a5aa0'), CI('Salamis', dy=70), IC('ship', 'Salamis', 1.1, dx=-140, dy=120, at_word='navy'), IC('fire', 'Salamis', 1, dx=140, dy=120, at_word='smashes', sfx='boom'),
    T('xer', 'Salamis', 1.5, dy=380, face='sad', at_word='home', sweat=True)],
   [VS('WHO REALLY WON?', dict(label='SPARTANS', color='#c0302a', who='leo'), dict(label='PERSIANS', color='#7a3a9a', who='xer'), 'spartans', 'persians')]]))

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
