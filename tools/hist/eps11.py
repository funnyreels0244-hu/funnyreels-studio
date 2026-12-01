"""Week of Dec 7: Wed Dec 9 batch."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

EPS['soap'] = dict(
 slug='who-invented-soap-babylon-or-arabs', bpm=106,
 CAST={'nar': NAR, 'roman': ('bm_lewis', 1.06), 'aleppo': ('am_echo', 1.04)},
 LINES=[
  ('nar', "Who invented soap? Ancient Babylon, or the Arabs?", 0, 1.02),
  ('nar', "Around 2800 BC, in Mesopotamia, people mix oil and wood ash. It's rough stuff, mostly for washing wool, not people.", .25, 1.04),
  ('nar', "The Egyptians mix oils with salts. And the Romans? They rub oil on their skin and scrape it off with a metal stick.", .25, 1.04),
  ('roman', "Very clean. Trust me.", .15, 1.06),
  ('nar', "Then in the Islamic Golden Age, soap becomes a real industry. Hard bars, nice smells, recipes written down by scientists like al-Razi.", .3, 1.04),
  ('nar', "And Aleppo, in Syria, makes a famous green bar, from olive oil and laurel oil.", .25, 1.04),
  ('aleppo', "Smell that. That's laurel.", .15, 1.04),
  ('nar', "Traders and Crusaders bring bars like this back to Europe, and Europe copies them. Spain's version becomes Castile soap.", .3, 1.04),
  ('nar', "So Babylon made the first soap-like stuff. But the hard, nice-smelling bar? That took off in the Arab world.", .25, 1.04),
  ('roman', "Fine. I'll stop scraping.", .15, 1.06),
  ('nar', "So who invented soap? Babylon, or the Arabs?", .3, 1.0)],
 scenes=dict(proj=[25, 35], bbox=[-10, 50, 25, 48],
  layers={'iraq': ['world_2000.geojson', ['Iraq']], 'egypt': ['world_2000.geojson', ['Egypt']], 'italy': ['world_2000.geojson', ['Italy']], 'syria': ['world_2000.geojson', ['Syria']], 'spain': ['world_2000.geojson', ['Spain']]},
  cities={'Babylon': [44.42, 32.54], 'Aleppo': [37.16, 36.2], 'Rome': [12.5, 41.9], 'Castile': [-4.0, 41.0]},
  cast={'roman': dict(hat='helmet', robe='#c0302a', pan=-.1), 'aleppo': dict(hat='turban', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a', pan=.1),
        'bab': dict(hat='crown', robe='#2a5aa0', beard='#2a1a0a', skin='#b07a50')},
  cam=[[25, 35, 26], [44.4, 32.5, 90], [20, 36, 40], [12.5, 41.9, 110], [40, 33, 50], [37.2, 36.2, 100], [37.2, 36.2, 110], [15, 40, 30], [25, 35, 28], [12.5, 41.9, 110], [25, 35, 26]],
  amb=['crowd', 'wind', 'shore', 'crowd', 'crowd', 'crowd', 'crowd', 'shore', 'wind', 'crowd', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED SOAP?', l2='BABYLON OR THE ARABS?'), T('bab', [44, 32], 1.4, screen=[330, 1050], face='smug'), T('aleppo', [37, 36], 1.4, screen=[750, 1050], face='smug')],
   [RB('~2800 BC', color='#2a5aa0'), EM('iraq', '#2a5aa0'), CI('Babylon', dy=70), T('bab', 'Babylon', 1.5, screen=[540, 1080], at_word='mesopotamia'), ST('OIL + ASH', 'ash', 560, color='#a07a1a', size=100),
    ST('FOR WOOL', 'wool', 1300, color='#2a5aa0', size=100)],
   [EM('egypt', '#a07a1a', at_word='egyptians'), EM('italy', '#c0302a', at_word='romans'), ST('OIL + SALTS', 'salts', 560, color='#a07a1a', size=90), ST('SCRAPE IT OFF', 'scrape', 1300, color='#c0302a', size=90)],
   [T('roman', 'Rome', 2.0, screen=[540, 1080], face='smug'), BU('VERY CLEAN.\nTRUST ME.', 520, size=100)],
   [RB('ISLAMIC GOLDEN AGE', color='#2f7a4a'), ST('HARD BARS', 'hard', 560, color='#2f7a4a', size=100), ST('NICE SMELLS', 'smells', 760, color='#a07a1a', size=90),
    dict(type='card', title='RECIPES', icon='book', at_word='recipes', upto='razi', big='AL-RAZI', bigy=170, bcolor='#2f7a4a')],
   [RB('ALEPPO', color='#2f7a4a'), EM('syria', '#2f7a4a'), CI('Aleppo', dy=70), T('aleppo', 'Aleppo', 1.5, screen=[540, 1080], at_word='aleppo'), ST('OLIVE + LAUREL', 'laurel', 1300, color='#2f7a4a', size=100)],
   [T('aleppo', 'Aleppo', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU("SMELL THAT.\nTHAT'S LAUREL.", 520, size=90)],
   [dict(type='route', **{'from': 'Aleppo', 'to': 'Castile'}, dur=2.5, color='#2f7a4a', icon='ship', s=.6, at_word='bring'), EM('spain', '#c0302a', at_word='spain'), CI('Castile', dy=70, at_word='castile'),
    ST('CASTILE SOAP', 'castile', 1300, color='#c0302a', size=100)],
   [ST('BABYLON: FIRST SOAP-LIKE STUFF', 'first', 560, color='#2a5aa0', size=60), ST('ARABS: THE REAL BAR', 'bar', 1300, color='#2f7a4a', size=80)],
   [T('roman', 'Rome', 2.0, screen=[540, 1080], face='sad', sweat=True), BU("FINE. I'LL STOP\nSCRAPING.", 520, size=86)],
   [VS('WHO INVENTED SOAP?', dict(label='BABYLON', color='#2a5aa0', who='bab'), dict(label='ARABS', color='#2f7a4a', who='aleppo'), 'babylon', 'arabs')]]))

EPS['icecream'] = dict(
 slug='who-invented-ice-cream-persia-or-italy', bpm=110,
 CAST={'nar': NAR, 'persian': ('am_echo', 1.04), 'polo': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Who invented ice cream? Persia, or Italy?", 0, 1.02),
  ('nar', "Around 400 BC, Persians drink sharbat. Fruit syrup cooled with snow. That's where the words sherbet and sorbet come from.", .25, 1.04),
  ('nar', "And they store ice through the desert summer in giant domed ice houses called yakhchals.", .25, 1.04),
  ('persian', "Ice. In the desert. In July.", .15, 1.04),
  ('nar', "Later comes faloodeh. Frozen noodles in rose water and syrup. Still sold in Iran today.", .25, 1.04),
  ('nar', "The famous story: Marco Polo brings ice cream from China to Italy. Food historians call that a myth.", .25, 1.04),
  ('polo', "Okay, I didn't bring everything.", .15, 1.08),
  ('nar', "What is real: in the 1500s, Italians figure out that ice plus salt freezes things faster. Now they can make ices on purpose.", .3, 1.04),
  ('nar', "By the late 1600s, Naples has recipes for frozen milk sorbets. That's basically ice cream. Then gelato takes over Europe.", .3, 1.04),
  ('nar', "So Persia had frozen desserts first. Italy made the creamy kind famous.", .25, 1.04),
  ('nar', "So who invented ice cream? Persia, or Italy?", .3, 1.0)],
 scenes=dict(proj=[30, 38], bbox=[0, 65, 25, 50],
  layers={'iran': ['world_2000.geojson', ['Iran']], 'italy': ['world_2000.geojson', ['Italy']]},
  cities={'Persepolis': [52.89, 29.93], 'Yazd': [54.37, 31.9], 'Naples': [14.27, 40.85], 'Venice': [12.33, 45.44]},
  cast={'persian': dict(hat='turban', robe='#2a5aa0', beard='#2a1a0a', skin='#c89a6a', pan=-.1), 'polo': dict(hat='hat', robe='#7a2a2a', pan=.1),
        'chef': dict(hat='scholar', robe='#e8e8e8')},
  cam=[[30, 38, 26], [52.9, 29.9, 80], [54.4, 31.9, 100], [54.4, 31.9, 110], [53, 31, 80], [12.3, 45.4, 90], [12.3, 45.4, 110], [14, 42, 70], [14.3, 40.85, 100], [30, 38, 28], [30, 38, 26]],
  amb=['crowd', 'desert', 'desert', 'desert', 'crowd', 'shore', 'shore', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED ICE CREAM?', l2='PERSIA OR ITALY?'), T('persian', [52, 30], 1.4, screen=[330, 1050], face='smug', prop='cup'), T('chef', [14, 41], 1.4, screen=[750, 1050], face='smug')],
   [RB('PERSIA · ~400 BC', color='#2a5aa0'), EM('iran', '#2a5aa0'), CI('Persepolis', dy=70), IC('cup', 'Persepolis', 1.3, dy=140, at_word='sharbat'),
    dict(type='card', title='SHARBAT →', icon='cup', items=[['SHERBET', 'sherbet'], ['SORBET', 'sorbet']], iy=1100)],
   [CI('Yazd', dy=70), IC('dome', 'Yazd', 1.5, dy=150, at_word='domed'), ST('YAKHCHAL', 'yakhchals', 1300, color='#2a5aa0', size=110)],
   [T('persian', 'Yazd', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('ICE. IN THE DESERT.\nIN JULY.', 520, size=80)],
   [ST('FALOODEH', 'faloodeh', 560, color='#c0302a', size=110), ST('STILL SOLD TODAY', 'still', 1300, color='#2a5aa0', size=90), T('persian', 'Yazd', 1.5, screen=[540, 1080], face='wide', prop='cup')],
   [LB('THE STORY GOES', 'Venice', dy=-200, size=50), EM('italy', '#2f7a4a'), CI('Venice', dy=70), T('polo', 'Venice', 1.5, screen=[540, 1080], at_word='polo', name='MARCO POLO'), ST('MYTH', 'myth', 1300, color='#7a2a1e', size=120)],
   [T('polo', 'Venice', 2.0, screen=[540, 1080], face='sad', sweat=True), BU("OKAY, I DIDN'T\nBRING EVERYTHING.", 520, size=80)],
   [RB('ITALY · 1500s', color='#2f7a4a'), EM('italy', '#2f7a4a'), ST('ICE + SALT', 'salt', 560, color='#2a5aa0', size=110), ST('FREEZES FASTER', 'faster', 1300, color='#2f7a4a', size=90)],
   [RB('NAPLES · 1690s', color='#2f7a4a'), CI('Naples', dy=70), T('chef', 'Naples', 1.5, screen=[540, 1080], face='smug', at_word='naples'), ST('MILK SORBETS', 'milk', 560, color='#a07a1a', size=100),
    ST('GELATO', 'gelato', 1300, color='#2f7a4a', size=120)],
   [ST('PERSIA: FIRST FROZEN DESSERTS', 'first', 560, color='#2a5aa0', size=60), ST('ITALY: MADE IT CREAMY', 'creamy', 1300, color='#2f7a4a', size=80)],
   [VS('WHO INVENTED ICE CREAM?', dict(label='PERSIA', color='#2a5aa0', who='persian'), dict(label='ITALY', color='#2f7a4a', who='chef'), 'persia', 'italy')]]))

EPS['gunpowder'] = dict(
 slug='who-invented-gunpowder-china-or-europe', bpm=112,
 CAST={'nar': NAR, 'monk': ('am_puck', 1.12), 'bacon': ('bm_lewis', 1.06)},
 LINES=[
  ('nar', "Who invented gunpowder? China, or Europe?", 0, 1.02),
  ('nar', "China, the 800s. Taoist alchemists are trying to cook up a potion to live forever.", .25, 1.04),
  ('nar', "They mix saltpeter, sulfur, and charcoal. Instead of living forever, things catch fire. Fast.", .25, 1.04),
  ('monk', "That is the opposite of living forever.", .15, 1.1),
  ('nar', "One old text even warns alchemists that this mix can burn your house down. They call it huo yao. Fire medicine.", .3, 1.04),
  ('nar', "1044. A Chinese military manual writes down the first known gunpowder formula. Fire arrows. Bombs. Later, the first guns.", .3, 1.04),
  ('nar', "Then gunpowder travels west, along trade routes and probably with the Mongols.", .25, 1.04),
  ('nar', "1267. In England, Roger Bacon writes about it. Europe's first written mention. About two hundred years after China's formula.", .3, 1.04),
  ('bacon', "I'll take the credit, thanks.", .15, 1.06),
  ('nar', "Europe built the biggest cannons later. But the powder itself? Chinese alchemists found it first.", .25, 1.04),
  ('nar', "So who invented gunpowder? China, or Europe?", .3, 1.0)],
 scenes=dict(proj=[60, 40], bbox=[-10, 125, 20, 58],
  layers={'china': ['world_2000.geojson', ['China']], 'uk': ['world_2000.geojson', ['United Kingdom']], 'mongol': ['world_1300.geojson', ['Mongol Empire']]},
  cities={"Chang'an": [108.94, 34.34], 'Kaifeng': [114.3, 34.8], 'Oxford': [-1.26, 51.75]},
  cast={'monk': dict(hat='scholar', robe='#a07a1a', pan=-.1), 'bacon': dict(hat='hood', robe='#7a4a22', pan=.1)},
  cam=[[60, 40, 18], [109, 34.3, 80], [109, 34.3, 100], [109, 34.3, 110], [109, 34.3, 90], [114.3, 34.8, 90], [60, 42, 20], [-1.3, 51.7, 100], [-1.3, 51.7, 110], [60, 40, 20], [60, 40, 18]],
  amb=['crowd', 'night', 'night', 'night', 'night', 'crowd', 'wind', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED GUNPOWDER?', l2='CHINA OR EUROPE?'), T('monk', [109, 34], 1.4, screen=[330, 1050], face='smug'), T('bacon', [-1, 51], 1.4, screen=[750, 1050], face='smug')],
   [RB('CHINA · 800s', color='#c0302a'), EM('china', '#c0302a'), CI("Chang'an", dy=70), T('monk', "Chang'an", 1.5, screen=[540, 1080], at_word='alchemists', name='TAOIST ALCHEMIST'),
    ST('LIVE FOREVER?', 'forever', 560, color='#a07a1a', size=100)],
   [dict(type='card', title='THE MIX', icon='box', items=[['SALTPETER', 'saltpeter'], ['SULFUR', 'sulfur'], ['CHARCOAL', 'charcoal']], iy=1050), dict(type='flash', at_word='fire'), dict(type='shake', at_word='fast')],
   [T('monk', "Chang'an", 2.0, screen=[540, 1080], face='wide', sweat=True), BU('THAT IS THE OPPOSITE\nOF LIVING FOREVER.', 520, size=74)],
   [ST('WARNING', 'warns', 560, color='#7a2a1e', size=110), ST('HUO YAO = FIRE MEDICINE', 'medicine', 1300, color='#c0302a', size=70), IC('fire', "Chang'an", 1.3, dy=150, at_word='burn')],
   [RB('1044', color='#c0302a'), CI('Kaifeng', dy=70), dict(type='card', title='FIRST KNOWN FORMULA', icon='book', items=[['FIRE ARROWS', 'arrows'], ['BOMBS', 'bombs'], ['LATER: GUNS', 'guns']], iy=1080)],
   [EM('mongol', '#a07a1a', at_word='mongols'), dict(type='route', **{'from': 'Kaifeng', 'to': 'Oxford'}, dur=3, color='#a07a1a', at_word='travels'), ST('WEST', 'west', 1300, color='#a07a1a', size=110)],
   [RB('1267', color='#2a5aa0'), EM('uk', '#2a5aa0'), CI('Oxford', dy=70), T('bacon', 'Oxford', 1.5, screen=[540, 1080], at_word='bacon', name='ROGER BACON'), ST('~200 YEARS LATER', 'hundred', 1300, color='#7a2a1e', size=90)],
   [T('bacon', 'Oxford', 2.0, screen=[540, 1080], face='smug'), BU("I'LL TAKE THE\nCREDIT, THANKS.", 520, size=86)],
   [ST('EUROPE: BIG CANNONS', 'cannons', 560, color='#2a5aa0', size=80), ST('CHINA: THE POWDER', 'powder', 1300, color='#c0302a', size=90)],
   [VS('WHO INVENTED GUNPOWDER?', dict(label='CHINA', color='#c0302a', who='monk'), dict(label='EUROPE', color='#2a5aa0', who='bacon'), 'china', 'europe')]]))

EPS['guitar'] = dict(
 slug='who-invented-the-guitar-arabs-or-spain', bpm=104,
 CAST={'nar': NAR, 'ziryab': ('am_echo', 1.04), 'spain': ('bm_george', 1.0)},
 LINES=[
  ('nar', "Who invented the guitar? The Arabs, or Spain?", 0, 1.02),
  ('nar', "Meet the oud. A round-backed string instrument, huge in the Arab world. In Arabic, al-ud means the wood.", .25, 1.04),
  ('nar', "Say al-ud fast in Spanish, and you get laúd. In English? Lute.", .25, 1.04),
  ('nar', "822. A star musician called Ziryab leaves Baghdad for Córdoba, in Muslim Spain.", .25, 1.04),
  ('ziryab', "I added a fifth string. You're welcome.", .15, 1.04),
  ('nar', "He starts a music school there, and the oud spreads across Spain and into Europe.", .25, 1.04),
  ('nar', "By 1200, Spain has two instruments called guitars. The Latin guitar, and the Moorish guitar.", .25, 1.04),
  ('nar', "Then come the vihuela, and the baroque guitar. And in the 1800s, a Spanish builder, Antonio de Torres, shapes the modern classical guitar.", .3, 1.04),
  ('spain', "Six strings. Perfect.", .15, 1.0),
  ('nar', "Even the word guitar goes back to the Greek kithara. So the family tree is messy. But the guitar as we know it was born in Spain.", .3, 1.04),
  ('nar', "So who invented the guitar? The Arabs, or Spain?", .3, 1.0)],
 scenes=dict(proj=[10, 38], bbox=[-12, 50, 28, 48],
  layers={'spain': ['world_2000.geojson', ['Spain']], 'iraq': ['world_2000.geojson', ['Iraq']], 'abbasid': ['world_900.geojson', ['Abbasid Caliphate']]},
  cities={'Baghdad': [44.36, 33.31], 'Córdoba': [-4.78, 37.88], 'Almería': [-2.46, 36.84], 'Seville': [-5.98, 37.39]},
  cast={'ziryab': dict(hat='turban', robe='#2a5aa0', beard='#2a1a0a', skin='#8a5a3a', pan=-.1), 'spain': dict(hat='hat', robe='#c0302a', beard='#3a2414', pan=.1)},
  cam=[[10, 38, 26], [44.4, 33.3, 80], [-4, 39, 70], [20, 36, 22], [-4.8, 37.9, 110], [-4.8, 37.9, 90], [-4, 39, 70], [-2.5, 37, 90], [-2.5, 37, 110], [10, 38, 28], [10, 38, 26]],
  amb=['crowd', 'crowd', 'wind', 'shore', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED THE GUITAR?', l2='THE ARABS OR SPAIN?'), T('ziryab', [44, 33], 1.4, screen=[330, 1050], face='smug'), T('spain', [-4, 40], 1.4, screen=[750, 1050], face='smug')],
   [EM('abbasid', '#2a5aa0'), CI('Baghdad', dy=70), RB('THE OUD', color='#2a5aa0'), ST('AL-UD = THE WOOD', 'wood', 1300, color='#a07a1a', size=90)],
   [EM('spain', '#c0302a'), dict(type='card', title='AL-UD →', icon='book', items=[['LAÚD', 'laúd'], ['LUTE', 'lute']], iy=1100)],
   [RB('822', color='#2a5aa0'), CI('Córdoba', dy=70), dict(type='route', **{'from': 'Baghdad', 'to': 'Córdoba'}, dur=3, color='#2a5aa0', at_word='leaves'),
    T('ziryab', 'Córdoba', 1.4, screen=[540, 1080], at_word='ziryab', name='ZIRYAB')],
   [T('ziryab', 'Córdoba', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU("I ADDED A FIFTH\nSTRING. YOU'RE WELCOME.", 520, size=74)],
   [IC('uni', 'Córdoba', 1.3, dy=150, at_word='school'), ST('MUSIC SCHOOL', 'school', 560, color='#2a5aa0', size=100), ST('→ EUROPE', 'europe', 1300, color='#2f7a4a', size=100)],
   [RB('~1200', color='#c0302a'), EM('spain', '#c0302a'), ST('LATIN GUITAR', 'latin', 560, color='#c0302a', size=90), ST('MOORISH GUITAR', 'moorish', 1300, color='#2a5aa0', size=90)],
   [RB('1800s', color='#c0302a'), CI('Almería', dy=70), ST('VIHUELA', 'vihuela', 560, color='#a07a1a', size=90), T('spain', 'Almería', 1.5, screen=[540, 1080], at_word='antonio', name='ANTONIO DE TORRES'),
    ST('MODERN GUITAR', 'modern', 1300, color='#c0302a', size=100)],
   [T('spain', 'Almería', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('SIX STRINGS.\nPERFECT.', 520, size=100)],
   [ST('KITHARA (GREEK)', 'kithara', 560, color='#a07a1a', size=80), ST('MESSY FAMILY TREE', 'messy', 860, color='#7a2a1e', size=80), ST('BORN IN SPAIN', 'born', 1300, color='#c0302a', size=90)],
   [VS('WHO INVENTED THE GUITAR?', dict(label='ARABS', color='#2a5aa0', who='ziryab'), dict(label='SPAIN', color='#c0302a', who='spain'), 'arabs', 'spain')]]))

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
