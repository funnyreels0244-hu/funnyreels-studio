"""Writes work/<ep>/spec.py and scenes.json for the history test batch."""
import json, os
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

# ---------------------------------------------------------------- 1. Queen of Sheba
EPS['sheba'] = dict(
 slug='queen-of-sheba-yemen-or-ethiopia', bpm=96,
 CAST={'nar': NAR, 'queen': ('af_bella', 1.12), 'sol': ('bm_george', 1.0), 'hoopoe': ('am_puck', 1.45)},
 LINES=[
  ('nar', "Was the Queen of Sheba from Yemen, or Ethiopia?", 0, 1.02),
  ('nar', "Three thousand years ago, a queen shows up in Jerusalem with camels full of gold and spices. She came to test the wisest king alive.", .25, 1.04),
  ('queen', "Riddle time.", .15, 1.0),
  ('sol', "Ask away.", .1, 1.0),
  ('nar', "The Bible never says her name. The Quran tells it with a talking bird. A hoopoe flies to Solomon and reports a queen whose people bow to the sun.", .3, 1.04),
  ('hoopoe', "I know something you don't. A queen with a mighty throne.", .15, 1.05),
  ('nar', "Her throne gets moved to Solomon's palace in the blink of an eye. Then she walks onto a glass floor, thinks it's water, and lifts her hem.", .25, 1.04),
  ('queen', "Okay. I'm convinced.", .15, 1.0),
  ('nar', "So where did she rule? Team Yemen says Sheba is Saba, a real kingdom with a giant dam at Marib, and a temple people still call the Throne of Bilqis.", .3, 1.04),
  ('nar', "Team Ethiopia has a book from the 1300s, the Kebra Nagast. It says she was Queen Makeda, and her son with Solomon brought the Ark of the Covenant to Aksum.", .3, 1.04),
  ('nar', "Ethiopia's emperors claimed her bloodline, all the way to Haile Selassie.", .2, 1.04),
  ('nar', "Plot twist. Archaeologists found Sabaean temples and writing in Ethiopia too, left by people who crossed the Red Sea.", .3, 1.04),
  ('nar', "And no inscription with her name has ever been found. Anywhere.", .25, 1.0),
  ('nar', "So who gets the queen? Yemen, or Ethiopia?", .3, 1.0)],
 scenes=dict(proj=[40, 20], bbox=[15, 65, -5, 45],
  layers={'saba': ['world_bc1000.geojson', ['Saba']], 'israel': ['world_bc1000.geojson', ['Kingdom of David and Solomon']],
          'axum': ['world_600.geojson', ['Axum']], 'eth': ['world_2000.geojson', ['Ethiopia']], 'yem': ['world_2000.geojson', ['Yemen']]},
  cities={'Jerusalem': [35.2, 31.8], 'Marib': [45.33, 15.43], 'Aksum': [38.72, 14.13]},
  cast={'queen': dict(hat='queen', robe='#7a3a9a', skin='#b07a50', hair='#1a0c06', pan=-.2), 'sol': dict(hat='crown', robe='#2a5aa0', beard='#3a2414', pan=.2),
        'hoopoe': dict(hat='hood', robe='#d08a3a', skin='#e8b070', pan=.1)},
  cam=[[40, 22, 42], [37, 27, 70], [35.2, 31, 150], [35.2, 31, 150], [38, 24, 60], [35.2, 31, 150], [35.2, 31, 150], [35.2, 31, 150], [45.3, 15.4, 120], [38.7, 14.1, 120], [38.7, 14.1, 120], [41, 15, 70], [41, 15, 55], [41, 18, 50]],
  amb=['wind', 'desert', 'crowd', 'crowd', 'desert', 'desert', 'crowd', 'crowd', 'desert', 'wind', 'wind', 'shore', 'wind', None],
  lines=[
   [dict(type='title', l1='WAS THE QUEEN OF SHEBA', l2='FROM YEMEN OR ETHIOPIA?'), EM('yem', '#3f9a5a'), EM('eth', '#d6a23a'), T('queen', [40, 21], 1.5, face='smug')],
   [RB('~1000 BC'), CI('Jerusalem'), EM('israel', '#4a7ac0'), dict(type='route', **{'from': 'Marib', 'to': 'Jerusalem'}, dur=4, icon='person', who='queen', s=.9),
    IC('gold', 'Jerusalem', 1, dy=60, at_word='gold')],
   [T('queen', 'Jerusalem', 1.8, dx=-190, dy=330, face='smug'), IC('crown', 'Jerusalem', 1.4, dx=190, dy=240), LB('SOLOMON', 'Jerusalem', dx=190, dy=330, size=44), BU('RIDDLE\nTIME.', 520, tail=-150)],
   [T('queen', 'Jerusalem', 1.8, dx=-190, dy=330, face='smug'), IC('crown', 'Jerusalem', 1.4, dx=190, dy=240), LB('SOLOMON', 'Jerusalem', dx=190, dy=330, size=44), BU('ASK AWAY.', 520, tail=150)],
   [CI('Jerusalem'), dict(type='card', title='THE QURAN', icon='book', big='A TALKING BIRD', bigy=170, at_word='quran', upto='hoopoe'),
    T('hoopoe', [38, 24], 1.4, at_word='hoopoe', face='wide', move=dict(to='Jerusalem', dy=260, dur=2)), dict(type='night', at_word='sun')],
   [T('hoopoe', 'Jerusalem', 1.9, dy=330, face='wide', vib=True), BU("I KNOW SOMETHING\nYOU DON'T.", 520, size=66)],
   [IC('crown', 'Jerusalem', 1.3, dx=200, dy=240), IC('castle', 'Jerusalem', 1, dx=-180, dy=180, at_word='throne', sfx='whoosh_heavy'), dict(type='flash', at_word='blink'),
    T('queen', 'Jerusalem', 1.6, dx=-160, dy=380, at_word='walks', face='wide'), ST('IT\'S GLASS', 'thinks', 1250, color='#2a6aa0', size=90)],
   [T('queen', 'Jerusalem', 2.0, dy=330, face='wide'), BU("OKAY. I'M\nCONVINCED.", 520, size=76)],
   [RB('TEAM YEMEN', color='#2f7a4a'), EM('saba', '#3f9a5a', until=9), CI('Marib', dy=70), IC('dam', 'Marib', 1, dx=-180, dy=-120, at_word='dam'), IC('temple', 'Marib', 1, dx=180, dy=-80, at_word='temple'),
    LB('THRONE OF BILQIS', 'Marib', dx=180, dy=10, size=36, at_word='throne')],
   [RB('TEAM ETHIOPIA', color='#a07a1a'), EM('axum', '#d6a23a', until=11), CI('Aksum', dy=70), dict(type='card', title='KEBRA NAGAST', icon='book', at_word='kebra', upto='queen', items=[['1300s', 'kebra']]),
    T('queen', 'Aksum', 1.4, dx=-140, dy=260, at_word='queen', name='MAKEDA'), IC('box', 'Aksum', .8, dx=160, dy=200, at_word='ark', sfx='sparkle'), LB('THE ARK?', 'Aksum', dx=160, dy=240, size=40, at_word='ark')],
   [T('x', 'Aksum', 1.6, dy=300, hat='crown', robe='#2a7a4a', beard='#1a1a1a', glasses=False, name='HAILE SELASSIE', at_word='haile'), dict(type='count', **{'from': 0, 'to': 3000}, suffix=' YEARS', x=540, y=520, at_word='claimed', dur=1.6, size=100)],
   [EM('saba', '#3f9a5a', reveal=2.5, **{'from': 'Marib'}), dict(type='route', **{'from': 'Marib', 'to': 'Aksum'}, dur=2.2, color='#2f7a4a', at_word='crossed', icon='ship', s=.6),
    ST('PLOT TWIST', 'plot', 520, color='#7a2a1e'), IC('temple', 'Aksum', .8, dx=-60, dy=-40, at_word='temples')],
   [dict(type='dim', a=.35), IC('scroll', [41, 15], 1.6), ST('NOT FOUND', 'found', 640, size=110), T('queen', [41, 15], 1.5, dx=0, dy=330, face='sad', at_word='never')],
   [VS('WHO GETS THE QUEEN?', dict(label='YEMEN', color='#3f9a5a', who='queen'), dict(label='ETHIOPIA', color='#d6a23a', who='queen'), 'yemen', 'ethiopia')]]))

