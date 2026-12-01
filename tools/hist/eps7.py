"""Week of Nov 30 — Day 6 + Day 7 episodes."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

# ================================================================ DAY 6
EPS['pizza'] = dict(
 slug='is-pizza-italian-or-american', bpm=112,
 CAST={'nar': NAR, 'esp': ('am_puck', 1.15), 'queen': ('af_bella', 1.1), 'ny': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Is pizza Italian, or American?", 0, 1.02),
  ('nar', "People have been putting toppings on flatbread for thousands of years. Greeks, Romans, Persians. But that's not really pizza.", .25, 1.04),
  ('nar', "The missing piece? Tomatoes. They come from the Americas, and only reach Europe in the 1500s. By the 1700s, poor people in Naples are eating tomato flatbread on the street.", .3, 1.04),
  ('nar', "1889. The story goes, a Naples pizza maker named Raffaele Esposito makes a pizza for Queen Margherita. Red tomato, white cheese, green basil. The colors of the Italian flag.", .3, 1.04),
  ('esp', "For you, your majesty.", .15, 1.05),
  ('queen', "This one's my favorite.", .15, 1.05),
  ('nar', "Historians argue about whether that really happened. But the pizza margherita is real.", .25, 1.04),
  ('nar', "Then Italian immigrants bring it to America. 1905, New York gets its first licensed pizzeria. And after World War Two, American soldiers come home from Italy wanting more.", .3, 1.04),
  ('ny', "Pepperoni. Extra cheese. Delivery.", .15, 1.06),
  ('nar', "Then come the pizza chains, delivery, and pizza everywhere on Earth.", .25, 1.04),
  ('nar', "So who owns pizza? Italy, or America?", .3, 1.0)],
 scenes=dict(proj=[-30, 40], bbox=[-85, 25, 20, 55],
  layers={'italy': ['world_2000.geojson', ['Italy']], 'usa': ['world_2000.geojson', ['United States']], 'mex': ['world_2000.geojson', ['Mexico']]},
  cities={'Naples': [14.27, 40.85], 'New York': [-74.0, 40.7], 'Rome': [12.5, 41.9]},
  cast={'esp': dict(hat='scholar', robe='#e8e8e8', beard='#3a2414', pan=-.1), 'queen': dict(hat='queen', robe='#2a5aa0', skin='#f0c8a0', hair='#7a4a22', pan=.2), 'ny': dict(hat='hat', robe='#c0302a', pan=.1)},
  cam=[[-30, 42, 22], [14, 40, 50], [-40, 30, 22], [14.3, 40.85, 100], [14.3, 40.85, 110], [14.3, 40.85, 110], [14.3, 40.85, 90], [-30, 42, 24], [-74, 40.7, 110], [-74, 40.7, 70], [-30, 42, 24]],
  amb=['wind', 'crowd', 'shore', 'crowd', 'crowd', 'crowd', 'crowd', 'shore', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='IS PIZZA', l2='ITALIAN OR AMERICAN?'), EM('italy', '#2f7a4a'), EM('usa', '#2a5aa0'), T('esp', [10, 42], 1.4, face='smug'), T('ny', [-80, 40], 1.4, face='smug')],
   [ST('GREEKS', 'greeks', 560, color='#2a5aa0', size=90), ST('ROMANS', 'romans', 860, color='#c0302a', size=90), ST('PERSIANS', 'persians', 1160, color='#2f7a4a', size=90), ST('NOT REALLY PIZZA', 'not', 1400, color='#7a2a1e', size=70)],
   [EM('mex', '#2f7a4a'), dict(type='route', **{'from': 'New York', 'to': 'Naples'}, dur=3, color='#c0302a', at_word='reach', icon='ship', s=.6), ST('TOMATOES', 'tomatoes', 560, color='#c0302a', size=110), RB('1500s', color='#c0302a'),
    CI('Naples', dy=70, at_word='naples'), ST('STREET FOOD', 'street', 1250, color='#a07a1a', size=96)],
   [RB('1889', color='#2f7a4a'), EM('italy', '#2f7a4a'), CI('Naples', dy=70), T('esp', 'Naples', 1.4, dx=-160, dy=300, at_word='raffaele', name='RAFFAELE ESPOSITO'), T('queen', 'Naples', 1.4, dx=170, dy=300, at_word='queen', name='QUEEN MARGHERITA'),
    LB('THE STORY GOES', 'Naples', dy=-200, size=50), ST('RED · WHITE · GREEN', 'colors', 1250, color='#2f7a4a', size=80)],
   [T('esp', 'Naples', 2.0, dy=330, face='smug'), BU('FOR YOU, YOUR\nMAJESTY.', 520, size=86)],
   [T('queen', 'Naples', 2.0, dy=330, face='smug', sparkle=True), BU("THIS ONE'S MY\nFAVORITE.", 520, size=84)],
   [dict(type='dim', a=.25), ST('DEBATED', 'argue', 560, color='#7a2a1e', size=110), ST('MARGHERITA IS REAL', 'real', 1250, color='#2f7a4a', size=80)],
   [dict(type='route', **{'from': 'Naples', 'to': 'New York'}, dur=3, color='#2f7a4a', icon='ship', s=.7, at_word='immigrants'), EM('usa', '#2a5aa0'), CI('New York', dy=70), RB('1905', color='#2a5aa0'),
    ST('FIRST PIZZERIA', 'pizzeria', 1250, color='#2a5aa0', size=90), ST('POST-WWII BOOM', 'war', 560, color='#a07a1a', size=80)],
   [T('ny', 'New York', 2.0, dy=330, face='smug', sparkle=True), BU('PEPPERONI. EXTRA\nCHEESE. DELIVERY.', 520, size=72)],
   [EM('usa', '#2a5aa0'), ST('CHAINS', 'chains', 560, color='#c0302a', size=110), ST('EVERYWHERE', 'everywhere', 1250, color='#2a5aa0', size=110)],
   [VS('WHO OWNS PIZZA?', dict(label='ITALY', color='#2f7a4a', who='esp'), dict(label='AMERICA', color='#2a5aa0', who='ny'), 'italy', 'america')]]))

EPS['empire'] = dict(
 slug='biggest-empire-ever-british-or-mongol', bpm=114,
 CAST={'nar': NAR, 'gk': ('am_onyx', .95), 'vic': ('af_bella', 1.06)},
 LINES=[
  ('nar', "Biggest empire in history. The British, or the Mongols?", 0, 1.02),
  ('nar', "1206. A man named Temujin unites the Mongol tribes, and takes the name Genghis Khan.", .25, 1.04),
  ('gk', "Let's ride.", .15, .95),
  ('nar', "Within about seventy years, the Mongols control land from Korea to Eastern Europe. China, Persia, Russia. On horseback.", .3, 1.04),
  ('nar', "It's the biggest connected land empire ever. One unbroken piece of land, about twenty four million square kilometers.", .3, 1.04),
  ('nar', "Now, the British. They didn't take one giant block. They took pieces everywhere. Canada, India, Australia, big parts of Africa.", .3, 1.04),
  ('vic', "The sun never sets on us.", .15, 1.0),
  ('nar', "By 1920, the British Empire covered about thirty five million square kilometers. Nearly a quarter of all land on Earth, and around a quarter of the world's people.", .3, 1.04),
  ('gk', "Ships are cheating.", .15, .95),
  ('nar', "So who had the bigger empire? The British, or the Mongols?", .3, 1.0)],
 scenes=dict(proj=[40, 30], bbox=[-140, 180, -45, 75],
  layers={'gk': ['world_1279.geojson', ['Great Khanate', 'Chagatai Khanate', 'Ilkhanate', 'Khanate of the Golden Horde']], 'mong0': ['world_1200.geojson', ['Mongol Empire']],
          'brit': ['world_1920.geojson', ['United Kingdom of Great Britain and Ireland', 'Canada', 'Australia', 'British Raj', 'Union of South Africa', 'New Zealand', 'Egypt', 'Sudan', 'Kenya', 'Nigeria', 'Mandatory Palestine (GB)', 'Dominion of Newfoundland', 'British Somaliland']]},
  cities={'Karakorum': [102.8, 47.2], 'London': [-0.13, 51.51]},
  cast={'gk': dict(hat='mongol', robe='#7a4a22', beard='#1a1a1a', pan=-.2), 'vic': dict(hat='crown', robe='#2a3a6a', pan=.2)},
  cam=[[40, 30, 10], [102.8, 47.2, 50], [102.8, 47.2, 90], [70, 45, 16], [70, 45, 15], [20, 10, 10], [-0.13, 51.5, 70], [20, 10, 10], [102.8, 47.2, 90], [40, 30, 10]],
  amb=['wind', 'wind', 'crowd', 'wind', 'wind', 'shore', 'crowd', 'shore', 'crowd', None],
  lines=[
   [dict(type='title', l1='BIGGEST EMPIRE EVER?', l2='BRITISH OR MONGOL?'), T('gk', [90, 45], 1.4, face='smug'), T('vic', [-10, 45], 1.4, face='smug')],
   [RB('1206', color='#7a4a22'), EM('mong0', '#7a4a22'), CI('Karakorum', dy=70), T('gk', 'Karakorum', 1.4, dy=260, at_word='temujin', name='GENGHIS KHAN')],
   [T('gk', 'Karakorum', 2.0, dy=330, face='angry', vib=True), BU("LET'S RIDE.", 520, size=110), IC('horse', 'Karakorum', 1.2, dx=-200, dy=200)],
   [EM('gk', '#7a4a22', reveal=3, **{'from': 'Karakorum'}), dict(type='count', **{'from': 0, 'to': 70}, prefix='~', suffix=' YEARS', y=560, size=100, at_word='seventy', dur=1), LB('KOREA', [127, 38], size=50, at_word='korea'), LB('EUROPE', [30, 52], size=50, at_word='europe')],
   [EM('gk', '#7a4a22'), ST('BIGGEST CONNECTED', 'connected', 560, color='#7a4a22', size=84), dict(type='count', **{'from': 0, 'to': 24}, prefix='~', suffix='M KM²', y=1250, size=110, at_word='twenty', dur=1.2)],
   [EM('brit', '#c0302a', reveal=3, **{'from': 'London'}), LB('CANADA', [-100, 58], size=50, at_word='canada'), LB('INDIA', [79, 22], size=50, at_word='india'), LB('AUSTRALIA', [134, -25], size=50, at_word='australia'), LB('AFRICA', [25, 0], size=50, at_word='africa')],
   [EM('brit', '#c0302a'), T('vic', 'London', 2.0, dy=330, face='smug', sparkle=True), BU('THE SUN NEVER\nSETS ON US.', 520, size=80)],
   [EM('brit', '#c0302a'), RB('1920', color='#c0302a'), dict(type='count', **{'from': 0, 'to': 35}, prefix='~', suffix='M KM²', y=560, size=110, at_word='thirty', dur=1.2), ST('~1/4 OF ALL LAND', 'quarter', 1250, color='#c0302a', size=80)],
   [T('gk', 'Karakorum', 2.0, dy=330, face='angry', vib=True), BU('SHIPS ARE\nCHEATING.', 520, size=96)],
   [VS('BIGGEST EMPIRE?', dict(label='BRITISH', color='#c0302a', who='vic'), dict(label='MONGOL', color='#7a4a22', who='gk'), 'british', 'mongol')]]))

EPS['sixty'] = dict(
 slug='why-60-minutes-in-an-hour-babylon-or-egypt', bpm=104,
 CAST={'nar': NAR, 'bab': ('am_echo', 1.06), 'egy': ('am_onyx', .97)},
 LINES=[
  ('nar', "Why does an hour have sixty minutes? Blame Babylon, or Egypt?", 0, 1.02),
  ('nar', "Mesopotamia, about four thousand years ago. The Sumerians and Babylonians count in groups of sixty, not ten.", .3, 1.04),
  ('bab', "Sixty is just better.", .15, 1.05),
  ('nar', "Why sixty? You can split it evenly into halves, thirds, quarters, fifths, sixths, tenths, twelfths. Super handy for trading and fractions.", .3, 1.04),
  ('nar', "Meanwhile in Egypt, astronomers split the night into twelve parts by watching stars, and the day into twelve with sundials. Twelve plus twelve. Twenty four hours.", .3, 1.04),
  ('egy', "Twelve and twelve. Done.", .15, .97),
  ('nar', "Then Greek astronomers combine both. Egypt's twenty four hours, and Babylon's base sixty for dividing them up.", .25, 1.04),
  ('nar', "In Latin, the first small part was called the pars minuta prima. Minute. The second small part, pars minuta secunda. Second.", .3, 1.04),
  ('nar', "So every time you check a clock, you're using math from four thousand years ago.", .25, 1.04),
  ('nar', "So who gets the credit for your clock? Babylon, or Egypt?", .3, 1.0)],
 scenes=dict(proj=[38, 30], bbox=[15, 60, 15, 42],
  layers={'egypt': ['world_bc2000.geojson', ['Egypt']], 'iraq': ['world_2000.geojson', ['Iraq']], 'greece': ['world_2000.geojson', ['Greece']]},
  cities={'Babylon': [44.42, 32.54], 'Ur': [46.1, 30.96], 'Thebes': [32.64, 25.7], 'Alexandria': [29.92, 31.2]},
  cast={'bab': dict(hat='crown', robe='#2a5aa0', beard='#1a0c06', skin='#c89a6a', pan=.2), 'egy': dict(hat='crown', robe='#d6a23a', skin='#a8724a', pan=-.2)},
  cam=[[38, 30, 40], [44.4, 32.5, 90], [44.4, 32.5, 110], [44.4, 32.5, 90], [32.6, 25.7, 90], [32.6, 25.7, 110], [30, 31, 60], [30, 31, 60], [38, 30, 40], [38, 30, 40]],
  amb=['wind', 'desert', 'crowd', 'crowd', 'night', 'desert', 'shore', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHY 60 MINUTES IN AN HOUR?', l2='BABYLON OR EGYPT?'), EM('iraq', '#2a5aa0'), EM('egypt', '#d6a23a'), T('bab', [44, 34], 1.4, face='smug'), T('egy', [31, 26], 1.4, face='smug')],
   [RB('~2000 BC', color='#2a5aa0'), EM('iraq', '#2a5aa0'), CI('Babylon', dy=70), CI('Ur', dy=60), T('bab', 'Babylon', 1.4, dy=260, at_word='babylonians', name='BABYLONIANS'), ST('COUNT BY 60', 'sixty', 1250, color='#2a5aa0', size=110)],
   [T('bab', 'Babylon', 2.0, dy=330, face='smug', prop='scroll'), BU('SIXTY IS JUST\nBETTER.', 520, size=90)],
   [dict(type='card', title='60 SPLITS INTO', at_word='halves', upto='twelfths', items=[['2 · 3 · 4 · 5', 'halves'], ['6 · 10 · 12', 'sixths']], iy=1000), ST('HANDY', 'handy', 1250, color='#2f7a4a', size=110)],
   [RB('EGYPT', color='#a07a1a'), EM('egypt', '#d6a23a'), CI('Thebes', dy=70), dict(type='night', until=5), dict(type='count', **{'from': 0, 'to': 12}, suffix=' + 12', y=560, size=120, at_word='twelve', dur=.8),
    ST('= 24 HOURS', 'twenty', 1250, color='#a07a1a', size=110)],
   [T('egy', 'Thebes', 2.0, dy=330, face='smug'), BU('TWELVE AND\nTWELVE. DONE.', 520, size=88)],
   [EM('greece', '#2a5aa0'), CI('Alexandria', dy=70), ST('24 HOURS', 'hours', 560, color='#a07a1a', size=100), ST('+ BASE 60', 'base', 1250, color='#2a5aa0', size=100)],
   [dict(type='card', title='LATIN', icon='book', at_word='latin', items=[['PARS MINUTA PRIMA → MINUTE', 'prima'], ['PARS MINUTA SECUNDA → SECOND', 'secunda']], iy=1050)],
   [dict(type='count', **{'from': 0, 'to': 4000}, suffix=' YEARS OLD', y=560, size=100, at_word='thousand', dur=1.4), ST('YOUR CLOCK', 'clock', 1250, color='#2a5aa0', size=110)],
   [VS('WHO GETS THE CREDIT?', dict(label='BABYLON', color='#2a5aa0', who='bab'), dict(label='EGYPT', color='#d6a23a', who='egy'), 'babylon', 'egypt')]]))

EPS['arthur'] = dict(
 slug='was-king-arthur-real', bpm=100,
 CAST={'nar': NAR, 'arthur': ('bm_george', 1.0), 'geoff': ('bm_lewis', 1.08), 'monk': ('am_puck', 1.15)},
 LINES=[
  ('nar', "Was King Arthur real? Or a legend?", 0, 1.02),
  ('nar', "The story everyone knows. A sword in a stone, Excalibur, the Round Table, Camelot, and the wizard Merlin.", .25, 1.04),
  ('arthur', "Only the true king can pull it out.", .15, 1.0),
  ('nar', "Britain, around 500 AD. The Romans have left, and Anglo-Saxons are moving in. A British monk named Gildas writes about a big British victory at a place called Badon. But he never mentions Arthur.", .3, 1.04),
  ('nar', "Arthur's name first shows up in a history written around 830, three hundred years later, listing twelve battles he supposedly won.", .3, 1.04),
  ('nar', "Then in 1136, a writer named Geoffrey of Monmouth turns him into a superstar king who conquers half of Europe.", .3, 1.04),
  ('geoff', "And then he beat Rome. Probably.", .15, 1.06),
  ('nar', "The Round Table gets added in 1155. Camelot shows up in a French poem around 1170. The legend just keeps growing.", .3, 1.04),
  ('nar', "And in 1191, monks at Glastonbury announce they've found Arthur's grave. Right after a fire, when they needed money to rebuild.", .3, 1.04),
  ('monk', "Great timing.", .15, 1.1),
  ('nar', "So King Arthur. Real, or legend?", .3, 1.0)],
 scenes=dict(proj=[-2, 52], bbox=[-12, 12, 46, 60],
  layers={'saxons': ['world_500.geojson', ['Anglo-Saxons', 'Saxons']], 'eng': ['world_1100.geojson', ['England']], 'uk': ['world_2000.geojson', ['United Kingdom']]},
  cities={'Glastonbury': [-2.71, 51.15], 'Monmouth': [-2.71, 51.81], 'Badon?': [-2.36, 51.38]},
  cast={'arthur': dict(hat='crown', robe='#c0302a', beard='#7a4a22', pan=0), 'geoff': dict(hat='scholar', robe='#3a3a3a', pan=.2), 'monk': dict(hat='hood', robe='#6a4a2a', pan=-.2), 'gildas': dict(hat='hood', robe='#4a3a2a', beard='#e8e8e8', pan=0)},
  cam=[[-2, 53, 50], [-2.5, 51.5, 80], [-2.5, 51.5, 110], [-1, 52.5, 60], [-2, 52.5, 70], [-2.7, 51.8, 90], [-2.7, 51.8, 110], [-1, 51.5, 70], [-2.7, 51.15, 90], [-2.7, 51.15, 110], [-2, 53, 50]],
  amb=['wind', 'wind', 'crowd', 'wind', 'wind', 'crowd', 'crowd', 'crowd', 'fire', 'crowd', None],
  lines=[
   [dict(type='title', l1='WAS KING ARTHUR REAL?', l2='OR A LEGEND?'), EM('uk', '#c0302a'), T('arthur', [-2, 53], 1.6, face='smug', prop='sword')],
   [dict(type='card', title='THE LEGEND', at_word='sword', upto='merlin', items=[['SWORD IN THE STONE', 'sword'], ['EXCALIBUR', 'excalibur'], ['ROUND TABLE', 'round'], ['CAMELOT', 'camelot'], ['MERLIN', 'merlin']], iy=950)],
   [T('arthur', 'Glastonbury', 2.0, dy=330, face='smug', prop='sword'), BU('ONLY THE TRUE KING\nCAN PULL IT OUT.', 520, size=72)],
   [RB('~500 AD', color='#4a3a2a'), EM('saxons', '#a07a1a'), T('gildas', [-3, 52], 1.4, dy=260, at_word='gildas', name='GILDAS', prop='book'), CI('Badon?', dy=60, at_word='badon'), ST('NO ARTHUR', 'never', 1250, color='#7a2a1e', size=110)],
   [RB('~830 AD', color='#3a3a3a'), dict(type='card', title='FIRST MENTION', icon='book', at_word='history', big='12 BATTLES', bigy=170, bcolor='#c0302a'), dict(type='count', **{'from': 0, 'to': 300}, suffix=' YEARS LATER', y=1250, size=86, at_word='three', dur=1.2)],
   [RB('1136', color='#3a3a3a'), EM('eng', '#c0302a'), CI('Monmouth', dy=70), T('geoff', 'Monmouth', 1.5, dy=280, at_word='geoffrey', name='GEOFFREY OF MONMOUTH', prop='book'), ST('SUPERSTAR KING', 'superstar', 1250, color='#c0302a', size=90)],
   [T('geoff', 'Monmouth', 2.0, dy=330, face='smug', prop='book'), BU('AND THEN HE BEAT\nROME. PROBABLY.', 520, size=74)],
   [ST('ROUND TABLE · 1155', 'round', 560, color='#a07a1a', size=80), ST('CAMELOT · ~1170', 'camelot', 860, color='#2a5aa0', size=80), ST('GROWING', 'growing', 1250, color='#2f7a4a', size=100)],
   [RB('1191', color='#6a4a2a'), CI('Glastonbury', dy=70), IC('fire', 'Glastonbury', 1, dx=-170, dy=100, at_word='fire'), IC('skull', 'Glastonbury', 1, dx=150, dy=150, at_word='grave'), T('monk', 'Glastonbury', 1.4, dy=320, at_word='monks', name='MONKS'),
    ST('NEEDED MONEY', 'money', 1250, color='#7a2a1e', size=90)],
   [T('monk', 'Glastonbury', 2.0, dy=330, face='smug', sparkle=True), BU('GREAT TIMING.', 520, size=100)],
   [VS('KING ARTHUR?', dict(label='REAL', color='#2f7a4a', who='arthur'), dict(label='LEGEND', color='#7a3a9a', who='geoff'), 'real', 'legend')]]))

# ================================================================ DAY 7
EPS['library'] = dict(
 slug='who-destroyed-the-library-of-alexandria', bpm=100,
 CAST={'nar': NAR, 'caesar': ('bm_george', 1.0), 'scholar': ('am_echo', 1.08)},
 LINES=[
  ('nar', "Who destroyed the Library of Alexandria? Julius Caesar, or the Arabs?", 0, 1.02),
  ('nar', "Egypt, around 280 BC. The Ptolemies build the greatest library of the ancient world. They even copied books from every ship that docked in the harbor.", .3, 1.04),
  ('scholar', "We keep the originals.", .15, 1.05),
  ('nar', "48 BC. Julius Caesar is trapped in Alexandria and sets fire to ships in the harbor. Ancient writers say the fire spread, and books burned.", .3, 1.04),
  ('caesar', "That was an accident.", .15, 1.0),
  ('nar', "But the library kept going after Caesar. It shrank over centuries. Scholars kicked out, funding cut, wars in the city in the 270s, and a sister library destroyed in 391.", .3, 1.04),
  ('nar', "Then there's the famous story. In 642, the Arabs take Alexandria, and a caliph supposedly orders the books burned.", .25, 1.04),
  ('nar', "But that story first appears in writers more than five hundred years later. Most historians today think it's a legend. By then, the great library was likely long gone.", .3, 1.04),
  ('nar', "So the library probably didn't die in one fire. It faded away.", .25, 1.04),
  ('nar', "So who gets the blame? Caesar, or the Arabs?", .3, 1.0)],
 scenes=dict(proj=[28, 32], bbox=[15, 42, 24, 40],
  layers={'ptol': ['world_bc200.geojson', ['Ptolemaic Kingdom']], 'rome': ['world_bc1.geojson', ['Roman Empire']], 'egypt': ['world_2000.geojson', ['Egypt']]},
  cities={'Alexandria': [29.92, 31.2]},
  cast={'caesar': dict(hat='crown', robe='#7a2a2a', pan=.2), 'scholar': dict(hat='scholar', robe='#e8d8a0', beard='#e8e8e8', pan=-.2)},
  cam=[[29.9, 31, 70], [29.9, 31.2, 100], [29.9, 31.2, 110], [29.9, 31.2, 100], [29.9, 31.2, 110], [29.9, 31.2, 80], [29.9, 31.2, 90], [29.9, 31.2, 90], [29.9, 31.2, 90], [29.9, 31, 70]],
  amb=['wind', 'shore', 'crowd', 'fire', 'fire', 'wind', 'crowd', 'wind', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO DESTROYED THE', l2='LIBRARY OF ALEXANDRIA?'), EM('egypt', '#d6a23a'), IC('book', [29.9, 31.2], 1.6, screen=[540, 1000]), T('caesar', [29, 31], 1.4, screen=[260, 1100], face='smug')],
   [RB('~280 BC', color='#a07a1a'), EM('ptol', '#d6a23a'), CI('Alexandria', dy=70), IC('temple', 'Alexandria', 1.3, dy=40), IC('ship', 'Alexandria', 1, dx=180, dy=160, at_word='ship'), ST('COPIED EVERY BOOK', 'copied', 1250, color='#a07a1a', size=80)],
   [T('scholar', 'Alexandria', 2.0, dy=330, face='smug', prop='scroll'), BU('WE KEEP THE\nORIGINALS.', 520, size=92)],
   [RB('48 BC', color='#7a2a2a'), EM('rome', '#7a2a2a'), T('caesar', 'Alexandria', 1.4, dy=280, at_word='caesar', name='JULIUS CAESAR'), IC('fire', 'Alexandria', 1.3, dx=170, dy=160, at_word='fire', sfx='boom'), ST('BOOKS BURNED', 'burned', 1250, color='#7a2a1e', size=96)],
   [T('caesar', 'Alexandria', 2.0, dy=330, face='wide', sweat=True), BU('THAT WAS AN\nACCIDENT.', 520, size=92)],
   [dict(type='card', title='SLOW DECLINE', at_word='shrank', upto='391', items=[['SCHOLARS KICKED OUT', 'scholars'], ['FUNDING CUT', 'funding'], ['WAR · 270s', 'wars'], ['SISTER LIBRARY · 391', 'sister']], iy=1000)],
   [RB('642', color='#2f7a4a'), LB('THE FAMOUS STORY', 'Alexandria', dy=-200, size=50), IC('fire', 'Alexandria', 1.1, dy=120, at_word='burned')],
   [dict(type='count', **{'from': 0, 'to': 500}, suffix='+ YEARS LATER', y=560, size=90, at_word='hundred', dur=1.2), ST('PROBABLY A LEGEND', 'legend', 1250, color='#2f7a4a', size=84)],
   [dict(type='dim', a=.3), IC('book', 'Alexandria', 1.4, dy=100), ST('FADED AWAY', 'faded', 600, color='#7a3a9a', size=110)],
   [VS('WHO GETS THE BLAME?', dict(label='CAESAR', color='#7a2a2a', who='caesar'), dict(label='THE ARABS', color='#2f7a4a', who='scholar', size=56), 'caesar', 'arabs')]]))

EPS['robin'] = dict(
 slug='was-robin-hood-real', bpm=108,
 CAST={'nar': NAR, 'robin': ('am_puck', 1.15), 'sheriff': ('bm_george', .98)},
 LINES=[
  ('nar', "Was Robin Hood a real person? Or just a legend?", 0, 1.02),
  ('nar', "Sherwood Forest. An outlaw in green, the best archer in England, robbing the rich to give to the poor.", .25, 1.04),
  ('robin', "Your gold looks heavy. Let me help.", .15, 1.1),
  ('sheriff', "Catch him!", .15, .98),
  ('nar', "The first clear mention of him is around 1377, in a poem complaining that people knew the rhymes of Robin Hood better than their prayers.", .3, 1.04),
  ('nar', "But here's the weird part. In the 1200s, English court records already use the name Robehod, or Robinhood, as a nickname for criminals. Like the name was already a joke for an outlaw.", .3, 1.04),
  ('nar', "And the earliest ballads? Robin is a tough yeoman, not a nobleman. And no Maid Marian. She shows up later.", .3, 1.04),
  ('nar', "The whole giving to the poor thing also grew over time. Historians have chased dozens of real Robins. Nobody has proven one.", .3, 1.04),
  ('robin', "Can't catch what you can't find.", .15, 1.1),
  ('nar', "So Robin Hood. Real person, or legend?", .3, 1.0)],
 scenes=dict(proj=[-1.5, 53], bbox=[-8, 4, 49.5, 56],
  layers={'eng': ['world_1500.geojson', ['England']], 'uk': ['world_2000.geojson', ['United Kingdom']]},
  cities={'Sherwood': [-1.07, 53.2], 'Nottingham': [-1.15, 52.95], 'York': [-1.08, 53.96]},
  cast={'robin': dict(hat='hood', robe='#2f7a4a', pan=-.2), 'sheriff': dict(hat='hat', robe='#2a2a2a', beard='#1a1a1a', pan=.2)},
  cam=[[-1.5, 53, 60], [-1.07, 53.2, 100], [-1.07, 53.2, 110], [-1.15, 52.95, 110], [-1.5, 53, 70], [-1.5, 53.3, 70], [-1.07, 53.2, 90], [-1.07, 53.2, 90], [-1.07, 53.2, 110], [-1.5, 53, 60]],
  amb=['wind', 'wind', 'wind', 'crowd', 'crowd', 'crowd', 'wind', 'wind', 'wind', None],
  lines=[
   [dict(type='title', l1='WAS ROBIN HOOD REAL?', l2='OR A LEGEND?'), EM('uk', '#2f7a4a'), T('robin', [-1.5, 53], 1.6, face='smug')],
   [EM('eng', '#2f7a4a'), CI('Sherwood', dy=70), T('robin', 'Sherwood', 1.5, dy=280, at_word='outlaw', name='ROBIN HOOD'), IC('arrow', 'Sherwood', 1, dx=170, dy=150, at_word='archer'), ST('ROB THE RICH', 'robbing', 1250, color='#2f7a4a', size=90)],
   [T('robin', 'Sherwood', 2.0, dy=330, face='smug', prop='gold'), BU('YOUR GOLD LOOKS\nHEAVY. LET ME HELP.', 520, size=70)],
   [CI('Nottingham', dy=70), T('sheriff', 'Nottingham', 2.0, dy=330, face='angry', vib=True, name='SHERIFF'), BU('CATCH HIM!', 520, size=110)],
   [RB('~1377', color='#3a3a3a'), dict(type='card', title='A POEM COMPLAINS', icon='book', at_word='poem', upto='prayers', big='"RHYMES OF\nROBIN HOOD"', bigy=170, bcolor='#2f7a4a')],
   [RB('1200s', color='#7a2a1e'), dict(type='card', title='COURT RECORDS', icon='scroll', at_word='court', upto='criminals', big='"ROBEHOD"', bigy=170, bcolor='#7a2a1e'), ST('= OUTLAW NICKNAME', 'joke', 1250, color='#7a2a1e', size=76)],
   [T('robin', 'Sherwood', 1.6, dy=330, face='smug'), ST('YEOMAN', 'yeoman', 560, color='#2f7a4a', size=110), ST('NO MARIAN (YET)', 'marian', 1250, color='#7a3a9a', size=84)],
   [ST('DOZENS OF SUSPECTS', 'dozens', 560, color='#2a5aa0', size=80), ST('NONE PROVEN', 'proven', 1250, color='#7a2a1e', size=100)],
   [T('robin', 'Sherwood', 2.0, dy=330, face='smug', sparkle=True), BU("CAN'T CATCH WHAT\nYOU CAN'T FIND.", 520, size=74)],
   [VS('ROBIN HOOD?', dict(label='REAL', color='#2f7a4a', who='robin'), dict(label='LEGEND', color='#7a3a9a', who='sheriff'), 'real', 'legend')]]))

EPS['compass'] = dict(
 slug='who-invented-the-compass-china-or-europe', bpm=104,
 CAST={'nar': NAR, 'shen': ('am_echo', 1.06), 'sailor': ('bm_lewis', 1.06)},
 LINES=[
  ('nar', "Who invented the compass? China, or Europe?", 0, 1.02),
  ('nar', "Ancient China. People notice a strange rock, lodestone, that always turns to point the same way. At first they use it for fortune telling.", .3, 1.04),
  ('nar', "Song dynasty, 1088. A scholar named Shen Kuo writes about a magnetized needle that points south, and notices it doesn't point exactly at true north and south.", .3, 1.04),
  ('shen', "It's slightly off. Interesting.", .15, 1.05),
  ('nar', "By the early 1100s, Chinese sailors are using it to navigate in bad weather.", .25, 1.04),
  ('nar', "Europe's first clear mention comes around 1190, from an English monk, Alexander Neckam. Persian and Arab writers describe it in the 1200s too.", .3, 1.04),
  ('nar', "Nobody knows for sure if Europe learned it from China through traders, or figured it out separately. Historians still argue.", .25, 1.04),
  ('nar', "But Europe turned it into the tool that sailed ships around the whole world.", .25, 1.04),
  ('sailor', "Land, ho!", .15, 1.05),
  ('nar', "So who gets the compass? China, or Europe?", .3, 1.0)],
 scenes=dict(proj=[60, 35], bbox=[-15, 130, 10, 58],
  layers={'song': ['world_1100.geojson', ['Song Empire']], 'eng': ['world_1100.geojson', ['England']], 'china': ['world_2000.geojson', ['China']]},
  cities={'Kaifeng': [114.3, 34.8], 'Guangzhou': [113.26, 23.13], 'London': [-0.13, 51.51]},
  cast={'shen': dict(hat='scholar', robe='#c0302a', beard='#1a1a1a', pan=-.1), 'sailor': dict(hat='hat', robe='#2a5aa0', beard='#7a4a22', pan=.2), 'monk': dict(hat='hood', robe='#6a4a2a', pan=0)},
  cam=[[60, 35, 18], [110, 32, 50], [114.3, 34.8, 90], [114.3, 34.8, 110], [113.3, 23.1, 80], [-0.13, 51.5, 70], [60, 35, 18], [-20, 30, 14], [-20, 30, 30], [60, 35, 18]],
  amb=['wind', 'wind', 'crowd', 'crowd', 'shore', 'crowd', 'wind', 'shore', 'shore', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED THE COMPASS?', l2='CHINA OR EUROPE?'), EM('china', '#c0302a'), IC('lens', [60, 35], 1.6, screen=[540, 1000])],
   [RB('ANCIENT CHINA', color='#c0302a'), EM('china', '#c0302a'), ST('LODESTONE', 'lodestone', 560, color='#3a3a3a', size=110), ST('FORTUNE TELLING', 'fortune', 1250, color='#7a3a9a', size=84)],
   [RB('1088', color='#c0302a'), EM('song', '#c0302a'), CI('Kaifeng', dy=70), T('shen', 'Kaifeng', 1.5, dy=280, at_word='shen', name='SHEN KUO', prop='book'), ST('MAGNETIC NEEDLE', 'needle', 1250, color='#c0302a', size=84)],
   [T('shen', 'Kaifeng', 2.0, dy=330, face='wide', prop='lens'), BU("IT'S SLIGHTLY OFF.\nINTERESTING.", 520, size=76)],
   [RB('EARLY 1100s', color='#c0302a'), CI('Guangzhou', dy=70), IC('ship', 'Guangzhou', 1.2, dy=150, at_word='sailors'), ST('BAD WEATHER', 'weather', 1250, color='#2a5aa0', size=96)],
   [RB('~1190', color='#2a5aa0'), EM('eng', '#2a5aa0'), CI('London', dy=70), T('monk', 'London', 1.4, dy=280, at_word='alexander', name='ALEXANDER NECKAM', prop='book'), ST('+ PERSIAN & ARAB 1200s', 'persian', 1250, color='#2f7a4a', size=64)],
   [dict(type='route', **{'from': 'Guangzhou', 'to': 'London'}, dur=3, color='#a07a1a', at_word='traders'), ST('COPIED?', 'learned', 560, color='#a07a1a', size=100), ST('OR SEPARATE?', 'separately', 1250, color='#2a5aa0', size=100)],
   [IC('ship', [-20, 20], 1.2, screen=[540, 1000]), ST('AROUND THE WORLD', 'world', 560, color='#2a5aa0', size=90)],
   [T('sailor', [-20, 30], 2.0, screen=[540, 1180], face='wide', sparkle=True), BU('LAND, HO!', 520, size=110)],
   [VS('WHO GETS THE COMPASS?', dict(label='CHINA', color='#c0302a', who='shen'), dict(label='EUROPE', color='#2a5aa0', who='sailor'), 'china', 'europe')]]))

EPS['tooth'] = dict(
 slug='who-invented-the-toothbrush-miswak-or-china', bpm=106,
 CAST={'nar': NAR, 'bab': ('am_echo', 1.06), 'emp': ('am_onyx', .97), 'addis': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Who invented the toothbrush? The miswak, or China?", 0, 1.02),
  ('nar', "Thousands of years ago, people across the Middle East, Africa, and India chew on twigs to clean their teeth. The most famous one is the miswak, from the arak tree.", .3, 1.04),
  ('nar', "It's still used by millions of people today, especially in the Muslim world, where it's a well known Sunnah. And studies have found the arak twig has natural antibacterial properties.", .3, 1.04),
  ('bab', "Nature's toothbrush.", .15, 1.05),
  ('nar', "Now, the toothbrush with a handle and bristles. China, 1498. A brush with stiff hairs from a hog's neck, attached to a bamboo or bone handle.", .3, 1.04),
  ('emp', "Hog hair. Very fancy.", .15, .97),
  ('nar', "And the first mass produced toothbrush? England, 1780. A man named William Addis, bored in prison, drills holes in a bone and ties in bristles.", .3, 1.04),
  ('addis', "Got time on my hands.", .15, 1.06),
  ('nar', "So who invented the toothbrush? The miswak, or China?", .3, 1.0)],
 scenes=dict(proj=[45, 30], bbox=[-15, 125, 0, 58],
  layers={'ming': ['world_1500.geojson', ['Ming Chinese Empire']], 'eng': ['world_1500.geojson', ['England']], 'saudi': ['world_2000.geojson', ['Saudi Arabia']], 'yemen': ['world_2000.geojson', ['Yemen']]},
  cities={'Mecca': [39.83, 21.42], 'Beijing': [116.4, 39.9], 'London': [-0.13, 51.51]},
  cast={'bab': dict(hat='kufi', cap='#e8e8e8', robe='#e8d8a0', beard='#3a2414', skin='#a8724a', pan=-.2), 'emp': dict(hat='crown', robe='#d6a23a', pan=.2), 'addis': dict(hat='hat', robe='#3a3a3a', pan=.1)},
  cam=[[45, 30, 18], [42, 22, 40], [39.8, 21.4, 90], [39.8, 21.4, 110], [116.4, 39.9, 90], [116.4, 39.9, 110], [-0.13, 51.5, 90], [-0.13, 51.5, 110], [45, 30, 18]],
  amb=['wind', 'desert', 'crowd', 'crowd', 'crowd', 'crowd', 'night', 'night', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED THE TOOTHBRUSH?', l2='THE MISWAK OR CHINA?'), T('bab', [40, 22], 1.4, face='smug'), T('emp', [110, 35], 1.4, face='smug')],
   [dict(type='count', **{'from': 0, 'to': 1000}, suffix='s OF YEARS AGO', y=560, size=84, at_word='thousands', dur=1), EM('saudi', '#2f7a4a'), EM('yemen', '#2f7a4a'), ST('THE MISWAK', 'miswak', 1250, color='#2f7a4a', size=110)],
   [CI('Mecca', dy=70), ST('MILLIONS TODAY', 'millions', 560, color='#2f7a4a', size=96), ST('ANTIBACTERIAL', 'antibacterial', 1250, color='#2a5aa0', size=96)],
   [T('bab', 'Mecca', 2.0, dy=330, face='smug', sparkle=True), BU("NATURE'S\nTOOTHBRUSH.", 520, size=96)],
   [RB('CHINA · 1498', color='#c0302a'), EM('ming', '#c0302a'), CI('Beijing', dy=70), T('emp', 'Beijing', 1.4, dy=280, name='MING CHINA'), ST('HOG HAIR BRISTLES', 'hog', 1250, color='#c0302a', size=84)],
   [T('emp', 'Beijing', 2.0, dy=330, face='smug'), BU('HOG HAIR.\nVERY FANCY.', 520, size=96)],
   [RB('ENGLAND · 1780', color='#3a3a3a'), EM('eng', '#2a5aa0'), CI('London', dy=70), T('addis', 'London', 1.5, dy=280, at_word='addis', name='WILLIAM ADDIS'), ST('IN PRISON', 'prison', 1250, color='#7a2a1e', size=100)],
   [dict(type='night'), T('addis', 'London', 2.0, dy=330, face='smug'), BU('GOT TIME ON\nMY HANDS.', 520, size=96)],
   [VS('WHO INVENTED IT?', dict(label='THE MISWAK', color='#2f7a4a', who='bab', size=56), dict(label='CHINA', color='#c0302a', who='emp'), 'miswak', 'china')]]))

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
