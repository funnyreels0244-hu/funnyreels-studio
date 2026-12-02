"""Growth-rules gate (GROWTH_RULES.md). usage: gate.py <video.mp4> [caption text]
Checks: R1 length 25-44 s, R2 motion in first 1.2 s, vertical 1080x1920, audio present, R3 send-prompt in caption.
Exit 0 = PASS, 1 = FAIL. Prints one line per check."""
import sys, json, subprocess
import numpy as np

def probe(p):
    o = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height', '-of', 'json', p],
                       capture_output=True, text=True).stdout
    return json.loads(o)

def frame(p, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', p, '-frames:v', '1', '-vf', 'scale=108:192,format=gray',
                          '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).astype(float)

def main():
    p = sys.argv[1]; cap = sys.argv[2] if len(sys.argv) > 2 else None
    info = probe(p); dur = float(info['format']['duration'])
    v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]
    has_a = any(s['codec_type'] == 'audio' for s in info['streams'])
    res = []
    LONG = '-v2' in p
    res.append(('R1 length 25-44s (v2: 55-180s)', (55 <= dur <= 180) if LONG else (25 <= dur <= 44), f'{dur:.1f}s'))
    res.append(('vertical 1080x1920', (v['width'], v['height']) == (1080, 1920), f"{v['width']}x{v['height']}"))
    res.append(('audio', has_a, ''))
    a, b = frame(p, 0.15), frame(p, 1.2)
    diff = float(np.mean(np.abs(a - b))) if a.size and a.size == b.size else 0
    res.append(('R2 motion in first 1.2s', diff >= 2.0, f'mean pixel change {diff:.1f} (need >=2.0)'))
    if cap is not None:
        ok = 'send this to' in cap.lower() or 'send it to' in cap.lower() or 'tag the friend' in cap.lower() or 'tag someone' in cap.lower()
        res.append(('R3 send prompt in caption', ok, ''))
    bad = [r for r in res if not r[1]]
    for n, ok, note in res: print(('PASS ' if ok else 'FAIL ') + n, note)
    print('GATE', 'PASS' if not bad else 'FAIL')
    sys.exit(1 if bad else 0)

main()
