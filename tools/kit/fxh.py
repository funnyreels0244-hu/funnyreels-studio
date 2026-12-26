
import os,json,base64,time,hashlib,subprocess,io,contextlib
import datetime as fxdt, re as fxre
FXR='https://api.github.com/repos/funnyreels0244-hu/funnyreels-studio'
FXM='https://static.metricool.com/planner/202612/8126449-file-'
CH='UCTstce3VmzjjBVOMSMZK4sg'
YTc='6b0e164c8541f09ecb006c74'; IGc='6afce33eece6dfde5f00cc76'; TTc='6b0ccdff8541f09ecbee3789'
def fx_quiet(f,*a,**k):
    b=io.StringIO()
    with contextlib.redirect_stdout(b): r=f(*a,**k)
    return r
def fx_api(m,p,q=None,body=None):
    kw={}
    if q: kw['query_params']=q
    if body is not None: kw['body']=body
    return fx_quiet(proxy_execute,m,FXR+p,'github',**kw)
def fx_gget(path,ref='main'):
    r,e=fx_api('GET',f'/contents/{path}',{'ref':ref})
    return base64.b64decode(r['content']).decode(), r['sha']
def fx_run_wf(wf,inputs):
    old={x['id'] for x in fx_api('GET',f'/actions/workflows/{wf}/runs',{'per_page':20})[0]['workflow_runs']}
    r,e=fx_api('POST',f'/actions/workflows/{wf}/dispatches',body={'ref':'main','inputs':inputs})
    if e: return ('ERR',e,None)
    for _ in range(12):
        time.sleep(3)
        for x in fx_api('GET',f'/actions/workflows/{wf}/runs',{'per_page':10})[0]['workflow_runs']:
            if x['id'] not in old: return (x['id'],x['status'],x['conclusion'])
    return ('?',None,None)
def fx_jobs(*ids):
    for i in ids:
        r,e=fx_api('GET',f'/actions/runs/{i}/jobs',{'per_page':40}); print(i,[(j['name'],j['status'],j['conclusion']) for j in r['jobs']])
def fx_waitrun(i,wait=100):
    t0=time.time(); r={}
    while time.time()-t0<wait:
        r,e=fx_api('GET',f'/actions/runs/{i}')
        if r.get('status')=='completed': break
        time.sleep(5)
    return r.get('status'),r.get('conclusion')
def fx_review(slug,run,wait=140):
    st,c=fx_waitrun(run,wait)
    if st!='completed': return st
    d=json.loads(fx_gget(f'review/{slug}.json','media')[0]); return d.get('model_used'),d.get('scores') or d,d.get('fix')
def fx_commit_many(files,msg):
    for k in range(3):
        head=fx_api('GET','/git/ref/heads/main')[0]['object']['sha']; tree=fx_api('GET',f'/git/commits/{head}')[0]['tree']['sha']
        t,e=fx_api('POST','/git/trees',body={'base_tree':tree,'tree':[{'path':p,'mode':'100755' if p.endswith('.sh') else '100644','type':'blob','content':c} for p,c in files.items()]})
        if e: return ('ERR tree',e)
        c,e=fx_api('POST','/git/commits',body={'message':msg,'tree':t['sha'],'parents':[head]})
        if e: return ('ERR commit',e)
        r,e=fx_api('PATCH','/git/refs/heads/main',body={'sha':c['sha'],'force':False})
        if not e: return c['sha'][:8]
        time.sleep(2)
    return ('ERR ref',e)
def fx_buf(query,vars_={}):
    i=fx_run_wf('buffer.yml',{'query':query,'variables':json.dumps(vars_)})[0]; print('buf run',i,fx_waitrun(i,90))
    j=fx_api('GET',f'/actions/runs/{i}/jobs')[0]['jobs'][0]['id']
    r,e=fx_api('GET',f'/actions/jobs/{j}/logs'); s=r if isinstance(r,str) else json.dumps(r)
    m=fxre.findall(r'RESULT_START\s*\n\S+Z (.*?)\n\S+Z RESULT_END',s,fxre.S); return (json.loads(m[-1]) if m else s[-1500:])
