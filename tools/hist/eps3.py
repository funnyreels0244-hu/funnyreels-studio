"""Week of Nov 30 — Day 2 episodes."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

# ---------------------------------------------------------------- Sphinx nose
EPS['sphinx'] = dict(
 slug='who-broke-the-sphinx-nose-napoleon', bpm=104,
 CAST={'nar': NAR, 'nap': ('bm_lewis', 1.08), 'sufi': ('am_echo', 1.05)},
 LINES=[
  ('nar', "Who broke the Sphinx's nose? Napoleon, or someone else?", 0, 1.02),
  ('nar', "The Great Sphinx of Giza. About four and a half thousand years old. And its nose is just gone.", .25, 1.04),
  ('nar', "The famous story: in 1798, Napoleon invades Egypt, and his soldiers use the Sphinx for target practice.", .3, 1.04),
  ('nap', "Fire!", .15, 1.0),
  ('nar', "One problem. A Danish artist named Frederic Norden drew the Sphinx in 1737. Already no nose. Napoleon wasn't even born yet.", .3, 1.04),
  ('nap', "So I'm innocent?", .15, 1.0),
  ('nar', "So who did it? A 15th century Egyptian historian, al-Maqrizi, wrote that in 1378, a Sufi preacher was furious that farmers were giving offerings to the Sphinx.", .3, 1.04),
  ('sufi', "Stop worshipping a rock!", .15, 1.0),
  ('nar', "And he damaged its face.", .2, 1.04),
  ('nar', "Archaeologists later found marks where rods were hammered in, and the nose was pried off on purpose. No cannonball needed.", .3, 1.04),
  ('nar', "So who gets the blame? Napoleon, or the preacher?", .3, 1.0)],
 scenes=dict(proj=[20, 38], bbox=[-10, 45, 20, 55],
  layers={'egypt': ['world_2000.geojson', ['Egypt']], 'france': ['world_1800.geojson', ['France']], 'mamluk': ['world_1400.geojson', ['Mamluke Sultanate']], 'denmark': ['world_2000.geojson', ['Denmark']]},
  cities={'Giza': [31.13, 29.98], 'Paris': [2.35, 48.86], 'Toulon': [5.93, 43.12], 'Copenhagen': [12.57, 55.68], 'Cairo': [31.24, 30.05]},
  cast={'nap': dict(hat='hat', robe='#2a3a6a', pan=.2), 'sufi': dict(hat='kufi', cap='#e8e8e8', robe='#6a5a3a', beard='#3a3a3a', skin='#a8724a', pan=-.2),
        'norden': dict(hat='hat', robe='#7a2a2a', pan=0)},
  cam=[[31.1, 30, 150], [31.1, 30, 170], [18, 38, 30], [31.1, 30, 160], [20, 43, 30], [31.1, 30, 170], [31.2, 30, 140], [31.2, 30, 170], [31.1, 30, 170], [31.1, 30, 160], [25, 38, 40]],
  amb=['desert', 'desert', 'shore', 'crowd', 'wind', 'desert', 'crowd', 'crowd', 'desert', 'desert', None],
  lines=[
   [dict(type='title', l1="WHO BROKE THE", l2="SPHINX'S NOSE?"), EM('egypt', '#d6a23a'), IC('temple', [31.1, 30], 1.6, dy=60), T('nap', [31.1, 30], 1.4, dx=-200, dy=330, face='smug')],
   [EM('egypt', '#d6a23a'), CI('Giza', dy=70), IC('temple', 'Giza', 1.8, dy=40), dict(type='count', **{'from': 0, 'to': 4500}, prefix='~', suffix=' YEARS OLD', y=560, size=90, at_word='half', dur=1.4),
    ST('NO NOSE', 'gone', 1250, color='#7a2a1e', size=110)],
   [RB('1798', color='#2a3a6a'), EM('france', '#4a6ac0'), CI('Toulon'), dict(type='route', **{'from': 'Toulon', 'to': 'Giza'}, dur=3, color='#2a3a6a', icon='ship', s=.7, at_word='invades'),
    T('nap', 'Giza', 1.4, dy=260, at_word='napoleon', name='NAPOLEON', face='smug'), LB('THE FAMOUS STORY', [10, 46], size=50)],
   [T('nap', 'Giza', 2.0, dy=330, face='angry', vib=True), BU('FIRE!', 520, size=130), dict(type='shake', at_word='fire'), IC('fire', 'Giza', 1, dx=160, dy=80)],
   [EM('denmark', '#c0302a'), CI('Copenhagen', dy=60), T('norden', 'Copenhagen', 1.3, dy=240, at_word='frederic', name='NORDEN', prop='scroll'),
    dict(type='card', title='DRAWN IN 1737', icon='scroll', at_word='drew', upto='nose', big='NO NOSE', bigy=170, bcolor='#7a2a1e'),
    dict(type='count', **{'from': 0, 'to': 32}, suffix=' YEARS BEFORE NAPOLEON WAS BORN', y=1250, size=50, at_word='born', dur=1)],
   [T('nap', 'Giza', 2.0, dy=330, face='wide', sparkle=True), BU("SO I'M\nINNOCENT?", 520, size=96)],
   [RB('1378', color='#2f7a4a'), EM('mamluk', '#2f7a4a'), CI('Cairo', dy=-60), dict(type='card', title='AL-MAQRIZI', icon='book', at_word='maqrizi', upto='sufi'),
    T('sufi', 'Giza', 1.5, dy=300, at_word='sufi', name='A SUFI PREACHER', face='angry')],
   [T('sufi', 'Giza', 2.0, dy=330, face='angry', vib=True), BU('STOP WORSHIPPING\nA ROCK!', 520, size=76)],
   [IC('temple', 'Giza', 1.6, dy=40), dict(type='flash', at_word='damaged'), ST('DAMAGED', 'damaged', 600, color='#7a2a1e', size=110), dict(type='shake', at_word='face')],
   [IC('lens', 'Giza', 1.3, dy=100, at_word='archaeologists'), ST('ROD MARKS', 'rods', 560, color='#2a5aa0', size=100), ST('NO CANNONBALL', 'cannonball', 1250, color='#7a2a1e', size=84, rot=.05)],
   [VS('WHO GETS THE BLAME?', dict(label='NAPOLEON', color='#2a3a6a', who='nap'), dict(label='THE PREACHER', color='#2f7a4a', who='sufi', size=56), 'napoleon', 'preacher')]]))

# ---------------------------------------------------------------- Al-Idrisi map
EPS['idrisi'] = dict(
 slug='best-map-of-the-middle-ages-al-idrisi', bpm=100,
 CAST={'nar': NAR, 'idrisi': ('am_echo', 1.08), 'roger': ('bm_george', 1.0)},
 LINES=[
  ('nar', "The best world map of the Middle Ages. Whose was it?", 0, 1.02),
  ('nar', "Europe, around 1300. A famous world map puts Jerusalem in the middle, and fills the edges with monsters. People with one giant foot. Dog-headed men.", .3, 1.04),
  ('nar', "Meanwhile, about 150 years earlier, in Sicily, a Christian king hires a Muslim scholar from North Africa.", .3, 1.04),
  ('roger', "Map me the whole world.", .15, 1.0),
  ('idrisi', "Give me fifteen years.", .15, 1.05),
  ('nar', "His name was Muhammad al-Idrisi. He interviewed sailors, merchants, and travelers, and checked every story against the others.", .3, 1.04),
  ('nar', "In 1154 he finished it. Seventy detailed maps. Rivers, cities, mountains, and no monsters. And a giant world map, carved in silver.", .3, 1.04),
  ('nar', "One weird thing. South is at the top. Africa is up, Europe is down.", .25, 1.04),
  ('idrisi', "That's how we drew it.", .15, 1.05),
  ('nar', "But the map is named after the king. The Tabula Rogeriana. Roger's map.", .25, 1.04),
  ('roger', "My idea, technically.", .15, 1.0),
  ('nar', "So whose map is it? The scholar, or the king?", .3, 1.0)],
 scenes=dict(proj=[15, 38], bbox=[-20, 60, 10, 58],
  layers={'sicily': ['world_1300.geojson', ['Sicily']], 'almo': ['world_1100.geojson', ['Almoravid dynasty']], 'france': ['world_1300.geojson', ['France']]},
  cities={'Palermo': [13.36, 38.12], 'Ceuta': [-5.32, 35.89], 'Hereford': [-2.72, 52.06], 'Jerusalem': [35.2, 31.8]},
  cast={'idrisi': dict(hat='scholar', robe='#2f7a4a', beard='#3a2414', skin='#c89a6a', pan=-.2), 'roger': dict(hat='crown', robe='#2a5aa0', beard='#c08a3a', pan=.2)},
  cam=[[15, 40, 30], [0, 50, 60], [13.4, 38.1, 120], [13.4, 38.1, 160], [13.4, 38.1, 160], [5, 37, 50], [13.4, 38.1, 140], [15, 30, 26], [13.4, 38.1, 160], [13.4, 38.1, 140], [13.4, 38.1, 160], [15, 38, 40]],
  amb=['shore', 'night', 'shore', 'crowd', 'crowd', 'shore', 'crowd', 'wind', 'crowd', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='BEST WORLD MAP OF THE', l2='MIDDLE AGES. WHOSE?'), T('idrisi', [10, 37], 1.4, face='smug'), T('roger', [22, 37], 1.4, face='smug')],
   [RB('EUROPE · ~1300', color='#7a2a1e'), CI('Hereford', dy=60), dict(type='card', title='A FAMOUS EUROPEAN MAP', icon='scroll', items=[['JERUSALEM IN THE MIDDLE', 'jerusalem'], ['MONSTERS', 'monsters'], ['ONE GIANT FOOT', 'foot'], ['DOG-HEADED MEN', 'dog']])],
   [RB('SICILY · 1150s', color='#2a5aa0'), EM('sicily', '#2a5aa0'), CI('Palermo', dy=70), T('roger', 'Palermo', 1.4, dx=160, dy=280, at_word='king', name='ROGER II'),
    EM('almo', '#2f7a4a', at_word='africa'), CI('Ceuta', dy=60), dict(type='route', **{'from': 'Ceuta', 'to': 'Palermo'}, dur=2, color='#2f7a4a', icon='person', who='idrisi', s=.7, at_word='scholar')],
   [T('roger', 'Palermo', 2.0, dy=330, face='smug'), BU('MAP ME THE\nWHOLE WORLD.', 520, size=80)],
   [T('idrisi', 'Palermo', 2.0, dy=330, face='smug', prop='scroll'), BU('GIVE ME\n15 YEARS.', 520, size=92)],
   [T('idrisi', [5, 37], 1.6, dy=330, name='AL-IDRISI', face='smug', prop='book'), IC('ship', [0, 36], 1, dx=-180, dy=-60, at_word='sailors'), IC('gold', [10, 36], .9, dx=180, dy=-60, at_word='merchants'), ST('FACT-CHECKED', 'checked', 600, color='#2f7a4a', size=90)],
   [RB('1154', color='#2f7a4a'), dict(type='count', **{'from': 0, 'to': 70}, suffix=' MAPS', y=560, size=120, at_word='seventy', dur=1.0), ST('NO MONSTERS', 'monsters', 1250, color='#2f7a4a', size=96), IC('gold', 'Palermo', 1.3, dy=120, at_word='silver', sfx='sparkle')],
   [dict(type='flash', at_word='south'), ST('SOUTH ON TOP', 'south', 560, size=100, color='#7a2a1e', rot=3.14), LB('AFRICA ↑', [15, 20], size=70, at_word='africa'), LB('EUROPE ↓', [15, 50], size=70, at_word='europe')],
   [T('idrisi', 'Palermo', 2.0, dy=330, face='smug'), BU("THAT'S HOW\nWE DREW IT.", 520, size=88)],
   [dict(type='card', title='THE MAP IS CALLED', icon='scroll', big='TABULA ROGERIANA', bigy=170, bcolor='#2a5aa0'), ST("ROGER'S MAP", 'roger', 1250, color='#2a5aa0', size=96)],
   [T('roger', 'Palermo', 2.0, dy=330, face='smug', sparkle=True), BU('MY IDEA,\nTECHNICALLY.', 520, size=86)],
   [VS('WHOSE MAP IS IT?', dict(label='AL-IDRISI', color='#2f7a4a', who='idrisi'), dict(label='KING ROGER', color='#2a5aa0', who='roger'), 'scholar', 'king')]]))

# ---------------------------------------------------------------- Ibn Battuta vs Marco Polo
EPS['battuta'] = dict(
 slug='greatest-traveler-ibn-battuta-or-marco-polo', bpm=108,
 CAST={'nar': NAR, 'polo': ('bm_lewis', 1.08), 'ib': ('am_echo', 1.06)},
 LINES=[
  ('nar', "Greatest traveler of the Middle Ages. Marco Polo, or Ibn Battuta?", 0, 1.02),
  ('nar', "Everyone knows Marco Polo. 1271, he leaves Venice with his father and uncle, heads to China, and comes back twenty four years later.", .3, 1.04),
  ('polo', "You won't believe what I saw.", .15, 1.0),
  ('nar', "He told his stories to a writer while sitting in prison in Genoa. And some historians aren't sure he ever reached China. He never mentions tea, or chopsticks.", .3, 1.04),
  ('polo', "I was busy, okay?", .15, 1.0),
  ('nar', "Now meet Ibn Battuta. 1325, he leaves Tangier, Morocco, at twenty one, just to do the Hajj. He doesn't come home for twenty four years.", .3, 1.04),
  ('ib', "One more trip.", .15, 1.0),
  ('nar', "He crossed Arabia, Persia, and Central Asia, worked as a judge in India for years, sailed to China, and later crossed the Sahara to the Mali Empire.", .3, 1.04),
  ('nar', "Altogether, about 117,000 kilometers. Roughly three times more than Marco Polo.", .25, 1.04),
  ('ib', "Hold my camel.", .15, 1.0),
  ('nar', "So who's the greatest traveler? Marco Polo, or Ibn Battuta?", .3, 1.0)],
 scenes=dict(proj=[50, 28], bbox=[-20, 125, -5, 55],
  layers={'venice': ['world_1300.geojson', ['Venice']], 'mor': ['world_1300.geojson', ['Morocco']], 'mali': ['world_1300.geojson', ['Mali']], 'delhi': ['world_1300.geojson', ['Sultanate of Delhi']],
          'china': ['world_2000.geojson', ['China']]},
  cities={'Venice': [12.33, 45.44], 'Genoa': [8.93, 44.41], 'Tangier': [-5.8, 35.76], 'Mecca': [39.83, 21.42], 'Delhi': [77.2, 28.6], 'Beijing': [116.4, 39.9], 'Quanzhou': [118.6, 24.9], 'Timbuktu': [-3.0, 16.77]},
  cast={'polo': dict(hat='hat', robe='#7a2a2a', pan=.2), 'ib': dict(hat='kufi', cap='#e8e8e8', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a', pan=-.2)},
  cam=[[50, 30, 18], [60, 38, 22], [116, 40, 90], [8.9, 44.4, 150], [8.9, 44.4, 160], [-5.8, 35.8, 130], [-5.8, 35.8, 160], [50, 25, 18], [55, 28, 18], [-3, 16.8, 120], [50, 30, 20]],
  amb=['wind', 'shore', 'crowd', 'night', 'night', 'shore', 'crowd', 'desert', 'wind', 'desert', None],
  lines=[
   [dict(type='title', l1='GREATEST TRAVELER EVER?', l2='MARCO POLO OR IBN BATTUTA?'), T('polo', [40, 40], 1.4, face='smug'), T('ib', [60, 40], 1.4, face='smug')],
   [RB('1271', color='#7a2a2a'), EM('venice', '#c0302a'), CI('Venice'), T('polo', 'Venice', 1.3, screen=[300, 1050], face='smug', name='MARCO POLO'), dict(type='route', **{'from': 'Venice', 'to': 'Beijing'}, dur=3.5, color='#c0302a', icon='person', who='polo', s=.7, at_word='heads'),
    EM('china', '#c0302a', at_word='china'), dict(type='count', **{'from': 0, 'to': 24}, suffix=' YEARS', y=1250, size=96, at_word='twenty', dur=1)],
   [T('polo', 'Beijing', 2.0, dy=330, face='wide', sparkle=True), BU("YOU WON'T BELIEVE\nWHAT I SAW.", 520, size=70)],
   [CI('Genoa', dy=70), dict(type='night'), T('polo', 'Genoa', 1.6, dy=330, face='sad', prop='book'), ST('IN PRISON', 'prison', 560, size=96, color='#7a2a1e'),
    dict(type='card', title='NEVER MENTIONS', at_word='never', upto='never', items=[['TEA', 'tea'], ['CHOPSTICKS', 'chopsticks']], iy=1150)],
   [T('polo', 'Genoa', 2.0, dy=330, face='angry', sweat=True), BU('I WAS BUSY,\nOKAY?', 520, size=86)],
   [RB('1325', color='#2f7a4a'), EM('mor', '#2f7a4a'), CI('Tangier', dy=70), T('ib', 'Tangier', 1.5, dy=280, at_word='battuta', name='IBN BATTUTA', face='smug'), ST('AGE 21', 'twenty', 560, size=96),
    dict(type='count', **{'from': 0, 'to': 24}, suffix=' YEARS', y=1250, size=96, at_word='home', dur=1)],
   [T('ib', 'Tangier', 2.0, dy=330, face='smug', sparkle=True), BU('ONE MORE\nTRIP.', 520, size=100)],
   [T('ib', 'Tangier', 1.3, screen=[540, 1120], face='smug', name='IBN BATTUTA'), CI('Tangier'), CI('Mecca', at_word='arabia'), CI('Delhi', at_word='india'), CI('Quanzhou', at_word='china'), CI('Timbuktu', dy=60, at_word='sahara'),
    dict(type='route', **{'from': 'Tangier', 'to': 'Mecca'}, dur=1.5, color='#2f7a4a', at_word='crossed'), dict(type='route', **{'from': 'Mecca', 'to': 'Delhi'}, dur=1.5, color='#2f7a4a', at_word='persia'),
    EM('delhi', '#2f7a4a', at_word='india'), dict(type='route', **{'from': 'Delhi', 'to': 'Quanzhou'}, dur=1.5, color='#2f7a4a', icon='ship', s=.6, at_word='sailed'),
    EM('mali', '#d6a23a', at_word='mali'), dict(type='route', **{'from': 'Tangier', 'to': 'Timbuktu'}, dur=1.5, color='#d6a23a', at_word='sahara')],
   [T('ib', 'Mecca', 1.6, screen=[540, 980], face='wide', sparkle=True), dict(type='count', **{'from': 0, 'to': 117000}, prefix='~', suffix=' KM', y=560, size=100, at_word='altogether', dur=1.8), ST('~3X MARCO POLO', 'three', 1250, color='#2f7a4a', size=90)],
   [T('ib', 'Timbuktu', 2.0, dy=330, face='smug', vib=True), BU('HOLD MY\nCAMEL.', 520, size=100)],
   [VS('GREATEST TRAVELER?', dict(label='MARCO POLO', color='#c0302a', who='polo', size=56), dict(label='IBN BATTUTA', color='#2f7a4a', who='ib', size=56), 'polo', 'battuta')]]))

# ---------------------------------------------------------------- Mansa Musa
EPS['mansa'] = dict(
 slug='richest-person-ever-mansa-musa', bpm=106,
 CAST={'nar': NAR, 'musa': ('am_onyx', .97), 'cairo': ('am_puck', 1.22)},
 LINES=[
  ('nar', "Richest person in history. Mansa Musa, or today's billionaires?", 0, 1.02),
  ('nar', "West Africa, 1312. Mansa Musa becomes king of the Mali Empire, which had some of the biggest gold mines on Earth.", .3, 1.04),
  ('musa', "I have a little gold.", .15, .97),
  ('nar', "In 1324 he goes on Hajj to Mecca. Writers at the time say he brought a caravan of thousands of people, and camels loaded with gold.", .3, 1.04),
  ('nar', "He stops in Cairo and hands out so much gold, the price of gold there crashes. A historian said it still hadn't recovered twelve years later.", .3, 1.04),
  ('cairo', "Why is gold so cheap?", .15, 1.0),
  ('musa', "My bad.", .15, .97),
  ('nar', "He put Mali on the map. Literally. A Spanish map from 1375 shows him on a throne, holding a gold nugget.", .3, 1.04),
  ('nar', "So how rich was he? Honestly, nobody can calculate it. There's no number. Just stories of more gold than anyone had seen.", .3, 1.04),
  ('nar', "Today's richest people are worth hundreds of billions, and we can count every dollar.", .25, 1.04),
  ('nar', "So who was richer? Mansa Musa, or today's billionaires?", .3, 1.0)],
 scenes=dict(proj=[10, 22], bbox=[-25, 50, 0, 45],
  layers={'mali': ['world_1300.geojson', ['Mali']], 'mamluk': ['world_1300.geojson', ['Mamluke Sultanate']]},
  cities={'Niani': [-8.38, 11.38], 'Timbuktu': [-3.0, 16.77], 'Cairo': [31.24, 30.05], 'Mecca': [39.83, 21.42], 'Majorca': [2.65, 39.57]},
  cast={'musa': dict(hat='crown', robe='#d6a23a', skin='#5a3a22', beard='#1a0c06', pan=0), 'cairo': dict(hat='kufi', cap='#c0302a', robe='#6a5a3a', skin='#a8724a', pan=.2)},
  cam=[[10, 22, 30], [-6, 13, 90], [-6, 13, 160], [10, 22, 30], [31.2, 30, 140], [31.2, 30, 160], [31.2, 30, 160], [2.6, 39.6, 120], [-6, 13, 90], [10, 25, 30], [10, 22, 34]],
  amb=['desert', 'desert', 'crowd', 'desert', 'crowd', 'crowd', 'crowd', 'shore', 'desert', 'wind', None],
  lines=[
   [dict(type='title', l1='RICHEST PERSON IN HISTORY?', l2='MANSA MUSA OR TODAY?'), EM('mali', '#d6a23a'), T('musa', [-6, 14], 1.6, screen=[380, 1050], face='smug', sparkle=True), IC('gold', [5, 20], 1.4, screen=[720, 1080])],
   [RB('1312', color='#a07a1a'), EM('mali', '#d6a23a'), CI('Niani', dy=70), CI('Timbuktu', dy=60), T('musa', 'Niani', 1.5, dy=280, at_word='mansa', name='MANSA MUSA'), IC('gold', 'Niani', 1.2, dx=170, dy=120, at_word='gold', sfx='sparkle')],
   [T('musa', 'Niani', 2.0, dy=330, face='smug', sparkle=True), BU('I HAVE A\nLITTLE GOLD.', 520, size=90), IC('gold', 'Niani', 1.4, dx=-200, dy=200)],
   [RB('1324 · HAJJ', color='#2f7a4a'), T('musa', 'Niani', 1.4, screen=[540, 1080], face='smug', name='MANSA MUSA'), CI('Mecca', dy=60), CI('Cairo', dy=-60), dict(type='route', **{'from': 'Niani', 'to': 'Cairo'}, dur=3, color='#d6a23a', icon='horse', s=.7, at_word='caravan'),
    dict(type='route', **{'from': 'Cairo', 'to': 'Mecca'}, dur=1.5, color='#d6a23a', at_word='camels'), ST('THOUSANDS OF PEOPLE', 'thousands', 1250, color='#a07a1a', size=72)],
   [EM('mamluk', '#2f7a4a'), CI('Cairo', dy=70), IC('gold', 'Cairo', 1.3, dy=120, at_word='gold', sfx='sparkle'), ST('PRICE CRASHES', 'crashes', 560, color='#c0302a', size=96),
    dict(type='count', **{'from': 0, 'to': 12}, suffix=' YEARS LATER', y=1250, size=90, at_word='twelve', dur=1)],
   [T('cairo', 'Cairo', 2.0, dy=330, face='wide', sweat=True), BU('WHY IS GOLD\nSO CHEAP?', 520, size=84)],
   [T('musa', 'Cairo', 2.0, dy=330, face='smug'), BU('MY BAD.', 520, size=120)],
   [RB('1375', color='#2a5aa0'), CI('Majorca', dy=60), dict(type='card', title='CATALAN ATLAS', icon='scroll', at_word='map', upto='nugget', big='MANSA MUSA', bigy=170, bcolor='#a07a1a'),
    T('musa', 'Majorca', 1.5, dy=380, face='smug', at_word='throne', sparkle=True)],
   [dict(type='dim', a=.3), T('musa', 'Niani', 1.6, screen=[540, 1000], face='wide', sweat=True), ST('NO NUMBER', 'number', 560, size=110, color='#7a2a1e'), IC('gold', 'Niani', 1.6, dy=120, at_word='gold')],
   [ST('HUNDREDS OF\nBILLIONS', 'hundreds', 560, color='#2a5aa0', size=90), ST('COUNTED', 'count', 1250, color='#2a5aa0', size=96, rot=.05)],
   [VS('WHO WAS RICHER?', dict(label='MANSA MUSA', color='#d6a23a', who='musa', size=56), dict(label='BILLIONAIRES', color='#2a5aa0', who='x', size=52), 'musa', 'billionaires')]]))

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
