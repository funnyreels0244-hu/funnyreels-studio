"""Week of Dec 7: Fri Dec 11 batch."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

EPS['cheque'] = dict(
 slug='who-invented-the-check-persia-or-europe', bpm=108,
 CAST={'nar': NAR, 'trader': ('am_echo', 1.06), 'banker': ('bm_lewis', 1.06)},
 LINES=[
  ('nar', "Who invented the check? The thing you sign so a bank pays someone. Persia, or Europe?", 0, 1.02),
  ('nar', "In ancient Persia, a written document or payment order is called a chak.", .25, 1.04),
  ('nar', "After the Arab conquests, the word becomes sakk. By the 800s, merchants in the Islamic world use sakks to move money between cities.", .3, 1.04),
  ('trader', "Why carry a bag of gold across the desert, when I can carry paper?", .15, 1.06),
  ('nar', "A merchant in one country could cash a sakk drawn on his banker in another. No robbers, no heavy coins.", .25, 1.04),
  ('nar', "Europe gets bills of exchange from Italian bankers in the Middle Ages. And England's oldest surviving check is from 1659.", .3, 1.04),
  ('banker', "Sign here. And here.", .15, 1.06),
  ('nar', "Plot twist. The English word check probably doesn't come from sakk at all.", .25, 1.04),
  ('nar', "It comes from check, like in chess. And chess check comes from the Persian word shah. King.", .25, 1.04),
  ('trader', "So it's Persian either way.", .15, 1.06),
  ('nar', "So who invented the check? Persia, or Europe?", .3, 1.0)],
 scenes=dict(proj=[35, 38], bbox=[-10, 65, 25, 55],
  layers={'iran': ['world_2000.geojson', ['Iran']], 'abbasid': ['world_900.geojson', ['Abbasid Caliphate']], 'italy': ['world_2000.geojson', ['Italy']], 'uk': ['world_2000.geojson', ['United Kingdom']]},
  cities={'Ctesiphon': [44.58, 33.09], 'Baghdad': [44.36, 33.31], 'Basra': [47.78, 30.5], 'Cairo': [31.24, 30.04], 'Florence': [11.26, 43.77], 'London': [-0.12, 51.5]},
  cast={'trader': dict(hat='turban', robe='#2a5aa0', beard='#2a1a0a', skin='#c89a6a', pan=-.1), 'banker': dict(hat='hat', robe='#2f2f2f', pan=.1)},
  cam=[[35, 38, 24], [52, 32, 40], [40, 31, 50], [44.4, 33.3, 110], [38, 31, 50], [10, 46, 40], [-0.1, 51.5, 110], [20, 40, 26], [52, 32, 40], [44.4, 33.3, 110], [35, 38, 24]],
  amb=['crowd', 'wind', 'crowd', 'desert', 'desert', 'crowd', 'crowd', 'wind', 'wind', 'crowd', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED THE CHECK?', l2='PERSIA OR EUROPE?'), T('trader', [52, 32], 1.4, screen=[330, 1050], face='smug'), T('banker', [0, 51], 1.4, screen=[750, 1050], face='smug')],
   [RB('ANCIENT PERSIA', color='#2a5aa0'), EM('iran', '#2a5aa0'), ST('CHAK = DOCUMENT', 'chak', 1300, color='#2a5aa0', size=100)],
   [EM('abbasid', '#2f7a4a'), CI('Baghdad', dy=70), CI('Basra'), CI('Cairo'), ST('SAKK', 'sakk', 560, color='#2f7a4a', size=130),
    dict(type='route', **{'from': 'Basra', 'to': 'Cairo'}, dur=2.5, color='#2f7a4a', at_word='move')],
   [T('trader', 'Baghdad', 2.0, screen=[540, 1080], face='smug', prop='book'), BU('WHY CARRY GOLD\nWHEN I CAN CARRY PAPER?', 520, size=70)],
   [dict(type='route', **{'from': 'Baghdad', 'to': 'Cairo'}, dur=2.5, color='#a07a1a', icon='horse', s=.6), ST('NO ROBBERS', 'robbers', 560, color='#2f7a4a', size=90), ST('NO HEAVY COINS', 'coins', 1300, color='#2f7a4a', size=90)],
   [EM('italy', '#c0302a', at_word='italian'), CI('Florence', at_word='italian'), EM('uk', '#2a5aa0', at_word='england'), CI('London', at_word='england'), ST('BILLS OF EXCHANGE', 'bills', 560, color='#c0302a', size=80),
    ST('OLDEST UK CHECK: 1659', 'oldest', 1300, color='#2a5aa0', size=80)],
   [T('banker', 'London', 2.0, screen=[540, 1080], face='smug', prop='book'), BU('SIGN HERE.\nAND HERE.', 520, size=100)],
   [ST('PLOT TWIST', 'twist', 560, color='#7a2a1e', size=120), ST('NOT FROM SAKK', 'sakk', 1300, color='#7a2a1e', size=100)],
   [EM('iran', '#2a5aa0'), IC('chess', 'Ctesiphon', 1.5, dy=150, at_word='chess'), dict(type='card', title='CHECK →', icon='chess', items=[['CHESS "CHECK"', 'chess'], ['SHAH = KING', 'shah']], iy=1100)],
   [T('trader', 'Baghdad', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU("SO IT'S PERSIAN\nEITHER WAY.", 520, size=90)],
   [VS('WHO INVENTED THE CHECK?', dict(label='PERSIA', color='#2a5aa0', who='trader'), dict(label='EUROPE', color='#2f2f2f', who='banker'), 'persia', 'europe')]]))

EPS['baklava'] = dict(
 slug='is-baklava-turkish-or-greek', bpm=108,
 CAST={'nar': NAR, 'sultan': ('bm_george', 1.0), 'greek': ('am_puck', 1.1)},
 LINES=[
  ('nar', "Baklava. Turkish, or Greek? Be careful. People fight about this.", 0, 1.02),
  ('nar', "The Greek side says: ancient Greeks and Romans made a layered cake of dough, cheese and honey, called placenta. And the word phyllo, the thin dough, is Greek for leaf.", .3, 1.04),
  ('greek', "Leaf. Phyllo. Greek.", .15, 1.1),
  ('nar', "But placenta cake had cheese, not nuts and syrup. Historians aren't sure it's the real ancestor.", .25, 1.04),
  ('nar', "The Turkish side says: Turkic peoples in Central Asia were folding layered breads long before. And the name baklava is Turkish.", .3, 1.04),
  ('nar', "Here's the hard evidence. In 1473, Ottoman palace kitchen records in Istanbul list baklava.", .25, 1.04),
  ('nar', "And every Ramadan, the sultan sends trays of baklava to his elite soldiers, the Janissaries. They called it the Baklava Procession.", .3, 1.04),
  ('sultan', "One tray for every ten men.", .15, 1.0),
  ('nar', "So the oldest written record of baklava as we know it comes from the Ottoman palace. The older roots? Still argued about.", .3, 1.04),
  ('greek', "We'll see about that.", .15, 1.1),
  ('nar', "So baklava. Turkish, or Greek?", .3, 1.0)],
 scenes=dict(proj=[28, 40], bbox=[15, 75, 30, 50],
  layers={'turkey': ['world_2000.geojson', ['Turkey']], 'greece': ['world_2000.geojson', ['Greece']], 'ottoman': ['world_1500.geojson', ['Ottoman Empire']], 'italy': ['world_2000.geojson', ['Italy']]},
  cities={'Istanbul': [28.98, 41.01], 'Athens': [23.73, 37.98], 'Rome': [12.5, 41.9], 'Samarkand': [66.97, 39.65]},
  cast={'sultan': dict(hat='ottoman', robe='#c0302a', beard='#2a1a0a', pan=.1), 'greek': dict(hat='hat', robe='#2a5aa0', beard='#2a1a0a', pan=-.1),
        'jan': dict(hat='ottoman', robe='#2f7a4a')},
  cam=[[28, 40, 50], [20, 39, 50], [23.7, 38, 110], [20, 39, 50], [50, 40, 26], [29, 41, 100], [29, 41, 90], [29, 41, 110], [28, 40, 50], [23.7, 38, 110], [28, 40, 50]],
  amb=['crowd', 'shore', 'crowd', 'wind', 'wind', 'crowd', 'crowd', 'crowd', 'wind', 'crowd', None],
  lines=[
   [dict(type='title', l1='BAKLAVA:', l2='TURKISH OR GREEK?'), EM('turkey', '#c0302a'), EM('greece', '#2a5aa0'), T('sultan', [29, 41], 1.4, screen=[750, 1050], face='smug'), T('greek', [23, 38], 1.4, screen=[330, 1050], face='angry')],
   [EM('greece', '#2a5aa0'), EM('italy', '#a07a1a'), CI('Athens', dy=70), CI('Rome'), ST('PLACENTA CAKE', 'placenta', 560, color='#a07a1a', size=90), ST('PHYLLO = LEAF', 'phyllo', 1300, color='#2a5aa0', size=100)],
   [T('greek', 'Athens', 2.0, screen=[540, 1080], face='smug'), BU('LEAF. PHYLLO.\nGREEK.', 520, size=100)],
   [dict(type='card', title='PLACENTA CAKE', icon='box', items=[['CHEESE', 'cheese'], ['NO NUTS · NO SYRUP', 'nuts']], iy=1080), ST('ANCESTOR?', 'ancestor', 1400, color='#7a2a1e', size=100)],
   [CI('Samarkand', dy=70), dict(type='route', **{'from': 'Samarkand', 'to': 'Istanbul'}, dur=3, color='#c0302a', at_word='folding'), ST('LAYERED BREADS', 'layered', 560, color='#c0302a', size=90),
    ST('NAME: TURKISH', 'name', 1300, color='#c0302a', size=100)],
   [RB('ISTANBUL · 1473', color='#c0302a'), EM('ottoman', '#c0302a'), CI('Istanbul', dy=70), dict(type='card', title='PALACE KITCHEN', icon='book', big='BAKLAVA', bigy=170, bcolor='#c0302a')],
   [T('jan', 'Istanbul', 1.3, screen=[760, 1080], face='wide', name='JANISSARIES', at_word='janissaries'), T('sultan', 'Istanbul', 1.4, screen=[320, 1080], face='smug', at_word='sultan'),
    ST('BAKLAVA PROCESSION', 'procession', 560, color='#c0302a', size=80)],
   [T('sultan', 'Istanbul', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('ONE TRAY FOR\nEVERY TEN MEN.', 520, size=90)],
   [ST('OLDEST RECORD: OTTOMAN', 'oldest', 560, color='#c0302a', size=80), ST('ROOTS: STILL ARGUED', 'argued', 1300, color='#7a2a1e', size=80)],
   [T('greek', 'Athens', 2.0, screen=[540, 1080], face='angry', vib=True), BU("WE'LL SEE\nABOUT THAT.", 520, size=100)],
   [VS('BAKLAVA?', dict(label='TURKISH', color='#c0302a', who='sultan'), dict(label='GREEK', color='#2a5aa0', who='greek'), 'turkish', 'greek')]]))

EPS['windmill'] = dict(
 slug='who-invented-the-windmill-persia-or-europe', bpm=104,
 CAST={'nar': NAR, 'miller': ('am_echo', 1.04), 'dutch': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "Windmills. You think Holland, right? But who invented the windmill? Persia, or Europe?", 0, 1.02),
  ('nar', "Sistan, on today's border of Iran and Afghanistan. The wind there blows hard for months.", .25, 1.04),
  ('nar', "By the 900s, a geographer writes that people in Sistan built windmills to grind grain.", .25, 1.04),
  ('miller', "Free wind. Free flour.", .15, 1.04),
  ('nar', "These first windmills spin sideways, on a standing shaft, inside walls that funnel the wind. Some of them still stand in Iran today.", .3, 1.04),
  ('nar', "Europe's windmills show up in the 1180s, in places like England and France. A different design. Big sails, on a post that turns to face the wind.", .3, 1.04),
  ('nar', "Then the Dutch go all in. They use thousands of windmills to pump water and drain land out of the sea.", .25, 1.04),
  ('dutch', "We literally made new land.", .15, 1.08),
  ('nar', "Historians still argue whether Europe copied the idea, or came up with its own.", .25, 1.04),
  ('nar', "But the oldest windmills we know about? Persia, about three hundred years earlier.", .25, 1.04),
  ('nar', "So who invented the windmill? Persia, or Europe?", .3, 1.0)],
 scenes=dict(proj=[30, 42], bbox=[-10, 70, 25, 58],
  layers={'iran': ['world_2000.geojson', ['Iran']], 'afg': ['world_2000.geojson', ['Afghanistan']], 'uk': ['world_2000.geojson', ['United Kingdom']], 'nl': ['world_2000.geojson', ['Netherlands']]},
  cities={'Sistan': [61.5, 31.0], 'Nashtifan': [60.18, 34.43], 'Yorkshire': [-1.5, 54.0], 'Amsterdam': [4.9, 52.37]},
  cast={'miller': dict(hat='turban', robe='#a07a1a', beard='#2a1a0a', skin='#c89a6a', pan=-.1), 'dutch': dict(hat='hat', robe='#e07a1a', pan=.1)},
  cam=[[30, 42, 24], [61.5, 31, 80], [61.5, 31, 90], [61.5, 31, 110], [60.2, 34.4, 90], [-1, 52, 60], [4.9, 52.4, 90], [4.9, 52.4, 110], [30, 45, 24], [61.5, 31, 70], [30, 42, 24]],
  amb=['wind', 'desert', 'desert', 'desert', 'wind', 'wind', 'shore', 'shore', 'wind', 'desert', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED THE WINDMILL?', l2='PERSIA OR EUROPE?'), T('miller', [61, 31], 1.4, screen=[330, 1050], face='smug'), T('dutch', [5, 52], 1.4, screen=[750, 1050], face='smug')],
   [RB('SISTAN', color='#a07a1a'), EM('iran', '#a07a1a'), EM('afg', '#a07a1a'), CI('Sistan', dy=70), ST('NONSTOP WIND', 'wind', 1300, color='#2a5aa0', size=100)],
   [RB('900s', color='#a07a1a'), CI('Sistan', dy=70), dict(type='card', title='A GEOGRAPHER WRITES', icon='book', items=[['WINDMILLS', 'windmills'], ['GRIND GRAIN', 'grain']], iy=1080)],
   [T('miller', 'Sistan', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('FREE WIND.\nFREE FLOUR.', 520, size=100)],
   [CI('Nashtifan', dy=70), ST('SPINS SIDEWAYS', 'sideways', 560, color='#a07a1a', size=100), ST('STILL STANDING', 'stand', 1300, color='#2f7a4a', size=100)],
   [RB('1180s', color='#2a5aa0'), EM('uk', '#2a5aa0'), CI('Yorkshire', dy=70), ST('BIG SAILS', 'sails', 560, color='#2a5aa0', size=100), ST('TURNS TO THE WIND', 'face', 1300, color='#2a5aa0', size=80)],
   [EM('nl', '#e07a1a'), CI('Amsterdam', dy=70), T('dutch', 'Amsterdam', 1.5, screen=[540, 1080], at_word='dutch'), ST('THOUSANDS', 'thousands', 560, color='#e07a1a', size=110), ST('PUMP WATER', 'pump', 1300, color='#2a5aa0', size=100)],
   [T('dutch', 'Amsterdam', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('WE LITERALLY\nMADE NEW LAND.', 520, size=90)],
   [ST('COPIED?', 'copied', 560, color='#7a2a1e', size=110), ST('OR INVENTED AGAIN?', 'own', 1300, color='#2a5aa0', size=90)],
   [dict(type='count', **{'from': 0, 'to': 300}, prefix='~', suffix=' YEARS EARLIER', y=560, size=90, at_word='three', dur=1.2), ST('PERSIA FIRST', 'persia', 1300, color='#a07a1a', size=110)],
   [VS('WHO INVENTED THE WINDMILL?', dict(label='PERSIA', color='#a07a1a', who='miller'), dict(label='EUROPE', color='#e07a1a', who='dutch'), 'persia', 'europe')]]))

EPS['boardgame'] = dict(
 slug='oldest-board-game-egypt-or-iran', bpm=106,
 CAST={'nar': NAR, 'pharaoh': ('bm_george', 1.0), 'persian': ('am_echo', 1.04)},
 LINES=[
  ('nar', "World's oldest board game. Egypt, or Iran?", 0, 1.02),
  ('nar', "Egypt has Senet. Thirty squares, pieces, and stick dice. Boards go back roughly five thousand years. Even pharaohs were buried with it.", .3, 1.04),
  ('pharaoh', "I'm taking my game with me.", .15, 1.0),
  ('nar', "In Iraq, the Royal Game of Ur shows up around 2600 BC. We even found a clay tablet with the rules.", .25, 1.04),
  ('nar', "Then Iran. In the Burnt City, in Sistan, archaeologists dig up a game board, with dice and sixty pieces, from about the same time.", .3, 1.04),
  ('nar', "News sites called it the world's oldest backgammon. Careful. It's more of a cousin of the Ur game.", .25, 1.04),
  ('persian', "Cousin still counts.", .15, 1.04),
  ('nar', "But backgammon's family tree does run through Persia. Iranians still call it Takht-e Nard.", .25, 1.04),
  ('nar', "So on age, Egypt's Senet probably wins. On the game half the Middle East still plays at cafés? That's Persia.", .3, 1.04),
  ('pharaoh', "Age wins. Obviously.", .15, 1.0),
  ('nar', "So who has the oldest board game? Egypt, or Iran?", .3, 1.0)],
 scenes=dict(proj=[45, 30], bbox=[25, 70, 18, 42],
  layers={'egypt': ['world_2000.geojson', ['Egypt']], 'iraq': ['world_2000.geojson', ['Iraq']], 'iran': ['world_2000.geojson', ['Iran']]},
  cities={'Abydos': [31.92, 26.18], 'Ur': [46.1, 30.96], 'Burnt City': [61.33, 30.6], 'Tehran': [51.39, 35.69]},
  cast={'pharaoh': dict(hat='crown', robe='#a07a1a', skin='#a8724a', pan=-.1), 'persian': dict(hat='turban', robe='#2a5aa0', beard='#2a1a0a', skin='#c89a6a', pan=.1)},
  cam=[[45, 30, 30], [31.9, 26.2, 80], [31.9, 26.2, 110], [46.1, 31, 90], [61.3, 30.6, 90], [61.3, 30.6, 80], [61.3, 30.6, 110], [51.4, 35.7, 80], [45, 30, 30], [31.9, 26.2, 110], [45, 30, 30]],
  amb=['crowd', 'desert', 'desert', 'crowd', 'desert', 'wind', 'crowd', 'crowd', 'wind', 'desert', None],
  lines=[
   [dict(type='title', l1='OLDEST BOARD GAME?', l2='EGYPT OR IRAN?'), T('pharaoh', [32, 26], 1.4, screen=[330, 1050], face='smug'), T('persian', [61, 30], 1.4, screen=[750, 1050], face='smug')],
   [RB('EGYPT', color='#a07a1a'), EM('egypt', '#a07a1a'), CI('Abydos', dy=70), dict(type='card', title='SENET', icon='chess', items=[['30 SQUARES', 'thirty'], ['~5,000 YEARS', 'five']], iy=1080)],
   [T('pharaoh', 'Abydos', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU("I'M TAKING MY\nGAME WITH ME.", 520, size=90)],
   [RB('~2600 BC', color='#2f7a4a'), EM('iraq', '#2f7a4a'), CI('Ur', dy=70), IC('chess', 'Ur', 1.3, dy=140), ST('ROYAL GAME OF UR', 'ur', 560, color='#2f7a4a', size=80), ST('RULES FOUND', 'rules', 1300, color='#2f7a4a', size=100)],
   [RB('BURNT CITY', color='#2a5aa0'), EM('iran', '#2a5aa0'), CI('Burnt City', dy=70), IC('chess', 'Burnt City', 1.3, dy=140, at_word='board'), ST('DICE + 60 PIECES', 'dice', 1300, color='#2a5aa0', size=90)],
   [ST('"OLDEST BACKGAMMON"', 'backgammon', 560, color='#a07a1a', size=80), ST('MORE LIKE A COUSIN', 'cousin', 1300, color='#7a2a1e', size=90)],
   [T('persian', 'Burnt City', 2.0, screen=[540, 1080], face='smug'), BU('COUSIN STILL\nCOUNTS.', 520, size=100)],
   [CI('Tehran', dy=70), ST('TAKHT-E NARD', 'nard', 1300, color='#2a5aa0', size=110), T('persian', 'Tehran', 1.5, screen=[540, 1080], face='smug')],
   [ST('OLDEST: SENET', 'age', 560, color='#a07a1a', size=100), ST('BACKGAMMON: PERSIA', 'persia', 1300, color='#2a5aa0', size=90)],
   [T('pharaoh', 'Abydos', 2.0, screen=[540, 1080], face='smug', sparkle=True), BU('AGE WINS.\nOBVIOUSLY.', 520, size=100)],
   [VS('OLDEST BOARD GAME?', dict(label='EGYPT', color='#a07a1a', who='pharaoh'), dict(label='IRAN', color='#2a5aa0', who='persian'), 'egypt', 'iran')]]))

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