# ---------------------------------------------------------------- 2. Zero
EPS['zero'] = dict(
 slug='who-invented-zero-india-or-arabs', bpm=108,
 CAST={'nar': NAR, 'brahma': ('am_echo', 1.1), 'roman': ('bm_lewis', 1.05), 'fib': ('am_puck', 1.25)},
 LINES=[
  ('nar', "Who gave the world zero? India, or the Arabs?", 0, 1.02),
  ('nar', "First, imagine math without zero. The Romans had no symbol for nothing. Try writing two thousand and five in Roman numerals.", .25, 1.04),
  ('roman', "M M V. Easy.", .15, 1.0),
  ('nar', "Now multiply it by forty-seven. In your head.", .15, 1.02),
  ('roman', "I quit.", .15, 1.0),
  ('nar', "628 AD, India. A mathematician named Brahmagupta writes the first rules for zero as a real number. A number minus itself is zero.", .3, 1.04),
  ('brahma', "Nothing is something now.", .15, 1.0),
  ('nar', "Then Baghdad. Around 825, al-Khwarizmi writes a book on the Hindu numerals, in Arabic. The Arabic word for zero was sifr.", .3, 1.04),
  ('nar', "Sifr becomes zephirum in Latin. Then zero. And cipher.", .2, 1.04),
  ('nar', "1202. An Italian named Fibonacci learns these numbers in North Africa, and sells them to Europe.", .3, 1.04),
  ('fib', "Trust me, it's better.", .15, 1.0),
  ('nar', "So today we call them Arabic numerals. But in Arabic, they're called Indian numerals.", .25, 1.02),
  ('nar', "So who really owns zero? India, or the Arabs?", .3, 1.0)],
 scenes=dict(proj=[50, 30], bbox=[-15, 95, 5, 55],
  layers={'india': ['world_600.geojson', ['Hindu kingdoms', 'Chalukyas', 'Kanauj', 'Pallavas', 'Chauhans', 'Shaskanka', 'Kamarupa']],
          'abbasid': ['world_800.geojson', ['Abbasid Caliphate']], 'roman': ['world_100.geojson', ['Roman Empire']]},
  cities={'Rome': [12.5, 41.9], 'Bhinmal': [72.27, 25.0], 'Baghdad': [44.4, 33.3], 'Pisa': [10.4, 43.7], 'Bejaia': [5.08, 36.75]},
  cast={'brahma': dict(hat='turban', robe='#d08a3a', beard='#3a2414', pan=-.2), 'roman': dict(hat='helmet', robe='#a02a2a', pan=.2),
        'fib': dict(hat='hat', robe='#2a5aa0', pan=.1)},
  cam=[[50, 30, 30], [12.5, 41.9, 110], [12.5, 41.9, 150], [12.5, 41.9, 150], [12.5, 41.9, 150], [72.3, 25, 110], [72.3, 25, 150], [44.4, 33.3, 110], [44.4, 33.3, 90], [8, 40, 100], [10.4, 43.7, 150], [45, 32, 30], [45, 32, 30]],
  amb=['wind', 'crowd', 'crowd', 'crowd', 'crowd', 'wind', 'wind', 'crowd', 'crowd', 'sea', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO GAVE THE WORLD ZERO?', l2='INDIA OR THE ARABS?'), IC('zero', [50, 30], 2.2), EM('india', '#e08a3a'), EM('abbasid', '#2f7a4a')],
   [EM('roman', '#a02a2a', until=5), CI('Rome'), RB('ROMAN NUMERALS'), ST('NO ZERO', 'nothing', 600, size=100), LB('2005 = ?', 'Rome', dy=-200, size=80, at_word='two')],
   [T('roman', 'Rome', 1.9, dy=330, face='smug'), BU('MMV.\nEASY.', 520)],
   [T('roman', 'Rome', 1.9, dy=330, face='wide', sweat=True), LB('MMV × XLVII = ???', 'Rome', dy=-260, size=72, at_word='multiply')],
   [T('roman', 'Rome', 2.0, dy=330, face='sad', vib=True), BU('I QUIT.', 520, size=90), IC('fire', 'Rome', 1, dx=180, dy=180)],
   [RB('INDIA · 628 AD'), EM('india', '#e08a3a', reveal=2, **{'from': 'Bhinmal'}, until=7), CI('Bhinmal'), T('brahma', 'Bhinmal', 1.4, dy=280, at_word='brahmagupta', name='BRAHMAGUPTA'),
    dict(type='card', title='THE RULE', big='5 − 5 = 0', at_word='number', bsize=140)],
   [T('brahma', 'Bhinmal', 2.0, dy=330, face='wide', sparkle=True), BU('NOTHING IS\nSOMETHING NOW.', 520, size=70)],
   [RB('BAGHDAD · ~825'), EM('abbasid', '#2f7a4a', until=9), CI('Baghdad'), dict(type='route', **{'from': 'Bhinmal', 'to': 'Baghdad'}, dur=2, icon='book', s=.6),
    T('x', 'Baghdad', 1.4, dy=280, hat='scholar', robe='#2f7a4a', beard='#2a1a10', prop='book', at_word='al', name='AL-KHWARIZMI'), LB('صفر = SIFR', 'Baghdad', dy=-230, size=70, at_word='sifr')],
   [dict(type='card', title='ONE WORD, MANY LIVES', at_word='sifr', items=[['SIFR', 'sifr'], ['ZEPHIRUM', 'zephirum'], ['ZERO', 'zero'], ['CIPHER', 'cipher']], iy=-120)],
   [RB('1202'), CI('Bejaia', dy=70), CI('Pisa'), dict(type='route', **{'from': 'Bejaia', 'to': 'Pisa'}, dur=2.5, icon='person', who='fib', s=.7, at_word='learns')],
   [T('fib', 'Pisa', 2.0, dy=330, face='smug', prop='scroll'), BU("TRUST ME,\nIT'S BETTER.", 520, size=74)],
   [EM('india', '#e08a3a', reveal=1.5, **{'from': 'Bhinmal'}), EM('abbasid', '#2f7a4a'), ST('"ARABIC" NUMERALS', 'arabic', 560, color='#2f7a4a', size=80), ST('"INDIAN NUMERALS"', 'indian', 1250, color='#c06a1a', size=86, rot=.08)],
   [VS('WHO OWNS ZERO?', dict(label='INDIA', color='#e08a3a', who='brahma'), dict(label='ARABS', color='#2f7a4a', who='x'), 'india', 'arabs')]]))

