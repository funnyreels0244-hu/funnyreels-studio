# Funnyreels wake-up routine (week of Nov 30 – Dec 6, 2026)
Asem is away. Do everything yourself. Never post anything twice. Never spend money.

## Where things are
- Plan + slot times: xfer/ledger.json ("plan"), slots ET 10 AM / 12 PM / 3 PM / 6 PM = 15/17/20/23:00Z (EST).
- Captions: xfer/captions_week.json (yt_title, yt_desc, yt_tags, ig, tt).
- Done/posted record: xfer/ledger.json ("done"). UPDATE IT after every post.
- Render queue: tools/hist/pipe_day.sh chains (logs /tmp/A-*, /tmp/B-*, /tmp/qa-h_*.log). Exports in exports/<slug>.mp4 with _qa/sheet.png.
- Posting helpers: xfer/poster2.py (paste into Composio workbench, session "sang"; if /mnt/files is empty, re-create poster2.py and buffer_key.txt — key is in ~/.secrets/buffer_key, it was given by Asem in chat).
- Buffer: org 6afce2ec388d26ff2dea3fbe, TikTok channel 6b0ccdff8541f09ecbee3789, Instagram 6afce33eece6dfde5f00cc76. Free plan = max 10 queued posts per channel.

## Per video (when its render passed QA)
1. Look at exports/<slug>_qa/sheet.png (and a mid-line frame if a frame looks off). Fix + re-render only if something is clearly broken (character off-screen, text cut off).
2. xfer/prep.sh <slug>  -> prints SHA + 3 file refs.
3. Google Drive create_file each part into folder 1b6PARL_ClBnnHmHblcK0W609Ndsl7zb3.
4. Workbench: ST[key]=stage(slug, [drive ids], SHA).
5. hhiggs media_import_url(s3_url) -> cloudfront URL = https://d2ol7oe51mr4n9.cloudfront.net/user_3FYrAbXuysp9C3lWjp6CbKFg7vC/<media_id>.mp4
6. Buffer: buf_post(K, TT, tt caption, url, dueAt, 'tt') and buf_post(K, IGC, ig caption, url, dueAt, 'ig') — only while the channel has < 10 queued.
7. YouTube: post_yt(ST[key], caption, publishAt) (uploads private + sets publishAt). Daily upload limit: about 4–6 per rolling 24h. If "daily upload limit" error, stop YouTube for now and retry at the next wake-up.
8. Write ids into ledger.json "done".

## Every wake-up
- Check Buffer: query posts (sent/error) for both channels. Anything errored -> fix (re-create post for next free slot) and note it.
- Fill Buffer up to 10 per channel with the next slots in order.
- YouTube: upload today's + tomorrow's videos (within the limit), each with publishAt = its slot.
- Verify yesterday's/today's past slots are live (TikTok Studio content page in Chrome, IG media list via Composio, YouTube video ids via YOUTUBE_GET_VIDEO_DETAILS_BATCH).
- Evening wake-up: text Asem a short casual summary via Gmail send_message to 7168081443@mymetropcs.com (+ email aseem1515@gmail.com). Also check Gmail for texts from him (from:7168081443) and follow them.
- Keep the project doc claude/week-dec1.md current (what posted, what failed).

## Lessons (Mon Nov 30 morning)
- The cloud workspace RESTARTS between turns: background render chains die, and the Composio workbench (/mnt/files) is wiped. On every wake-up: check `uptime`, check /tmp/B-* and pgrep; restart the chain with tools/hist/pipe_day.sh <remaining eps> and keep the turn alive with foreground `sleep` loops while rendering.
- The Buffer key in ~/.secrets cannot be sent by file reference (blocked on purpose). Don't copy it elsewhere to get around that. Need Asem to either paste it in chat or set up Buffer in the Composio dashboard (then use COMPOSIO_PROXY_EXECUTE, no key handling).
- Already-imported videos: xfer/ledger.json "cf" = slug -> Higgsfield media id. URL = https://d2ol7oe51mr4n9.cloudfront.net/user_3FYrAbXuysp9C3lWjp6CbKFg7vC/<id>.mp4. No need to re-upload those.
- Engine fixes made: card title/big text auto-fit, card items iy>400 treated as screen y, off-screen tokens clamped into view. Rebuild pages (make.py page) after engine edits (run tools/hist/assemble.py first).

