"""New map story from one small plan file: writes eps/<slug>.json, .3d.json and .act.json.
usage: newmap.py plan.json    plan = {slug,title,seed,yt_title,captions,first_comment,facts,sets,cast,lines:[[who,text,mood,{stage}]],gaps,sfx,beds,mutes,fx,sp,yt_drop}
stage words: see tools/cb3d/scenes/xmas_ep/mapauto.js. mood words: tools/accent/act.py. With yt_drop it also writes <slug>_yt (shorter cut, same voices)."""
import json, sys
NAMES = {'fr': 'FRANCE', 'mc': 'MONACO', 'de': 'GERMANY', 'uk': 'BRITAIN', 'us': 'USA', 'it': 'ITALY', 'id': 'INDONESIA', 'pl': 'POLAND', 'ch': 'SWITZERLAND', 'ye': 'YEMEN', 'et': 'ETHIOPIA', 'in': 'INDIA', 'cn': 'CHINA', 'tr': 'TURKEY', 'nl': 'NETHERLANDS', 'br': 'BRAZIL', 'es': 'SPAIN', 'be': 'BELGIUM', 'pe': 'PERU', 'ca': 'CANADA', 'jp': 'JAPAN'}
def tts(t): return ('...' + t[3:].lower()) if t.startswith('...') else t.lower()
P = json.load(open(sys.argv[1])); s = P['slug']; L = P['lines']; who = []
for l in L:
    if l[0] not in who: who.append(l[0])
ep = {"title": P['title'], "badge": "TRUE STORY", "theme": {"seed": P.get('seed', 7)}, "cast": {w: {"ref": "us", "flag": P['cast'].get(w, {}).get('flag', w), "name": NAMES.get(w, w.upper()), "voice": f"designed:{w}"} for w in who}, "v2": {"loop_to_start": True}, "captions": P['captions'], "yt_title": P['yt_title'], "first_comment": P['first_comment'], "facts": P['facts'], "lines": [{"who": l[0], "text": l[1], "tts": tts(l[1])} for l in L]}
mood = {str(i): l[2] for i, l in enumerate(L) if l[0] != 'us'}
d = {"scene": "xmas_ep", "d3": {"module": "mapauto", "stage": {"sets": P['sets'], "cast": P['cast'], "lines": {str(i): l[3] for i, l in enumerate(L) if len(l) > 3 and l[3]}}, "mood": mood}, "mix": "tools/voiceab/mix3.sh", "audio": {"preproc": True, "gap_default": .12, "gap_before": P.get('gaps', {}), "tail": P.get('tail', .5), "ev": {}, "fx": P['sfx'], "beds": P.get('beds', []), "music": {"fn": "music3", "level": .12, "duck": .045, "flat_level": .1, "mutes": P.get('mutes', [])}, "moves": {"gain": 1.0}}}
def w(n, x): json.dump(x, open(f'eps/{n}', 'w'), indent=1, ensure_ascii=False)
w(f'{s}.json', ep); w(f'{s}.3d.json', d); w(f'{s}.act.json', {"mood": mood, "fx": P.get('fx', {}), "sp": P.get('sp', {})})
if P.get('yt_drop'):
    e2 = {**ep, "voices_of": s}; d2 = json.loads(json.dumps(d)); d2['audio']['drop'] = P['yt_drop']; w(f'{s}_yt.json', e2); w(f'{s}_yt.3d.json', d2)
print(s, len(L), 'lines | act:', ','.join(str(i) for i, l in enumerate(L) if l[0] != 'us'), '| usa:', [(i, l[1]) for i, l in enumerate(L) if l[0] == 'us'])
