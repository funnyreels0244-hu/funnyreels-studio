# Handbook: youtube
Job: YouTube uploads and health.

Read this before every run. It holds every mistake made in this job, by you or by whoever had it before you, and how not to repeat it. Add to it, never delete from it.

## Mistakes and lessons
- 2026-12-24: Found three broken uploads and only left a note. Nothing got fixed for hours. LESSON: Fix a broken upload in the same run or raise the alarm. An upload counts only when YouTube shows it processed with a real length.

- 2026-12-24: YouTube Studio said "Daily upload limit reached, wait 24 hours or verify" at 12:30 PM and again at 1:58 PM. The day's uploads ran about 8 AM to 12:25 PM. If ny_plates or scone1 is refused before Friday noon, that is this limit, not a broken file. Don't raise an alarm for it and don't keep retrying: the main chat tries again Friday 11:20 AM and 2:30 PM. Neither video is due before Friday 6 PM.
- 2026-12-24: xmas_scone1 WvEdbLEL864 (27 s) is the OLD version, still booked for Friday 6 PM as the fallback. The better one is media:cc2/cc_xmas_scone1.mp4 (22.5 s). When the new one is up and shows Scheduled, the main chat sets WvEdbLEL864 to private. Only one may go public.
- 2026-12-24: Buffer refuses a second YouTube post on the same day ("maximum 1"), so Friday 6 PM and Saturday 6 PM must go through YouTube itself.
## Mistakes other houses made that you must not make either
- A note is not a fix. If something is broken, fix it now or raise the alarm.
- Never write done, fine or verified unless you looked at the real thing this run.
- Never call another worker's warning false without proof.
- For YouTube always use the account named funnyreels. The default account is a different channel.
- Follow the newest order from Asem, not an old routine.

