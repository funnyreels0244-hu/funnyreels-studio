"""Make a longer cut of a map video by putting new lines between the old ones (TikTok needs 60 s+), without redoing any numbers by hand.
usage: extend.py <base slug> <new slug> <plan.json> [voices of the base] [voices out]
plan = {"insert": {"<after old line>": [{"who","text","mood","gap","stage":{...},"fx":phonemes}]}, "change": {"<old line>": {...}}, "sfx": [["S(x1) - 0.1","pop",0.4]], "json": {...}, "facts": [...], "yt_drop": [...]}
new lines can be named x1, x2 ... in order inside sfx, beds and mutes; old numbers keep meaning the OLD line."""
import json, re, sys, os, shutil
b, n, pf = sys.argv[1:4]; P = json.load(open(pf)); ep = json.load(open(f'eps/{b}.json')); d3 = json.load(open(f'eps/{b}.3d.json')); act = json.load(open(f'eps/{b}.act.json'))
new = []; mp = {}; xs = {}
def tts(t): return re.sub(r'^\.\.\.', '', t).lower() if not t.startswith('...') else '...' + t[3:].lower()
k = 0
for i, l in enumerate(ep['lines']):
    mp[i] = len(new); c = P.get('change', {}).get(str(i)); l = dict(l)
    if c and c.get('text'): l['text'] = c['text']; l['tts'] = c.get('tts') or tts(c['text'])
    new.append(('old', i, l, c))
    for x in P['insert'].get(str(i), []): k += 1; xs[k] = len(new); new.append(('new', k, {'who': x['who'], 'text': x['text'], 'tts': x.get('tts') or tts(x['text'])}, x))
def re_i(s): 
    if not isinstance(s, str): return s
    return re.sub(r'([SEW])\((x?)(\d+)', lambda m: f"{m[1]}({xs[int(m[3])] if m[2] else mp[int(m[3])]}", s)
ep['lines'] = [q[2] for q in new]; ep.update(P.get('json', {})); ep['facts'] = ep.get('facts', []) + P.get('facts', [])
st = d3['d3']['stage']; L = {}
for i, q in st['lines'].items():
    q = dict(q); 
    if 'propTo' in q: q['propTo'] = mp[q['propTo']]
    L[str(mp[int(i)])] = q
A = d3['audio']; A['gap_before'] = {str(mp[int(i)]): v for i, v in A['gap_before'].items()}
for kind in ('fx', 'beds'): A[kind] = [[re_i(z) for z in f] for f in A.get(kind, []) + P.get('sfx' if kind == 'fx' else 'beds', [])]
A['music']['mutes'] = [[re_i(z) for z in f] for f in A['music'].get('mutes', []) + P.get('mutes', [])]
M = {str(mp[int(i)]): v for i, v in act['mood'].items()}; F = {str(mp[int(i)]): v for i, v in act.get('fx', {}).items()}; S = {str(mp[int(i)]): v for i, v in act.get('sp', {}).items()}
todo = []
for j, (kind, i, l, x) in enumerate(new):
    if not x: continue
    j = str(j)
    if x.get('stage') is not None:
        q = dict(x['stage'])
        if 'propTo' in q: z = str(q['propTo']); q['propTo'] = xs[int(z[1:])] if z[0] == 'x' else mp[int(z)]
        L[j] = q
    if x.get('gap') is not None: A['gap_before'][j] = x['gap']
    if x.get('mood'): M[j] = x['mood']
    if x.get('text'): F.pop(j, None)
    if x.get('fx'): F[j] = x['fx']
    if x.get('sp'): S[j] = x['sp']
    if kind == 'new' or x.get('text'): todo.append((int(j), l['who']))
st['lines'] = L; act['mood'] = M; act['fx'] = F; act['sp'] = S; d3['d3']['mood'] = M
json.dump(ep, open(f'eps/{n}.json', 'w'), indent=1, ensure_ascii=False); json.dump(d3, open(f'eps/{n}.3d.json', 'w'), indent=1, ensure_ascii=False); json.dump(act, open(f'eps/{n}.act.json', 'w'), indent=1, ensure_ascii=False)
if len(sys.argv) > 5:
    o = sys.argv[5]; os.makedirs(o, exist_ok=True)
    for i, j in mp.items():
        if (j, ep['lines'][j]['who']) not in todo: shutil.copy(f'{sys.argv[4]}/line{i:02d}.wav', f'{o}/line{j:02d}.wav')
print(n, len(new), 'lines; act:', ','.join(str(j) for j, w in todo if w != 'us'), '| usa:', [(j, ep['lines'][j]['text']) for j, w in todo if w == 'us'], '| x:', xs)
