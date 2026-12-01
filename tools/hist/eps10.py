"""Week of Dec 7: Tue Dec 8 batch."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

# ---------------------------------------------------------------- Queen Arwa vs Sheba
EPS['arwa'] = dict(
 slug='greatest-queen-of-yemen-sheba-or-arwa', bpm=104,
 CAST={'nar': NAR, 'arwa': ('af_bella', 1.06), 'sheba': ('af_nicole', 1.04)},
 LINES=[
  ('nar', "Greatest queen of Yemen? Everybody says Sheba. But have you heard of Queen Arwa?", 0, 1.02),
  ('nar', "Sheba is famous from the Bible and the Quran. But nobody has found hard proof of who she was, or exactly where she ruled.", .25, 1.04),
  ('sheba', "Still famous though.", .15, 1.04),
  ('nar', "Arwa is real, and we have the receipts. Born around 1048, she marries into the family ruling Yemen.", .25, 1.04),
  ('nar', "Her husband gets sick and steps back. So Arwa takes over. Running armies, money, and politics.", .25, 1.04),
  ('arwa', "I'll handle it.", .15, 1.06),
  ('nar', "She moves the capital from Sana'a to the mountain town of Jibla, and builds a palace and a mosque there that still stand.", .3, 1.04),
  ('nar', "And the Friday sermons were said in her name. For a woman, that was almost unheard of.", .25, 1.04),
  ('nar', "She stays in charge for about fifty years, until she dies at around ninety, in 1138. People called her the little Queen of Sheba.", .3, 1.04),
  ('arwa', "Little? I ruled for fifty years.", .15, 1.06),
  ('nar', "So who's the greatest queen of Yemen? Sheba, or Arwa?", .3, 1.0)],
 scenes=dict(proj=[44, 15], bbox=[38, 52, 10, 20],
  layers={'yemen': ['world_2000.geojson', ['Yemen']]},
  cities={"Sana'a": [44.21, 15.35], 'Jibla': [44.15, 13.92], 'Marib': [45.32, 15.46]},
  cast={'arwa': dict(hat='veil', robe='#2f7a4a', skin='#c89a6a', pan=.1), 'sheba': dict(hat='queen', robe='#a07a1a', skin='#a8724a', hair='#2a160c', pan=-.1)},
  cam=[[44, 15, 60], [45.3, 15.5, 90], [45.3, 15.5, 110], [44.2, 15, 80], [44.2, 15, 90], [44.2, 15, 110], [44.2, 14.6, 90], [44.15, 13.9, 100], [44.2, 14.6, 80], [44.15, 13.9, 110], [44, 15, 60]],
  amb=['wind', 'wind', 'crowd', 'crowd', 'crowd', 'crowd', 'wind', 'crowd', 'wind', 'crowd', None],
  lines=[
   [dict(type='title', l1='GREATEST QUEEN OF YEMEN?', l2='SHEBA OR ARWA?'), EM('yemen', '#2f7a4a'), T('sheba', [44, 15], 1.4, screen=[330, 1050], face='smug'), T('arwa', [44, 15], 1.4, screen=[750, 1050], face='smug')],
   [CI('Marib', dy=70), LB('THE LEGEND', 'Marib', dy=-200, size=50), T('sheba', 'Marib', 1.5, screen=[540, 1080], at_word='sheba', name='QUEEN OF SHEBA'), ST('NO HARD PROOF', 'proof', 1300, color='#7a2a1e', size=100)],
   [T('sheba', 'Marib', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('STILL FAMOUS\nTHOUGH.', 520, size=100)],
   [RB('YEMEN · ~1048', color='#2f7a4a'), EM('yemen', '#2f7a4a'), CI("Sana'a", dy=70), T('arwa', "Sana'a", 1.5, screen=[540, 1080], at_word='arwa', name='ARWA'), ST('REAL + RECORDED', 'receipts', 560, color='#2f7a4a', size=90)],
   [T('arwa', "Sana'a", 1.6, screen=[540, 1080], face='smug', at_word='takes'), ST('ARMIES', 'armies', 560, color='#c0302a', size=90), ST('MONEY', 'money', 760, color='#a07a1a', size=90), ST('POLITICS', 'politics', 960, color='#2a5aa0', size=90)],
   [T('arwa', "Sana'a", 2.0, screen=[540, 1080], face='smug', sparkle=True), BU("I'LL HANDLE IT.", 520, size=110)],
   [CI('Jibla', dy=70), dict(type='route', **{'from': "Sana'a", 'to': 'Jibla'}, dur=2, color='#2f7a4a', at_word='moves'), IC('mosque', 'Jibla', 1.3, dy=150, at_word='mosque'), ST('STILL STANDING', 'stand', 1300, color='#2f7a4a', size=90)],
   [IC('mosque', 'Jibla', 1.5, dy=120), ST('SERMONS IN HER NAME', 'sermons', 560, color='#2f7a4a', size=80), ST('ALMOST UNHEARD OF', 'unheard', 1300, color='#7a2a1e', size=80)],
   [RB('1138', color='#2f7a4a'), dict(type='count', **{'from': 0, 'to': 50}, prefix='~', suffix=' YEARS', y=560, size=110, at_word='fifty', dur=1.2), ST('LITTLE QUEEN OF SHEBA', 'little', 1300, color='#a07a1a', size=70)],
   [T('arwa', 'Jibla', 2.0, screen=[540, 1080], face='angry'), BU('LITTLE? I RULED\nFOR FIFTY YEARS.', 520, size=80)],
   [VS('GREATEST QUEEN OF YEMEN?', dict(label='SHEBA', color='#a07a1a', who='sheba'), dict(label='ARWA', color='#2f7a4a', who='arwa'), 'sheba', 'arwa')]]))

# ---------------------------------------------------------------- Tariq ibn Ziyad: Berber or Arab?
EPS['tariq'] = dict(
 slug='tariq-ibn-ziyad-berber-or-arab', bpm=108,
 CAST={'nar': NAR, 'tariq': ('bm_george', 1.0), 'roderic': ('bm_lewis', 1.04)},
 LINES=[
  ('nar', "The man Gibraltar is named after. Tariq ibn Ziyad. Was he Berber, or Arab?", 0, 1.02),
  ('nar', "711. Tariq is the Muslim governor of Tangier, working for the Arab general Musa ibn Nusayr.", .25, 1.04),
  ('nar', "He crosses the sea to Spain with a few thousand men, mostly Berbers, and lands at a big rock.", .25, 1.04),
  ('nar', "That rock becomes Jabal Tariq. The mountain of Tariq. Say it fast in Spanish, and you get Gibraltar.", .3, 1.04),
  ('tariq', "Yeah. It's named after me.", .15, 1.0),
  ('nar', "The famous story: he burns his own ships, so nobody can run home. But that story first shows up about four hundred years later.", .3, 1.04),
  ('nar', "July 711. He beats the Visigoth king Roderic, and most of Spain falls within a few years.", .25, 1.04),
  ('roderic', "I did not see that coming.", .15, 1.04),
  ('nar', "So what was he? Most Arabic historians, like Ibn Khaldun, say Berber. A few later writers claim he was Arab, or even Persian.", .3, 1.04),
  ('nar', "He fought for an Arab empire, and has an Arab name. But his army, and probably his family, were Berber.", .25, 1.04),
  ('nar', "So Tariq ibn Ziyad. Berber, or Arab?", .3, 1.0)],
 scenes=dict(proj=[-5, 36], bbox=[-12, 2, 30, 44],
  layers={'umayyad': ['world_700.geojson', ['Umayyad Caliphate']], 'visi': ['world_700.geojson', ['Visigothic Kingdom']]},
  cities={'Tangier': [-5.8, 35.76], 'Gibraltar': [-5.35, 36.14], 'Guadalete': [-5.9, 36.6], 'Toledo': [-4.02, 39.86]},
  cast={'tariq': dict(hat='turban', robe='#2f7a4a', beard='#2a1a0a', skin='#b07a50', pan=.1), 'roderic': dict(hat='crown', robe='#7a2a2a', beard='#7a4a22', pan=-.1),
        'musa': dict(hat='turban', robe='#e8e8e8', beard='#c8c8c8')},
  cam=[[-5, 36, 60], [-5.8, 35.8, 100], [-5.5, 36, 100], [-5.35, 36.14, 110], [-5.35, 36.14, 110], [-5.35, 36.14, 90], [-5, 37.5, 50], [-5.9, 36.6, 110], [-5, 36, 60], [-5, 36, 60], [-5, 36, 50]],
  amb=['shore', 'crowd', 'shore', 'shore', 'shore', 'night', 'crowd', 'crowd', 'wind', 'wind', None],
  lines=[
   [dict(type='title', l1='TARIQ IBN ZIYAD:', l2='BERBER OR ARAB?'), T('tariq', [-5, 36], 1.6, screen=[540, 1050], face='smug', sparkle=True)],
   [RB('711', color='#2f7a4a'), EM('umayyad', '#2f7a4a'), CI('Tangier', dy=70), T('tariq', 'Tangier', 1.4, screen=[380, 1080], at_word='tariq', name='TARIQ'), T('musa', 'Tangier', 1.3, screen=[720, 1080], at_word='musa', name='MUSA IBN NUSAYR')],
   [dict(type='route', **{'from': 'Tangier', 'to': 'Gibraltar'}, dur=2.5, color='#2f7a4a', icon='ship', s=.7, at_word='crosses'), EM('visi', '#c0302a'), ST('MOSTLY BERBERS', 'berbers', 1300, color='#2f7a4a', size=100)],
   [CI('Gibraltar', dy=70), dict(type='card', title='JABAL TARIQ', icon='temple', items=[['MOUNTAIN OF TARIQ', 'mountain'], ['→ GIBRALTAR', 'gibraltar']], iy=1100)],
   [T('tariq', 'Gibraltar', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU("YEAH. IT'S NAMED\nAFTER ME.", 520, size=86)],
   [LB('THE STORY GOES', 'Gibraltar', dy=-200, size=50), IC('ship', 'Gibraltar', 1.3, dy=150, at_word='ships'), IC('fire', 'Gibraltar', 1.2, dy=120, at_word='burns'),
    ST('~400 YEARS LATER', 'later', 1300, color='#7a2a1e', size=90)],
   [RB('JULY 711', color='#2f7a4a'), CI('Guadalete', dy=70), CI('Toledo', at_word='spain'), dict(type='shake', at_word='beats'), T('roderic', 'Guadalete', 1.3, screen=[760, 1080], face='sad', sweat=True, name='KING RODERIC'),
    T('tariq', 'Guadalete', 1.4, screen=[320, 1080], face='smug'), EM('umayyad', '#2f7a4a', at_word='falls')],
   [T('roderic', 'Guadalete', 2.0, screen=[540, 1080], face='wide', sweat=True), BU('I DID NOT SEE\nTHAT COMING.', 520, size=86)],
   [dict(type='card', title='WHAT WAS HE?', icon='book', items=[['MOST SOURCES: BERBER', 'berber'], ['SOME: ARAB', 'arab'], ['ONE: PERSIAN', 'persian']], iy=1080)],
   [ST('ARAB EMPIRE · ARAB NAME', 'empire', 560, color='#2a5aa0', size=70), ST('BERBER ARMY + FAMILY', 'army', 1300, color='#2f7a4a', size=70), T('tariq', [-5, 36], 1.6, screen=[540, 960], face='wide')],
   [VS('TARIQ IBN ZIYAD?', dict(label='BERBER', color='#2f7a4a', who='tariq'), dict(label='ARAB', color='#2a5aa0', who='tariq'), 'berber', 'arab')]]))

# ---------------------------------------------------------------- First coffee shop: Istanbul or London?
EPS['coffeehouse'] = dict(
 slug='who-invented-the-coffee-shop-istanbul-or-london', bpm=108,
 CAST={'nar': NAR, 'syr': ('am_echo', 1.06), 'rosee': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Who invented the coffee shop? Istanbul, or London?", 0, 1.02),
  ('nar', "Coffee drinking starts in Yemen. By the early 1500s, people in Mecca are drinking it together in tavern-like spots.", .25, 1.04),
  ('nar', "Around 1554, two merchants from Syria open coffeehouses in Istanbul. People go crazy.", .25, 1.04),
  ('syr', "Sit down. Have a cup. Stay a while.", .15, 1.06),
  ('nar', "By the end of the century, Istanbul has hundreds of them. Chess, poetry, storytellers, and politics.", .25, 1.04),
  ('nar', "So much talking, that some sultans tried to shut them down. It never lasted.", .25, 1.04),
  ('nar', "Almost a hundred years later, 1652. Pasqua Rosée, a Greek servant who learned coffee in Ottoman Turkey, opens London's first coffeehouse.", .3, 1.04),
  ('rosee', "It's called coffee. Trust me.", .15, 1.08),
  ('nar', "London loves it. Coffeehouses become the place for news and business. One of them, Lloyd's, turns into a giant insurance market.", .3, 1.04),
  ('nar', "So London made coffee shops a business empire. But Istanbul had them first.", .25, 1.04),
  ('nar', "So who invented the coffee shop? Istanbul, or London?", .3, 1.0)],
 scenes=dict(proj=[15, 42], bbox=[-10, 50, 18, 56],
  layers={'ottoman': ['world_1600.geojson', ['Ottoman Empire']], 'england': ['world_1600.geojson', ['England and Ireland']], 'yemen': ['world_2000.geojson', ['Yemen']]},
  cities={'Istanbul': [28.98, 41.01], 'London': [-0.09, 51.51], 'Mecca': [39.83, 21.42], 'Damascus': [36.29, 33.51], 'Izmir': [27.14, 38.42]},
  cast={'syr': dict(hat='turban', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a', pan=-.1), 'rosee': dict(hat='hat', robe='#2a5aa0', pan=.1),
        'sultan': dict(hat='ottoman', robe='#c0302a', beard='#2a1a0a')},
  cam=[[15, 42, 26], [40, 24, 50], [29, 41, 100], [29, 41, 110], [29, 41, 90], [29, 41, 100], [14, 45, 30], [-0.1, 51.5, 110], [-0.1, 51.5, 90], [15, 46, 28], [15, 42, 26]],
  amb=['crowd', 'wind', 'crowd', 'crowd', 'crowd', 'crowd', 'shore', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED', l2='THE COFFEE SHOP?'), T('syr', [29, 41], 1.4, screen=[330, 1050], face='smug', prop='cup'), T('rosee', [0, 51], 1.4, screen=[750, 1050], face='smug', prop='cup')],
   [EM('yemen', '#c0302a'), CI('Mecca', dy=70), IC('cup', 'Mecca', 1.3, dy=140, at_word='mecca'), ST('EARLY 1500s', 'early', 560, color='#a07a1a', size=100)],
   [RB('ISTANBUL · ~1554', color='#c0302a'), EM('ottoman', '#c0302a'), CI('Istanbul', dy=70), CI('Damascus', at_word='syria'), dict(type='route', **{'from': 'Damascus', 'to': 'Istanbul'}, dur=2, color='#c0302a', at_word='merchants'),
    IC('coffeehouse', 'Istanbul', 1.4, dy=150, at_word='coffeehouses')],
   [T('syr', 'Istanbul', 2.0, screen=[540, 1080], face='smug', prop='cup'), BU('SIT DOWN. HAVE A\nCUP. STAY A WHILE.', 520, size=76)],
   [IC('coffeehouse', 'Istanbul', 1.5, dy=120), ST('HUNDREDS', 'hundreds', 560, color='#c0302a', size=110), ST('CHESS · POETRY · POLITICS', 'chess', 1300, color='#2a5aa0', size=66)],
   [T('sultan', 'Istanbul', 1.6, screen=[540, 1080], face='angry', name='SULTAN'), ST('BANNED', 'shut', 560, color='#7a2a1e', size=120), ST('NEVER LASTED', 'lasted', 1300, color='#2f7a4a', size=100)],
   [RB('LONDON · 1652', color='#2a5aa0'), EM('england', '#2a5aa0'), CI('London', dy=70), CI('Izmir', at_word='ottoman'), dict(type='route', **{'from': 'Izmir', 'to': 'London'}, dur=2.5, color='#2a5aa0', icon='ship', s=.6, at_word='opens'),
    T('rosee', 'London', 1.4, screen=[540, 1080], at_word='pasqua', name='PASQUA ROSÉE')],
   [T('rosee', 'London', 2.0, screen=[540, 1080], face='smug', prop='cup'), BU("IT'S CALLED COFFEE.\nTRUST ME.", 520, size=80)],
   [IC('coffeehouse', 'London', 1.4, dy=150), ST('NEWS + BUSINESS', 'news', 560, color='#2a5aa0', size=90), ST("LLOYD'S", 'lloyd', 1300, color='#a07a1a', size=110)],
   [ST('LONDON: THE BUSINESS', 'business', 560, color='#2a5aa0', size=80), ST('ISTANBUL: FIRST', 'first', 1300, color='#c0302a', size=90)],
   [VS('FIRST COFFEE SHOP?', dict(label='ISTANBUL', color='#c0302a', who='syr'), dict(label='LONDON', color='#2a5aa0', who='rosee'), 'istanbul', 'london')]]))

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
