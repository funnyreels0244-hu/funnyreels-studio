"""Week of Dec 7: Sat 12/12 slot + Sun 12/13."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

EPS['sheba'] = dict(
 slug='queen-of-sheba-yemen-or-ethiopia', bpm=106,
 CAST={'nar': NAR, 'yemen': ('af_bella', 1.06), 'ethiopia': ('af_nicole', 1.04)},
 LINES=[
  ('nar', "The Queen of Sheba. Was she from Yemen, or Ethiopia? Both countries say she's theirs.", 0, 1.02),
  ('nar', "The Bible and the Quran both tell of a rich queen who visits King Solomon. Gold, spices, precious stones.", .25, 1.04),
  ('nar', "Team Yemen. In Yemen there's a real ancient kingdom called Saba. That's Sheba. Its capital, Marib, had a giant dam and grew rich selling frankincense.", .3, 1.04),
  ('yemen', "Saba. Sheba. Same thing.", .15, 1.06),
  ('nar', "In Arab tradition, the queen even has a name. Bilqis.", .25, 1.04),
  ('nar', "Team Ethiopia. Their national epic, the Kebra Nagast, calls her Makeda, queen of Ethiopia.", .25, 1.04),
  ('nar', "It says she had a son with Solomon, Menelik, who became Ethiopia's first emperor. Their emperors claimed that line all the way to 1974.", .3, 1.04),
  ('ethiopia', "Three thousand years of receipts.", .15, 1.04),
  ('nar', "But careful. That epic was written down in the 1300s, about two thousand years after her time. And Saba's culture even spread across the Red Sea into Ethiopia.", .3, 1.04),
  ('nar', "And honestly? Nobody has found a single inscription with her name. Most historians put Sheba in Yemen. Her story lives in Ethiopia too.", .3, 1.04),
  ('nar', "So the Queen of Sheba. Yemen, or Ethiopia?", .3, 1.0)],
 scenes=dict(proj=[42, 15], bbox=[32, 52, 5, 33],
  layers={'yemen': ['world_2000.geojson', ['Yemen']], 'ethiopia': ['world_2000.geojson', ['Ethiopia']], 'eritrea': ['world_2000.geojson', ['Eritrea']]},
  cities={'Marib': [45.32, 15.47], "Sana'a": [44.2, 15.35], 'Aksum': [38.72, 14.13], 'Jerusalem': [35.21, 31.77]},
  cast={'yemen': dict(hat='queen', robe='#2f7a4a', skin='#b07a50', hair='#2a160c', pan=-.1), 'ethiopia': dict(hat='queen', robe='#a07a1a', skin='#6a4228', hair='#1a0e08', pan=.1),
        'solomon': dict(hat='crown', robe='#2a5aa0', beard='#3a2a1a')},
  cam=[[42, 18, 30], [35.2, 31.8, 90], [45.3, 15.5, 90], [45.3, 15.5, 110], [45.3, 15.5, 90], [38.7, 14.1, 90], [38.7, 14.1, 80], [38.7, 14.1, 110], [41, 15, 60], [42, 17, 40], [42, 18, 30]],
  amb=['desert', 'crowd', 'desert', 'desert', 'desert', 'wind', 'wind', 'wind', 'shore', 'wind', None],
  lines=[
   [dict(type='title', l1='QUEEN OF SHEBA:', l2='YEMEN OR ETHIOPIA?'), EM('yemen', '#2f7a4a'), EM('ethiopia', '#a07a1a'), T('yemen', [45, 15], 1.4, screen=[330, 1050], face='smug'), T('ethiopia', [38, 13], 1.4, screen=[750, 1050], face='smug')],
   [CI('Jerusalem', dy=70), T('solomon', 'Jerusalem', 1.5, screen=[540, 1080], at_word='solomon', name='KING SOLOMON'), ST('GOLD', 'gold', 560, color='#a07a1a', size=100), ST('SPICES', 'spices', 760, color='#a07a1a', size=100)],
   [RB('TEAM YEMEN', color='#2f7a4a'), EM('yemen', '#2f7a4a'), CI('Marib', dy=70), IC('dam', 'Marib', 1.3, dy=140, at_word='dam'), ST('FRANKINCENSE', 'frankincense', 1300, color='#2f7a4a', size=90)],
   [T('yemen', 'Marib', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('SABA. SHEBA.\nSAME THING.', 520, size=96)],
   [dict(type='card', title='ARAB TRADITION', icon='book', big='BILQIS', bigy=170, bcolor='#2f7a4a')],
   [RB('TEAM ETHIOPIA', color='#a07a1a'), EM('ethiopia', '#a07a1a'), CI('Aksum', dy=70), dict(type='card', title='KEBRA NAGAST', icon='book', items=[['MAKEDA', 'makeda'], ['QUEEN OF ETHIOPIA', 'queen']], iy=1100)],
   [ST('SON: MENELIK', 'menelik', 560, color='#a07a1a', size=100), ST('LINE UNTIL 1974', '1974', 1300, color='#a07a1a', size=90)],
   [T('ethiopia', 'Aksum', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('THREE THOUSAND\nYEARS OF RECEIPTS.', 520, size=84)],
   [ST('WRITTEN 1300s', '1300s', 560, color='#7a2a1e', size=100), EM('eritrea', '#2f7a4a', at_word='spread'), EM('yemen', '#2f7a4a', at_word='spread'), ST('SABA CROSSED THE SEA', 'spread', 1300, color='#2f7a4a', size=80)],
   [ST('NO INSCRIPTION', 'inscription', 560, color='#7a2a1e', size=100), ST('MOST HISTORIANS: YEMEN', 'historians', 1300, color='#2f7a4a', size=76)],
   [VS('QUEEN OF SHEBA?', dict(label='YEMEN', color='#2f7a4a', who='yemen'), dict(label='ETHIOPIA', color='#a07a1a', who='ethiopia'), 'yemen', 'ethiopia')]]))

EPS['zhenghe'] = dict(
 slug='bigger-explorer-zheng-he-or-columbus', bpm=110,
 CAST={'nar': NAR, 'zheng': ('am_onyx', .98), 'columbus': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Who was the bigger explorer? Columbus, or a Chinese Muslim admiral named Zheng He?", 0, 1.02),
  ('nar', "1405. Zheng He leaves China with a fleet of over two hundred ships, and about twenty seven thousand men.", .25, 1.04),
  ('nar', "The biggest are the treasure ships. Old records make them over a hundred meters long. Historians argue it was more like fifty to seventy. Still huge.", .3, 1.04),
  ('zheng', "Room for everybody.", .15, .98),
  ('nar', "Seven voyages. India, Arabia, Mecca, all the way to East Africa. Kenya sends back a giraffe for the emperor.", .3, 1.04),
  ('nar', "Then China just stops. After 1433, the voyages end, and the fleet is left to rot.", .25, 1.04),
  ('nar', "1492. Columbus sails from Spain with three ships, and about ninety men. His biggest ship, the Santa Maria? About twenty six meters long.", .3, 1.04),
  ('columbus', "It's not the size of the boat.", .15, 1.08),
  ('nar', "But Columbus crossed the Atlantic and reached the Americas. And that changed the whole world, for better and for much worse.", .3, 1.04),
  ('nar', "Zheng He had the bigger fleet, almost ninety years earlier. Columbus had the bigger impact.", .25, 1.04),
  ('nar', "So who's the bigger explorer? Zheng He, or Columbus?", .3, 1.0)],
 scenes=dict(proj=[40, 20], bbox=[-90, 125, -10, 45],
  layers={'china': ['world_2000.geojson', ['China']], 'spain': ['world_2000.geojson', ['Spain']], 'kenya': ['world_2000.geojson', ['Kenya']], 'india': ['world_2000.geojson', ['India']]},
  cities={'Nanjing': [118.8, 32.06], 'Calicut': [75.78, 11.25], 'Malindi': [40.12, -3.22], 'Palos': [-6.89, 37.23], 'Bahamas': [-75.5, 24.2]},
  cast={'zheng': dict(hat='ming', robe='#c0302a', pan=-.1), 'columbus': dict(hat='hat', robe='#2a5aa0', pan=.1)},
  cam=[[40, 20, 14], [118.8, 32, 60], [118.8, 32, 80], [118.8, 32, 110], [80, 10, 22], [118.8, 32, 50], [-40, 30, 18], [-6.9, 37.2, 110], [-40, 30, 16], [20, 20, 12], [40, 20, 14]],
  amb=['shore', 'shore', 'shore', 'shore', 'shore', 'wind', 'shore', 'shore', 'shore', 'wind', None],
  lines=[
   [dict(type='title', l1='BIGGER EXPLORER?', l2='ZHENG HE OR COLUMBUS?'), EM('china', '#c0302a'), EM('spain', '#2a5aa0'), T('zheng', [110, 30], 1.4, screen=[330, 1050], face='smug'), T('columbus', [-5, 40], 1.4, screen=[750, 1050], face='smug')],
   [RB('1405', color='#c0302a'), EM('china', '#c0302a'), CI('Nanjing', dy=70), T('zheng', 'Nanjing', 1.5, screen=[540, 1080], at_word='zheng', name='ZHENG HE'), dict(type='count', **{'from': 0, 'to': 200}, suffix='+ SHIPS', y=560, size=100, at_word='two', dur=1.2), ST('~27,000 MEN', 'thousand', 1300, color='#c0302a', size=100)],
   [dict(type='card', title='TREASURE SHIPS', icon='ship', items=[['RECORDS: 100+ M', 'hundred'], ['HISTORIANS: 50–70 M', 'fifty']], iy=1100)],
   [T('zheng', 'Nanjing', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('ROOM FOR\nEVERYBODY.', 520, size=100)],
   [ST('7 VOYAGES', 'seven', 560, color='#c0302a', size=100), EM('india', '#c0302a', at_word='india'), EM('kenya', '#c0302a', at_word='africa'), CI('Calicut', at_word='india'), CI('Malindi', at_word='africa'),
    dict(type='route', **{'from': 'Nanjing', 'to': 'Malindi'}, dur=3, color='#c0302a', icon='ship', s=.6, at_word='india'), ST('A GIRAFFE', 'giraffe', 1300, color='#a07a1a', size=110)],
   [RB('1433', color='#7a2a1e'), ST('THE END', 'stops', 560, color='#7a2a1e', size=110), ST('LEFT TO ROT', 'rot', 1300, color='#7a2a1e', size=100)],
   [RB('1492', color='#2a5aa0'), EM('spain', '#2a5aa0'), CI('Palos', dy=70), CI('Bahamas'), T('columbus', 'Palos', 1.5, screen=[540, 1080], at_word='columbus', name='COLUMBUS'), ST('3 SHIPS · ~90 MEN', 'ninety', 560, color='#2a5aa0', size=90),
    ST('~26 M', 'twenty', 1300, color='#2a5aa0', size=110)],
   [T('columbus', 'Palos', 2.0, screen=[540, 1080], face='smug', prop='flag'), BU("IT'S NOT THE SIZE\nOF THE BOAT.", 520, size=84)],
   [dict(type='route', **{'from': 'Palos', 'to': 'Bahamas'}, dur=3, color='#2a5aa0', icon='ship', s=.6, at_word='crossed'), ST('CHANGED THE WORLD', 'changed', 1300, color='#2a5aa0', size=90)],
   [ST('ZHENG HE: BIGGER FLEET', 'fleet', 560, color='#c0302a', size=72), ST('COLUMBUS: BIGGER IMPACT', 'impact', 1300, color='#2a5aa0', size=72)],
   [VS('BIGGER EXPLORER?', dict(label='ZHENG HE', color='#c0302a', who='zheng'), dict(label='COLUMBUS', color='#2a5aa0', who='columbus'), 'zheng', 'columbus')]]))

EPS['damascus'] = dict(
 slug='damascus-steel-syria-or-india', bpm=110,
 CAST={'nar': NAR, 'smith': ('am_echo', 1.02), 'india': ('am_puck', 1.06)},
 LINES=[
  ('nar', "Damascus steel. The legendary swords. Are they really from Syria, or India?", 0, 1.02),
  ('nar', "In the Middle Ages, Crusaders run into these blades. Wavy patterns like water. Super hard, but they bend instead of snapping.", .3, 1.04),
  ('nar', "The name says Damascus. And Damascus is where a lot of them were forged and sold.", .25, 1.04),
  ('smith', "Best swords in the world. Made right here.", .15, 1.02),
  ('nar', "Well. The steel itself? Mostly from South India. They called it wootz. Small cakes of steel, melted in clay pots.", .3, 1.04),
  ('india', "Wootz. From us. Shipped to you.", .15, 1.06),
  ('nar', "Arab poets even called a great sword muhannad. Meaning, from India.", .25, 1.04),
  ('nar', "Merchants carried the steel west, and smiths in places like Damascus and Persia hammered it into blades.", .25, 1.04),
  ('nar', "And historians say there's no proof the raw steel was made in Damascus at all. The name might just be a brand.", .3, 1.04),
  ('nar', "So India made the steel. Syria made it famous.", .25, 1.04),
  ('nar', "So Damascus steel. Syria, or India?", .3, 1.0)],
 scenes=dict(proj=[58, 25], bbox=[25, 90, 2, 42],
  layers={'syria': ['world_2000.geojson', ['Syria']], 'india': ['world_2000.geojson', ['India']], 'iran': ['world_2000.geojson', ['Iran']], 'srilanka': ['world_2000.geojson', ['Sri Lanka']]},
  cities={'Damascus': [36.29, 33.51], 'Golconda': [78.4, 17.38], 'Tamil Nadu': [78.6, 11.1], 'Isfahan': [51.67, 32.65]},
  cast={'smith': dict(hat='turban', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a', pan=-.1), 'india': dict(hat='turban', robe='#e08a2a', beard='#1a0e08', skin='#8a5a38', pan=.1),
        'knight': dict(hat='helmet', robe='#c0302a')},
  cam=[[58, 25, 20], [36.3, 33.5, 60], [36.3, 33.5, 90], [36.3, 33.5, 110], [78.5, 13, 60], [78.5, 13, 110], [50, 25, 25], [58, 25, 25], [36.3, 33.5, 90], [58, 25, 22], [58, 25, 20]],
  amb=['crowd', 'crowd', 'crowd', 'crowd', 'fire', 'fire', 'desert', 'shore', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='DAMASCUS STEEL:', l2='SYRIA OR INDIA?'), EM('syria', '#2f7a4a'), EM('india', '#e08a2a'), T('smith', [36, 33], 1.4, screen=[330, 1050], face='smug'), T('india', [78, 15], 1.4, screen=[750, 1050], face='smug')],
   [T('knight', 'Damascus', 1.5, screen=[540, 1080], at_word='crusaders', name='CRUSADER'), ST('WAVY LIKE WATER', 'water', 560, color='#2a5aa0', size=90), ST('BENDS, NO SNAP', 'bend', 1300, color='#2f7a4a', size=90)],
   [EM('syria', '#2f7a4a'), CI('Damascus', dy=70), IC('sword', 'Damascus', 1.4, dy=140), ST('FORGED + SOLD', 'forged', 1300, color='#2f7a4a', size=100)],
   [T('smith', 'Damascus', 2.0, screen=[540, 1080], face='smug', prop='sword'), BU('BEST SWORDS IN THE\nWORLD. MADE RIGHT HERE.', 520, size=72)],
   [EM('india', '#e08a2a'), CI('Tamil Nadu', dy=70), IC('fire', 'Tamil Nadu', 1.3, dy=140), dict(type='card', title='WOOTZ', icon='box', items=[['STEEL CAKES', 'cakes'], ['CLAY POTS', 'clay']], iy=1100)],
   [T('india', 'Tamil Nadu', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('WOOTZ. FROM US.\nSHIPPED TO YOU.', 520, size=84)],
   [dict(type='card', title='ARAB POETRY', icon='book', items=[['MUHANNAD', 'muhannad'], ['= FROM INDIA', 'india']], iy=1100)],
   [dict(type='route', **{'from': 'Tamil Nadu', 'to': 'Damascus'}, dur=3, color='#e08a2a', icon='ship', s=.6, at_word='merchants'), EM('iran', '#2f7a4a', at_word='persia'), CI('Isfahan', at_word='persia'), ST('HAMMERED INTO BLADES', 'hammered', 1300, color='#2f7a4a', size=76)],
   [ST('NO PROOF', 'proof', 560, color='#7a2a1e', size=110), ST('JUST A BRAND?', 'brand', 1300, color='#a07a1a', size=100)],
   [ST('INDIA: THE STEEL', 'steel', 560, color='#e08a2a', size=96), ST('SYRIA: THE FAME', 'famous', 1300, color='#2f7a4a', size=96)],
   [VS('DAMASCUS STEEL?', dict(label='SYRIA', color='#2f7a4a', who='smith'), dict(label='INDIA', color='#e08a2a', who='india'), 'syria', 'india')]]))

EPS['assassins'] = dict(
 slug='were-the-assassins-really-on-hashish', bpm=108,
 CAST={'nar': NAR, 'hasan': ('am_onyx', .96), 'polo': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "The word assassin comes from the Arabic hashishin. Hashish users. But were the original Assassins really high? Myth, or real?", 0, 1.02),
  ('nar', "1090. A Persian named Hasan-i Sabbah takes over the mountain castle of Alamut, in northern Iran.", .25, 1.04),
  ('hasan', "Nice castle. Mine now.", .15, .96),
  ('nar', "His group, the Nizari Ismailis, is small and surrounded by enemies. So instead of big armies, they send agents to take out enemy leaders.", .3, 1.04),
  ('nar', "Their enemies in Syria call them hashishin. It's an insult, like calling someone a stoner or lowlife.", .25, 1.04),
  ('nar', "Crusaders hear the word, and bring it home. Assassin.", .25, 1.04),
  ('nar', "Then Marco Polo tells a wild story. The Old Man of the Mountain drugs young men, shows them a secret paradise garden, and sends them out to kill.", .3, 1.04),
  ('polo', "Trust me, I heard it from a guy.", .15, 1.08),
  ('nar', "But Polo passed through the region after the Mongols had already destroyed Alamut. And historians say no source from that time shows them actually using hashish.", .3, 1.04),
  ('nar', "So the name was real. The drugs? Probably just an insult that stuck.", .25, 1.04),
  ('nar', "So the hashish Assassins. Myth, or real?", .3, 1.0)],
 scenes=dict(proj=[45, 34], bbox=[25, 65, 25, 45],
  layers={'iran': ['world_2000.geojson', ['Iran']], 'syria': ['world_2000.geojson', ['Syria']], 'italy': ['world_2000.geojson', ['Italy']]},
  cities={'Alamut': [50.58, 36.44], 'Masyaf': [36.35, 35.07], 'Venice': [12.33, 45.44]},
  cast={'hasan': dict(hat='turban', robe='#e8e8e8', beard='#3a2a1a', skin='#c89a6a', pan=-.1), 'polo': dict(hat='hat', robe='#7a2aa0', pan=.1)},
  cam=[[45, 34, 30], [50.6, 36.4, 90], [50.6, 36.4, 110], [44, 35, 45], [36.3, 35.1, 90], [30, 38, 30], [50.6, 36.4, 80], [50.6, 36.4, 110], [50.6, 36.4, 80], [45, 34, 35], [45, 34, 30]],
  amb=['wind', 'wind', 'wind', 'wind', 'crowd', 'shore', 'wind', 'wind', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='THE HASHISH ASSASSINS:', l2='MYTH OR REAL?'), T('hasan', [50, 36], 1.4, screen=[330, 1050], face='smug'), T('polo', [12, 45], 1.4, screen=[750, 1050], face='smug'),
    ST('HASHISHIN → ASSASSIN', 'assassin', 1500, color='#7a2a1e', size=70)],
   [RB('1090', color='#2f7a4a'), EM('iran', '#2f7a4a'), CI('Alamut', dy=70), IC('castle', 'Alamut', 1.4, dy=140), T('hasan', 'Alamut', 1.5, screen=[540, 1080], at_word='hasan', name='HASAN-I SABBAH')],
   [T('hasan', 'Alamut', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('NICE CASTLE.\nMINE NOW.', 520, size=100)],
   [ST('SMALL + SURROUNDED', 'surrounded', 560, color='#2f7a4a', size=80), ST('TARGET THE LEADERS', 'leaders', 1300, color='#7a2a1e', size=80)],
   [EM('syria', '#7a2a1e'), CI('Masyaf', dy=70), dict(type='card', title='HASHISHIN', icon='book', big='= AN INSULT', bigy=170, bcolor='#7a2a1e')],
   [dict(type='route', **{'from': 'Masyaf', 'to': 'Venice'}, dur=2.5, color='#c0302a', icon='ship', s=.6, at_word='crusaders'), ST('ASSASSIN', 'assassin', 1300, color='#c0302a', size=120)],
   [LB('MARCO POLO', 'Alamut', dy=-200, size=50), ST('DRUGGED', 'drugs', 560, color='#7a2aa0', size=100), ST('SECRET GARDEN', 'garden', 760, color='#2f7a4a', size=90), ST('SENT TO KILL', 'kill', 1300, color='#7a2a1e', size=100)],
   [T('polo', 'Alamut', 2.0, screen=[540, 1080], face='smug', prop='book'), BU('TRUST ME, I HEARD\nIT FROM A GUY.', 520, size=84)],
   [ST('ALAMUT GONE BY THEN', 'destroyed', 560, color='#7a2a1e', size=76), ST('NO HASHISH IN SOURCES', 'hashish', 1300, color='#2f7a4a', size=72)],
   [ST('NAME: REAL', 'name', 560, color='#2f7a4a', size=110), ST('DRUGS: AN INSULT', 'insult', 1300, color='#7a2a1e', size=96)],
   [VS('HASHISH ASSASSINS?', dict(label='MYTH', color='#2f7a4a', who='hasan'), dict(label='REAL', color='#7a2aa0', who='polo'), 'myth', 'real')]]))

EPS['hammam'] = dict(
 slug='who-invented-the-hammam-romans-or-arabs', bpm=104,
 CAST={'nar': NAR, 'roman': ('bm_george', 1.0), 'arab': ('am_echo', 1.04)},
 LINES=[
  ('nar', "The hammam. The steamy bathhouse. Did the Romans invent it, or the Arabs?", 0, 1.02),
  ('nar', "The Romans are obsessed with baths. Every city has public baths, called thermae. Hot room, warm room, cold room.", .3, 1.04),
  ('roman', "We basically invented being clean.", .15, 1.0),
  ('nar', "But in Western Europe, after Rome falls, the big public baths slowly die out.", .25, 1.04),
  ('nar', "In the East, they keep going. In the 700s, Umayyad caliphs build baths into their desert palaces, like Qusayr Amra in Jordan.", .3, 1.04),
  ('nar', "They change the design. Drop the cold pool, add bigger lounging rooms. And Islam puts a big focus on washing, so every town needs a bath.", .3, 1.04),
  ('arab', "Cold pool? Nah, we're good.", .15, 1.04),
  ('nar', "One writer claimed Baghdad had sixty thousand bathhouses. Definitely exaggerated, but you get the idea.", .25, 1.04),
  ('nar', "Then the Ottomans build giant domed hammams. And the English start calling it the Turkish bath.", .25, 1.04),
  ('nar', "So the Romans built the first version. The hammam as we know it grew up in the Islamic world.", .25, 1.04),
  ('nar', "So who invented the hammam? The Romans, or the Arabs?", .3, 1.0)],
 scenes=dict(proj=[25, 38], bbox=[0, 50, 25, 48],
  layers={'italy': ['world_2000.geojson', ['Italy']], 'jordan': ['world_2000.geojson', ['Jordan']], 'syria': ['world_2000.geojson', ['Syria']], 'iraq': ['world_2000.geojson', ['Iraq']], 'turkey': ['world_2000.geojson', ['Turkey']],
          'rome': ['world_100.geojson', ['Roman Empire']], 'umayyad': ['world_700.geojson', ['Umayyad Caliphate']]},
  cities={'Rome': [12.5, 41.9], 'Qusayr Amra': [36.58, 31.8], 'Baghdad': [44.36, 33.31], 'Istanbul': [28.98, 41.01]},
  cast={'roman': dict(hat='helmet', robe='#c0302a', pan=-.1), 'arab': dict(hat='kufi', cap='#e8e8e8', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a', pan=.1)},
  cam=[[25, 38, 24], [12.5, 41.9, 60], [12.5, 41.9, 110], [8, 45, 35], [36.6, 31.8, 90], [36.6, 31.8, 80], [36.6, 31.8, 110], [44.4, 33.3, 90], [29, 41, 90], [25, 38, 26], [25, 38, 24]],
  amb=['crowd', 'crowd', 'crowd', 'wind', 'desert', 'desert', 'desert', 'crowd', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED THE HAMMAM?', l2='ROMANS OR ARABS?'), T('roman', [12, 42], 1.4, screen=[330, 1050], face='smug'), T('arab', [37, 32], 1.4, screen=[750, 1050], face='smug')],
   [EM('rome', '#c0302a'), CI('Rome', dy=70), IC('temple', 'Rome', 1.3, dy=140), dict(type='card', title='THERMAE', icon='box', items=[['HOT ROOM', 'hot'], ['WARM ROOM', 'warm'], ['COLD ROOM', 'cold']], iy=1050)],
   [T('roman', 'Rome', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('WE BASICALLY INVENTED\nBEING CLEAN.', 520, size=76)],
   [ST('ROME FALLS', 'falls', 560, color='#7a2a1e', size=110), ST('BATHS DIE OUT', 'die', 1300, color='#7a2a1e', size=100)],
   [RB('700s', color='#2f7a4a'), EM('umayyad', '#2f7a4a'), CI('Qusayr Amra', dy=70), IC('castle', 'Qusayr Amra', 1.3, dy=140), ST('DESERT PALACE BATHS', 'desert', 1300, color='#2f7a4a', size=76)],
   [ST('NO COLD POOL', 'cold', 560, color='#2a5aa0', size=96), ST('BIGGER LOUNGES', 'bigger', 760, color='#2f7a4a', size=90), ST('EVERY TOWN', 'every', 1300, color='#2f7a4a', size=100)],
   [T('arab', 'Qusayr Amra', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU("COLD POOL?\nNAH, WE'RE GOOD.", 520, size=90)],
   [EM('iraq', '#2f7a4a'), CI('Baghdad', dy=70), dict(type='count', **{'from': 0, 'to': 60000}, suffix=' BATHS?', y=560, size=100, at_word='sixty', dur=1.2), ST('EXAGGERATED', 'exaggerated', 1300, color='#7a2a1e', size=100)],
   [EM('turkey', '#c0302a'), CI('Istanbul', dy=70), IC('dome', 'Istanbul', 1.4, dy=140), ST('"TURKISH BATH"', 'turkish', 1300, color='#c0302a', size=100)],
   [ST('ROMANS: FIRST VERSION', 'first', 560, color='#c0302a', size=76), ST('HAMMAM: ISLAMIC WORLD', 'islamic', 1300, color='#2f7a4a', size=76)],
   [VS('WHO INVENTED THE HAMMAM?', dict(label='ROMANS', color='#c0302a', who='roman'), dict(label='ARABS', color='#2f7a4a', who='arab'), 'romans', 'arabs')]]))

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
