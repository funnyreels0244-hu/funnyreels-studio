"""Week of Dec 7: Thu Dec 10 batch."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

EPS['hospital'] = dict(
 slug='who-invented-the-hospital-baghdad-or-rome', bpm=104,
 CAST={'nar': NAR, 'roman': ('bm_lewis', 1.06), 'razi': ('am_echo', 1.04)},
 LINES=[
  ('nar', "Who invented the hospital as we know it? Rome, or Baghdad?", 0, 1.02),
  ('nar', "The Romans had military hospitals called valetudinaria. But they were for soldiers, not regular people.", .25, 1.04),
  ('roman', "Sorry. Soldiers only.", .15, 1.06),
  ('nar', "Around 370 AD, a bishop named Basil builds a big charity hospital in Caesarea, in what's now Turkey.", .25, 1.04),
  ('nar', "Then around 805, in Baghdad, the court of Harun al-Rashid sets up the first documented general hospital. A bimaristan.", .3, 1.04),
  ('nar', "Rich or poor, man or woman, local or foreigner. Everyone gets treated, for free.", .25, 1.04),
  ('nar', "Separate wards, pharmacies, medical students, patient records. Soon Damascus and Cairo build their own.", .25, 1.04),
  ('nar', "The story goes, when al-Razi had to pick a spot for a new Baghdad hospital, he hung raw meat around the city, and chose where it rotted slowest.", .3, 1.04),
  ('razi', "Cleanest air. Science.", .15, 1.04),
  ('nar', "So Rome had hospitals for soldiers, and Basil built an early one. But big free hospitals for everyone, with wards and teaching? That's Baghdad.", .3, 1.04),
  ('nar', "So who invented the hospital? Rome, or Baghdad?", .3, 1.0)],
 scenes=dict(proj=[30, 37], bbox=[5, 55, 25, 48],
  layers={'italy': ['world_2000.geojson', ['Italy']], 'turkey': ['world_2000.geojson', ['Turkey']], 'iraq': ['world_2000.geojson', ['Iraq']], 'abbasid': ['world_900.geojson', ['Abbasid Caliphate']]},
  cities={'Rome': [12.5, 41.9], 'Caesarea': [35.48, 38.72], 'Baghdad': [44.36, 33.31], 'Damascus': [36.29, 33.51], 'Cairo': [31.24, 30.04]},
  cast={'roman': dict(hat='helmet', robe='#c0302a', pan=-.1), 'razi': dict(hat='turban', robe='#2a5aa0', beard='#2a1a0a', skin='#c89a6a', pan=.1),
        'basil': dict(hat='hood', robe='#7a4a22', beard='#c8c8c8'), 'doc': dict(hat='turban', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a')},
  cam=[[30, 37, 24], [12.5, 41.9, 90], [12.5, 41.9, 110], [35.5, 38.7, 90], [44.4, 33.3, 90], [44.4, 33.3, 100], [38, 32, 50], [44.4, 33.3, 100], [44.4, 33.3, 110], [30, 37, 26], [30, 37, 24]],
  amb=['crowd', 'crowd', 'crowd', 'wind', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED', l2='THE HOSPITAL?'), T('roman', [12, 42], 1.4, screen=[330, 1050], face='smug'), T('doc', [44, 33], 1.4, screen=[750, 1050], face='smug')],
   [RB('ROME', color='#c0302a'), EM('italy', '#c0302a'), CI('Rome', dy=70), T('roman', 'Rome', 1.5, screen=[540, 1080], at_word='romans'), ST('VALETUDINARIA', 'valetudinaria', 560, color='#c0302a', size=80),
    ST('SOLDIERS ONLY', 'soldiers', 1300, color='#7a2a1e', size=100)],
   [T('roman', 'Rome', 2.0, screen=[540, 1080], face='smug'), BU('SORRY.\nSOLDIERS ONLY.', 520, size=100)],
   [RB('~370 AD', color='#a07a1a'), EM('turkey', '#a07a1a'), CI('Caesarea', dy=70), T('basil', 'Caesarea', 1.5, screen=[540, 1080], at_word='basil', name='BASIL'), ST('CHARITY HOSPITAL', 'charity', 1300, color='#a07a1a', size=90)],
   [RB('BAGHDAD · ~805', color='#2f7a4a'), EM('abbasid', '#2f7a4a'), CI('Baghdad', dy=70), IC('dome', 'Baghdad', 1.4, dy=150, at_word='hospital'), ST('BIMARISTAN', 'bimaristan', 1300, color='#2f7a4a', size=110)],
   [T('doc', 'Baghdad', 1.6, screen=[540, 1080], face='smug'), ST('RICH OR POOR', 'rich', 560, color='#2a5aa0', size=80), ST('EVERYONE', 'everyone', 760, color='#2f7a4a', size=100), ST('FREE', 'free', 1300, color='#c0302a', size=140)],
   [CI('Damascus', at_word='damascus'), CI('Cairo', at_word='cairo'), dict(type='card', title='INSIDE', icon='book', items=[['WARDS', 'wards'], ['PHARMACY', 'pharmacies'], ['STUDENTS', 'students'], ['RECORDS', 'records']], iy=1000)],
   [LB('THE STORY GOES', 'Baghdad', dy=-200, size=50), T('razi', 'Baghdad', 1.5, screen=[540, 1080], at_word='razi', name='AL-RAZI'), ST('RAW MEAT TEST', 'meat', 1300, color='#c0302a', size=90)],
   [T('razi', 'Baghdad', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('CLEANEST AIR.\nSCIENCE.', 520, size=100)],
   [ST('ROME: SOLDIERS', 'soldiers', 560, color='#c0302a', size=80), ST('BAGHDAD: EVERYONE, FREE', 'baghdad', 1300, color='#2f7a4a', size=70)],
   [VS('WHO INVENTED THE HOSPITAL?', dict(label='ROME', color='#c0302a', who='roman'), dict(label='BAGHDAD', color='#2f7a4a', who='doc'), 'rome', 'baghdad')]]))

EPS['papermoney'] = dict(
 slug='who-invented-paper-money-china-or-europe', bpm=110,
 CAST={'nar': NAR, 'merchant': ('am_puck', 1.12), 'polo': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Who invented paper money? China, or Europe?", 0, 1.02),
  ('nar', "China, the 1000s. In Sichuan, people pay with iron coins. A thousand of them weighs about as much as a small child.", .25, 1.04),
  ('merchant', "My back. My back!", .15, 1.12),
  ('nar', "So merchants start handing out paper receipts instead, called jiaozi. You carry paper, and swap it for coins later.", .25, 1.04),
  ('nar', "1024. The Song government takes over and prints official paper money. The world's first government banknotes.", .3, 1.04),
  ('nar', "Later, under the Mongols, Marco Polo can't believe it. People buying stuff with pieces of paper.", .25, 1.04),
  ('polo', "They pay with paper. Paper!", .15, 1.08),
  ('nar', "Back home in Europe, a lot of people didn't believe him.", .25, 1.04),
  ('nar', "Europe's first banknotes? Sweden, 1661, from the Stockholm bank. It printed too much, and went bust within a few years.", .3, 1.04),
  ('nar', "So China printed paper money more than six hundred years before Europe.", .25, 1.04),
  ('nar', "So who invented paper money? China, or Europe?", .3, 1.0)],
 scenes=dict(proj=[65, 42], bbox=[0, 125, 20, 65],
  layers={'china': ['world_2000.geojson', ['China']], 'sweden': ['world_2000.geojson', ['Sweden']], 'italy': ['world_2000.geojson', ['Italy']]},
  cities={'Chengdu': [104.07, 30.67], 'Kaifeng': [114.3, 34.8], 'Venice': [12.33, 45.44], 'Stockholm': [18.07, 59.33], 'Beijing': [116.4, 39.9]},
  cast={'merchant': dict(hat='scholar', robe='#c0302a', pan=-.1), 'polo': dict(hat='hat', robe='#7a2a2a', pan=.1), 'swede': dict(hat='hat', robe='#2a5aa0', beard='#c8a050')},
  cam=[[65, 42, 18], [104, 30.7, 90], [104, 30.7, 110], [104, 30.7, 90], [114.3, 34.8, 80], [116.4, 39.9, 80], [116.4, 39.9, 110], [12.3, 45.4, 90], [18.1, 59.3, 90], [65, 45, 20], [65, 42, 18]],
  amb=['crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'shore', 'shore', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED PAPER MONEY?', l2='CHINA OR EUROPE?'), T('merchant', [104, 30], 1.4, screen=[330, 1050], face='smug'), T('swede', [18, 59], 1.4, screen=[750, 1050], face='smug')],
   [RB('SICHUAN · 1000s', color='#c0302a'), EM('china', '#c0302a'), CI('Chengdu', dy=70), T('merchant', 'Chengdu', 1.5, screen=[540, 1080], at_word='iron', face='sad', sweat=True),
    ST('IRON COINS', 'iron', 560, color='#7a4a22', size=100), ST('HEAVY', 'weighs', 1300, color='#7a2a1e', size=120)],
   [T('merchant', 'Chengdu', 2.0, screen=[540, 1080], face='wide', sweat=True), BU('MY BACK.\nMY BACK!', 520, size=110)],
   [ST('PAPER RECEIPTS', 'receipts', 560, color='#a07a1a', size=90), ST('JIAOZI', 'jiaozi', 1300, color='#c0302a', size=130), T('merchant', 'Chengdu', 1.5, screen=[540, 1080], face='smug')],
   [RB('1024', color='#c0302a'), CI('Kaifeng', dy=70), dict(type='card', title='SONG GOVERNMENT', icon='box', big='FIRST BANKNOTES', bigy=170, bcolor='#c0302a')],
   [CI('Beijing', dy=70), T('polo', 'Beijing', 1.5, screen=[540, 1080], at_word='polo', name='MARCO POLO', face='wide'), ST('PAPER = MONEY?', 'paper', 1300, color='#a07a1a', size=100)],
   [T('polo', 'Beijing', 2.0, screen=[540, 1080], face='wide', sparkle=True), BU('THEY PAY WITH\nPAPER. PAPER!', 520, size=90)],
   [EM('italy', '#2a5aa0'), CI('Venice', dy=70), ST('NOBODY BELIEVED HIM', 'believe', 1300, color='#7a2a1e', size=80)],
   [RB('1661', color='#2a5aa0'), EM('sweden', '#2a5aa0'), CI('Stockholm', dy=70), T('swede', 'Stockholm', 1.5, screen=[540, 1080], at_word='sweden', face='smug'), ST('WENT BUST', 'bust', 1300, color='#7a2a1e', size=110)],
   [dict(type='count', **{'from': 0, 'to': 600}, suffix='+ YEARS', y=560, size=110, at_word='six', dur=1.2), ST('CHINA FIRST', 'china', 1300, color='#c0302a', size=110)],
   [VS('WHO INVENTED PAPER MONEY?', dict(label='CHINA', color='#c0302a', who='merchant'), dict(label='EUROPE', color='#2a5aa0', who='swede'), 'china', 'europe')]]))

EPS['fork'] = dict(
 slug='who-invented-the-fork-byzantines-or-italy', bpm=110,
 CAST={'nar': NAR, 'maria': ('af_bella', 1.08), 'damian': ('bm_george', .98)},
 LINES=[
  ('nar', "Who invented the fork? The Byzantines, or Italy?", 0, 1.02),
  ('nar', "For most of history, people in Europe eat with a knife, a spoon, and their hands.", .25, 1.04),
  ('nar', "But in the Byzantine Empire, rich people in Constantinople are already using little table forks, centuries earlier.", .25, 1.04),
  ('nar', "1004. A Byzantine noblewoman, Maria Argyropoulina, marries the son of the Doge of Venice. At the wedding feast, she eats with a golden fork.", .3, 1.04),
  ('maria', "What? It's cleaner.", .15, 1.08),
  ('nar', "Venice is shocked. A churchman, Peter Damian, later calls it vanity. God gave you fingers.", .25, 1.04),
  ('damian', "God gave you fingers!", .15, .98),
  ('nar', "But Italy slowly comes around. By the 1300s and 1400s, forks are spreading in Italy. Pasta probably helped.", .3, 1.04),
  ('nar', "Then forks spread to France, and finally to England in the 1600s, where people still made fun of them.", .25, 1.04),
  ('maria', "Told you.", .15, 1.08),
  ('nar', "So who invented the fork? The Byzantines, or Italy?", .3, 1.0)],
 scenes=dict(proj=[20, 42], bbox=[-5, 40, 30, 55],
  layers={'byz': ['world_1000.geojson', ['Byzantine Empire']], 'italy': ['world_2000.geojson', ['Italy']], 'france': ['world_2000.geojson', ['France']], 'uk': ['world_2000.geojson', ['United Kingdom']]},
  cities={'Constantinople': [28.98, 41.01], 'Venice': [12.33, 45.44], 'Paris': [2.35, 48.86], 'London': [-0.12, 51.5]},
  cast={'maria': dict(hat='queen', robe='#7a2aa0', skin='#f0c8a0', hair='#3a2414', pan=-.1), 'damian': dict(hat='hood', robe='#7a4a22', beard='#c8c8c8', pan=.1)},
  cam=[[20, 42, 26], [10, 46, 40], [29, 41, 90], [12.3, 45.4, 90], [12.3, 45.4, 110], [12.3, 45.4, 90], [12.3, 45.4, 110], [12.5, 43, 70], [5, 48, 40], [12.3, 45.4, 110], [20, 42, 26]],
  amb=['crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'wind', 'crowd', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED THE FORK?', l2='BYZANTINES OR ITALY?'), T('maria', [29, 41], 1.4, screen=[330, 1050], face='smug'), T('damian', [12, 45], 1.4, screen=[750, 1050], face='angry')],
   [ST('KNIFE', 'knife', 560, color='#7a4a22', size=100), ST('SPOON', 'spoon', 760, color='#2a5aa0', size=100), ST('HANDS', 'hands', 1300, color='#c0302a', size=120)],
   [EM('byz', '#7a2aa0'), CI('Constantinople', dy=70), RB('BYZANTINE EMPIRE', color='#7a2aa0'), ST('LITTLE TABLE FORKS', 'forks', 1300, color='#7a2aa0', size=90)],
   [RB('VENICE · 1004', color='#2a5aa0'), EM('italy', '#2a5aa0'), CI('Venice', dy=70), T('maria', 'Venice', 1.5, screen=[540, 1080], at_word='maria', name='MARIA ARGYROPOULINA'),
    ST('GOLDEN FORK', 'golden', 560, color='#a07a1a', size=100)],
   [T('maria', 'Venice', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU("WHAT? IT'S\nCLEANER.", 520, size=100)],
   [T('damian', 'Venice', 1.5, screen=[540, 1080], at_word='peter', name='PETER DAMIAN', face='angry'), ST('SHOCKED', 'shocked', 560, color='#7a2a1e', size=110), ST('VANITY', 'vanity', 1300, color='#7a2a1e', size=120)],
   [T('damian', 'Venice', 2.0, screen=[540, 1080], face='angry', vib=True), BU('GOD GAVE YOU\nFINGERS!', 520, size=100)],
   [RB('1300s–1400s', color='#2a5aa0'), EM('italy', '#2a5aa0'), ST('FORKS SPREAD', 'spreading', 560, color='#2a5aa0', size=100), ST('PASTA HELPED', 'pasta', 1300, color='#a07a1a', size=100)],
   [EM('france', '#2a5aa0', at_word='france'), EM('uk', '#c0302a', at_word='england'), CI('Paris', at_word='france'), CI('London', at_word='england'), ST('ENGLAND · 1600s', 'england', 1300, color='#c0302a', size=90)],
   [T('maria', 'Venice', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('TOLD YOU.', 520, size=120)],
   [VS('WHO INVENTED THE FORK?', dict(label='BYZANTINES', color='#7a2aa0', who='maria', size=50), dict(label='ITALY', color='#2a5aa0', who='damian'), 'byzantines', 'italy')]]))

EPS['tea'] = dict(
 slug='is-tea-chinese-or-british', bpm=104,
 CAST={'nar': NAR, 'luyu': ('am_echo', 1.04), 'brit': ('bm_lewis', 1.06)},
 LINES=[
  ('nar', "Tea. Is it Chinese, or British?", 0, 1.02),
  ('nar', "The legend says a Chinese emperor discovered tea when leaves blew into his boiling water. That's a legend. But tea in China is really old.", .3, 1.04),
  ('nar', "By the 700s, a writer named Lu Yu writes a whole book about tea. How to grow it, brew it, and serve it.", .25, 1.04),
  ('luyu', "Water temperature matters.", .15, 1.04),
  ('nar', "Europe meets tea in the 1600s, through Dutch and Portuguese traders.", .25, 1.04),
  ('nar', "1662. A Portuguese princess, Catherine of Braganza, marries the English king, and makes tea a royal habit.", .3, 1.04),
  ('brit', "Fancy. Pour me one.", .15, 1.06),
  ('nar', "Britain gets obsessed. But all the tea comes from China. So in 1848, a Scottish botanist sneaks tea plants and seeds out of China, to India.", .3, 1.04),
  ('nar', "Soon India grows huge amounts of tea for Britain. Milk, sugar, afternoon tea. That part is very British.", .25, 1.04),
  ('brit', "Milk first. Obviously.", .15, 1.06),
  ('nar', "So tea. Chinese, or British?", .3, 1.0)],
 scenes=dict(proj=[60, 35], bbox=[-10, 125, 5, 58],
  layers={'china': ['world_2000.geojson', ['China']], 'uk': ['world_2000.geojson', ['United Kingdom']], 'india': ['world_2000.geojson', ['India']], 'portugal': ['world_2000.geojson', ['Portugal']]},
  cities={'Hangzhou': [120.15, 30.27], 'Xian': [108.94, 34.34], 'London': [-0.12, 51.5], 'Lisbon': [-9.14, 38.72], 'Darjeeling': [88.26, 27.04]},
  cast={'luyu': dict(hat='scholar', robe='#2f7a4a', beard='#2a1a0a', pan=-.1), 'brit': dict(hat='hat', robe='#c0302a', pan=.1), 'cath': dict(hat='queen', robe='#2a5aa0', skin='#f0c8a0', hair='#3a2414')},
  cam=[[60, 35, 18], [110, 32, 50], [109, 34.3, 90], [109, 34.3, 110], [10, 45, 30], [-0.1, 51.5, 90], [-0.1, 51.5, 110], [60, 30, 20], [88, 27, 80], [-0.1, 51.5, 110], [60, 35, 18]],
  amb=['crowd', 'wind', 'crowd', 'crowd', 'shore', 'crowd', 'crowd', 'shore', 'wind', 'crowd', None],
  lines=[
   [dict(type='title', l1='TEA:', l2='CHINESE OR BRITISH?'), T('luyu', [110, 32], 1.4, screen=[330, 1050], face='smug', prop='cup'), T('brit', [0, 51], 1.4, screen=[750, 1050], face='smug', prop='cup')],
   [EM('china', '#2f7a4a'), LB('THE LEGEND', 'Xian', dy=-200, size=50), ST('LEAVES IN THE POT', 'leaves', 560, color='#2f7a4a', size=90), ST('REALLY OLD', 'old', 1300, color='#a07a1a', size=110)],
   [RB('700s', color='#2f7a4a'), CI('Xian', dy=70), T('luyu', 'Xian', 1.5, screen=[540, 1080], at_word='lu', name='LU YU'), dict(type='card', title='THE CLASSIC OF TEA', icon='book', items=[['GROW IT', 'grow'], ['BREW IT', 'brew'], ['SERVE IT', 'serve']], iy=1050)],
   [T('luyu', 'Xian', 2.0, screen=[540, 1080], face='smug', prop='cup'), BU('WATER TEMPERATURE\nMATTERS.', 520, size=80)],
   [RB('1600s', color='#a07a1a'), dict(type='route', **{'from': 'Hangzhou', 'to': 'Lisbon'}, dur=3, color='#a07a1a', icon='ship', s=.6, at_word='traders'), ST('DUTCH + PORTUGUESE', 'dutch', 1300, color='#a07a1a', size=80)],
   [RB('1662', color='#c0302a'), EM('uk', '#c0302a'), EM('portugal', '#2a5aa0'), CI('London', dy=70), T('cath', 'London', 1.5, screen=[540, 1080], at_word='catherine', name='CATHERINE OF BRAGANZA'), ST('ROYAL HABIT', 'royal', 1300, color='#c0302a', size=100)],
   [T('brit', 'London', 2.0, screen=[540, 1080], face='smug', prop='cup'), BU('FANCY.\nPOUR ME ONE.', 520, size=100)],
   [RB('1848', color='#2a5aa0'), EM('india', '#2a5aa0'), CI('Darjeeling', at_word='india'), dict(type='route', **{'from': 'Hangzhou', 'to': 'Darjeeling'}, dur=2.5, color='#2a5aa0', at_word='sneaks'),
    ST('SMUGGLED PLANTS', 'sneaks', 1300, color='#7a2a1e', size=90)],
   [CI('Darjeeling', dy=70), ST('INDIA GROWS IT', 'india', 560, color='#2a5aa0', size=90), ST('MILK · SUGAR · AFTERNOON TEA', 'milk', 1300, color='#c0302a', size=64)],
   [T('brit', 'London', 2.0, screen=[540, 1080], face='smug', prop='cup', sparkle=True), BU('MILK FIRST.\nOBVIOUSLY.', 520, size=100)],
   [VS('TEA?', dict(label='CHINESE', color='#2f7a4a', who='luyu'), dict(label='BRITISH', color='#c0302a', who='brit'), 'chinese', 'british')]]))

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
