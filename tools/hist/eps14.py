"""Week of Dec 7: extra batch (Tue slot + Sat)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

EPS['shawarma'] = dict(
 slug='is-shawarma-turkish-or-arab', bpm=112,
 CAST={'nar': NAR, 'iskender': ('bm_george', 1.0), 'arab': ('am_echo', 1.06)},
 LINES=[
  ('nar', "Shawarma. Is it Turkish, or Arab? Somebody's getting mad in the comments.", 0, 1.02),
  ('nar', "In the Ottoman Empire, cooks already roast stacks of seasoned meat on a spit. But the spit is lying sideways, over coals.", .25, 1.04),
  ('nar', "Then in the 1800s, somebody stands it up. The story goes, a cook in Bursa named Iskender, around 1867.", .3, 1.04),
  ('iskender', "Stand it up. Slice it thin. Done.", .15, 1.0),
  ('nar', "That's the döner. Döner means turning in Turkish.", .25, 1.04),
  ('nar', "Now the Arab side. The word shawarma comes from another Turkish word, çevirme. Also, turning.", .25, 1.04),
  ('arab', "Okay, but we made it ours.", .15, 1.06),
  ('nar', "Garlic sauce, pickles, wrapped tight in thin bread. Across Lebanon, Syria and the Gulf, shawarma becomes its own thing.", .3, 1.04),
  ('nar', "And it keeps traveling. Greece makes gyros. And Lebanese immigrants in Mexico help inspire tacos al pastor.", .3, 1.04),
  ('nar', "So the vertical spit started in the Ottoman Empire. But shawarma, the sandwich you know? That's Arab street food.", .25, 1.04),
  ('nar', "So shawarma. Turkish, or Arab?", .3, 1.0)],
 scenes=dict(proj=[28, 38], bbox=[-100, 60, 10, 50],
  layers={'turkey': ['world_2000.geojson', ['Turkey']], 'lebanon': ['world_2000.geojson', ['Lebanon']], 'syria': ['world_2000.geojson', ['Syria']], 'greece': ['world_2000.geojson', ['Greece']], 'mexico': ['world_2000.geojson', ['Mexico']], 'ottoman': ['world_1880.geojson', ['Ottoman Empire']]},
  cities={'Bursa': [29.06, 40.19], 'Beirut': [35.5, 33.89], 'Damascus': [36.29, 33.51], 'Athens': [23.73, 37.98], 'Mexico City': [-99.13, 19.43]},
  cast={'iskender': dict(hat='ottoman', robe='#c0302a', beard='#2a1a0a', pan=-.1), 'arab': dict(hat='kufi', cap='#e8e8e8', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a', pan=.1)},
  cam=[[30, 38, 40], [30, 40, 50], [29.06, 40.2, 90], [29.06, 40.2, 110], [29.06, 40.2, 90], [33, 37, 60], [35.5, 33.9, 110], [36, 33, 80], [-30, 30, 14], [30, 38, 40], [30, 38, 40]],
  amb=['crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'shore', 'crowd', None],
  lines=[
   [dict(type='title', l1='SHAWARMA:', l2='TURKISH OR ARAB?'), EM('turkey', '#c0302a'), EM('lebanon', '#2f7a4a'), EM('syria', '#2f7a4a'), T('iskender', [29, 40], 1.4, screen=[330, 1050], face='smug'),
    T('arab', [35, 33], 1.4, screen=[750, 1050], face='smug')],
   [EM('ottoman', '#c0302a'), ST('SIDEWAYS SPIT', 'sideways', 560, color='#c0302a', size=100), ST('OVER COALS', 'coals', 1300, color='#7a4a22', size=100)],
   [RB('BURSA · ~1867', color='#c0302a'), CI('Bursa', dy=70), LB('THE STORY GOES', 'Bursa', dy=-200, size=50), T('iskender', 'Bursa', 1.5, screen=[540, 1080], at_word='iskender', name='ISKENDER'),
    ST('STAND IT UP', 'stands', 560, color='#c0302a', size=110)],
   [T('iskender', 'Bursa', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('STAND IT UP.\nSLICE IT THIN. DONE.', 520, size=78)],
   [dict(type='card', title='DÖNER', icon='box', big='= TURNING', bigy=170, bcolor='#c0302a')],
   [EM('lebanon', '#2f7a4a'), EM('syria', '#2f7a4a'), dict(type='card', title='SHAWARMA ←', icon='book', items=[['ÇEVIRME', 'çevirme'], ['= TURNING', 'turning']], iy=1100)],
   [T('arab', 'Beirut', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('OKAY, BUT WE\nMADE IT OURS.', 520, size=90)],
   [CI('Beirut', dy=70), CI('Damascus'), ST('GARLIC SAUCE', 'garlic', 560, color='#2f7a4a', size=90), ST('PICKLES', 'pickles', 760, color='#2f7a4a', size=90), ST('WRAPPED TIGHT', 'wrapped', 1300, color='#a07a1a', size=90)],
   [EM('greece', '#2a5aa0', at_word='greece'), EM('mexico', '#2f7a4a', at_word='mexico'), CI('Athens', at_word='greece'), CI('Mexico City', at_word='mexico'),
    dict(type='route', **{'from': 'Beirut', 'to': 'Mexico City'}, dur=3, color='#2f7a4a', icon='ship', s=.6, at_word='immigrants'), ST('GYROS', 'gyros', 560, color='#2a5aa0', size=100), ST('AL PASTOR', 'pastor', 1300, color='#2f7a4a', size=100)],
   [ST('SPIT: OTTOMAN', 'started', 560, color='#c0302a', size=90), ST('SANDWICH: ARAB', 'sandwich', 1300, color='#2f7a4a', size=90)],
   [VS('SHAWARMA?', dict(label='TURKISH', color='#c0302a', who='iskender'), dict(label='ARAB', color='#2f7a4a', who='arab'), 'turkish', 'arab')]]))

EPS['sudan'] = dict(
 slug='most-pyramids-egypt-or-sudan', bpm=106,
 CAST={'nar': NAR, 'pharaoh': ('bm_george', 1.0), 'kush': ('am_onyx', .98)},
 LINES=[
  ('nar', "Which country has the most pyramids? Egypt, or Sudan?", 0, 1.02),
  ('nar', "Egypt has the famous ones. Giza, the Great Pyramid. Egyptologists count roughly a hundred and twenty pyramids in Egypt.", .25, 1.04),
  ('pharaoh', "Obviously us.", .15, 1.0),
  ('nar', "But go south, into Sudan. That's the old Kingdom of Kush.", .25, 1.04),
  ('nar', "Around 750 BC, Kushite kings even conquer Egypt, and rule it as pharaohs for about a hundred years.", .25, 1.04),
  ('kush', "Your house now.", .15, .98),
  ('nar', "And the Kushites keep building pyramids, long after Egypt stopped. At Meroë alone, there are around two hundred.", .3, 1.04),
  ('nar', "They're smaller and steeper, and the kings are buried under them, not inside.", .25, 1.04),
  ('nar', "Total count for Sudan? Over two hundred, roughly double Egypt.", .25, 1.04),
  ('pharaoh', "Ours are bigger, though.", .15, 1.0),
  ('nar', "So who has the most pyramids? Egypt, or Sudan?", .3, 1.0)],
 scenes=dict(proj=[32, 22], bbox=[24, 40, 10, 32],
  layers={'egypt': ['world_2000.geojson', ['Egypt']], 'sudan': ['world_2000.geojson', ['Sudan']], 'kush': ['world_bc700.geojson', ['Kush']]},
  cities={'Giza': [31.13, 29.98], 'Meroë': [33.75, 16.94], 'Napata': [31.83, 18.53], 'Thebes': [32.64, 25.7]},
  cast={'pharaoh': dict(hat='crown', robe='#a07a1a', skin='#a8724a', pan=-.1), 'kush': dict(hat='crown', robe='#2a5aa0', skin='#5a3a22', pan=.1)},
  cam=[[32, 22, 40], [31.1, 30, 90], [31.1, 30, 110], [32.5, 18, 70], [32, 24, 50], [32.6, 25.7, 110], [33.75, 16.9, 90], [33.75, 16.9, 110], [32, 22, 40], [31.1, 30, 110], [32, 22, 40]],
  amb=['desert', 'desert', 'desert', 'desert', 'crowd', 'crowd', 'desert', 'desert', 'wind', 'desert', None],
  lines=[
   [dict(type='title', l1='MOST PYRAMIDS?', l2='EGYPT OR SUDAN?'), EM('egypt', '#a07a1a'), EM('sudan', '#2a5aa0'), T('pharaoh', [31, 28], 1.4, screen=[330, 1050], face='smug'), T('kush', [33, 17], 1.4, screen=[750, 1050], face='smug')],
   [EM('egypt', '#a07a1a'), CI('Giza', dy=70), IC('temple', 'Giza', 1.4, dy=140), dict(type='count', **{'from': 0, 'to': 120}, prefix='~', suffix=' PYRAMIDS', y=560, size=100, at_word='hundred', dur=1.2)],
   [T('pharaoh', 'Giza', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('OBVIOUSLY US.', 520, size=110)],
   [EM('sudan', '#2a5aa0'), RB('KINGDOM OF KUSH', color='#2a5aa0'), CI('Napata', dy=70), ST('GO SOUTH', 'south', 560, color='#2a5aa0', size=110)],
   [RB('~750 BC', color='#2a5aa0'), dict(type='route', **{'from': 'Napata', 'to': 'Thebes'}, dur=2.5, color='#2a5aa0', at_word='conquer'), EM('egypt', '#2a5aa0', at_word='conquer'), ST('~100 YEARS', 'hundred', 1300, color='#2a5aa0', size=100)],
   [T('kush', 'Thebes', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('YOUR HOUSE NOW.', 520, size=110)],
   [CI('Meroë', dy=70), IC('temple', 'Meroë', 1.3, dy=140), dict(type='count', **{'from': 0, 'to': 200}, prefix='~', suffix=' AT MEROË', y=560, size=100, at_word='two', dur=1.2)],
   [ST('SMALLER', 'smaller', 560, color='#2a5aa0', size=100), ST('STEEPER', 'steeper', 760, color='#2a5aa0', size=100), ST('BURIED UNDER', 'under', 1300, color='#a07a1a', size=100)],
   [dict(type='count', **{'from': 0, 'to': 200}, suffix='+ IN SUDAN', y=560, size=100, at_word='over', dur=1.2), ST('~DOUBLE EGYPT', 'double', 1300, color='#2a5aa0', size=110)],
   [T('pharaoh', 'Giza', 2.0, screen=[540, 1080], face='angry'), BU('OURS ARE\nBIGGER, THOUGH.', 520, size=90)],
   [VS('MOST PYRAMIDS?', dict(label='EGYPT', color='#a07a1a', who='pharaoh'), dict(label='SUDAN', color='#2a5aa0', who='kush'), 'egypt', 'sudan')]]))

EPS['khaldun'] = dict(
 slug='father-of-economics-ibn-khaldun-or-adam-smith', bpm=104,
 CAST={'nar': NAR, 'khaldun': ('am_echo', 1.02), 'smith': ('bm_lewis', 1.06)},
 LINES=[
  ('nar', "Father of economics. Adam Smith, or Ibn Khaldun?", 0, 1.02),
  ('nar', "Every economics class starts with Adam Smith. 1776, Scotland. The Wealth of Nations.", .25, 1.04),
  ('smith', "Division of labor. You're welcome.", .15, 1.06),
  ('nar', "But four hundred years earlier, in 1377, a scholar from Tunis named Ibn Khaldun sits in a fortress in Algeria and writes the Muqaddimah.", .3, 1.04),
  ('nar', "In it: workers specializing makes everyone richer. Prices move with supply and demand. And human labor is what creates wealth.", .3, 1.04),
  ('nar', "And taxes. When a new dynasty starts, taxes are low, and the money pours in. Later, taxes get high, people stop working, and the money drops.", .3, 1.04),
  ('khaldun', "Tax people too much, and you get less.", .15, 1.02),
  ('nar', "Centuries later, the economist Arthur Laffer credited Ibn Khaldun for that idea. And Ronald Reagan quoted him at a press conference.", .3, 1.04),
  ('nar', "Smith built economics into a full system that changed the modern world. Ibn Khaldun got to a lot of the big ideas first.", .25, 1.04),
  ('khaldun', "Four hundred years first.", .15, 1.02),
  ('nar', "So who's the real father of economics? Ibn Khaldun, or Adam Smith?", .3, 1.0)],
 scenes=dict(proj=[0, 42], bbox=[-12, 20, 30, 60],
  layers={'tunisia': ['world_2000.geojson', ['Tunisia']], 'algeria': ['world_2000.geojson', ['Algeria']], 'uk': ['world_2000.geojson', ['United Kingdom']]},
  cities={'Tunis': [10.18, 36.8], 'Qalat Ibn Salama': [1.4, 35.3], 'Edinburgh': [-3.19, 55.95], 'Kirkcaldy': [-3.16, 56.11]},
  cast={'khaldun': dict(hat='turban', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a', pan=-.1), 'smith': dict(hat='hat', robe='#2a5aa0', pan=.1)},
  cam=[[0, 42, 30], [-3.2, 56, 90], [-3.2, 56, 110], [4, 36, 60], [1.4, 35.3, 90], [1.4, 35.3, 90], [1.4, 35.3, 110], [-20, 45, 20], [0, 45, 30], [1.4, 35.3, 110], [0, 42, 30]],
  amb=['wind', 'crowd', 'crowd', 'desert', 'desert', 'desert', 'desert', 'crowd', 'wind', 'desert', None],
  lines=[
   [dict(type='title', l1='FATHER OF ECONOMICS?', l2='SMITH OR IBN KHALDUN?'), T('smith', [-3, 56], 1.4, screen=[330, 1050], face='smug'), T('khaldun', [1, 35], 1.4, screen=[750, 1050], face='smug')],
   [RB('SCOTLAND · 1776', color='#2a5aa0'), EM('uk', '#2a5aa0'), CI('Kirkcaldy', dy=70), T('smith', 'Kirkcaldy', 1.5, screen=[540, 1080], at_word='smith', name='ADAM SMITH'), ST('THE WEALTH OF NATIONS', 'wealth', 1300, color='#2a5aa0', size=70)],
   [T('smith', 'Kirkcaldy', 2.0, screen=[540, 1080], face='smug', prop='book'), BU("DIVISION OF LABOR.\nYOU'RE WELCOME.", 520, size=80)],
   [RB('1377', color='#2f7a4a'), EM('tunisia', '#2f7a4a'), EM('algeria', '#2f7a4a'), CI('Tunis'), CI('Qalat Ibn Salama', dy=70, at_word='algeria'), T('khaldun', 'Qalat Ibn Salama', 1.5, screen=[540, 1080], at_word='khaldun', name='IBN KHALDUN'),
    ST('THE MUQADDIMAH', 'muqaddimah', 1300, color='#2f7a4a', size=90)],
   [dict(type='card', title='THE MUQADDIMAH', icon='book', items=[['SPECIALIZE = RICHER', 'specializing'], ['SUPPLY + DEMAND', 'supply'], ['LABOR = WEALTH', 'labor']], iy=1050)],
   [ST('LOW TAXES → MORE MONEY', 'low', 560, color='#2f7a4a', size=70), ST('HIGH TAXES → LESS', 'high', 1300, color='#7a2a1e', size=80)],
   [T('khaldun', 'Qalat Ibn Salama', 2.0, screen=[540, 1080], face='smug', prop='book'), BU('TAX PEOPLE TOO MUCH,\nAND YOU GET LESS.', 520, size=74)],
   [ST('LAFFER CURVE', 'laffer', 560, color='#a07a1a', size=100), ST('REAGAN QUOTED HIM', 'reagan', 1300, color='#2a5aa0', size=90)],
   [ST('SMITH: THE SYSTEM', 'system', 560, color='#2a5aa0', size=90), ST('IBN KHALDUN: FIRST', 'first', 1300, color='#2f7a4a', size=90)],
   [T('khaldun', 'Qalat Ibn Salama', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('FOUR HUNDRED\nYEARS FIRST.', 520, size=96)],
   [VS('FATHER OF ECONOMICS?', dict(label='IBN KHALDUN', color='#2f7a4a', who='khaldun', size=50), dict(label='ADAM SMITH', color='#2a5aa0', who='smith', size=50), 'khaldun', 'smith')]]))

EPS['perfume'] = dict(
 slug='who-invented-perfume-middle-east-or-france', bpm=104,
 CAST={'nar': NAR, 'tapputi': ('af_bella', 1.06), 'french': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Who invented perfume? France, or the Middle East?", 0, 1.02),
  ('nar', "Around 1200 BC, in Assyria, in today's Iraq, a woman named Tapputi runs a team of royal perfume makers.", .25, 1.04),
  ('nar', "A clay tablet records her recipe. Flowers, oils, water, heating and filtering again and again. Historians call her the first recorded chemist.", .3, 1.04),
  ('tapputi', "First chemist. Also, I smell amazing.", .15, 1.06),
  ('nar', "Later, in Baghdad, the scholar al-Kindi writes a whole book on the chemistry of perfume, with over a hundred recipes.", .25, 1.04),
  ('nar', "And around the year 1000, Ibn Sina improves distillation, pulling scented oil and rose water out of flowers. Perfumers still use the same idea.", .3, 1.04),
  ('nar', "Even the alembic, the still used for distilling, keeps its Arabic name.", .25, 1.04),
  ('nar', "Europe catches on much later. And by the 1600s and 1700s, France, especially Grasse, becomes the world's perfume capital.", .3, 1.04),
  ('french', "Perfume is French. Everybody knows.", .15, 1.08),
  ('nar', "So France made perfume a luxury brand. But the recipes and the science started in the Middle East.", .25, 1.04),
  ('nar', "So who invented perfume? France, or the Middle East?", .3, 1.0)],
 scenes=dict(proj=[25, 38], bbox=[-5, 60, 25, 52],
  layers={'iraq': ['world_2000.geojson', ['Iraq']], 'iran': ['world_2000.geojson', ['Iran']], 'france': ['world_2000.geojson', ['France']]},
  cities={'Assur': [43.26, 35.46], 'Baghdad': [44.36, 33.31], 'Hamadan': [48.51, 34.8], 'Grasse': [6.92, 43.66], 'Paris': [2.35, 48.86]},
  cast={'tapputi': dict(hat='queen', robe='#2a5aa0', skin='#b07a50', hair='#2a160c', pan=-.1), 'french': dict(hat='hat', robe='#7a2aa0', pan=.1),
        'sina': dict(hat='turban', robe='#2f7a4a', beard='#2a1a0a', skin='#c89a6a')},
  cam=[[25, 38, 26], [43.3, 35.5, 90], [43.3, 35.5, 90], [43.3, 35.5, 110], [44.4, 33.3, 90], [48.5, 34.8, 90], [46, 34, 70], [6.9, 43.7, 90], [6.9, 43.7, 110], [25, 38, 28], [25, 38, 26]],
  amb=['crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', 'wind', 'crowd', 'wind', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED PERFUME?', l2='FRANCE OR THE MIDDLE EAST?'), T('tapputi', [43, 35], 1.4, screen=[330, 1050], face='smug'), T('french', [7, 44], 1.4, screen=[750, 1050], face='smug')],
   [RB('ASSYRIA · ~1200 BC', color='#2a5aa0'), EM('iraq', '#2a5aa0'), CI('Assur', dy=70), T('tapputi', 'Assur', 1.5, screen=[540, 1080], at_word='tapputi', name='TAPPUTI'), ST('ROYAL PERFUMERS', 'royal', 1300, color='#2a5aa0', size=90)],
   [dict(type='card', title='CLAY TABLET', icon='book', items=[['FLOWERS + OILS', 'flowers'], ['HEAT + FILTER', 'heating']], iy=1080), ST('FIRST RECORDED CHEMIST', 'chemist', 1400, color='#a07a1a', size=70)],
   [T('tapputi', 'Assur', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('FIRST CHEMIST.\nALSO, I SMELL AMAZING.', 520, size=76)],
   [RB('BAGHDAD · 800s', color='#2f7a4a'), CI('Baghdad', dy=70), dict(type='card', title='AL-KINDI', icon='book', big='100+ RECIPES', bigy=170, bcolor='#2f7a4a')],
   [RB('~1000', color='#2f7a4a'), EM('iran', '#2f7a4a'), CI('Hamadan', dy=70), T('sina', 'Hamadan', 1.5, screen=[540, 1080], at_word='sina', name='IBN SINA'), ST('ROSE WATER', 'rose', 560, color='#c0302a', size=100),
    ST('DISTILLATION', 'distillation', 1300, color='#2f7a4a', size=90)],
   [dict(type='card', title='ALEMBIC ←', icon='book', items=[['AL-INBIQ', 'alembic'], ['ARABIC NAME', 'arabic']], iy=1100)],
   [RB('1600s–1700s', color='#7a2aa0'), EM('france', '#7a2aa0'), CI('Grasse', dy=70), T('french', 'Grasse', 1.5, screen=[540, 1080], at_word='france'), ST('PERFUME CAPITAL', 'capital', 1300, color='#7a2aa0', size=90)],
   [T('french', 'Grasse', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('PERFUME IS FRENCH.\nEVERYBODY KNOWS.', 520, size=78)],
   [ST('FRANCE: THE BRAND', 'brand', 560, color='#7a2aa0', size=90), ST('MIDDLE EAST: THE SCIENCE', 'science', 1300, color='#2f7a4a', size=70)],
   [VS('WHO INVENTED PERFUME?', dict(label='MIDDLE EAST', color='#2f7a4a', who='tapputi', size=50), dict(label='FRANCE', color='#7a2aa0', who='french'), 'middle', 'france')]]))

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
