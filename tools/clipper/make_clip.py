"""Facecam-on-top vertical clip with title bar + word captions.
usage: python3 make_clip.py <src.mp4> <start> <end> <out.mp4> "<TITLE with *CAPS* words>" [cam x,y,w,h] [game_cx]
Transcribes the window itself (Whisper small) so captions match exactly."""
import sys, subprocess, re, json, numpy as np
from faster_whisper import WhisperModel
src, st, en, out, title = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
cam = [int(v) for v in (sys.argv[6] if len(sys.argv) > 6 else '4,292,253,140').split(',')]
gcx = int(sys.argv[7]) if len(sys.argv) > 7 else 700
dur = en - st
W, CH, TB = 1080, 600, 150          # cam height, title bar height
GH = 1920 - CH - TB                 # game area 1170
gw = int(720 * W / GH); gx = max(cam[0] + cam[2] + 4, min(1280 - gw, gcx - gw // 2))
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(st), '-t', str(dur), '-i', src, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                                   capture_output=True).stdout, dtype=np.float32)
m = WhisperModel('/home/claude/models/small', device='cpu', compute_type='int8', cpu_threads=2)
segs, _ = m.transcribe(pcm, language='en', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
words = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or []) if w.word.strip()]
SW = re.compile(r"\b(fuck\w*|motherfuck\w*|shit\w*|bitch\w*|cunt\w*|dick\w*|pussy\w*|asshole\w*|ass)\b", re.I)
SL = re.compile(r"\b(nigg\w*|n[i1]gg?a\w*|f[a@]gg?\w*|retard\w*)\b", re.I)
mask = lambda s: SL.sub(lambda m: m.group(0)[0] + '*' * (len(m.group(0)) - 1), SW.sub(lambda m: m.group(0)[0] + '*' * (len(m.group(0)) - 1), s))
def t(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
cap_y = CH + TB + GH - 330
ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", "PlayResY: 1920", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Cap,Inter,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,9,4,5,40,40,0,1",
       "Style: Title,Inter,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,0,0,5,30,30,0,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
# title: *word* -> yellow
ttl = re.sub(r"\*(.+?)\*", r"{\\c&H00D7FF&}\1{\\c&HFFFFFF&}", title)
ass.append(f"Dialogue: 2,{t(0)},{t(dur)},Title,,0,0,0,,{{\\pos({W//2},{CH + TB//2})}}{ttl}")
# captions: groups of up to 3 words, active word yellow + pop
groups, cur = [], []
for w in words:
    if cur and (len(cur) >= 3 or w[1] - cur[-1][2] > .6): groups.append(cur); cur = []
    cur.append(w)
if cur: groups.append(cur)
for gi, g in enumerate(groups):
    gend = groups[gi + 1][0][1] if gi + 1 < len(groups) else g[-1][2] + .4
    gend = min(gend, g[-1][2] + .8)
    for wi, w in enumerate(g):
        ws = w[1]; we = g[wi + 1][1] if wi + 1 < len(g) else gend
        txt = ' '.join(("{\\c&H00D7FF&\\fscx112\\fscy112}" + mask(x[0]).upper() + "{\\c&HFFFFFF&\\fscx100\\fscy100}") if j == wi else mask(x[0]).upper() for j, x in enumerate(g))
        ass.append(f"Dialogue: 1,{t(ws)},{t(max(we, ws + .05))},Cap,,0,0,0,,{{\\pos({W//2},{cap_y})}}{txt}")
open(out + '.ass', 'w').write('\n'.join(ass))
fc = (f"[0:v]split=2[a][b];[a]crop={cam[2]}:{cam[3]}:{cam[0]}:{cam[1]},scale={W}:{CH}:force_original_aspect_ratio=increase,crop={W}:{CH},unsharp=5:5:0.8[cam];"
      f"[b]crop={gw}:720:{gx}:0,scale={W}:{GH}[game];"
      f"color=c=0x0e0612:s={W}x{TB}:r=30:d={dur}[bar];"
      f"[cam][bar][game]vstack=inputs=3:shortest=1,fps=30,format=yuv420p,ass={out}.ass[v]")
cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(st), '-t', str(dur), '-i', src, '-filter_complex', fc, '-map', '[v]', '-map', '0:a',
       '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True)
json.dump({'title': title, 'words': words}, open(out + '.json', 'w'))
print('ok', out, len(words), 'words')