def ym(t): return {'youtube':{'title':t,'privacy':'public','madeForKids':False,'isAiGenerated':False,'notifySubscribers':True,'categoryId':'1','type':'short'}}
im={'instagram':{'type':'reel','shouldShareToFeed':True,'isAiGenerated':True}}
def tm(t): return {'tiktok':{'title':t,'isAiGenerated':True}}
def fx_dl(slug):
    os.makedirs('/home/user/xm',exist_ok=True); p=f'/home/user/xm/raw_{slug}.mp4'; subprocess.run(['curl','-sfL','-o',p,f'https://raw.githubusercontent.com/funnyreels0244-hu/funnyreels-studio/media/cc2/cc_{slug}.mp4?x={int(time.time())}'],check=True); return p
def fx_enc(src,out):   # needs: pip install imageio-ffmpeg
    import imageio_ffmpeg; FF=imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([FF,'-y','-loglevel','error','-threads','2','-i',src,*'-c:v libx264 -preset veryfast -threads 2 -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -r 30 -c:a aac -b:a 208k -ar 48000 -ac 1 -movflags +faststart'.split(),out],check=True); return os.path.getsize(out)//1024
def fx_drive_bundle(fid,sha):
    r,e=fx_quiet(run_composio_tool,'GOOGLEDRIVE_DOWNLOAD_FILE',{'fileId':fid})
    d=r.get('data',r); b=subprocess.run(['curl','-sfL',d['downloaded_file_content']['s3url']],capture_output=True).stdout
    assert hashlib.sha256(b).hexdigest()==sha,len(b); return json.loads(b)
def fx_mkv(ch,text,due,fid,meta,off=1300): return {'channelId':ch,'text':text,'dueAt':due,'mode':'customScheduled','schedulingType':'automatic','assets':[{'video':{'url':FXM+fid+'.mp4','metadata':{'thumbnailOffset':off}}}],'metadata':meta}
def fx_post(items):
    ks='abcdefgh'[:len(items)]; q='mutation('+','.join(f'${k}: CreatePostInput!' for k in ks)+'){'+' '.join(f'{k}: createPost(input:${k}){{ __typename ... on PostActionSuccess {{ post {{ id dueAt }} }} ... on MutationError {{ message }} }}' for k in ks)+'}'
    return fx_buf(q,dict(zip(ks,items)))
def fx_ep(s): return json.loads(fx_gget(f'eps/{s}.json')[0])
def pat(slug,args,secs=60,gap=3):   # YouTube: always account funnyreels, retries the shared quota
    t0=time.time(); n=0; e=''
    while time.time()-t0<secs:
        n+=1; r,e=fx_quiet(run_composio_tool,slug,args,account='funnyreels')
        if not e: return n,(r or {}).get('data') or {}
        time.sleep(gap)
    return -n,str(e)[-250:]
def fx_feed():
    x=subprocess.run(['curl','-sL','-m','20',f'https://www.youtube.com/feeds/videos.xml?channel_id={CH}'],capture_output=True,text=True).stdout
    return list(zip(fxre.findall(r'<yt:videoId>(.*?)<',x),fxre.findall(r'<title>(.*?)</title>',x)[1:],fxre.findall(r'<published>(.*?)<',x)[1:]))
def fx_bundle(fid,sha,msg):   # {'main':{path:text},'media':{path:base64}} from Drive into both branches
    from concurrent.futures import ThreadPoolExecutor
    b=fx_drive_bundle(fid,sha); out=[]
    for br,enc in (('main','utf-8'),('media','base64')):
        fs=b.get(br) or {}
        if not fs: continue
        def bl(kv):
            r,e=fx_api('POST','/git/blobs',body={'content':kv[1],'encoding':enc}); assert not e,e; return kv[0],r['sha']
        with ThreadPoolExecutor(4) as ex: S=list(ex.map(bl,fs.items()))
        for _ in range(3):
            h=fx_api('GET',f'/git/ref/heads/{br}')[0]['object']['sha']; tr=fx_api('GET',f'/git/commits/{h}')[0]['tree']['sha']
            t,e=fx_api('POST','/git/trees',body={'base_tree':tr,'tree':[{'path':p,'mode':'100644','type':'blob','sha':x} for p,x in S]}); assert not e,e
            c,e=fx_api('POST','/git/commits',body={'message':msg,'tree':t['sha'],'parents':[h]}); assert not e,e
            r,e=fx_api('PATCH',f'/git/refs/heads/{br}',body={'sha':c['sha'],'force':False})
            if not e: out.append(c['sha'][:8]); break
            time.sleep(2)
        else: out.append('ERR '+str(e))
    return out
