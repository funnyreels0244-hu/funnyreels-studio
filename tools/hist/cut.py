"""Make a short cut of an episode.  usage: cut.py <src_ep_name> <keep idx,idx,...>
Creates work/<src>_s with the kept lines (spec + scenes lines/cam/amb), same slug + '-short' marker in scenes.
Then run: make.py work/<src>_s voice map page audio ; render ; mux."""
import sys, os, json, shutil
W = '/home/claude/studio/work/'
src, keep = sys.argv[1], [int(x) for x in sys.argv[2].split(',')]
SP = float(sys.argv[3]) if len(sys.argv) > 3 else 1.10
MIDQ = (sys.argv[4] != 'no') if len(sys.argv) > 4 else True
Q = ('nar', 'Which side so far? Comment it.', 0.2, 1.08, None)
SUF = sys.argv[5] if len(sys.argv) > 5 else 's'   # 's' = short cut, 'f' = full-length with new hook + mid-question
s, d = W + src, W + src + '_' + SUF
os.makedirs(d, exist_ok=True)
ns = {}; exec(open(s + '/spec.py').read(), ns)
assert keep[0] == 0 and keep[-1] == len(ns['LINES']) - 1, 'keep must start with the hook line and end with the VS line'
with open(d + '/spec.py', 'w') as f:
    f.write('CAST=' + repr(ns['CAST']) + '\nLINES=[\n')
    QPOS = max(2, len(keep) // 2) if MIDQ else -1
    for n, i in enumerate(keep):
        if n == QPOS: f.write(repr(Q) + ',\n')
        l = list(ns['LINES'][i]); l[3] = round(l[3] * SP, 3); f.write(repr(tuple(l)) + ',\n')
    f.write(']\nHUMAN=' + repr(ns.get('HUMAN', ['nar'])) + '\n')
sc = json.load(open(s + '/scenes.json'))
for k in ('lines', 'cam', 'amb'):
    sc[k] = [sc[k][i] for i in keep]
QPOS = max(2, len(keep) // 2) if MIDQ else -1
if QPOS > 0:
    sc['lines'].insert(QPOS, [dict(type='stamp', text='COMMENT YOUR SIDE', at_word='which', y=820, color='#c0302a', size=96),
                              dict(type='stamp', text='WHO WINS SO FAR?', at_word='comment', y=1180, color='#2a5aa0', rot=0.08, size=86)])
    sc['cam'].insert(QPOS, sc['cam'][QPOS - 1]); sc['amb'].insert(QPOS, sc['amb'][QPOS - 1])
sc['short_of'] = src; sc['slug'] = sc['slug'] + ('-short' if SUF == 's' else '-v2')
json.dump(sc, open(d + '/scenes.json', 'w'), indent=0)
if os.path.exists(s + '/map.json'): shutil.copy(s + '/map.json', d + '/map.json')
print(d, len(keep), 'lines')
