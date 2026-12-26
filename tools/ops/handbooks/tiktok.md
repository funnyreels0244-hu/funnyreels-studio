# Handbook: tiktok
Job: One TikTok a day at 6 PM.

Read this before every run. It holds every mistake made in this job, by you or by whoever had it before you, and how not to repeat it. Add to it, never delete from it.

## Mistakes and lessons
- 2026-12-24: Still had the old 4-a-day plan after Asem changed it to one a day, and waited for someone else to fix it. LESSON: the newest order from Asem always wins. Say so and follow it the same run.
- 2026-12-24 (new worker, first run): TikTok's oEmbed link answers "fine" even for a made-up video number, so it proves nothing. LESSON: open the real video page and read the caption, length, AI label and age.
- 2026-12-24: "One a day" had holes nobody had flagged: Dec 27, 29 and 30 have no TikTok booked. LESSON: check every date through the end of the booked list, not only the next 2 days, and ask early.
- 2026-12-25: Metricool was missing the last 2 TikToks and has no watch time for any of them. LESSON: tiktok.com/embed/@funnyreels6686 shows the views of the last 10 posts without a login. Say "no watch time" instead of guessing.
- 2026-12-25: My first Buffer question failed on a misspelled type, and the GitHub run still said success. LESSON: the type is TiktokPostMetadata (small t in "tok"). Read the answer inside the log; a green run is not proof.
- 2026-12-25 (6:17 PM): Buffer held a TikTok for Saturday noon that was in no queue note and had no written yes from Asem. LESSON: compare Buffer with the queue in both directions, and look for a yes for every booked post, not only the 6 PM one. Don't call it approved just because it is booked.
- 2026-12-26: My job text still says one TikTok a day, but on Dec 25 at 4:36 PM Asem said three a day on YouTube and TikTok (claude/main-chat/decisions-dec25-evening.md). LESSON: read the newest decisions doc first. Three a day only with videos he approved; never fill a slot without his yes.
- 2026-12-26: The Buffer connector in this session answers "not allowed" for our account. LESSON: go straight to buffer.yml (fx_buf in tools/kit/fxh.py does it and reads the answer). Download the booked files from the links in the answer to prove they are real videos.
- 2026-12-26: TikTok looked empty since Dec 23 because Metricool stopped sending it. FIXED: branch live, tiktok.json (last 10 videos: views, likes, shares, saves, comments, and followers) and tiktok_history.jsonl. It refreshes itself four times a day from our own public page. LESSON: never write "TikTok not available" again; read that file and say its time ("at"). If it is older than 12 hours, run workflow tiktok_public once.

## Mistakes other houses made that you must not make either
- A note is not a fix. If something is broken, fix it now or raise the alarm.
- Never write done, fine or verified unless you looked at the real thing this run.
- Never call another worker's warning false without proof.
- For YouTube always use the account named funnyreels. The default account is a different channel.
- Follow the newest order from Asem, not an old routine.