# ---------------------------------------------------------------- 3. Chess
EPS['chess'] = dict(
 slug='who-invented-chess-india-or-persia', bpm=100,
 CAST={'nar': NAR, 'raja': ('am_adam', 1.15), 'shah': ('am_onyx', 1.05), 'vizier': ('bm_fable', 1.2)},
 LINES=[
  ('nar', "Who invented chess? India, or Persia?", 0, 1.02),
  ('nar', "India, around 1,500 years ago. A war game called chaturanga. Four parts of an army: foot soldiers, horses, elephants and chariots.", .25, 1.04),
  ('nar', "And one rule that changed everything. Lose your king, lose the game.", .2, 1.0),
  ('nar', "Then it crosses into Persia. An old Persian legend says an Indian king sent the game to the Persian king, Khosrow, as a test.", .3, 1.04),
  ('raja', "Figure out the rules, or pay us.", .15, 1.0),
  ('nar', "His wise vizier cracks it in a few days. Then he invents a new game to send back. Backgammon.", .25, 1.04),
  ('vizier', "Your turn.", .15, 1.0),
  ('nar', "Persians called it chatrang, and they gave us the words we still yell. Shah means king. Shah mat means the king is helpless.", .3, 1.04),
  ('shah', "Check. Mate.", .15, .95),
  ('nar', "Then the Arabs call it shatranj, and carry it all the way to Spain. That's how Europe learns chess.", .25, 1.04),
  ('nar', "So India built the game. Persia named it. Who gets the credit? India, or Persia?", .3, 1.0)],
 scenes=dict(proj=[55, 30], bbox=[-15, 100, 5, 50],
  layers={'india': ['world_600.geojson', ['Hindu kingdoms', 'Chalukyas', 'Kanauj', 'Pallavas', 'Chauhans', 'Shaskanka', 'Kamarupa']],
          'sasan': ['world_600.geojson', ['Sasanian Empire']], 'abbasid': ['world_800.geojson', ['Abbasid Caliphate']], 'cordoba': ['world_900.geojson', ['Emirate of Córdoba']]},
  cities={'Pataliputra': [85.1, 25.6], 'Ctesiphon': [44.58, 33.09], 'Cordoba': [-4.78, 37.88]},
  cast={'raja': dict(hat='crown', robe='#e08a3a', beard='#1a1a1a', pan=-.2), 'shah': dict(hat='crown', robe='#2a5aa0', beard='#3a2414', pan=.2),
        'vizier': dict(hat='turban', robe='#2f7a4a', beard='#888', prop='scroll', pan=.15)},
  cam=[[55, 30, 30], [80, 24, 70], [85.1, 25.6, 130], [64, 30, 50], [85.1, 25.6, 140], [44.6, 33.1, 130], [44.6, 33.1, 150], [44.6, 33.1, 100], [44.6, 33.1, 150], [20, 35, 32], [60, 30, 30]],
  amb=['wind', 'wind', 'wind', 'desert', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'sea', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED CHESS?', l2='INDIA OR PERSIA?'), IC('chess', [65, 30], 1.6), EM('india', '#e08a3a'), EM('sasan', '#2a5aa0')],
   [RB('INDIA · ~1,500 YEARS AGO'), EM('india', '#e08a3a', until=3), CI('Pataliputra', dy=70), IC('chess', 'Pataliputra', 1, dy=-180, at_word='chaturanga'),
    dict(type='card', title='4 PARTS OF AN ARMY', at_word='four', items=[['FOOT SOLDIERS', 'foot'], ['HORSES', 'horses'], ['ELEPHANTS', 'elephants'], ['CHARIOTS', 'chariots']], iy=-140)],
   [T('raja', 'Pataliputra', 1.9, dy=330, face='smug'), ST('KING = GAME', 'king', 560, size=100), IC('skull', 'Pataliputra', 1, dx=200, dy=200, at_word='lose')],
   [EM('sasan', '#2a5aa0', reveal=2, **{'from': 'Ctesiphon'}, until=10), CI('Ctesiphon'), CI('Pataliputra', dy=70), dict(type='route', **{'from': 'Pataliputra', 'to': 'Ctesiphon'}, dur=3, icon='chess', s=.5, at_word='crosses'),
    ST('LEGEND', 'legend', 430, color='#7a2a1e', x=820, size=70)],
   [T('raja', 'Pataliputra', 2.0, dy=330, face='smug', prop='gold'), BU('FIGURE OUT THE\nRULES, OR PAY US.', 520, size=66)],
   [T('vizier', 'Ctesiphon', 1.7, dy=330, face='wide', sparkle=True), IC('chess', 'Ctesiphon', .9, dx=-210, dy=120), dict(type='flash', at_word='backgammon'), ST('BACKGAMMON', 'backgammon', 1250, color='#2a5aa0', size=96)],
   [T('vizier', 'Ctesiphon', 2.0, dy=330, face='smug'), BU('YOUR TURN.', 520, size=90)],
   [RB('PERSIA: CHATRANG'), dict(type='card', title='PERSIAN WORDS', at_word='shah', items=[['SHAH = KING', 'shah'], ['SHAH MAT =', 'mat'], ['KING IS HELPLESS', 'helpless']], iy=-80)],
   [T('shah', 'Ctesiphon', 2.0, dy=330, face='smug'), BU('CHECK.\nMATE.', 520, size=96), dict(type='shake', at_word='mate')],
   [EM('abbasid', '#2f7a4a', reveal=2.5, **{'from': 'Ctesiphon'}), EM('cordoba', '#2f7a4a', at_word='spain'), CI('Cordoba'), dict(type='route', **{'from': 'Ctesiphon', 'to': 'Cordoba'}, dur=3, icon='chess', s=.5, at_word='carry'),
    LB('SHATRANJ', [30, 30], size=70, at_word='shatranj')],
   [VS('WHO GETS CHESS?', dict(label='INDIA', color='#e08a3a', who='raja'), dict(label='PERSIA', color='#2a5aa0', who='shah'), 'india', 'persia')]]))