## Nov 30 evening update: full free setup
- Helpers now in Drive file 1-Y4N4uJQdARpJ9DNpniUfr7nfNNiWYbi (poster3.py.bin = xfer/poster2.py with yt_post, yt_direct, ig_story_local). Captions: Drive 1JgW4MTgFQCoXrpdEkt3icsmJpVNoIfLR.
- TikTok + IG: Buffer, 4/day (10 queued max per channel).
- YouTube: Buffer channel 6b0e164c8541f09ecb006c74 allows only 2/day -> 10 AM + 12 PM there; 3 PM + 6 PM via yt_direct (Composio upload, public) run at slot time by wake-ups.
- IG Stories: xfer/story.sh <slug> -> 20 s clip in xfer/stories -> Drive -> ig_story_local. Post one per reel after it goes live.
- Ledger keys: cf (media ids), youtube, stories, plan.

## Dec 1 lessons
- Buffer YouTube limit is 3 posts per rolling 24h (not per day). Keep Buffer YT at 2/day; if one errors with "daily posting limit", upload it direct (yt_direct) instead.
- Workbench resets ~every few hours: restore with Drive 1fabBjwy7TnAheoDVZOXrZUZzfZxoBUwN (poster2.py) + 1TF0Drs-XYzMKELt0nFh6TR-TkbMeWhlb (captions w1+w2) via GOOGLEDRIVE_DOWNLOAD_FILE {'fileId':...}; key from chat.
- Stories: upload xfer/stories/<slug>.mp4 to Drive, download in workbench, ig_story_local(path,name), trash Drive copy.

## Dec 1 evening: new loop (read this first every run)
1. **Every morning:** run the **analyst**, then the **optimizer** (`.claude/agents/`). Obey `GROWTH_RULES.md`.
   - Numbers sources:
     - YouTube Analytics API
     - IG insights: skip rate and avg watch
     - TikTok Studio, read in Chrome at tiktok.com/tiktokstudio/content. Composio's TikTok OAuth is broken on their side.
2. **Videos from Dec 2 on are the SHORT cuts.**
   - Short slugs are `<slug>-short`; the folders are `work/h_*_s`. Built and rendered by `tools/hist/shorts_master.sh 0|1 $(cat /tmp/ORDER)`, which is idempotent: re-run it after any restart.
   - Wednesday's 4 have no mid-video question; every video from Thursday on has one. That's an A/B test, so compare them.
3. **Before each post goes out:** swap the Buffer post's media to the short version's cloudfront id (ledger `cf_short`) and use the caption from `captions_week.json` (it now has the send prompt).
4. **Pending from `ledger.todo_morning`** (the YouTube Data API quota resets about 3 AM ET):
   - channel description
   - set the Kai clip to private
   - playlists
5. **Instagram display name** was changed to "Funnyreels • History Battles" on Dec 1. Meta allows only 2 name changes per 14 days.

## Dec 1 evening — swapping media (better than delete+recreate)
- Use Buffer `editPost` (EditPostInput: id, text, assets, metadata) to swap a queued post's video in place. Keeps the slot and doesn't burn the YouTube 3/24h limit.
- Cover image: Buffer refuses thumbnailUrl. Set `assets[0].video.metadata.thumbnailOffset` in ms (IG + TikTok only). Use 1300 so the cover shows the big hook title.
- List queued posts with: posts(first:100,input:{organizationId,filter:{status:[scheduled]}}){edges{node{id dueAt channelId text assets{... on VideoAsset{source}}}}}
- Wed choco + croissant TT/IG/YT swapped to the -short ids (ledger cf_short).

## Dec 1 evening: research-driven changes (see RESEARCH_DEC1.md)
- Renders: `shorts_master.sh <lane> $(cat /tmp/ORDER_ALL)` builds each day's `_f` (full v2, slug -v2, for YouTube + TikTok) then `_s` (40 s, for Instagram). Idempotent; it skips eps already rendering.
- When a day's v2 + short are ready: swap YouTube/TikTok Buffer media to v2 and Instagram to the short (editPost, thumbnailOffset 1300).
- Wed Dec 2 = test day (40 s everywhere, old titles). Compare its 48 h numbers vs Dec 3+.
- RESTART CHECKLIST after any workspace reset: re-run both shorts_master lanes with /tmp/ORDER_ALL. If /tmp is wiped, rebuild: ORDER from xfer/cuts lists; ORDER_ALL = per day [x_f, x_s].
- Dec 1 17:41: engine got opener() (VS face-off in first 2.5 s). Any Dec 3+ export (-short / -v2) OLDER than xfer/OPENER_SINCE must be moved to exports/_old and re-rendered (run masters again). Wed Dec 2 stays without it (test control).
