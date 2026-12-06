"""History-map video pipeline.  usage: make.py <epdir> <step...>
steps: voice  map  page  audio  mux  all-but-render
epdir has spec.py (CAST, LINES, HUMAN) and scenes.json (proj, bbox, layers, cities, cast, cam, lines, amb, bpm)."""
import sys, os, json, math, glob, subprocess, re
ST = '/home/claude/studio'; G = '/home/claude/untrusted/skillvet/historical-basemaps/geojson/'
ep = os.path.abspath(sys.argv[1]); steps = sys.argv[2:]
SCN = json.load(open(f'{ep}/scenes.json'))
def run(*a, **k): print('>', ' '.join(a)); subprocess.run(a, check=True, **k)

def step_voice():
    run('python3', f'{ST}/tools/dialog_voice2.py', ep)
    run('python3', f'{ST}/tools/align.py', ep)

def step_map():
    lon0, lat0 = SCN['proj']; K = math.cos(math.radians(lat0)); bb = SCN['bbox']
    proj = lambda c: [round((c[0] - lon0) * K, 3), round(-(c[1] - lat0), 3)]
    def polys(g):
        return [g['coordinates']] if g['type'] == 'Polygon' else (g['coordinates'] if g['type'] == 'MultiPolygon' else [])
    def keep(r, pad=(0, 0)): return any(bb[0] - pad[0] <= c[0] <= bb[1] + pad[0] and bb[2] - pad[1] <= c[1] <= bb[3] + pad[1] for c in r)
    PAD = (45, 35)  # land must also cover what the zoomed-out camera sees, not just the story box
    step = max(.03, (bb[1] - bb[0]) / 1500)
    def dec(r, s):
        o = []; last = None
        for c in r:
            p = proj(c)
            if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) > s: o.append(p); last = p
        return o if len(o) >= 3 else None
    cache = {}
    def load(f):
        if f not in cache: cache[f] = json.load(open(G + f))
        return cache[f]
    def layer(f, names=None, s=step, pad=(0, 0)):
        res = []
        for ft in load(f)['features']:
            n = ft['properties'].get('NAME') or ''
            if names and n not in names: continue
            for pg in polys(ft['geometry']):
                if not keep(pg[0], pad): continue
                r = dec(pg[0], s)
                if r: res.append(r)
        return res
    M = {'proj': [lon0, lat0], 'land': layer('world_2000.geojson', s=step * 1.3, pad=PAD), 'layers': {}}
    for k, (f, names) in SCN.get('layers', {}).items():
        M['layers'][k] = layer(f, set(names)); print('layer', k, len(M['layers'][k]))
        if not M['layers'][k]: print('  WARNING empty layer', k)
    M['cities'] = {k: proj(v) for k, v in SCN.get('cities', {}).items()}
    json.dump(M, open(f'{ep}/map.json', 'w'), separators=(',', ':'))
    print('map', os.path.getsize(f'{ep}/map.json') // 1024, 'KB', 'land', len(M['land']))

def step_page():
    T = json.load(open(f'{ep}/voice/timing.json')); dur = round(T['lines'][-1]['end'] + 2.2, 2)
    assert len(SCN['lines']) == len(T['lines']), ('scenes lines', len(SCN['lines']), 'voice lines', len(T['lines']))
    h = open(f'{ST}/tools/hist/engine.html').read()
    sc = {'cast': SCN.get('cast', {}), 'cam': SCN['cam'], 'lines': SCN['lines'], 'series': SCN.get('series')}
    h = h.replace('__T__', json.dumps(T)).replace('__MAP__', open(f'{ep}/map.json').read()).replace('__DUR__', str(dur)).replace('__SC__', json.dumps(sc))
    os.makedirs(f'{ep}/assets', exist_ok=True)
    if not os.path.exists(f'{ep}/assets/inter-tight-var.woff2'):
        run('cp', f'{ST}/work/ww3/assets/inter-tight-var.woff2', f'{ep}/assets/')
    open(f'{ep}/index.html', 'w').write(h); print('page dur', dur)

def step_audio():
    T = json.load(open(f'{ep}/voice/timing.json')); L = T['lines']; ls = lambda i: L[i]['start']
    nrm = lambda s: ''.join(c for c in s.lower() if c.isalnum())
    def wt(i, p):
        for w in L[i]['words']:
            if nrm(w['w']).startswith(nrm(p)): return w['s']
        print('  WARN word not found', i, p); return ls(i)
    def TW(i, at):
        if at is None: return ls(i)
        if isinstance(at, (int, float)): return ls(i) + at
        a, _, b = str(at).partition('+'); return wt(i, a) + (float(b) if b else 0)
    D = round(L[-1]['end'] + 2.2, 2)
    A = f'{ST}/sfxlib/amb/'; S = f'{ST}/sfxlib/'; WI = lambda n: glob.glob(S + 'whatif/' + n + '-*.mp3')[0]
    C = []; c = lambda t, ty, **k: C.append(dict(t=round(t, 3), type=ty, **k)); h = []
    H = lambda f, t, g=-8, p=0, v=.2: h.append(dict(file=f, t=round(t, 3), gain_db=g, pan=p, verb=v))
    H(A + 'timpani_hit.wav', 0.02, -6, 0, .3); c(0.05, 'boom', g=.6)
    for i, arr in enumerate(SCN['lines']):
        for e in arr or []:
            t = TW(i, e.get('at_word', e.get('when'))); ty = e['type']; sfx = e.get('sfx')
            if ty == 'ribbon': H(A + 'whoosh_heavy.wav', t - .3, -11, 0, .3); H(A + 'timpani_hit.wav', t + .05, -11, 0, .35); c(t, 'whoosh')
            elif ty == 'stamp': c(t, 'stamp'); H(A + 'door_slam.wav', t, -12, 0, .3)
            elif ty == 'bubble': c(t, 'pop')
            elif ty in ('card', 'vs', 'magnifier'): c(t, 'swish')
            elif ty == 'count': c(t, 'count', t1=t + e.get('dur', 1.6), **{'from': e['from'], 'to': e['to'], 'step': max(1, abs(e['to'] - e['from']) / 26)})
            elif ty == 'flash': c(t, 'boom', g=.7)
            elif ty == 'shake': H(A + 'timpani_hit.wav', t, -6, 0, .4); c(t, 'boom', g=.8)
            elif ty == 'empire' and e.get('reveal'): H(A + 'gong_hit.wav', t, -14, 0, .3)
            elif ty == 'route':
                for k in range(int(e.get('dur', 2) / .45)): H(A + 'step_floorboard.wav', t + k * .45, -17, .2)
            elif ty == 'token' and e.get('move'): H(A + 'whoosh_airy.wav', TW(i, e['move'].get('at_word', e.get('at_word'))), -12)
            elif ty == 'icon' and e.get('grow'):
                for k in range(min(e.get('n', 1), 10)): H(A + 'tick_glass.wav', t + k / e['grow'], -16, (k % 3 - 1) * .6)
            if ty == 'vs': H(A + 'timpani_hit.wav', TW(i, e['lt']), -9, -.4, .3); H(A + 'timpani_hit.wav', TW(i, e['rt']), -9, .4, .3)
            if ty == 'token' and e.get('sparkle'): H(WI('sparkle'), t, -10, 0, .4)
            if sfx:  # explicit extra sound: name or [name, gain]
                for s in (sfx if isinstance(sfx, list) and sfx and isinstance(sfx[0], list) else [sfx]):
                    n, g = (s, -10) if isinstance(s, str) else s
                    f = A + n + '.wav' if os.path.exists(A + n + '.wav') else (S + n + '.wav' if os.path.exists(S + n + '.wav') else WI(n))
                    H(f, t, g, 0, .25)
    json.dump({'duration': D, 'cues': C}, open(f'{ep}/cues.json', 'w'))
    AMB = {'desert': (A + 'desert.wav', -23), 'night': (S + 'crickets.wav', -16), 'wind': (A + 'wind_gale.wav', -27), 'sea': (S + 'ocean.wav', -19),
           'crowd': (A + 'walla.wav', -18), 'shore': (A + 'waves_sand.wav', -20), 'fire': (S + 'fire.wav', -20)}
    beds = []; amb = SCN.get('amb', []); i = 0
    while i < len(L):
        a = amb[i] if i < len(amb) else None; j = i
        while j + 1 < len(L) and (amb[j + 1] if j + 1 < len(amb) else None) == a: j += 1
        if a:
            for nm in a.split('+'):
                f, g = AMB[nm]; beds.append(dict(file=f, start=max(0, ls(i) - .2), end=(ls(j + 1) if j + 1 < len(L) else D), gain_db=g, fade=.5))
        i = j + 1
    P = dict(duration=D, voice='voice/vo.wav', timing='voice/timing.json', music='music.wav', music_db=-16, duck=.75, bed_duck=.55, sfx='sfx.wav', sfx_db=-9,
             beds=beds, hits=h, pan={'nar': 0}, verb={'nar': .06})
    for k in SCN.get('cast', {}): P['pan'][k] = SCN['cast'][k].get('pan', 0); P['verb'][k] = .18
    json.dump(P, open(f'{ep}/mix_rich.json', 'w'), indent=0)
    run('python3', f'{ST}/tools/iso/sfx.py', 'cues.json', 'sfx.wav', cwd=ep)
    run('python3', f'{ST}/tools/music_maqsum.py', 'voice/timing.json', 'music.wav', str(SCN.get('bpm', 104)), cwd=ep)
    run('python3', f'{ST}/tools/mix_rich.py', 'mix_rich.json', 'final.wav', cwd=ep)

def step_mux():
    name = os.path.basename(ep); out = f'{ST}/exports/{SCN.get("slug", name)}.mp4'
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', f'{ep}/video.mp4', '-i', f'{ep}/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', out)
    T = json.load(open(f'{ep}/voice/timing.json')); open(f'{ep}/script.txt', 'w').write(' '.join(l['text'] for l in T['lines']))
    subprocess.run(['python3', f'{ST}/tools/qa/check_video.py', out, '--script', f'{ep}/script.txt'])
    print('OUT', out)

for s in steps:
    {'voice': step_voice, 'map': step_map, 'page': step_page, 'audio': step_audio, 'mux': step_mux}[s]()