## Working notes (worker 2)
- 2026-12-24: The Buffer connector in the chat is a different Buffer login and answers "not allowed". Read Buffer only through buffer.yml.
- 2026-12-24: When the API allowance is gone, the public watch page still proves a live video: right title, our channel, and a view count that is going up. The player itself may ask for a sign-in there. Leave that alone.
- 2026-12-24: A native video can also have a leftover Buffer draft (norad does: 6b2b2c27c966e5f43cfd42e8). Check for a live copy before turning any draft on.
- 2026-12-24: The videos scheduled inside YouTube Studio for Dec 24 and 25 (carol, what-if Japan, yule lads, scone 1) have no Buffer draft, and Buffer refuses a second YouTube post within about 24 hours. When the API allowance is also gone, the only rescue is YouTube Studio, so raise the alarm right away.
- 2026-12-24: MY MISTAKE: I asked Asem to approve a title I made up for the plates video, but its title and description were already in eps/ny_plates.json. LESSON: look in eps/<slug>.json (yt_title, captions.youtube) before saying a title is missing or asking him.
- 2026-12-24: Main chat has one-time upload jobs too. ny_plates: its job runs 3:06 AM ET Dec 25, two minutes before mine (possible retry 3:06 AM Dec 26). At 3:08 list the newest uploads first, wait until about 3:20, list them again, and upload only if ny_plates is still not there. One copy only.
- 2026-12-24: xmas_carolbells was replaced on YouTube: 5YBhYstud0o is the only copy that may go out. gvy88Yq3O_Q is the old version, set to private on purpose. Never publish or delete it.
- 2026-12-24: xmas_whatif_kfc was replaced on YouTube: WFTLjmzb93U is the only copy that may go out. CQLg08f-ArU is the old version, set to private on purpose. Never publish or delete it.
- 2026-12-24: xmas_yulelads was replaced on YouTube: XCHU3SQY7Jk is the only copy that may go out. JFD597bg0mM is the old version, set to private on purpose. Never publish or delete it.
- 2026-12-24: The cloud browser shows "Video unavailable" on every Short, also on ones that play fine. Before believing it, open a video already proven live as a control. The better proof without the API: fetch the watch page from the Composio workbench and read playabilityStatus OK, lengthSeconds, channelId, isPrivate false and publishDate. The channel's /about page gives subscribers, views and videos.
- 2026-12-24: Two one-time reminders for Friday still name uploads that are gone: 10 AM "Make Iceland's 13 Santas public" (bujPUkvQUuo) and 6 PM "Make heist part 1 public" (j38v7pMLgU8). They can't publish anything. The real copies, XCHU3SQY7Jk and the scone 1 copy that is booked that day, go public by themselves. An error from those reminders is not a broken video: check the real copy.
- 2026-12-24: Without the API, the watch page's playabilityStatus gave ERROR for deleted uploads and LOGIN_REQUIRED for private ones that still exist. That shows a private copy is still there, not that it works.
- 2026-12-25: These three replace the older notes above. yule lads: only oOrVtFrnoRM may go out (XCHU3SQY7Jk and JFD597bg0mM are private old copies). scone 1: only QwXpbuvrEW8 (WvEdbLEL864 is a private old copy). plates: only QnqiNT1i--8, already up, do not upload again. All three read processed with their right publish time at 3:13 AM ET.
- 2026-12-25: "Public and playable" is not the same as "being shown". The what-if Japan Short (WFTLjmzb93U) had 1 view after 9 hours while the other Christmas Shorts have 900+. LESSON: at every check read the view count of the last day's videos too, and report one that is stuck near zero.
- 2026-12-25: Buffer read that works through buffer.yml: query($a:PostInput!){post(input:$a){id status dueAt text error{message} metadata{... on YoutubePostMetadata{title privacy}} assets{... on VideoAsset{source}}}} with variables {"a":{"id":"<post id>"}}. The Composio workbench has no ffmpeg or ffprobe; read the length from the mp4 header instead.
- 2026-12-25: The API allowance worked at 3:13 AM ET and was gone at 6:08 AM ET, and I did not find out what used it. LESSON: do the full check and any upload right at 3:08, and don't count on an API rescue at 6:08 or later. Buffer reads through buffer.yml still work.
- 2026-12-25: What-if Japan (WFTLjmzb93U) stuck at 1 view: the main chat opened it in YouTube Studio and found no notice and no restriction (claude/main-chat/research/youtube-studio-dec25.md). Don't ask Asem to look again and don't re-upload it.
- 2026-12-25: Opening about 10 watch pages in a few minutes got a tiny empty page back (about 3 KB). That is not a broken video. Read the channel's /shorts page once instead: it lists every public Short with its views.
- 2026-12-25: At 8:08 AM ET the API allowance was still gone, and the watch pages came back empty (3 KB) from the first one. A buffer.yml job waited about 3 minutes for a free runner, and an 8 AM one from another job took 9. LESSON: start it, then look for the answer in a second call; don't wait for it inside the same workbench call, which is cut off at 180 seconds.
- 2026-12-25: Best go-live proof when the API allowance is gone: https://www.youtube.com/feeds/videos.xml?channel_id=UCTstce3VmzjjBVOMSMZK4sg lists the newest public videos with the exact second each went live. Yule lads: 10:00:14 AM ET. Then open that one watch page for playable, length and channel.
- 2026-12-25: When the /watch page comes back empty (3 KB), open https://www.youtube.com/shorts/<id> instead: same playable, length, channel and publish-time fields, and it worked on the first try at 1:09 PM ET. Buffer posts can go live a few minutes late (Coca-Cola Santa: 1:04:12 PM for a 1:00 PM slot), so wait until about 10 minutes after the slot before calling it missed.
- 2026-12-25: To start buffer.yml from the workbench, "inputs" must be a JSON string (json.dumps), not a dictionary; my first try was refused for that.
- 2026-12-25: Eiffel Tower for Sat 6 PM: the approved file is cc2/cc_tower_pull.mp4 at media commit 94fe69990e8a9c24f5f3eda1d8564a68f686b6a6 (new opening), not cc_tower_yt.mp4. The queue note still named the old file, so a 6:08 AM rescue would have put up the wrong opening. Corrected in postqueue.json. LESSON: before any rescue upload, read the newest claude/main-chat/decisions-* doc in the "reels" Project for the file name.
- 2026-12-25: Saturday 3 AM plan. The main chat's 3:14 AM job uploads the Eiffel Tower (6 PM) and the Swiss invasion (10 AM, cc2/cc_swisstrip.mp4), then takes plates QnqiNT1i--8 off the schedule. The Swiss one has no line in postqueue.json, and I found his yes only in that job's own text (Dec 25, 5:15 PM), not in a decisions doc. Don't upload it yourself without a written yes; do check at 10:08 whether it went public.
- 2026-12-25: The 6:08 AM rescue can fail, because the allowance was already gone at 6:08 this morning. LESSON: on Saturday do the check at 3:08, stay until about 3:30, and list the uploads again. If the Eiffel Tower is not there by then, start Backup right away and don't wait for 6:08.
- 2026-12-25: buffer.yml waited 12 minutes for a free runner at 6:09 PM because video renders were using them. Start it first thing in the run.