# ---------------------------------------------------------------- 4. First university
EPS['uni'] = dict(
 slug='worlds-first-university-fez-or-bologna', bpm=100,
 CAST={'nar': NAR, 'fatima': ('af_heart', 1.08), 'prof': ('bm_lewis', 1.05), 'student': ('am_puck', 1.3)},
 LINES=[
  ('nar', "Was the world's first university started by a Muslim woman?", 0, 1.02),
  ('nar', "859 AD, Fez, Morocco. A woman named Fatima al-Fihri inherits a fortune from her father. She doesn't buy a palace.", .25, 1.04),
  ('fatima', "I'm building a mosque. And a school.", .15, 1.0),
  ('nar', "It becomes al-Qarawiyyin. Students come for law, grammar, math and astronomy.", .25, 1.04),
  ('nar', "Today, Guinness World Records calls it the oldest existing educational institution in the world. Still open.", .3, 1.04),
  ('nar', "But Italy says, not so fast. The University of Bologna, 1088, is where the word university as we use it was born.", .3, 1.04),
  ('prof', "A mosque school is not a university.", .15, 1.0),
  ('nar', "And they have a point. Al-Qarawiyyin only joined Morocco's state university system in 1963.", .25, 1.04),
  ('student', "So it's both the oldest, and the newest?", .15, 1.05),
  ('nar', "So who really had the first university? Morocco, or Italy?", .3, 1.0)],
 scenes=dict(proj=[3, 40], bbox=[-20, 30, 20, 55],
  layers={'idrisid': ['world_800.geojson', ['Idrisid Caliphate']], 'morocco': ['world_2000.geojson', ['Morocco']], 'italy': ['world_2000.geojson', ['Italy']]},
  cities={'Fez': [-5.0, 34.03], 'Bologna': [11.34, 44.49]},
  cast={'fatima': dict(hat='veil', veil='#2a6a5a', robe='#2a6a5a', skin='#c08a5a', pan=-.15), 'prof': dict(hat='hat', robe='#2a2a2a', glasses=True, pan=.2),
        'student': dict(hat='kufi', cap='#c0302a', robe='#4a8ac0', pan=.1)},
  cam=[[3, 40, 40], [-5, 34, 130], [-5, 34, 150], [-5, 34, 130], [-5, 34, 100], [11.3, 44.5, 130], [11.3, 44.5, 150], [-5, 34, 110], [3, 40, 60], [3, 40, 40]],
  amb=['wind', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1="THE WORLD'S FIRST UNIVERSITY", l2='STARTED BY A MUSLIM WOMAN?'), T('fatima', [-3, 37], 1.6, face='smug'), IC('uni', [8, 41], 1.2)],
   [RB('FEZ · 859 AD'), EM('idrisid', '#2f7a4a', until=5), CI('Fez', dy=70), T('fatima', 'Fez', 1.6, dy=300, at_word='fatima', name='FATIMA AL-FIHRI'), IC('gold', 'Fez', 1, dx=200, dy=160, at_word='fortune', sfx='coins_floor'),
    IC('castle', 'Fez', .9, dx=-200, dy=130, at_word='palace'), ST('NOPE', 'buy', 1250, size=100)],
   [T('fatima', 'Fez', 2.0, dy=330, face='smug'), BU("I'M BUILDING A\nMOSQUE. AND\nA SCHOOL.", 520, size=64), IC('mosque', 'Fez', 1, dx=230, dy=100, at_word='mosque')],
   [IC('mosque', 'Fez', 1.4, dy=60), LB('AL-QARAWIYYIN', 'Fez', dy=110, size=56), dict(type='card', title='SUBJECTS', at_word='students', items=[['LAW', 'law'], ['GRAMMAR', 'grammar'], ['MATH', 'math'], ['ASTRONOMY', 'astronomy']], iy=-120),
    T('student', 'Fez', 1.1, dx=-220, dy=300, at_word='students', move=dict(to='Fez', dx=-80, dy=300, dur=2))],
   [IC('mosque', 'Fez', 1.4, dy=60), ST('GUINNESS: OLDEST', 'guinness', 560, color='#c09a1a', size=86), ST('STILL OPEN', 'still', 1250, color='#2a8a4a', size=96, rot=.06)],
   [RB('BOLOGNA · 1088', color='#2a5aa0'), EM('italy', '#4a7ac0', until=7), CI('Bologna', dy=70), IC('church', 'Bologna', 1.1, dx=-160, dy=140), T('prof', 'Bologna', 1.4, dx=150, dy=300, at_word='university', face='smug'),
    LB('"UNIVERSITAS"', 'Bologna', dy=-240, size=64, at_word='word')],
   [T('prof', 'Bologna', 2.0, dy=330, face='smug'), BU('A MOSQUE SCHOOL\nIS NOT A\nUNIVERSITY.', 520, size=64)],
   [EM('morocco', '#2f7a4a'), IC('mosque', 'Fez', 1.2, dy=60), dict(type='count', **{'from': 859, 'to': 1963}, prefix='', at_word='1963', y=1250, dur=1.4), ST('STATE UNIVERSITY', 'state', 560, color='#2a5aa0', size=84)],
   [EM('morocco', '#2f7a4a'), EM('italy', '#4a7ac0'), T('student', [3, 40], 2.0, dy=200, face='wide', sweat=True), BU("SO IT'S BOTH THE\nOLDEST, AND\nTHE NEWEST?", 520, size=62)],
   [VS('WHO HAD THE FIRST?', dict(label='MOROCCO', color='#2f7a4a', who='fatima'), dict(label='ITALY', color='#4a7ac0', who='prof'), 'morocco', 'italy')]]))

