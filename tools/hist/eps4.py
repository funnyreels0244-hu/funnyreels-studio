"""Week of Nov 30 — Day 3 episodes."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from eps2 import T, RB, BU, ST, CI, EM, IC, LB, VS, NAR, W
EPS = {}

# ---------------------------------------------------------------- Chocolate
EPS['choco'] = dict(
 slug='who-invented-chocolate-aztecs-or-swiss', bpm=108,
 CAST={'nar': NAR, 'aztec': ('am_onyx', .97), 'spain': ('bm_lewis', 1.05), 'swiss': ('am_puck', 1.2)},
 LINES=[
  ('nar', "Who invented chocolate? The Aztecs, or the Swiss?", 0, 1.02),
  ('nar', "Mexico, 1500s. The Aztecs drink chocolate. But not like you think. Bitter, foamy, cold, and sometimes with chili pepper.", .25, 1.04),
  ('aztec', "Spicy is the point.", .15, .97),
  ('nar', "Cacao beans were so valuable, the Aztecs used them as money. And people were drinking cacao in the Americas thousands of years before the Aztecs.", .3, 1.04),
  ('nar', "Then the Spanish arrive, take cacao back to Spain, and do the obvious thing. Add sugar.", .25, 1.04),
  ('spain', "Better.", .15, 1.0),
  ('nar', "For three hundred years, chocolate is a drink. The first real chocolate bar? England, 1847.", .25, 1.04),
  ('nar', "And milk chocolate? 1875, Switzerland. Daniel Peter mixes in condensed milk from his neighbor, Henri Nestle.", .3, 1.04),
  ('swiss', "You're welcome, world.", .15, 1.0),
  ('nar', "So who gets chocolate? The Aztecs, or the Swiss?", .3, 1.0)],
 scenes=dict(proj=[-45, 30], bbox=[-120, 20, 5, 60],
  layers={'aztec': ['world_1500.geojson', ['Aztec Empire']], 'castile': ['world_1500.geojson', ['Castille']], 'swiss': ['world_2000.geojson', ['Switzerland']], 'uk': ['world_2000.geojson', ['United Kingdom']], 'mex': ['world_2000.geojson', ['Mexico']]},
  cities={'Tenochtitlan': [-99.13, 19.43], 'Seville': [-5.98, 37.39], 'Bristol': [-2.59, 51.45], 'Vevey': [6.84, 46.46]},
  cast={'aztec': dict(hat='crown', robe='#2f7a4a', skin='#a8724a', pan=-.2), 'spain': dict(hat='hat', robe='#c0302a', beard='#3a2414', pan=.1), 'swiss': dict(hat='hat', robe='#c0302a', pan=.2)},
  cam=[[-45, 35, 22], [-99, 19.4, 100], [-99, 19.4, 110], [-99, 19.4, 90], [-50, 30, 24], [-6, 37.4, 100], [-2.6, 51.5, 90], [6.8, 46.5, 100], [6.8, 46.5, 110], [-45, 35, 24]],
  amb=['wind', 'crowd', 'crowd', 'crowd', 'shore', 'crowd', 'crowd', 'wind', 'crowd', None],
  lines=[
   [dict(type='title', l1='WHO INVENTED CHOCOLATE?', l2='AZTECS OR THE SWISS?'), T('aztec', [-90, 35], 1.4, face='smug'), T('swiss', [-10, 35], 1.4, face='smug')],
   [RB('MEXICO · 1500s', color='#2f7a4a'), EM('aztec', '#2f7a4a'), CI('Tenochtitlan', dy=70), IC('cup', 'Tenochtitlan', 1.2, dy=120, at_word='drink'),
    dict(type='card', title='AZTEC CHOCOLATE', at_word='bitter', upto='chili', items=[['BITTER', 'bitter'], ['FOAMY', 'foamy'], ['COLD', 'cold'], ['+ CHILI', 'chili']], iy=1100)],
   [T('aztec', 'Tenochtitlan', 2.0, dy=330, face='smug', prop='cup'), BU('SPICY IS\nTHE POINT.', 520, size=92)],
   [IC('beans', 'Tenochtitlan', 1.3, dy=100, at_word='beans'), ST('= MONEY', 'money', 560, color='#a07a1a', size=110), ST('THOUSANDS OF YEARS\nBEFORE THEM', 'thousands', 1250, color='#2f7a4a', size=70)],
   [RB('1500s', color='#c0302a'), EM('castile', '#c0302a'), CI('Seville'), dict(type='route', **{'from': 'Tenochtitlan', 'to': 'Seville'}, dur=3, color='#c0302a', icon='ship', s=.7, at_word='take'),
    ST('+ SUGAR', 'sugar', 600, color='#c0302a', size=110)],
   [T('spain', 'Seville', 2.0, dy=330, face='smug', prop='cup'), BU('BETTER.', 520, size=120)],
   [dict(type='count', **{'from': 0, 'to': 300}, suffix=' YEARS', y=560, size=100, at_word='three', dur=1.2), EM('uk', '#2a5aa0', at_word='england'), CI('Bristol', dy=60, at_word='england'),
    dict(type='card', title='FIRST CHOCOLATE BAR', icon='box', at_word='bar', upto='1847', big='1847', bigy=170, bcolor='#2a5aa0')],
   [RB('1875', color='#c0302a'), EM('swiss', '#c0302a'), CI('Vevey', dy=70), T('swiss', 'Vevey', 1.5, dy=280, at_word='daniel', name='DANIEL PETER'), ST('+ MILK', 'milk', 1250, color='#2a5aa0', size=110), LB('NESTLE', 'Vevey', dy=-160, size=56, at_word='nestle')],
   [T('swiss', 'Vevey', 2.0, dy=330, face='smug', sparkle=True), BU("YOU'RE WELCOME,\nWORLD.", 520, size=80)],
   [VS('WHO GETS CHOCOLATE?', dict(label='AZTECS', color='#2f7a4a', who='aztec'), dict(label='SWISS', color='#c0302a', who='swiss'), 'aztecs', 'swiss')]]))

# ---------------------------------------------------------------- Croissant
EPS['croissant'] = dict(
 slug='is-the-croissant-french-or-austrian', bpm=104,
 CAST={'nar': NAR, 'zang': ('bm_george', 1.0), 'paris': ('af_bella', 1.1)},
 LINES=[
  ('nar', "Is the croissant French, or Austrian?", 0, 1.02),
  ('nar', "The famous story: Vienna, 1683. The Ottoman army surrounds the city. Bakers working at night hear them digging tunnels and raise the alarm.", .3, 1.04),
  ('nar', "To celebrate the win, they bake a pastry shaped like the crescent on the Ottoman flag.", .25, 1.04),
  ('nar', "Great story. Historians say there's basically no proof it happened.", .25, 1.04),
  ('nar', "What is real: Austria had a crescent shaped roll called the kipferl, for centuries.", .25, 1.04),
  ('nar', "Then around 1838, an Austrian named August Zang opens a Viennese bakery in Paris. Parisians go crazy for his kipferl.", .3, 1.04),
  ('zang', "Viennese bread, Paris prices.", .15, 1.0),
  ('paris', "We'll take ten.", .15, 1.08),
  ('nar', "But the flaky, buttery, layered croissant you know? French bakers developed that later, in the early 1900s.", .3, 1.04),
  ('nar', "So who owns the croissant? France, or Austria?", .3, 1.0)],
 scenes=dict(proj=[10, 47], bbox=[-10, 35, 38, 58],
  layers={'otto': ['world_1600.geojson', ['Ottoman Empire']], 'austria': ['world_2000.geojson', ['Austria']], 'france': ['world_2000.geojson', ['France']]},
  cities={'Vienna': [16.37, 48.21], 'Paris': [2.35, 48.86]},
  cast={'zang': dict(hat='hat', robe='#c0302a', beard='#3a2414', pan=.1), 'paris': dict(hat='veil', veil='#2a5aa0', robe='#2a5aa0', pan=-.2), 'baker': dict(hat='scholar', robe='#e8e8e8', pan=0)},
  cam=[[10, 47, 40], [16.4, 48.2, 100], [16.4, 48.2, 110], [16.4, 48.2, 90], [16.4, 48.2, 100], [8, 48.5, 50], [2.35, 48.86, 110], [2.35, 48.86, 110], [2.35, 48.86, 90], [10, 47, 40]],
  amb=['wind', 'night', 'crowd', 'wind', 'crowd', 'crowd', 'crowd', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='IS THE CROISSANT', l2='FRENCH OR AUSTRIAN?'), EM('france', '#2a5aa0'), EM('austria', '#c0302a'), T('baker', [9, 47], 1.5, face='smug')],
   [RB('VIENNA · 1683', color='#7a2a1e'), dict(type='night'), EM('otto', '#2f7a4a', reveal=2, **{'from': 'Vienna'}), CI('Vienna', dy=70), LB('THE FAMOUS STORY', 'Vienna', dy=-200, size=50),
    T('baker', 'Vienna', 1.4, dy=280, at_word='bakers', name='BAKERS', face='wide'), ST('TUNNELS!', 'digging', 1250, color='#7a2a1e', size=100)],
   [IC('flag', 'Vienna', 1.2, dx=-150, dy=100, at_word='flag'), T('baker', 'Vienna', 1.6, dx=150, dy=330, face='smug'), ST('CRESCENT', 'crescent', 600, color='#2f7a4a', size=100)],
   [dict(type='dim', a=.35), ST('NO PROOF', 'proof', 600, size=120, color='#7a2a1e'), dict(type='shake', at_word='proof')],
   [EM('austria', '#c0302a'), CI('Vienna', dy=70), dict(type='card', title='WHAT IS REAL', at_word='real', big='THE KIPFERL', bigy=170, bcolor='#c0302a'), ST('FOR CENTURIES', 'centuries', 1250, size=84)],
   [RB('~1838', color='#2a5aa0'), EM('france', '#2a5aa0'), CI('Paris', dy=70), dict(type='route', **{'from': 'Vienna', 'to': 'Paris'}, dur=2.5, color='#c0302a', icon='person', who='zang', s=.7, at_word='opens'),
    T('zang', 'Paris', 1.4, dy=280, at_word='zang', name='AUGUST ZANG')],
   [T('zang', 'Paris', 2.0, dy=330, face='smug', sparkle=True), BU('VIENNESE BREAD,\nPARIS PRICES.', 520, size=78)],
   [T('paris', 'Paris', 2.0, dy=330, face='wide'), BU("WE'LL TAKE\nTEN.", 520, size=100)],
   [ST('FLAKY. BUTTERY.\nLAYERED.', 'flaky', 560, color='#a07a1a', size=78), ST('EARLY 1900s', 'early', 1250, color='#2a5aa0', size=96), T('paris', 'Paris', 1.6, dy=380, face='smug')],
   [VS('WHO OWNS THE CROISSANT?', dict(label='FRANCE', color='#2a5aa0', who='paris'), dict(label='AUSTRIA', color='#c0302a', who='zang'), 'france', 'austria')]]))

# ---------------------------------------------------------------- Dracula
EPS['dracula'] = dict(
 slug='vlad-the-impaler-hero-or-villain', bpm=112,
 CAST={'nar': NAR, 'vlad': ('am_onyx', .95), 'mehmed': ('bm_george', 1.0)},
 LINES=[
  ('nar', "The real Dracula. Hero, or villain?", 0, 1.02),
  ('nar', "Wallachia, in today's Romania, 1400s. A prince named Vlad. His father was Vlad Dracul, the dragon. So he's Dracula. Son of the dragon.", .3, 1.04),
  ('nar', "As a kid, he and his little brother are handed to the Ottoman sultan as hostages, to keep their father loyal.", .3, 1.04),
  ('vlad', "I will remember this.", .15, .95),
  ('nar', "He grows up, takes the throne, and becomes famous for one thing. Impaling his enemies on wooden stakes. Thousands of them.", .3, 1.04),
  ('nar', "1462. Sultan Mehmed, the man who conquered Constantinople, invades. Vlad attacks his camp at night and almost gets him.", .3, 1.04),
  ('nar', "Then the sultan reaches Vlad's capital, and finds a forest of impaled prisoners. One writer said twenty thousand.", .3, 1.04),
  ('mehmed', "Nope. Going home.", .15, 1.0),
  ('nar', "In 1897, Bram Stoker borrows the name for his vampire novel. But in Romania, many still see Vlad as a hero who stood up to an empire.", .3, 1.04),
  ('nar', "So, Vlad the Impaler. Hero, or villain?", .3, 1.0)],
 scenes=dict(proj=[27, 43], bbox=[10, 45, 33, 52],
  layers={'wal': ['world_1400.geojson', ['Principality of Wallachia']], 'otto': ['world_1400.geojson', ['Ottoman Empire']], 'romania': ['world_2000.geojson', ['Romania']], 'uk': ['world_2000.geojson', ['United Kingdom']]},
  cities={'Targoviste': [25.46, 44.93], 'Edirne': [26.56, 41.68], 'Constantinople': [28.98, 41.01]},
  cast={'vlad': dict(hat='crown', robe='#7a2a2a', beard='#1a0c06', pan=-.2), 'mehmed': dict(hat='kufi', cap='#e8e8e8', robe='#2f7a4a', beard='#3a2414', pan=.2), 'kid': dict(hat='hat', robe='#7a2a2a', pan=0)},
  cam=[[26, 44, 60], [25.5, 44.9, 100], [26.5, 42.5, 80], [26.56, 41.68, 110], [25.5, 44.9, 100], [27, 43, 70], [25.5, 44.9, 100], [25.5, 44.9, 110], [25.5, 44.9, 80], [26, 44, 60]],
  amb=['wind', 'wind', 'crowd', 'night', 'fire', 'night', 'wind', 'wind', 'wind', None],
  lines=[
   [dict(type='title', l1='THE REAL DRACULA:', l2='HERO OR VILLAIN?'), EM('romania', '#c0302a'), T('vlad', [25.5, 45], 1.6, face='angry')],
   [RB('WALLACHIA · 1400s', color='#7a2a2a'), EM('wal', '#c0302a'), CI('Targoviste', dy=70), T('vlad', 'Targoviste', 1.5, dy=280, at_word='vlad', name='VLAD'),
    dict(type='card', title='DRACUL = DRAGON', at_word='dragon', upto='dragon', big='DRACULA', bigy=170, bcolor='#7a2a2a'), ST('SON OF THE DRAGON', 'son', 1250, color='#7a2a2a', size=76)],
   [EM('otto', '#2f7a4a'), CI('Edirne', dy=70), dict(type='route', **{'from': 'Targoviste', 'to': 'Edirne'}, dur=2, color='#2f7a4a', icon='person', who='kid', s=.7, at_word='handed'), ST('HOSTAGES', 'hostages', 1250, color='#7a2a1e', size=100)],
   [T('kid', 'Edirne', 2.0, dy=330, face='angry', name='YOUNG VLAD'), BU('I WILL\nREMEMBER THIS.', 520, size=86)],
   [EM('wal', '#c0302a'), T('vlad', 'Targoviste', 1.8, dy=330, face='angry', at_word='throne'), ST('THE IMPALER', 'impaling', 560, color='#7a2a1e', size=100), ST('THOUSANDS', 'thousands', 1250, color='#7a2a1e', size=96)],
   [RB('1462', color='#2f7a4a'), EM('otto', '#2f7a4a'), CI('Constantinople', dy=60), T('mehmed', 'Constantinople', 1.4, dy=260, at_word='mehmed', name='MEHMED II'),
    dict(type='route', **{'from': 'Constantinople', 'to': 'Targoviste'}, dur=2.5, color='#2f7a4a', icon='sword', s=.7, at_word='invades'), dict(type='night', at_word='night'), ST('NIGHT ATTACK', 'night', 1250, color='#7a2a1e', size=90)],
   [dict(type='dim', a=.4), T('mehmed', 'Targoviste', 1.7, dy=330, face='wide', sweat=True), dict(type='count', **{'from': 0, 'to': 20000}, y=560, size=120, at_word='twenty', dur=1.4), LB('ONE WRITER SAID', 'Targoviste', dy=-200, size=48, at_word='writer')],
   [T('mehmed', 'Targoviste', 2.0, dy=330, face='wide', sweat=True), BU('NOPE.\nGOING HOME.', 520, size=96)],
   [RB('1897', color='#2a2a2a'), dict(type='card', title='BRAM STOKER', icon='book', at_word='stoker', upto='novel', big='"DRACULA"', bigy=170, bcolor='#7a2a2a'),
    EM('romania', '#c0302a', at_word='romania'), ST('NATIONAL HERO?', 'hero', 1250, color='#2a5aa0', size=90)],
   [VS('VLAD THE IMPALER?', dict(label='HERO', color='#2a5aa0', who='vlad'), dict(label='VILLAIN', color='#7a2a1e', who='vlad'), 'hero', 'villain')]]))

# ---------------------------------------------------------------- Alhambra
EPS['alhambra'] = dict(
 slug='is-the-alhambra-spanish-or-arab', bpm=96,
 CAST={'nar': NAR, 'nasrid': ('am_echo', 1.05), 'isa': ('af_bella', 1.08), 'irving': ('bm_lewis', 1.08)},
 LINES=[
  ('nar', "The Alhambra. Is it Spanish, or Arab?", 0, 1.02),
  ('nar', "Granada, 1238. The last Muslim kingdom in Spain is getting smaller. Its new ruler, Muhammad ibn al-Ahmar, starts building a palace fortress on the hill.", .3, 1.04),
  ('nasrid', "Make it beautiful.", .15, 1.0),
  ('nar', "For more than two hundred years his family, the Nasrids, keep adding. Carved ceilings, fountains, and poems written on the walls in Arabic.", .3, 1.04),
  ('nar', "Then, January 1492. Granada surrenders to Ferdinand and Isabella. Same year Columbus sails.", .25, 1.04),
  ('isa', "We'll take the palace.", .15, 1.0),
  ('nar', "The Spanish kings move in. Charles the Fifth even builds his own palace right in the middle of it.", .25, 1.04),
  ('nar', "Then it's half forgotten, until an American writer, Washington Irving, lives there in 1829 and writes a bestseller about it.", .3, 1.04),
  ('irving', "Everyone needs to see this.", .15, 1.0),
  ('nar', "Today it's one of the most visited places in Spain. Built by Arab Muslim rulers. Owned by Spain for over five hundred years.", .3, 1.04),
  ('nar', "So the Alhambra. Spanish, or Arab?", .3, 1.0)],
 scenes=dict(proj=[-4, 38], bbox=[-12, 6, 34, 46],
  layers={'granada': ['world_1400.geojson', ['Granada']], 'castile': ['world_1400.geojson', ['Castile']], 'spain': ['world_2000.geojson', ['Spain']]},
  cities={'Granada': [-3.59, 37.18], 'Seville': [-5.98, 37.39]},
  cast={'nasrid': dict(hat='kufi', cap='#c0302a', robe='#2f7a4a', beard='#1a0c06', skin='#c89a6a', pan=-.2), 'isa': dict(hat='queen', robe='#c0302a', skin='#f0c8a0', hair='#7a4a22', pan=.2),
        'irving': dict(hat='hat', robe='#2a3a6a', pan=.1)},
  cam=[[-4, 38, 70], [-3.6, 37.2, 110], [-3.6, 37.2, 110], [-3.6, 37.2, 100], [-3.6, 37.4, 80], [-3.6, 37.2, 110], [-3.6, 37.2, 100], [-3.6, 37.2, 100], [-3.6, 37.2, 110], [-4, 38, 70], [-4, 38, 60]],
  amb=['wind', 'wind', 'crowd', 'shore', 'crowd', 'crowd', 'crowd', 'wind', 'crowd', 'crowd', None],
  lines=[
   [dict(type='title', l1='THE ALHAMBRA:', l2='SPANISH OR ARAB?'), EM('spain', '#c0302a'), IC('castle', [-3.6, 37.2], 1.6, dy=40), T('nasrid', [-4, 38], 1.4, dx=-200, dy=330, face='smug')],
   [RB('GRANADA · 1238', color='#2f7a4a'), EM('granada', '#2f7a4a'), EM('castile', '#c0302a'), CI('Granada', dy=70), T('nasrid', 'Granada', 1.4, dy=280, at_word='muhammad', name='IBN AL-AHMAR'),
    IC('castle', 'Granada', 1.2, dx=170, dy=-40, at_word='palace')],
   [T('nasrid', 'Granada', 2.0, dy=330, face='smug'), BU('MAKE IT\nBEAUTIFUL.', 520, size=96)],
   [dict(type='count', **{'from': 0, 'to': 200}, suffix='+ YEARS', y=560, size=100, at_word='hundred', dur=1.2), IC('castle', 'Granada', 1.4, dy=40),
    dict(type='card', title='THE NASRIDS ADD', at_word='carved', upto='arabic', items=[['CARVED CEILINGS', 'carved'], ['FOUNTAINS', 'fountains'], ['POEMS ON THE WALLS', 'poems']], iy=1080)],
   [RB('JANUARY 1492', color='#c0302a'), EM('castile', '#c0302a'), EM('granada', '#c0302a', at_word='surrenders'), CI('Granada', dy=70), ST('SURRENDER', 'surrenders', 560, color='#c0302a', size=100), ST('+ COLUMBUS SAILS', 'columbus', 1250, color='#2a5aa0', size=80)],
   [T('isa', 'Granada', 2.0, dy=330, face='smug', name='ISABELLA'), BU("WE'LL TAKE\nTHE PALACE.", 520, size=86)],
   [EM('spain', '#c0302a'), IC('castle', 'Granada', 1.3, dx=-150, dy=40), IC('temple', 'Granada', 1.1, dx=150, dy=60, at_word='builds'), LB('CHARLES V', 'Granada', dx=150, dy=180, size=48, at_word='charles')],
   [RB('1829', color='#2a3a6a'), T('irving', 'Granada', 1.5, dy=300, at_word='washington', name='WASHINGTON IRVING', prop='book'), ST('BESTSELLER', 'bestseller', 1250, color='#2a3a6a', size=96)],
   [T('irving', 'Granada', 2.0, dy=330, face='wide', sparkle=True), BU('EVERYONE NEEDS\nTO SEE THIS.', 520, size=80)],
   [EM('spain', '#c0302a'), ST('BUILT BY ARAB\nMUSLIM RULERS', 'built', 560, color='#2f7a4a', size=72), ST('OWNED BY SPAIN\n500+ YEARS', 'owned', 1250, color='#c0302a', size=72)],
   [VS('THE ALHAMBRA IS...', dict(label='SPANISH', color='#c0302a', who='isa'), dict(label='ARAB', color='#2f7a4a', who='nasrid'), 'spanish', 'arab')]]))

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
