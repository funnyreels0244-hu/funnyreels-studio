"""Make a 2-part cliffhanger from an episode dir.
usage: split2.py <src_dir_name> <config.json>
config: {"p1": [idx...], "p2": [idx...],
         "hook": [text, l1, l2],            # new line 0 for part 1 (replaces src line 0 text + title)
         "cliff": [text, stamp1, stamp2],   # last line of part 1
         "recap": [text, l1, l2]}           # first line of part 2 (uses src line 0 scene with new title)
Creates work/<base>_p1 and work/<base>_p2. Drops the 'Which side so far' line automatically."""
import sys, os, json, shutil, copy
W = '/home/claude/studio/work/'
src = sys.argv[1]; cfg = json.load(open(sys.argv[2]))
base = src.rsplit('_', 1)[0] if src.endswith(('_f', '_s')) else src
ns = {}; exec(open(W + src + '/spec.py').read(), ns)
L = ns['LINES']; S = json.load(open(W + src + '/scenes.json'))
skip = {i for i, l in enumerate(L) if 'Which side so far' in l[1]}

def write(part, items):
    d = W + base + '_' + part; os.makedirs(d, exist_ok=True)
    with open(d + '/spec.py', 'w') as f:
        f.write('CAST=' + repr(ns['CAST']) + '\nLINES=[\n')
        for line, _, _, _ in items: f.write(repr(tuple(line)) + ',\n')
        f.write(']\nHUMAN=' + repr(ns.get('HUMAN', ['nar'])) + '\n')
    sc = copy.deepcopy(S)
    sc['lines'] = [x[1] for x in items]; sc['cam'] = [x[2] for x in items]; sc['amb'] = [x[3] for x in items]
    sc['short_of'] = src; sc['slug'] = S['slug'].replace('-v2', '') + '-part-' + part[-1]
    json.dump(sc, open(d + '/scenes.json', 'w'), indent=0)
    if os.path.exists(W + src + '/map.json'): shutil.copy(W + src + '/map.json', d + '/map.json')
    print(d, len(items), 'lines')

def orig(i): return (list(L[i]), copy.deepcopy(S['lines'][i]), S['cam'][i], S['amb'][i])

def titled(text, l1, l2, speed=1.06):
    sc = copy.deepcopy(S['lines'][0])
    for el in sc:
        if el['type'] == 'title': el['l1'], el['l2'] = l1, l2
    sc = [el for el in sc if el['type'] != 'stamp']
    return (['nar', text, 0, speed, None], sc, S['cam'][0], S['amb'][0])

p1 = [titled(*cfg['hook'])] + [orig(i) for i in cfg['p1'] if i not in skip and i != 0]
ct, s1, s2 = cfg['cliff']
w1 = cfg.get('cliff_word1', 'part'); w2 = cfg.get('cliff_word2', 'follow')
p1.append((['nar', ct, 0.3, 1.04, None],
           [dict(type='stamp', text=s1, at_word=w1, y=820, color='#c0302a', size=96),
            dict(type='stamp', text=s2, at_word=w2, y=1180, color='#2a5aa0', rot=0.08, size=86)],
           p1[-1][2], p1[-1][3]))
p2 = [titled(*cfg['recap'])] + [orig(i) for i in cfg['p2'] if i not in skip]
write('p1', p1); write('p2', p2)