# ---------------------------------------------------------------- 5. Saladin vs Richard
EPS['crusade'] = dict(
 slug='saladin-vs-richard-who-won', bpm=112,
 CAST={'nar': NAR, 'sal': ('am_onyx', 1.0), 'rich': ('bm_daniel', 1.02)},
 LINES=[
  ('nar', "Who won the Third Crusade? Saladin, or Richard the Lionheart?", 0, 1.02),
  ('nar', "1187. Saladin crushes the crusaders at Hattin, then takes Jerusalem.", .25, 1.04),
  ('sal', "Mine now.", .15, 1.0),
  ('nar', "Europe panics. King Richard of England sails east with a huge army. 1191, he helps take Acre. Then he beats Saladin at Arsuf.", .3, 1.04),
  ('rich', "Jerusalem, I'm coming.", .15, 1.0),
  ('nar', "He marches toward Jerusalem. He gets about twelve miles away. Then he turns back. Twice.", .25, 1.04),
  ('nar', "Meanwhile, the weirdest war ever. When Richard gets sick, Saladin sends him fruit, chilled with mountain snow. When Richard's horse is killed, they send him two new ones.", .3, 1.04),
  ('rich', "Thanks, I guess?", .15, 1.0),
  ('nar', "Richard even offered his own sister as a bride for Saladin's brother. It never happened.", .25, 1.04),
  ('nar', "1192. They sign a truce. Jerusalem stays with Saladin. Christian pilgrims can visit. Richard goes home and never sees Jerusalem.", .3, 1.04),
  ('nar', "Richard won the battles. Saladin kept the city. So who really won? Saladin, or Richard?", .3, 1.0)],
 scenes=dict(proj=[35.5, 32], bbox=[25, 45, 25, 40],
  layers={'levant': ['world_2000.geojson', ['Israel', 'Palestine', 'West Bank', 'Lebanon', 'Jordan']]},
  cities={'Jerusalem': [35.2, 31.78], 'Acre': [35.08, 32.93], 'Hattin': [35.45, 32.8], 'Arsuf': [34.82, 32.2], 'Jaffa': [34.75, 32.05]},
  cast={'sal': dict(hat='turban', robe='#2f7a4a', beard='#2a1a10', prop='sword', pan=-.2), 'rich': dict(hat='helmet', robe='#c0302a', prop='sword', pan=.2)},
  cam=[[35.5, 32, 140], [35.4, 32.4, 230], [35.2, 31.8, 300], [35, 32.5, 220], [35, 32.3, 300], [35, 32, 260], [35, 32, 220], [35, 32, 300], [35, 32, 220], [35.2, 31.8, 260], [35.5, 32, 140]],
  amb=['wind', 'wind', 'crowd', 'sea', 'sea', 'desert', 'desert', 'desert', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='WHO WON THE THIRD CRUSADE?', l2='SALADIN OR RICHARD?'), T('sal', [35.2, 32.0], 1.4, dx=-200, face='smug'), T('rich', [35.2, 32.0], 1.4, dx=200, face='angry')],
   [RB('1187'), CI('Hattin'), CI('Jerusalem', dy=70), IC('fire', 'Hattin', 1, dy=-40, sfx='boom'), dict(type='shake', at_word='crushes'), dict(type='route', **{'from': 'Hattin', 'to': 'Jerusalem'}, dur=2.2, color='#2f7a4a', at_word='takes', icon='person', who='sal', s=.8)],
   [T('sal', 'Jerusalem', 2.0, dy=330, face='smug', prop='flag'), BU('MINE NOW.', 520, size=90)],
   [RB('1191', color='#c0302a'), CI('Acre'), CI('Arsuf'), dict(type='route', **{'from': [33.6, 34.2], 'to': 'Acre'}, dur=1.8, icon='ship', s=.6, color='#c0302a', at_word='sails'),
    ST('ACRE', 'acre', 560, color='#c0302a'), ST('ARSUF', 'arsuf', 1250, color='#c0302a', rot=.06)],
   [T('rich', 'Arsuf', 2.0, dy=330, face='smug', prop='flag'), BU("JERUSALEM,\nI'M COMING.", 520, size=76)],
   [CI('Jerusalem', dy=70), dict(type='route', **{'from': 'Jaffa', 'to': 'Jerusalem'}, dur=2.5, color='#c0302a', bend=-.1, at_word='marches'), LB('12 MILES', 'Jerusalem', dx=-150, dy=-100, size=56, at_word='twelve'),
    T('rich', 'Jaffa', 1.4, dy=250, at_word='turns', face='sad'), ST('TWICE', 'twice', 600, size=110)],
   [T('rich', 'Jaffa', 1.6, dx=-120, dy=300, face='sad', sweat=True), T('sal', 'Jerusalem', 1.4, dy=260, face='smug'), dict(type='route', **{'from': 'Jerusalem', 'to': 'Jaffa'}, dur=2, icon='cup', s=.5, at_word='sends', color='#2f7a4a'),
    IC('horse', 'Jaffa', .8, dx=140, dy=280, at_word='horse'), ST('ICE + FRUIT', 'fruit', 560, color='#2a6aa0', size=90)],
   [T('rich', 'Jaffa', 2.0, dy=330, face='wide'), BU('THANKS,\nI GUESS?', 520, size=80)],
   [T('rich', 'Jaffa', 1.5, dx=-180, dy=330, face='smug'), T('x', 'Jaffa', 1.5, dx=180, dy=330, hat='turban', robe='#4a8a6a', beard='#2a1a10', face='wide', at_word='brother', name="SALADIN'S BROTHER"),
    ST('NEVER HAPPENED', 'never', 600, size=86)],
   [RB('1192 · TRUCE'), EM('levant', '#2f7a4a', at_word='stays'), CI('Jerusalem', dy=70), IC('church', 'Jerusalem', .9, dx=-150, dy=120, at_word='pilgrims'), IC('mosque', 'Jerusalem', .9, dx=150, dy=120, at_word='stays'),
    dict(type='route', **{'from': 'Jaffa', 'to': [30, 36]}, dur=2.4, icon='ship', s=.5, color='#c0302a', at_word='home')],
   [VS('WHO REALLY WON?', dict(label='SALADIN', color='#2f7a4a', who='sal'), dict(label='RICHARD', color='#c0302a', who='rich'), 'saladin', 'richard')]]))

# ---------------------------------------------------------------- 6. Ain Jalut
EPS['mongols'] = dict(
 slug='who-stopped-the-mongols-ain-jalut', bpm=118,
 CAST={'nar': NAR, 'hulagu': ('am_fenrir', .95), 'qutuz': ('am_adam', 1.05), 'baybars': ('am_onyx', 1.0)},
 LINES=[
  ('nar', "The Mongols were unstoppable. So who stopped them?", 0, 1.02),
  ('nar', "1258. Hulagu, grandson of Genghis Khan, destroys Baghdad, the greatest city in the Muslim world, and kills the caliph.", .25, 1.04),
  ('nar', "Then Syria falls. Next stop, Egypt. He sends a message to the sultan of Egypt, Qutuz.", .25, 1.04),
  ('hulagu', "Surrender, or else.", .15, .95),
  ('nar', "Qutuz kills the messengers and hangs their heads on the gates of Cairo.", .25, 1.02),
  ('qutuz', "That's my answer.", .15, 1.0),
  ('nar', "But then, luck. The Great Khan dies far away in Asia. Hulagu pulls most of his army back home, and leaves a smaller force behind.", .3, 1.04),
  ('nar', "September 1260. Ain Jalut, in Palestine. The Mamluks fake a retreat, lure the Mongols into the hills, then hit them from every side.", .3, 1.04),
  ('nar', "The Mongol general is killed. Their first big defeat that stuck.", .25, 1.02),
  ('nar', "And the winner's reward? A few weeks later, his own commander Baybars kills Qutuz, and becomes sultan.", .3, 1.04),
  ('baybars', "Thanks for your service.", .15, 1.0),
  ('nar', "So who really stopped the Mongols? The Mamluks, or bad luck?", .3, 1.0)],
 scenes=dict(proj=[42, 32], bbox=[20, 110, 20, 55],
  layers={'ilkhan': ['world_1279.geojson', ['Ilkhanate']], 'mamluk': ['world_1279.geojson', ['Mamluke Sultanate']]},
  cities={'Baghdad': [44.4, 33.3], 'Cairo': [31.24, 30.04], 'Damascus': [36.3, 33.5], 'Ain Jalut': [35.35, 32.55], 'Karakorum': [102.8, 47.2]},
  cast={'hulagu': dict(hat='mongol', robe='#7a4a22', beard='#2a1a10', pan=.2), 'qutuz': dict(hat='mamluk', robe='#d6a23a', beard='#2a1a10', prop='sword', pan=-.2),
        'baybars': dict(hat='mamluk', robe='#3a5a9a', beard='#5a3a1a', prop='sword', pan=.15)},
  cam=[[60, 38, 18], [44.4, 33.3, 120], [36, 32, 60], [44.4, 33.3, 150], [31.24, 30.04, 130], [31.24, 30.04, 150], [70, 40, 16], [35.35, 32.55, 160], [35.35, 32.55, 140], [31.24, 30.04, 140], [31.24, 30.04, 150], [40, 33, 40]],
  amb=['wind', 'fire', 'wind', 'wind', 'crowd', 'crowd', 'wind', 'wind', 'wind', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='THE MONGOLS WERE UNSTOPPABLE.', l2='SO WHO STOPPED THEM?'), EM('ilkhan', '#7a4a22', reveal=2.5, **{'from': 'Karakorum'}), T('hulagu', [45, 38], 1.6, face='angry')],
   [RB('BAGHDAD · 1258'), EM('ilkhan', '#7a4a22', until=6), CI('Baghdad'), IC('fire', 'Baghdad', 1.4, dy=40, at_word='destroys', sfx='fire_whoosh'), dict(type='shake', at_word='destroys'),
    T('hulagu', 'Baghdad', 1.4, dx=-200, dy=300, at_word='hulagu', name='HULAGU'), ST('CALIPH KILLED', 'kills', 600, size=90)],
   [CI('Damascus'), CI('Cairo', dy=70), EM('mamluk', '#d6a23a', at_word='egypt', until=9), ST('SYRIA FALLS', 'syria', 560, size=90), dict(type='route', **{'from': 'Baghdad', 'to': 'Cairo'}, dur=2.5, icon='scroll', s=.5, at_word='sends')],
   [T('hulagu', 'Baghdad', 2.0, dy=330, face='angry'), BU('SURRENDER,\nOR ELSE.', 520, size=84)],
   [CI('Cairo', dy=70), IC('castle', 'Cairo', 1.4, dy=60), T('qutuz', 'Cairo', 1.3, dx=-210, dy=300, face='angry', name='QUTUZ'), ST('MESSAGE RECEIVED', 'heads', 600, size=80)],
   [T('qutuz', 'Cairo', 2.0, dy=330, face='smug'), BU("THAT'S MY\nANSWER.", 520, size=86)],
   [EM('ilkhan', '#7a4a22'), CI('Karakorum'), IC('skull', 'Karakorum', 1.2, dy=-40, at_word='dies'), ST('THE GREAT KHAN DIES', 'dies', 560, size=74),
    dict(type='route', **{'from': [40, 34], 'to': [60, 40]}, dur=2.2, icon='horse', s=.6, color='#7a4a22', at_word='pulls')],
   [RB('AIN JALUT · 1260'), CI('Ain Jalut', dy=80), T('x', 'Ain Jalut', 1.3, dx=-230, dy=260, hat='mamluk', robe='#d6a23a', beard='#2a1a10', prop='sword', at_word='mamluks', move=dict(at_word='retreat', dx=-330, dy=380, dur=1.2)),
    T('hulagu', 'Ain Jalut', 1.2, dx=230, dy=250, at_word='lure', move=dict(to='Ain Jalut', dx=0, dy=260, dur=1.6)), IC('arrow', 'Ain Jalut', 1, dx=-160, dy=60, at_word='hit'), IC('arrow', 'Ain Jalut', 1, dx=160, dy=40, at_word='side'),
    dict(type='shake', at_word='hit')],
   [EM('mamluk', '#d6a23a', reveal=1.5, **{'from': 'Ain Jalut'}), CI('Ain Jalut', dy=80), ST('MONGOLS DEFEATED', 'killed', 560, color='#2a8a4a', size=84), T('qutuz', 'Ain Jalut', 1.6, dy=320, face='happy', prop='flag', bob=None)],
   [T('qutuz', 'Cairo', 1.5, dx=-180, dy=320, face='happy'), T('baybars', 'Cairo', 1.5, dx=180, dy=320, at_word='baybars', face='smug', name='BAYBARS'), ST('BETRAYED', 'kills', 600, size=110), dict(type='shake', at_word='kills')],
   [T('baybars', 'Cairo', 2.0, dy=330, face='smug', prop='flag'), BU('THANKS FOR\nYOUR SERVICE.', 520, size=76)],
   [VS('WHO STOPPED THE MONGOLS?', dict(label='MAMLUKS', color='#d6a23a', who='qutuz'), dict(label='BAD LUCK', color='#6a5a8a', who='hulagu'), 'mamluks', 'luck')]]))

