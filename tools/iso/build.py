import json,sys,pathlib,subprocess
ep=pathlib.Path(sys.argv[1]);base=pathlib.Path(__file__).parent
T=json.load(open(ep/'voice/timing.json'));meta=json.load(open(ep/'ep.json'))
dur=round(T['duration']+0.5,2)
js=(open(base/'engine.js').read()+'\n'+open(base/'lib.js').read()+'\n'+open(ep/'scenes.js').read()+'\n'+open(base/'tail.js').read())
js=js.replace('__TIMING__',json.dumps(T)).replace('__EP__',json.dumps(meta))
html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"IT";src:url("assets/inter-tight-var.woff2") format("woff2");font-weight:100 900;}}
html,body{{margin:0;background:#000;overflow:hidden}}canvas{{width:1080px;height:1920px;display:block}}
.fl{{font-family:"IT";font-weight:900;position:absolute;opacity:0}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920" data-no-timeline>
<canvas id="c" width="1080" height="1920"></canvas><span class="fl">x</span></div>
<script>window.__hf=window.__hf||{{}};window.__hf.buildReady=window.__hf.buildReady||{{}};window.__hf.buildReady.scene=new Promise(r=>{{window.__sceneReady=r;}});</script>
<script>
{js}
</script></body></html>'''
open(ep/'index.html','w').write(html)
open(ep/'_node.js','w').write(js)
out=subprocess.run(['node',str(ep/'_node.js')],capture_output=True,text=True)
if out.returncode:print(out.stderr[:2000]);sys.exit(1)
d=json.loads(out.stdout);d['duration']=dur
json.dump(d,open(ep/'cues.json','w'),indent=0)
# coverage check
gaps=[];sc=sorted(d['scenes']);t=0
for a,b in sc:
    if a>t+0.01:gaps.append((round(t,2),round(a,2)))
    t=max(t,b)
if t<dur-0.05:gaps.append((round(t,2),dur))
print('built',ep.name,'dur',dur,'scenes',len(sc),'cues',len(d['cues']),'gaps',gaps)
