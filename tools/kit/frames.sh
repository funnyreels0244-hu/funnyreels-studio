# usage: frames.sh out.jpg cols t1 t2 ...  (stills of the work in /tmp/w_sw)
o=$1; c=$2; shift 2; cd /home/claude/fr/clean/tools/cb3d; rm -rf /tmp/fr_$$; T=$(echo "$@" | tr ' ' ','); CHROME_PATH=/usr/bin/google-chrome timeout 500 node render.mjs ${W:-/tmp/w_sw} /tmp/fr_$$ --stills=$T 2>&1 | grep -v -E "Canvas2D|404" | tail -2; n=$(ls /tmp/fr_$$ | wc -l); python3 - /tmp/fr_$$ $o $c <<'Q'
import sys,glob; from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/*.jpg'),key=lambda f:float(f.split('_')[-1][:-4])); c=int(sys.argv[3]); r=-(-len(fs)//c); w=2000//c; h=w*16//9; S=Image.new('RGB',(c*w,r*h))
for i,f in enumerate(fs): S.paste(Image.open(f).resize((w-3,h-3)),((i%c)*w,(i//c)*h))
S.save(sys.argv[2],quality=88)
Q