# ---------------------------------------------------------------- 7. Camera / Ibn al-Haytham
EPS['camera'] = dict(
 slug='who-invented-the-camera-ibn-al-haytham', bpm=100,
 CAST={'nar': NAR, 'ibn': ('am_echo', 1.08), 'caliph': ('am_onyx', .98)},
 LINES=[
  ('nar', "Did a man faking madness invent the camera?", 0, 1.02),
  ('nar', "Around 1010, Cairo. A scientist from Basra, Ibn al-Haytham, brags he can control the floods of the Nile.", .25, 1.04),
  ('nar', "The caliph, al-Hakim, a ruler famous for being unpredictable, says great. Do it.", .25, 1.04),
  ('caliph', "Go fix my river.", .15, .98),
  ('nar', "He travels up the Nile, and realizes it's impossible. Failing this caliph could cost his head. So, the story goes, he acts insane.", .3, 1.04),
  ('ibn', "I am a teapot.", .15, 1.05),
  ('nar', "It works. He's locked in his house for about ten years. And in that dark room, he studies light.", .3, 1.04),
  ('nar', "A tiny hole in the wall throws an upside down picture of the outside world. A camera obscura. Camera literally means room.", .3, 1.04),
  ('nar', "His Book of Optics proves we see because light comes into our eyes, not out of them. And he tested it with experiments.", .3, 1.04),
  ('ibn', "Being crazy was the smartest thing I did.", .15, 1.0),
  ('nar', "Chinese and Greek thinkers noticed pinhole images centuries earlier. So who started the camera? Ibn al-Haytham, or the ancients?", .3, 1.0)],
 scenes=dict(proj=[36, 28], bbox=[20, 55, 15, 40],
  layers={'fatimid': ['world_1000.geojson', ['Fatimid Caliphate']], 'buyid': ['world_1000.geojson', ['Buwayhid Emirates']]},
  cities={'Cairo': [31.24, 30.04], 'Basra': [47.8, 30.5], 'Aswan': [32.9, 24.09]},
  cast={'ibn': dict(hat='scholar', robe='#4a6a9a', beard='#5a4a3a', pan=-.15), 'caliph': dict(hat='turban', robe='#7a2a8a', beard='#1a1a1a', pan=.2), 'ancient': dict(hat=None, robe='#f0ece0', beard='#bbb')},
  cam=[[38, 28, 50], [38, 29, 70], [31.24, 30.04, 150], [31.24, 30.04, 160], [32, 27, 90], [31.24, 30.04, 160], [31.24, 30.04, 150], [31.24, 30.04, 150], [31.24, 30.04, 130], [31.24, 30.04, 160], [36, 28, 50]],
  amb=['wind', 'crowd', 'crowd', 'crowd', 'shore', 'crowd', 'night', 'night', 'wind', 'wind', None],
  lines=[
   [dict(type='title', l1='DID A MAN FAKING MADNESS', l2='INVENT THE CAMERA?'), T('ibn', [33, 29], 1.6, face='wide', vib=True), IC('box', [40, 28], .9)],
   [RB('CAIRO · ~1010'), EM('fatimid', '#2f7a4a', until=9), CI('Basra'), CI('Cairo', dy=70), dict(type='route', **{'from': 'Basra', 'to': 'Cairo'}, dur=2.5, icon='person', who='ibn', s=.8), ST('"I CAN FIX THE NILE"', 'brags', 1250, size=72)],
   [IC('castle', 'Cairo', 1.3, dy=60), T('caliph', 'Cairo', 1.5, dx=170, dy=300, at_word='caliph', name='AL-HAKIM', face='smug'), ST('UNPREDICTABLE', 'unpredictable', 560, size=80)],
   [T('caliph', 'Cairo', 2.0, dy=330, face='smug'), BU('GO FIX\nMY RIVER.', 520, size=84)],
   [CI('Cairo'), CI('Aswan', dy=70), dict(type='route', **{'from': 'Cairo', 'to': 'Aswan'}, dur=3, icon='ship', s=.55, color='#2a6aa0', bend=.05), ST('IMPOSSIBLE', 'impossible', 600, size=100), IC('skull', 'Aswan', .8, dx=200, dy=120, at_word='head')],
   [T('ibn', 'Cairo', 2.1, dy=330, face='wide', vib=True, sparkle=True), BU('I AM A\nTEAPOT.', 520, size=92)],
   [dict(type='night'), IC('castle', 'Cairo', 1.2, dy=60), dict(type='count', **{'from': 0, 'to': 10}, suffix=' YEARS', at_word='ten', y=1250, dur=1.2), ST('HOUSE ARREST', 'locked', 560, size=84)],
   [dict(type='dim', a=.55), dict(type='magnifier', kind='box', screen=[540, 900], r=330, s=1.8), LB('CAMERA = ROOM', [31.24, 30.04], dy=-520, size=72, at_word='camera')],
   [dict(type='card', title='BOOK OF OPTICS', icon='book', at_word='book', items=[['LIGHT GOES INTO', 'proves'], ['YOUR EYES', 'eyes'], ['PROVEN BY TESTS', 'tested']], iy=40)],
   [T('ibn', 'Cairo', 2.0, dy=330, face='smug', prop='lens'), BU('BEING CRAZY WAS\nTHE SMARTEST\nTHING I DID.', 520, size=62)],
   [VS('WHO STARTED THE CAMERA?', dict(label='IBN AL-HAYTHAM', color='#2f7a4a', who='ibn', size=48), dict(label='THE ANCIENTS', color='#8a6a3a', who='ancient', size=56), 'ibn', 'ancients')]]))

