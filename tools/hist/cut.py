"""Make a short cut of an episode.  usage: cut.py <src_ep_name> <keep idx,idx,...>
Creates work/<src>_s with the kept lines (spec + scenes lines/cam/amb), same slug + '-short' marker in scenes.
Then run: make.py work/<src>_s voice map page audio ; render ; mux."""
import sys, os, json, shutil
W = '/home/claude/studio/work/'
src, keep = sys.argv[1], [int(x) for x in sys.argv[2].split(',')]
SP = float(sys.argv[3]) if len(sys.argv) > 3 else 1.06
s, d = W + src, W + src + '_s'
os.makedirs(d, exist_ok=True)
ns = {}; exec(open(s + '/spec.py').read(), ns)
assert keep[0] == 0 and keep[-1] == len(ns['LINES']) - 1, 'keep must start with the hook line and end with the VS line'
with open(d + '/spec.py', 'w') as f:
    f.write('CAST=' + repr(ns['CAST']) + '\nLINES=[\n')
    for i in keep:
        l = list(ns['LINES'][i]); l[3] = round(l[3] * SP, 3); f.write(repr(tuple(l)) + ',\n')
    f.write(']\nHUMAN=' + repr(ns.get('HUMAN', ['nar'])) + '\n')
sc = json.load(open(s + '/scenes.json'))
for k in ('lines', 'cam', 'amb'):
    sc[k] = [sc[k][i] for i in keep]
sc['short_of'] = src; sc['slug'] = sc['slug'] + '-short'
json.dump(sc, open(d + '/scenes.json', 'w'), indent=0)
if os.path.exists(s + '/map.json'): shutil.copy(s + '/map.json', d + '/map.json')
print(d, len(keep), 'lines')
