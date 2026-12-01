"""Week of Nov 30 — Day 4 episodes."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

# ---------------------------------------------------------------- Paper
EPS['paper'] = dict(
 slug='who-gave-the-world-paper-china-or-arabs', bpm=104,
 CAST={'nar': NAR, 'cai': ('am_echo', 1.08), 'harun': ('am_onyx', .97)},
 LINES=[
  ('nar', "Who gave the world paper? China, or the Arabs?", 0, 1.02),
  ('nar', "China, 105 AD. A court official named Cai Lun presents a new way to make paper. Tree bark, rags, old fishing nets, mashed into pulp.", .3, 1.04),
  ('cai', "Cheaper than silk.", .15, 1.05),
  ('nar', "Archaeologists have found Chinese paper even older than that. But for hundreds of years, the recipe stays in East Asia.", .3, 1.04),
  ('nar', "Then, the story goes, in 751, at the Battle of Talas, Arab armies capture Chinese prisoners who know how to make paper. They teach it in Samarkand.", .3, 1.04),
  ('nar', "Historians argue about that story. But here's what's certain. By the 790s, Baghdad has a paper mill.", .3, 1.04),
  ('harun', "Paper for everyone.", .15, .97),
  ('nar', "Paper is cheap, so books explode. Libraries, bookshops, and translations all over the Islamic world.", .25, 1.04),
  ('nar', "From there it reaches Spain. And Europe gets its first paper mills in the 1100s, about a thousand years after China.", .3, 1.04),
  ('nar', "So who gets the credit for paper? China, or the Arabs?", .3, 1.0)],
 scenes=dict(proj=[75, 35], bbox=[-15, 125, 10, 55],
  layers={'han': ['world_100.geojson', ['Han']], 'tang': ['world_800.geojson', ['Tang Empire']], 'abbasid': ['world_800.geojson', ['Abbasid Caliphate']], 'umayyad': ['world_700.geojson', ['Umayyad Caliphate']]},
  cities={'Luoyang': [112.45, 34.62], 'Talas': [72.25, 42.52], 'Samarkand': [66.96, 39.65], 'Baghdad': [44.4, 33.3], 'Xativa': [-0.52, 38.99]},
  cast={'cai': dict(hat='scholar', robe='#c0302a', beard='#1a1a1a', pan=-.1), 'harun': dict(hat='crown', robe='#2f7a4a', beard='#1a0c06', skin='#c89a6a', pan=.2)},
  cam=[[75, 35, 18], [112.4, 34.6, 90], [112.4, 34.6, 110], [100, 35, 40], [70, 41, 70], [44.4, 33.3, 90], [44.4, 33.3, 110], [44.4, 33.3, 70], [20, 37, 26], [75, 35, 20]],
  amb=['wind', 'crowd', 'crowd', 'wind', 'wind', 'crowd', 'crowd', 'crowd', 'shore', None],
  lines=[
   [dict(type='title', l1='WHO GAVE THE WORLD PAPER?', l2='CHINA OR THE ARABS?'), T('cai', [100, 35], 1.4, face='smug', prop='scroll'), T('harun', [50, 35], 1.4, face='smug', prop='book')],
   [RB('105 AD', color='#c0302a'), EM('han', '#c0302a'), CI('Luoyang', dy=70), T('cai', 'Luoyang', 1.5, dy=280, at_word='cai', name='CAI LUN', prop='scroll'),
    dict(type='card', title='THE RECIPE', at_word='bark', upto='pulp', items=[['TREE BARK', 'bark'], ['RAGS', 'rags'], ['FISHING NETS', 'nets']], iy=1100)],
   [T('cai', 'Luoyang', 2.0, dy=330, face='smug', prop='scroll'), BU('CHEAPER\nTHAN SILK.', 520, size=96)],
   [EM('han', '#c0302a'), ST('EVEN OLDER', 'older', 560, color='#c0302a', size=100), ST('EAST ASIA ONLY', 'stays', 1250, color='#7a2a1e', size=84)],
   [RB('751 · TALAS', color='#2f7a4a'), EM('tang', '#c0302a'), EM('abbasid', '#2f7a4a'), CI('Talas', dy=60), CI('Samarkand', dy=70), IC('sword', 'Talas', 1, dy=100, at_word='battle'),
    dict(type='route', **{'from': 'Talas', 'to': 'Samarkand'}, dur=2, color='#2f7a4a', icon='person', s=.6, at_word='prisoners'), LB('THE STORY GOES', 'Talas', dy=-200, size=48)],
   [dict(type='dim', a=.2), ST('DEBATED', 'argue', 560, color='#7a2a1e', size=96), EM('abbasid', '#2f7a4a'), CI('Baghdad', dy=70), RB('790s', color='#2f7a4a'), ST('PAPER MILL', 'mill', 1250, color='#2f7a4a', size=100)],
   [T('harun', 'Baghdad', 2.0, dy=330, face='smug', prop='book', sparkle=True), BU('PAPER FOR\nEVERYONE.', 520, size=96)],
   [EM('abbasid', '#2f7a4a'), IC('book', 'Baghdad', 1.3, dx=-160, dy=60, at_word='books'), IC('scroll', 'Baghdad', 1.1, dx=160, dy=60, at_word='libraries'), ST('BOOKS EXPLODE', 'explode', 1250, color='#2f7a4a', size=90)],
   [EM('umayyad', '#2f7a4a'), CI('Xativa', dy=70), dict(type='route', **{'from': 'Baghdad', 'to': 'Xativa'}, dur=2.5, color='#2f7a4a', at_word='reaches'), RB('1100s', color='#2a5aa0'),
    dict(type='count', **{'from': 0, 'to': 1000}, prefix='~', suffix=' YEARS AFTER CHINA', y=1250, size=66, at_word='thousand', dur=1.2)],
   [VS('WHO GETS PAPER?', dict(label='CHINA', color='#c0302a', who='cai'), dict(label='ARABS', color='#2f7a4a', who='harun'), 'china', 'arabs')]]))

# ---------------------------------------------------------------- Ibn al-Nafis vs Harvey
EPS['nafis'] = dict(
 slug='who-discovered-blood-circulation-ibn-al-nafis', bpm=100,
 CAST={'nar': NAR, 'nafis': ('am_echo', 1.06), 'harvey': ('bm_lewis', 1.06), 'galen': ('bm_george', 1.0)},
 LINES=[
  ('nar', "Who figured out how blood moves through your body? Ibn al-Nafis, or William Harvey?", 0, 1.02),
  ('nar', "For over a thousand years, doctors followed the Greek physician Galen. He said blood passes straight through tiny invisible holes in the heart.", .3, 1.04),
  ('galen', "Trust me, the holes are there.", .15, 1.0),
  ('nar', "Cairo, around 1242. A Syrian born doctor, Ibn al-Nafis, says no. There are no holes. Blood goes from the heart, through the lungs, and back.", .3, 1.04),
  ('nafis', "Galen was wrong.", .15, 1.05),
  ('nar', "That's the first known description of blood flowing through the lungs. Then his book sits on shelves, mostly ignored in Europe.", .3, 1.04),
  ('nar', "England, 1628. William Harvey publishes the full picture. The heart is a pump, and blood goes around the whole body in a loop. Europe calls him the discoverer.", .3, 1.04),
  ('harvey', "I'll take the credit.", .15, 1.0),
  ('nar', "Then in 1924, an Egyptian doctor studying in Berlin finds Ibn al-Nafis's manuscript in a library, and realizes he described part of it almost four hundred years before Harvey.", .3, 1.04),
  ('nar', "So who gets the credit? Ibn al-Nafis, or Harvey?", .3, 1.0)],
 scenes=dict(proj=[15, 42], bbox=[-12, 45, 25, 58],
  layers={'uk': ['world_1600.geojson', ['England and Ireland']], 'egypt': ['world_2000.geojson', ['Egypt']], 'germany': ['world_2000.geojson', ['Germany']], 'greece': ['world_2000.geojson', ['Greece']]},
  cities={'Cairo': [31.24, 30.05], 'Damascus': [36.29, 33.51], 'London': [-0.13, 51.51], 'Berlin': [13.4, 52.52], 'Pergamon': [27.18, 39.13]},
  cast={'nafis': dict(hat='kufi', cap='#e8e8e8', robe='#2f7a4a', beard='#3a2414', skin='#c89a6a', pan=-.2), 'harvey': dict(hat='hat', robe='#2a2a2a', beard='#7a4a22', pan=.2),
        'galen': dict(hat='scholar', robe='#e8d8a0', beard='#e8e8e8', pan=0), 'doc': dict(hat='hat', robe='#2a3a6a', pan=0)},
  cam=[[15, 42, 26], [27.2, 39.1, 80], [27.2, 39.1, 110], [31.2, 30.05, 90], [31.2, 30.05, 110], [20, 40, 30], [-0.13, 51.5, 90], [-0.13, 51.5, 110], [13.4, 52.5, 90], [15, 42, 28]],
  amb=['wind', 'crowd', 'crowd', 'crowd', 'crowd', 'wind', 'crowd', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='WHO FIGURED OUT BLOOD FLOW?', l2='IBN AL-NAFIS OR HARVEY?'), T('nafis', [5, 40], 1.4, face='smug'), T('harvey', [25, 40], 1.4, face='smug')],
   [RB('~170 AD', color='#2a5aa0'), CI('Pergamon', dy=60), T('galen', 'Pergamon', 1.5, dy=280, at_word='galen', name='GALEN', prop='book'), dict(type='count', **{'from': 0, 'to': 1000}, suffix='+ YEARS', y=560, size=96, at_word='thousand', dur=1.2),
    ST('INVISIBLE HOLES', 'holes', 1250, color='#7a2a1e', size=90)],
   [T('galen', 'Pergamon', 2.0, dy=330, face='smug'), BU('TRUST ME, THE\nHOLES ARE THERE.', 520, size=76)],
   [RB('CAIRO · ~1242', color='#2f7a4a'), EM('egypt', '#2f7a4a'), CI('Cairo', dy=70), CI('Damascus', dy=60), T('nafis', 'Cairo', 1.5, dy=280, at_word='nafis', name='IBN AL-NAFIS', prop='book'),
    ST('NO HOLES', 'holes', 560, color='#2f7a4a', size=110), ST('HEART → LUNGS → HEART', 'lungs', 1250, color='#c0302a', size=70)],
   [T('nafis', 'Cairo', 2.0, dy=330, face='angry', vib=True), BU('GALEN WAS\nWRONG.', 520, size=100)],
   [dict(type='card', title='FIRST KNOWN', icon='book', big='BLOOD THROUGH\nTHE LUNGS', bigy=170, bcolor='#c0302a'), ST('IGNORED IN EUROPE', 'ignored', 1250, color='#7a2a1e', size=80)],
   [RB('ENGLAND · 1628', color='#2a2a2a'), EM('uk', '#2a5aa0'), CI('London', dy=70), T('harvey', 'London', 1.5, dy=280, at_word='harvey', name='WILLIAM HARVEY', prop='book'), ST('HEART = PUMP', 'pump', 560, color='#c0302a', size=100),
    ST('FULL LOOP', 'loop', 1250, color='#2a5aa0', size=96)],
   [T('harvey', 'London', 2.0, dy=330, face='smug', sparkle=True), BU("I'LL TAKE\nTHE CREDIT.", 520, size=92)],
   [RB('1924', color='#2f7a4a'), EM('germany', '#7a7a7a'), CI('Berlin', dy=70), T('doc', 'Berlin', 1.5, dy=280, at_word='egyptian', name='EGYPTIAN DOCTOR', prop='scroll'),
    dict(type='count', **{'from': 0, 'to': 386}, prefix='~', suffix=' YEARS EARLIER', y=1250, size=76, at_word='hundred', dur=1.4)],
   [VS('WHO GETS THE CREDIT?', dict(label='IBN AL-NAFIS', color='#2f7a4a', who='nafis', size=56), dict(label='HARVEY', color='#2a2a2a', who='harvey'), 'nafis', 'harvey')]]))

# ---------------------------------------------------------------- Napoleon height
EPS['napoleon'] = dict(
 slug='was-napoleon-actually-short', bpm=110,
 CAST={'nar': NAR, 'nap': ('bm_lewis', 1.08), 'gil': ('am_puck', 1.22)},
 LINES=[
  ('nar', "Was Napoleon actually short? Or did the British troll him?", 0, 1.02),
  ('nar', "Everybody knows Napoleon was a tiny angry man. There's even a name for it. The Napoleon complex.", .25, 1.04),
  ('nap', "I'm not angry.", .15, 1.0),
  ('nar', "When he died in 1821, his height was written down as five feet two. But in French inches, which were longer than English ones.", .3, 1.04),
  ('nar', "Converted, that's about five foot six or five foot seven. Around average, or a bit above, for a Frenchman back then.", .3, 1.04),
  ('nap', "Thank you.", .15, 1.0),
  ('nar', "So why the short jokes? British cartoonists, like James Gillray, drew him as a tiny man throwing tantrums. They called him Little Boney.", .3, 1.04),
  ('gil', "Make him smaller.", .15, 1.0),
  ('nar', "His soldiers also called him the little corporal, as a nickname. And he was usually standing next to his Imperial Guard, who had to be extra tall.", .3, 1.04),
  ('nar', "So was Napoleon short? Or was it British propaganda?", .3, 1.0)],
 scenes=dict(proj=[0, 49], bbox=[-12, 20, 40, 58],
  layers={'france': ['world_1800.geojson', ['France']], 'uk': ['world_1800.geojson', ['United Kingdom']]},
  cities={'Paris': [2.35, 48.86], 'London': [-0.13, 51.51], 'St Helena': [-5.7, -15.95]},
  cast={'nap': dict(hat='hat', robe='#2a3a6a', pan=.1), 'gil': dict(hat='hat', robe='#7a2a2a', pan=-.2), 'guard': dict(hat='helmet', robe='#2a3a6a', pan=0)},
  cam=[[1, 50, 40], [2.35, 48.86, 90], [2.35, 48.86, 110], [2.35, 48.86, 90], [2.35, 48.86, 90], [2.35, 48.86, 110], [-0.13, 51.51, 90], [-0.13, 51.51, 110], [2.35, 48.86, 90], [1, 50, 40]],
  amb=['wind', 'crowd', 'crowd', 'wind', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='WAS NAPOLEON SHORT?', l2='OR DID BRITAIN TROLL HIM?'), EM('france', '#2a5aa0'), EM('uk', '#c0302a'), T('nap', [2, 47], 1.2, face='angry')],
   [EM('france', '#2a5aa0'), T('nap', 'Paris', 1.1, dy=300, face='angry', vib=True, name='NAPOLEON'), ST('NAPOLEON COMPLEX', 'complex', 1250, color='#7a2a1e', size=84)],
   [T('nap', 'Paris', 1.6, dy=330, face='angry', vib=True), BU("I'M NOT\nANGRY.", 520, size=110), dict(type='shake', at_word='angry')],
   [RB('1821', color='#2a3a6a'), dict(type='card', title='RECORDED HEIGHT', icon='scroll', at_word='height', big="5'2\"", bigy=170, bcolor='#2a5aa0'), ST('FRENCH INCHES', 'french', 1250, color='#2a5aa0', size=90)],
   [dict(type='card', title='IN ENGLISH INCHES', icon='scroll', at_word='converted', big="~5'7\"", bigy=170, bcolor='#2f7a4a'), ST('AVERAGE', 'average', 1250, color='#2f7a4a', size=110)],
   [T('nap', 'Paris', 2.0, dy=330, face='smug', sparkle=True), BU('THANK YOU.', 520, size=110)],
   [EM('uk', '#c0302a'), CI('London', dy=70), T('gil', 'London', 1.4, dx=-150, dy=300, at_word='gillray', name='JAMES GILLRAY', prop='scroll'), T('nap', 'London', .9, dx=160, dy=340, face='angry', vib=True),
    ST('"LITTLE BONEY"', 'boney', 1250, color='#c0302a', size=90)],
   [T('gil', 'London', 2.0, dy=330, face='smug'), BU('MAKE HIM\nSMALLER.', 520, size=100)],
   [T('nap', 'Paris', 1.3, dy=360, face='sad'), T('guard', 'Paris', 1.9, dx=-200, dy=300, at_word='guard'), T('guard', 'Paris', 1.9, dx=200, dy=300, at_word='guard'), ST('"THE LITTLE CORPORAL"', 'corporal', 560, color='#2a5aa0', size=70),
    ST('EXTRA TALL', 'tall', 1250, color='#7a2a1e', size=96)],
   [VS('WAS NAPOLEON...', dict(label='SHORT', color='#7a2a1e', who='nap'), dict(label='PROPAGANDA', color='#c0302a', who='gil', size=52), 'short', 'propaganda')]]))

# ---------------------------------------------------------------- Flat earth myth
EPS['flat'] = dict(
 slug='did-medieval-people-think-the-earth-was-flat', bpm=104,
 CAST={'nar': NAR, 'era': ('am_echo', 1.08), 'col': ('bm_lewis', 1.05), 'irving': ('bm_george', 1.02)},
 LINES=[
  ('nar', "Did people in the Middle Ages think the Earth was flat? Yes, or no?", 0, 1.02),
  ('nar', "The famous story: Columbus wants to sail west, and everyone warns him he'll fall off the edge of the world.", .25, 1.04),
  ('col', "It's round, guys.", .15, 1.0),
  ('nar', "Problem. People knew the Earth was round for about seventeen hundred years before Columbus.", .25, 1.04),
  ('nar', "Egypt, around 240 BC. A Greek scholar in Alexandria, Eratosthenes, compares shadows in two cities, and calculates the size of the Earth. And he's surprisingly close.", .3, 1.04),
  ('era', "Shadows don't lie.", .15, 1.05),
  ('nar', "In the 800s, astronomers working for the caliph in Baghdad measure it again. And medieval European universities taught from a textbook literally called On the Sphere.", .3, 1.04),
  ('nar', "The real argument with Columbus was about size. He thought the Earth was much smaller than it is. He was wrong. He just got lucky that America was in the way.", .3, 1.04),
  ('nar', "So where does the flat Earth story come from? Partly from an 1828 Columbus biography by the American writer Washington Irving, who added drama.", .3, 1.04),
  ('irving', "It's a better story.", .15, 1.0),
  ('nar', "So, medieval people and the flat Earth. Myth, or true?", .3, 1.0)],
 scenes=dict(proj=[0, 35], bbox=[-80, 60, 5, 60],
  layers={'ptol': ['world_bc300.geojson', ['Ptolemaic Kingdom']], 'abbasid': ['world_800.geojson', ['Abbasid Caliphate']], 'castile': ['world_1492.geojson', ['Castille']]},
  cities={'Alexandria': [29.92, 31.2], 'Syene': [32.9, 24.09], 'Baghdad': [44.4, 33.3], 'Palos': [-6.89, 37.23], 'Paris': [2.35, 48.86], 'New York': [-74.0, 40.7]},
  cast={'era': dict(hat='scholar', robe='#e8d8a0', beard='#e8e8e8', pan=-.1), 'col': dict(hat='hat', robe='#7a2a2a', pan=.2), 'irving': dict(hat='hat', robe='#2a3a6a', pan=.1)},
  cam=[[0, 38, 26], [-6.9, 37.2, 90], [-6.9, 37.2, 110], [10, 35, 30], [31, 28, 70], [29.9, 31.2, 110], [30, 40, 30], [-30, 30, 22], [-74, 40.7, 80], [-74, 40.7, 110], [0, 38, 28]],
  amb=['wind', 'shore', 'shore', 'wind', 'desert', 'desert', 'crowd', 'shore', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='DID MEDIEVAL PEOPLE THINK', l2='THE EARTH WAS FLAT?'), T('col', [-10, 38], 1.4, face='wide'), IC('lens', [10, 38], 1.4)],
   [EM('castile', '#c0302a'), CI('Palos', dy=70), T('col', 'Palos', 1.5, dy=280, at_word='columbus', name='COLUMBUS'), LB('THE FAMOUS STORY', 'Palos', dy=-200, size=50), ST('FALL OFF THE EDGE?', 'fall', 1250, color='#7a2a1e', size=80)],
   [T('col', 'Palos', 2.0, dy=330, face='smug'), BU("IT'S ROUND,\nGUYS.", 520, size=100)],
   [dict(type='dim', a=.3), dict(type='count', **{'from': 0, 'to': 1700}, prefix='~', suffix=' YEARS EARLIER', y=560, size=84, at_word='seventeen', dur=1.4), ST('THEY KNEW', 'knew', 1250, color='#2f7a4a', size=110)],
   [RB('~240 BC', color='#2a5aa0'), EM('ptol', '#d6a23a'), CI('Alexandria', dy=-60), CI('Syene', dy=60), T('era', 'Alexandria', 1.4, dy=280, at_word='eratosthenes', name='ERATOSTHENES'),
    dict(type='route', **{'from': 'Alexandria', 'to': 'Syene'}, dur=1.6, color='#2a5aa0', at_word='shadows'), ST('SURPRISINGLY CLOSE', 'close', 1250, color='#2f7a4a', size=80)],
   [T('era', 'Alexandria', 2.0, dy=330, face='smug', prop='lens'), BU("SHADOWS\nDON'T LIE.", 520, size=96)],
   [RB('800s', color='#2f7a4a'), EM('abbasid', '#2f7a4a'), CI('Baghdad', dy=70), IC('lens', 'Baghdad', 1, dy=100, at_word='measure'), CI('Paris', dy=60, at_word='universities'),
    dict(type='card', title='MEDIEVAL TEXTBOOK', icon='book', at_word='textbook', upto='sphere', big='"ON THE SPHERE"', bigy=170, bcolor='#2a5aa0')],
   [ST('ABOUT SIZE', 'size', 560, color='#2a5aa0', size=110), ST('LUCKY', 'lucky', 1250, color='#7a2a1e', size=120), CI('Palos'), dict(type='route', **{'from': 'Palos', 'to': 'New York'}, dur=3, color='#7a2a2a', icon='ship', s=.7, at_word='america')],
   [RB('1828', color='#2a3a6a'), CI('New York', dy=70), T('irving', 'New York', 1.5, dy=280, at_word='washington', name='WASHINGTON IRVING', prop='book'), ST('+ DRAMA', 'drama', 1250, color='#7a2a1e', size=110)],
   [T('irving', 'New York', 2.0, dy=330, face='smug', prop='book'), BU("IT'S A BETTER\nSTORY.", 520, size=92)],
   [VS('MEDIEVAL FLAT EARTH?', dict(label='MYTH', color='#2f7a4a', who='era'), dict(label='TRUE', color='#7a2a1e', who='col'), 'myth', 'true')]]))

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
