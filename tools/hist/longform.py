"""Weekly long video: join a series' episodes into one 16:9 YouTube video (8-10 min) with chapter cards.
usage: python3 tools/hist/longform.py <out.mp4> "<Series title>" ep1.mp4 ep2.mp4 ...   (vertical 1080x1920 inputs)
Each episode is centered on a blurred, darkened copy of itself (1920x1080), preceded by a 2 s chapter card.
Prints YouTube chapter timestamps for the description."""
import sys, subprocess, json, os, tempfile
out, title, eps = sys.argv[1], sys.argv[2], sys.argv[3:]
FF = os.environ.get('FFMPEG', 'ffmpeg'); FP = os.environ.get('FFPROBE', 'ffprobe')
def dur(p):
    r = subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', p], capture_output=True, text=True)
    return float(json.loads(r.stdout)['format']['duration'])
tmp = tempfile.mkdtemp(); parts = []; t = 0.0; chapters = []
font = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
CARD = 1.5
def esc(s): return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")
for i, ep in enumerate(eps, 1):
    card = f'{tmp}/c{i}.mp4'
    txt = esc(f'{title}  EP.{i}')
    # EP.1 starts straight on its hook (no card, no dead air); later cards are 1.5 s with a soft chime
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'lavfi', '-i', f'color=c=0x1a0f08:s=1920x1080:d={CARD}:r=30',
        '-f', 'lavfi', '-i', f'sine=frequency=660:sample_rate=48000:duration={CARD}',
        '-vf', f"drawtext=fontfile={font}:text='{txt}':fontcolor=0xffd35a:fontsize=84:x=(w-tw)/2:y=(h-th)/2",
        '-af', 'volume=0.18,afade=t=in:d=0.03,afade=t=out:st=0.12:d=0.6,aformat=channel_layouts=stereo',
        '-t', str(CARD), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', card], check=True)
    wide = f'{tmp}/e{i}.mp4'
    subprocess.run([FF, '-y', '-v', 'error', '-i', ep, '-filter_complex',
        '[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:3,eq=brightness=-0.25[bg];'
        '[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,fps=30,format=yuv420p[v]',
        '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-ar', '48000', wide], check=True)
    if i == 1:
        chapters.append((t, f'EP.{i}')); t += dur(wide); parts += [wide]
    else:
        chapters.append((t, f'EP.{i}')); t += CARD + dur(wide); parts += [card, wide]
lst = f'{tmp}/list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out], check=True)
print('total', round(t, 1), 's')
for s, name in chapters: print(f'{int(s//60)}:{int(s%60):02d} {name}')
