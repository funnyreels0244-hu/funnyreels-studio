
import time,json,base64,requests,subprocess,os
O,RP='funnyreels0244-hu','funnyreels-studio'
CF='https://d2ol7oe51mr4n9.cloudfront.net/user_3FYrAbXuysp9C3lWjp6CbKFg7vC/{}.mp4'
CH={'6b0ccdff8541f09ecbee3789':'TT','6afce33eece6dfde5f00cc76':'IG','6b0e164c8541f09ecb006c74':'YT'}
def gh(slug,args):
    r,e=run_composio_tool(slug,args)
    if e: raise Exception(str(e)[:300])
    return r['data']
def lastrun(wf):
    rs=gh('GITHUB_LIST_WORKFLOW_RUNS_FOR_A_WORKFLOW',{'owner':O,'repo':RP,'workflow_id':wf,'per_page':1})['workflow_runs']
    return rs[0] if rs else {}
def joblog(rid):
    jid=gh('GITHUB_LIST_JOBS_FOR_A_WORKFLOW_RUN',{'owner':O,'repo':RP,'run_id':rid})['jobs'][0]['id']
    return gh('GITHUB_DOWNLOAD_JOB_LOGS_FOR_A_WORKFLOW_RUN',{'owner':O,'repo':RP,'job_id':jid})['details']
def bq(query,variables=None,wait=150):
    t0=time.time(); prev=lastrun('buffer.yml').get('id')
    gh('GITHUB_CREATE_A_WORKFLOW_DISPATCH_EVENT',{'owner':O,'repo':RP,'workflow_id':'buffer.yml','ref':'main','inputs':json.dumps({'query':query,'variables':json.dumps(variables or {})})})
    while time.time()-t0<wait:
        time.sleep(5); x=lastrun('buffer.yml')
        if x.get('id')!=prev and x.get('status')=='completed': break
    else: return None
    s=joblog(x['id']); i=s.rfind('RESULT_START'); j=s.rfind('RESULT_END'); seg=s[i:j]; k=seg.find('{')
    return json.loads(seg[k:].split('\n')[0])
def mget(name):
    d=gh('GITHUB_GET_REPOSITORY_CONTENT',{'owner':O,'repo':RP,'path':'media','ref':'media'})
    u={i['name']:i['download_url'] for i in d['content']}[name]
    return requests.get(u,timeout=180).content
M_EDIT='mutation($i: EditPostInput!){ editPost(input:$i){ __typename ... on PostActionSuccess { post { id dueAt assets { ... on VideoAsset { source } } } } ... on MutationError { message } } }'
M_CREATE='mutation($i: CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id dueAt channelId assets { ... on VideoAsset { source } } } } ... on MutationError { message } } }'
