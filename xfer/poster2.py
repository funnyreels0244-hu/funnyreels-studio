import json, hashlib, requests, os, time
FOLDER = '1b6PARL_ClBnnHmHblcK0W609Ndsl7zb3'
ORG = '6afce2ec388d26ff2dea3fbe'; TT = '6b0ccdff8541f09ecbee3789'; IGC = '6afce33eece6dfde5f00cc76'

def dl(fid, tries=4):
    for i in range(tries):
        r, e = run_composio_tool('GOOGLEDRIVE_DOWNLOAD_FILE', {'fileId': fid})
        if not e:
            u = r['data']['downloaded_file_content']['s3url']
            b = requests.get(u, timeout=120).content
            if b: return b
        time.sleep(3)
    raise Exception('download failed ' + fid + ' ' + str(e))

def stage(name, ids, sha):
    data = b''.join(dl(i) for i in ids)
    h = hashlib.sha256(data).hexdigest()
    assert h == sha, ('SHA MISMATCH', name, h)
    p = '/tmp/' + name + '.mp4'; open(p, 'wb').write(data)
    r, e = upload_local_file(p)
    assert not e, e
    return {'path': p, 's3key': r['s3key'], 's3_url': r['s3_url'], 'bytes': len(data)}

def post_yt(st, cap, publish_at):
    r, e = run_composio_tool('YOUTUBE_MULTIPART_UPLOAD_VIDEO', {'title': cap['yt_title'], 'description': cap['yt_desc'], 'tags': cap['yt_tags'],
        'categoryId': '27', 'privacyStatus': 'private', 'videoFile': {'name': os.path.basename(st['path']), 'mimetype': 'video/mp4', 's3key': st['s3key']}})
    assert not e, e
    vid = r['data'].get('id') or r['data'].get('response_data', {}).get('id')
    body = {'id': vid, 'status': {'privacyStatus': 'private', 'publishAt': publish_at, 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': True}}
    r2, e2 = proxy_execute('PUT', 'https://www.googleapis.com/youtube/v3/videos?part=status', 'youtube', body=body)
    return vid, (r2, e2)

def gq(K, q, v=None):
    r = requests.post('https://api.buffer.com', headers={'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json'}, json={'query': q, 'variables': v or {}}, timeout=90)
    return r.json()

M_CREATE = 'mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt } } ... on MutationError { message } } }'

def buf_post(K, channel, text, video_url, due_iso, kind):
    md = {'tiktok': {'title': text[:150], 'isAiGenerated': True}} if kind == 'tt' else {'instagram': {'type': 'reel', 'shouldShareToFeed': True, 'isAiGenerated': True}}
    v = {'i': {'channelId': channel, 'text': text, 'mode': 'customScheduled', 'dueAt': due_iso, 'schedulingType': 'automatic', 'needsApproval': False,
               'assets': [{'video': {'url': video_url}}], 'metadata': md}}
    return gq(K, M_CREATE, v)

CF = 'https://d2ol7oe51mr4n9.cloudfront.net/user_3FYrAbXuysp9C3lWjp6CbKFg7vC/'
YT = '6b0e164c8541f09ecb006c74'; IGU = '29545116165082909'

def yt_post(K, CAP, slug, url, due):  # Buffer YouTube (cap: 2 per day)
    c = CAP[slug]
    md = {'youtube': {'title': c['yt_title'][:100], 'privacy': 'public', 'categoryId': '27', 'madeForKids': False, 'notifySubscribers': True, 'isAiGenerated': True, 'embeddable': True}}
    v = {'i': {'channelId': YT, 'text': c['yt_desc'], 'mode': 'customScheduled', 'dueAt': due, 'schedulingType': 'automatic', 'needsApproval': False, 'assets': [{'video': {'url': url}}], 'metadata': md}}
    return gq(K, M_CREATE, v)

def yt_direct(CAP, slug, mid):  # Composio direct public upload, run AT the slot time
    b = requests.get(CF + mid + '.mp4', timeout=120).content; p = '/tmp/' + slug + '.mp4'; open(p, 'wb').write(b)
    up, e = upload_local_file(p); assert not e, e
    c = CAP[slug]
    r, e = run_composio_tool('YOUTUBE_MULTIPART_UPLOAD_VIDEO', {'title': c['yt_title'], 'description': c['yt_desc'] + '\n\nanimated with ai tools', 'tags': c['yt_tags'], 'categoryId': '27', 'privacyStatus': 'public', 'videoFile': {'name': slug + '.mp4', 'mimetype': 'video/mp4', 's3key': up['s3key']}})
    if e: return ('ERR', str(e)[:400])
    v = r['data'].get('video') or r['data']
    return (v.get('id'), v.get('status'))

def ig_story_local(p, name):  # story clip must be < 60 s; use video_file s3key (redirect URLs fail)
    up, e = upload_local_file(p); assert not e, e
    r, e = run_composio_tool('INSTAGRAM_POST_IG_USER_MEDIA', {'ig_user_id': IGU, 'media_type': 'STORIES', 'video_file': {'name': name, 'mimetype': 'video/mp4', 's3key': up['s3key']}})
    if e: return ('CONT_ERR', str(e)[:300])
    r2, e2 = run_composio_tool('INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH', {'ig_user_id': IGU, 'creation_id': r['data']['id'], 'max_wait_seconds': 240})
    return ('PUB', (r2 or {}).get('data'), str(e2)[:200])
