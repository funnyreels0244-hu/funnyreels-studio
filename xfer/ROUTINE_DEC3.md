# ROUTINE addendum, Dec 2–3 (rebuilt Dec 3, 5 PM, after the cloud workspace was replaced)
Read with xfer/ROUTINE.md (repo copy is from Dec 1). This file is the source of truth for Dec 2+.

## Restore (every run)
- Workspace: Buffer key in /home/claude/studio/.secrets/buffer_key (chmod 600, never in git). If missing, Asem must resend.
- Workbench (Composio session "sang") resets often:
  - exec the gzipped poster2.py inline (the repo has xfer/poster2.py; download via GITHUB_GET_REPOSITORY_CONTENT + base64).
  - Set K, IG=IGC, OWN/REPO, ME (editPost mutation), MC=M_CREATE.
  - CAP = json of Drive 1Qvy_EMmN-8SGyAF3Zm3CEc2WkhujIDA9 (captions v5).
- IG stories: in the workbench, pip imageio-ffmpeg → requests.get(cloudfront mp4) → ffmpeg -t 20 → ig_story_local.
- Video → cloudfront: GitHub media branch download_url → upload_local_file → hhiggs media_import_url(s3_url) → check with HEAD.

## Rules learned Dec 2–3
- YouTube PUT status: always the FULL status object. Upload id = r['data']['video']['id'].
- Data API quota ~3 uploads/day; it resets ~3 AM ET. Analytics API is separate (not affected).
- Chrome: work only on Funnyreels accounts. Do not touch Fahad Babakr's channel (another account in the same Chrome).
- No paid tools (getanyapi etc.). Asem: everything free.
- No "send this to" in captions (0 shares in 40 reels). TikTok: person-story + #storytime, ≤5 tags. IG: "year + twist".
- Narrator for NEW episodes: am_puck (Asem picked voice 3). Test B (library/compass/tooth) stays am_michael.
- Comment replies: casual, accurate, take a side nicely; skip political ones.

## State (Dec 3, 5 PM)
- Re-renders done 02:14–03:48Z (Test B new hooks + 2-parters with Puck). Media branch is updated.
- cloudfront: pizza c10146c1-a21d-405e-b322-cd766596674a, empire c4ac02c4-e01c-4ffc-866b-da0c1ec237ba, arthur a255ae9a-dcd9-4cd1-b301-affc75f915b5.
- YouTube direct with publishAt:
  - nafis NRqlNFUL1NY Dec 3 17Z
  - napoleon ceYeLk9dBQ4 Dec 3 20Z
  - troy d9sB_ZmNRW8 Dec 4 17Z
  - vikings LPYgOpXwDN8 Dec 4 20Z
  - empire ojcVsmRJL5Q Dec 5 17Z
  - sixty ZgSop7Et7Tk Dec 5 20Z
- Buffer Sat Dec 5:
  - TikTok + IG: pizza 15Z, empire 17Z.
  - YouTube Buffer: pizza 15Z, arthur 23Z.
  - TODO tonight: TikTok + IG sixty 20Z, arthur 23Z (queues were 10/10).
- Sun Dec 6 (library, robin, compass, tooth): not queued yet.
- 2-parters for week 2: Ibn Firnas part 1/2, Assassins part 1/2.
- 12 YouTube replies posted Dec 2 (verified via API Dec 3). TikTok: 15 off-topic posts set to Only me, bio updated.
- New research Dec 3: claude/competitor-stickmans-explain.md (face-first character, "you / in Japan" hooks, 1/day, 35–45 s).
- Lost in the reset: local exports/, xfer/stories, testweek.csv rows after Dec 1 (the project doc test-week-log.md has them).

- Dec 4, 3:30 AM: Sunday YouTube direct uploads:
  - robin -m47Ym-Y6OA publishAt Dec 6 17Z
  - compass X-UrrIQ-s1c publishAt Dec 6 20Z
- Dec 3 evening: all 12 Thursday posts were live. Sun Buffer (TikTok/IG) has library 15Z + robin 17Z; compass/tooth still to add. YouTube Buffer has library 15Z + tooth 23Z.