# ---------------------------------------------------------------- 8. Algebra
EPS['algebra'] = dict(
 slug='who-invented-algebra-greeks-or-baghdad', bpm=106,
 CAST={'nar': NAR, 'khw': ('am_echo', 1.05), 'kid': ('am_puck', 1.35), 'dio': ('bm_fable', 1.08)},
 LINES=[
  ('nar', "Hate algebra? Who do you blame, Baghdad, or Greece?", 0, 1.02),
  ('nar', "Around 820, Baghdad's House of Wisdom is a giant library where scholars translate Greek, Persian and Indian books.", .25, 1.04),
  ('nar', "Its star is a Persian scholar, al-Khwarizmi. He writes a book on solving equations, step by step, so anyone can use it.", .3, 1.04),
  ('nar', "Its title has the word al-jabr. In Latin, it becomes algebra.", .25, 1.02),
  ('kid', "So he's the reason I have homework?", .15, 1.05),
  ('khw', "You're welcome.", .15, 1.0),
  ('nar', "And his own name, al-Khwarizmi, turned into the word algorithm. Every app on your phone runs on his name.", .3, 1.04),
  ('nar', "But wait. Almost six hundred years earlier in Alexandria, a Greek named Diophantus wrote a book full of equations, with symbols for unknowns.", .3, 1.04),
  ('dio', "I was here first.", .15, 1.0),
  ('nar', "Some historians call Diophantus the father of algebra. Others say al-Khwarizmi made it a real subject.", .25, 1.04),
  ('nar', "So who's the true father of algebra? Al-Khwarizmi, or Diophantus?", .3, 1.0)],
 scenes=dict(proj=[42, 33], bbox=[15, 70, 20, 50],
  layers={'abbasid': ['world_800.geojson', ['Abbasid Caliphate']], 'roman': ['world_200.geojson', ['Roman Empire']]},
  cities={'Baghdad': [44.4, 33.3], 'Alexandria': [29.92, 31.2], 'Khwarazm': [60.36, 41.38]},
  cast={'khw': dict(hat='scholar', robe='#2f7a4a', beard='#3a2414', prop='book', pan=-.15), 'kid': dict(hat='kufi', cap='#4a8ac0', robe='#e0a03a', pan=.2),
        'dio': dict(hat=None, robe='#f0ece0', beard='#bbb', prop='scroll', pan=.2)},
  cam=[[40, 33, 50], [44.4, 33.3, 120], [50, 36, 60], [44.4, 33.3, 140], [44.4, 33.3, 160], [44.4, 33.3, 160], [44.4, 33.3, 120], [29.9, 31.2, 130], [29.9, 31.2, 160], [37, 32, 60], [37, 32, 50]],
  amb=['crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'sea', 'sea', 'wind', None],
  lines=[
   [dict(type='title', l1='HATE ALGEBRA?', l2='BAGHDAD OR GREECE?'), LB('x² + 10x = 39', [40, 32], size=90, screen=[540, 560]), T('kid', [40, 32], 1.6, dy=320, face='sad', sweat=True)],
   [RB('BAGHDAD · ~820'), EM('abbasid', '#2f7a4a', until=7), CI('Baghdad', dy=70), IC('uni', 'Baghdad', 1.3, dy=40, at_word='house', name='HOUSE OF WISDOM'),
    dict(type='card', title='TRANSLATED', at_word='translate', upto='indian', items=[['GREEK', 'greek'], ['PERSIAN', 'persian'], ['INDIAN', 'indian']], iy=-80)],
   [CI('Khwarazm'), CI('Baghdad', dy=70), dict(type='route', **{'from': 'Khwarazm', 'to': 'Baghdad'}, dur=2, icon='person', who='khw', s=.8), ST('STEP BY STEP', 'step', 1250, size=90)],
   [dict(type='card', title='AL-JABR', icon='book', at_word='title', items=[['AL-JABR', 'jabr'], ['↓', 'latin'], ['ALGEBRA', 'algebra', 90]], iy=60)],
   [T('kid', 'Baghdad', 2.0, dy=330, face='angry', vib=True), BU("SO HE'S THE\nREASON I HAVE\nHOMEWORK?", 520, size=64)],
   [T('khw', 'Baghdad', 2.0, dy=330, face='smug'), BU("YOU'RE\nWELCOME.", 520, size=86)],
   [T('khw', 'Baghdad', 1.6, dy=330, face='smug'), ST('AL-KHWARIZMI', 'name', 560, color='#2f7a4a', size=80), ST('ALGORITHM', 'algorithm', 1250, color='#2a5aa0', size=96, rot=.06)],
   [RB('ALEXANDRIA · ~250 AD', color='#2a5aa0'), EM('roman', '#7a6aa0', until=10), CI('Alexandria', dy=70), T('dio', 'Alexandria', 1.5, dy=300, at_word='diophantus', name='DIOPHANTUS'),
    dict(type='count', **{'from': 0, 'to': 570}, prefix='~', suffix=' YEARS EARLIER', at_word='almost', y=560, size=86, dur=1.4)],
   [T('dio', 'Alexandria', 2.0, dy=330, face='smug'), BU('I WAS\nHERE FIRST.', 520, size=84)],
   [EM('abbasid', '#2f7a4a'), T('dio', 'Alexandria', 1.7, screen=[300, 1180], face='smug'), T('khw', 'Baghdad', 1.7, screen=[780, 1180], face='smug'), ST('FATHER?', 'father', 600, size=110)],
   [VS('FATHER OF ALGEBRA?', dict(label='AL-KHWARIZMI', color='#2f7a4a', who='khw', size=52), dict(label='DIOPHANTUS', color='#2a5aa0', who='dio', size=56), 'al', 'diophantus')]]))

# ---------------------------------------------------------------- 9. Arabian Nights / Aladdin
EPS['aladdin'] = dict(
 slug='aladdin-was-never-in-the-arabian-nights', bpm=110,
 CAST={'nar': NAR, 'shah': ('am_onyx', .98), 'sch': ('af_heart', 1.06), 'hanna': ('am_echo', 1.12), 'galland': ('bm_lewis', 1.05)},
 LINES=[
  ('nar', "Aladdin was never in the original Arabian Nights. So whose stories are they?", 0, 1.02),
  ('nar', "The frame story: a king marries a new wife every night, and has her killed in the morning. Until Scheherazade.", .25, 1.04),
  ('sch', "Want to hear a story? I'll finish it tomorrow.", .15, 1.0),
  ('shah', "Fine. One more night.", .15, .98),
  ('nar', "She keeps him hooked for a thousand and one nights.", .2, 1.02),
  ('nar', "The book itself likely started in Persia, as A Thousand Tales. In Baghdad it was translated into Arabic, and grew into the Arabian Nights.", .3, 1.04),
  ('nar', "Then, around 1709, in Paris, a Frenchman named Antoine Galland is translating it. And he runs out of stories.", .3, 1.04),
  ('galland', "I need more stories.", .15, 1.0),
  ('nar', "A young Syrian traveler from Aleppo, Hanna Diyab, tells him new ones. Including Aladdin, and Ali Baba.", .3, 1.04),
  ('hanna', "Oh, I've got stories.", .15, 1.05),
  ('nar', "No older Arabic text of either one has ever been found. And the original Aladdin? It's set in China.", .3, 1.04),
  ('nar', "So who owns the Arabian Nights? Persia, or the Arabs? And Aladdin? A Syrian, in Paris.", .3, 1.0)],
 scenes=dict(proj=[30, 38], bbox=[-10, 125, 15, 55],
  layers={'sasan': ['world_600.geojson', ['Sasanian Empire']], 'abbasid': ['world_800.geojson', ['Abbasid Caliphate']], 'france': ['world_2000.geojson', ['France']], 'china': ['world_2000.geojson', ['China']]},
  cities={'Baghdad': [44.4, 33.3], 'Paris': [2.35, 48.86], 'Aleppo': [37.16, 36.2], 'Ctesiphon': [44.58, 33.09], 'China': [104, 34]},
  cast={'shah': dict(hat='crown', robe='#7a2a2a', beard='#1a1a1a', pan=.2), 'sch': dict(hat='veil', veil='#7a3a9a', robe='#7a3a9a', skin='#c89a6a', pan=-.2),
        'hanna': dict(hat='kufi', cap='#d6a23a', robe='#4a6a3a', skin='#c89a6a', pan=-.1), 'galland': dict(hat='hat', robe='#2a3a6a', pan=.2)},
  cam=[[30, 38, 26], [44.5, 33.2, 150], [44.5, 33.2, 160], [44.5, 33.2, 160], [44.5, 33.2, 130], [48, 34, 60], [2.35, 48.86, 130], [2.35, 48.86, 160], [20, 43, 40], [2.35, 48.86, 160], [60, 38, 22], [40, 38, 30]],
  amb=['wind', 'night', 'night', 'night', 'night', 'crowd', 'crowd', 'crowd', 'wind', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='ALADDIN WAS NEVER IN', l2='THE ORIGINAL ARABIAN NIGHTS'), T('x', [30, 40], 1.6, hat='kufi', cap='#3a6a9a', robe='#6a4a2a', face='wide'), IC('cup', [40, 38], 1.1)],
   [dict(type='night'), EM('sasan', '#2a5aa0', until=5), IC('castle', 'Ctesiphon', 1.3, dy=60), T('shah', 'Ctesiphon', 1.5, dx=-170, dy=300, face='angry'), IC('skull', 'Ctesiphon', .9, dx=180, dy=200, at_word='killed'),
    T('sch', 'Ctesiphon', 1.5, dx=170, dy=300, at_word='scheherazade', name='SCHEHERAZADE', face='smug')],
   [dict(type='night'), T('sch', 'Ctesiphon', 2.0, dy=330, face='smug', prop='book'), BU("WANT TO HEAR\nA STORY? I'LL\nFINISH IT TOMORROW.", 520, size=58)],
   [dict(type='night'), T('shah', 'Ctesiphon', 2.0, dy=330, face='sad'), BU('FINE. ONE\nMORE NIGHT.', 520, size=78)],
   [dict(type='night'), T('sch', 'Ctesiphon', 1.6, dx=-130, dy=330, face='smug'), T('shah', 'Ctesiphon', 1.6, dx=170, dy=330, face='wide'), dict(type='count', **{'from': 1, 'to': 1001}, suffix=' NIGHTS', y=560, size=100, dur=1.8)],
   [EM('sasan', '#2a5aa0', reveal=1.5, **{'from': 'Ctesiphon'}), LB('PERSIA', [52, 32], size=70), EM('abbasid', '#2f7a4a', at_word='baghdad', reveal=2, **{'from': 'Baghdad'}), CI('Baghdad', dy=70),
    dict(type='card', title='THE BOOK', at_word='thousand', upto='baghdad', items=[['"A THOUSAND TALES"', 'thousand']]), ST('ARABIC', 'arabic', 1250, color='#2f7a4a', size=96)],
   [RB('PARIS · ~1709', color='#2a3a6a'), EM('france', '#4a6ac0', until=10), CI('Paris', dy=70), T('galland', 'Paris', 1.5, dy=300, at_word='antoine', name='ANTOINE GALLAND', prop='book'), ST('OUT OF STORIES', 'runs', 600, size=84)],
   [T('galland', 'Paris', 2.0, dy=330, face='sad', sweat=True), BU('I NEED MORE\nSTORIES.', 520, size=80)],
   [CI('Aleppo'), CI('Paris', dy=70), dict(type='route', **{'from': 'Aleppo', 'to': 'Paris'}, dur=3, icon='person', who='hanna', s=.8), LB('HANNA DIYAB', 'Aleppo', dy=90, size=44, at_word='hanna'),
    ST('ALADDIN', 'aladdin', 560, color='#7a3a9a', size=96), ST('ALI BABA', 'ali', 1250, color='#c09a1a', size=96, rot=.06)],
   [T('hanna', 'Paris', 2.0, dy=330, face='smug', sparkle=True), BU("OH, I'VE GOT\nSTORIES.", 520, size=80)],
   [EM('china', '#c0302a', at_word='china'), CI('China', dy=60, at_word='china'), dict(type='card', title='OLDER ARABIC TEXT?', at_word='no', upto='original', big='NONE FOUND', bcolor='#c0302a'),
    T('x', 'China', 1.3, dy=260, hat='kufi', cap='#3a6a9a', robe='#6a4a2a', at_word='china', name='ALADDIN', face='wide')],
   [VS('WHO OWNS THE NIGHTS?', dict(label='PERSIA', color='#2a5aa0', who='shah'), dict(label='ARABS', color='#2f7a4a', who='sch'), 'persia', 'arabs')]]))

for name, e in EPS.items():
    d = W + 'h_' + name; os.makedirs(d, exist_ok=True)
    with open(d + '/spec.py', 'w') as f:
        f.write('CAST=' + repr(e['CAST']) + '\nLINES=[\n')
        for l in e['LINES']: f.write(repr((l[0], l[1], l[2], l[3], None)) + ',\n')
        f.write(']\nHUMAN=["nar"]\n')
    sc = dict(e['scenes']); sc['slug'] = e['slug']; sc['bpm'] = e['bpm']
    assert len(sc['lines']) == len(e['LINES']) == len(sc['cam']) == len(sc['amb']), (name, len(sc['lines']), len(e['LINES']), len(sc['cam']), len(sc['amb']))
    json.dump(sc, open(d + '/scenes.json', 'w'), indent=0)
    print(name, len(e['LINES']), 'lines', sum(len(l[1].split()) for l in e['LINES']), 'words')
