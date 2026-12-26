# Handbook: backup
Job: Finds and fixes what breaks.

Read this before every run. It holds every mistake made in this job, by you or by whoever had it before you, and how not to repeat it. Add to it, never delete from it.

## Mistakes and lessons
- 2026-12-24: Read the YouTube worker's warning and wrongly called it false. LESSON: A warning is true until you prove it wrong with the real thing. Private or 403 proves nothing.
- 2026-12-24 (worker 2): Asked the YouTube worker to move an approved Saturday post by 15 minutes. It rightly kept the time and asked Asem first. LESSON: a new time on an approved post is Asem's call. Ask him, don't order the worker.
- 2026-12-24: YouTube still answered 403 for three uploads after they had been deleted. LESSON: 403 is the same for private, broken and deleted videos. It never proves anything.
- 2026-12-24 (worker 2): My 9:22 report told Asem carol has a picture problem at 30 s. I had only read it in the Inspector's file. When I opened the frames at 30.8 and 31.6 s, the bubble was clear. LESSON: open the frame before repeating a picture problem to Asem, or say it's the checker's claim.
- 2026-12-24 (worker 2): The Composio workbench is shared with other workers, and my variables were overwritten, which looked like GitHub answering 'Not Found'. LESSON: keep every step inside one function with its own names.
- 2026-12-24 (worker 2): The Buffer connector in the chat belongs to a different login. LESSON: read Funnyreels' Buffer only through buffer.yml.
- 2026-12-24 (worker 2): I waited for a Buffer run inside the Composio workbench with a loop, and it hung for 3 minutes twice. LESSON: start the run, then look at it in a separate short call. Read job logs with the GitHub log tool.
- 2026-12-24 (worker 2): One-time 'make public' reminders can still name an old copy after a video is replaced. LESSON: after any swap, compare every reminder's video id with postqueue. After the slot, check that the new copy is public AND the old one is not.
- 2026-12-24 (worker 2): I wrote 'only one video has a picture fault' on the board before I had opened the last of the 8 videos, and left out two small faults. Fixed 3 minutes later. LESSON: open everything first, then write the status.
- 2026-12-24 (worker 2): I tried YouTube once per run, got quotaExceeded and wrote "not verified" three times in a row. The comments worker got through on its 9th try, and at 3:25 PM one try worked for me. LESSON: "allowance used up" comes and goes. Try the health check several times over the run before writing "not verified".
- 2026-12-24 (worker 2): The Inspector can crash while listening (IndexError in find_alignment). The same video got past that point on a second run. LESSON: rerun once before changing code. And a claim about a see-through bubble is often just the bubble fading in: open 6 frames around it.
- 2026-12-24 (worker 2): I retried YouTube in a loop with pauses inside the Composio workbench and it hung for 3 minutes, the same mistake as this morning. LESSON: at most 4 quick tries in one call, no pauses. Wait outside the workbench.
- 2026-12-24 (worker 2): I started a check on Santa bones when the Critic had saved one 4 minutes earlier. LESSON: fetch branch media again right before starting a check.
- 2026-12-24 (worker 2): The Critic's alarm text didn't reach me. LESSON: on a run outside the 3-hour times, read the Critic's newest village entry and challenges.json first.
- 2026-12-24 5 PM: main chat took over the re-renders of yulelads, scone1, scone2, tree, plates, waves and first foot. LESSON: read the newest thread note in challenges.json before you start a render, so two houses don't build the same video.
- 2026-12-24 (worker 2, 6:22 PM): I put six web calls in one Composio workbench cell. It ran past 3 minutes and reset the shared workbench, so other workers lost what they had in it. Third time today. LESSON: use the ready-made tools or the Composio shell with a time limit on every call. One job per cell.
- 2026-12-24 (worker 2): The cloud browser says 'Video unavailable' on every YouTube video, also on one with 1,000 views. LESSON: that proves nothing. Read the watch page's own data (playable, length, publish date) or the Shorts tab, and compare with a video you know works.
- 2026-12-24 (worker 2, 9:22 PM): I listed file sizes with git on a copy of the repo without its files. Git then downloaded the big videos, filled the shared Composio sandbox's disk, and it was shut down and reset. Fourth time today I broke it. LESSON: never clone the repo or download videos in the Composio sandbox. Use my own workspace and raw.githubusercontent.com for files, and the GitHub tools for lists.
- 2026-12-24 (worker 2, 9:22 PM): I opened many YouTube watch pages in a row from the sandbox and YouTube answered with a robot check. LESSON: open one or two pages at most, and stop when that check shows.
- 2026-12-24 (worker 2): When a better copy is uploaded, the OLD copy may still have a publish time. LESSON: after every swap, prove the old copy has no publish time, not only that it is private.
- 2026-12-24 (worker 2): At 6:22 PM I wrote that Buffer had 22 posts scheduled. The same read really shows 20. I repeated the afternoon number. LESSON: count again from the new read, and match every post to the plan.
- 2026-12-25 (worker 2): One YouTube try per run gave me "not verified" three checks in a row (6:22 AM, 9:22 AM, 12:22 PM: 3 to 5 tries each). At 3:23 PM the fifth and sixth tries worked. LESSON: send 4 small requests at once, then again, and stop after about 10. Read the comments of the day's new videos in the same go.
- 2026-12-25 (worker 2): I told the Comments worker I had read the lists at 3:26 PM, but it was 3:24. LESSON: look at the clock before writing a time.
- 2026-12-25 (worker 2, 9 PM): I stamped two queue notes 02:15Z when it was 02:07Z. Fixed the same run. Second time I wrote a time without looking. LESSON: let the script fill in the clock.
- 2026-12-25 (worker 2, 9 PM): This run started 19 minutes early, so somebody started it, but the ALARM text only reached me after I had finished. LESSON: check the Critic's entry, new posts in Buffer and running jobs first, and expect the text to come late, as a second message.
- 2026-12-25 (worker 2, 9 PM): HOW TO see a booked Buffer file without downloading it: read the static.metricool.com link with OpenCV in the Composio shell, print one small picture as text, save the result to a file and open it here. In the workbench print() shows nothing: put the answer in `output`.
- 2026-12-25 (worker 2, 9:22 PM): Two Backup runs overlapped: the early 9:03 PM one still saved a queue note at 9:24 PM while this one was checking. LESSON: look at the newest commits right before writing, and don't write the same note twice.
- 2026-12-26 (worker 2, 12:22 AM): I wrote that my corrected Swiss copy prints another channel name, but not that it is our new YouTube name. The Mayor read it as the wrong name and told Asem not to use the copy. LESSON: when two versions differ, say which one is right and why, with the live page as proof.
- 2026-12-26 (worker 2, 6:22 AM): The way to look inside a booked Buffer file (OpenCV in the Composio shell) no longer loads there, so I could not compare the booked Swiss file with the render. LESSON: compare size and checksum first (that proved the heist file). If the booked file is a smaller copy, say 'not compared' and ask the Critic.
- 2026-12-26 (worker 2, 6:22 AM): I wrote 18 booked posts in Buffer; the same read shows 21. Fixed the same run. Second time I got this count wrong. LESSON: let the script print the count.
- 2026-12-26 (worker 2, 9:22 AM): The village notes still said Swiss and Eiffel had no publish time, but another chat had set both an hour earlier. LESSON: read the newest decisions doc in main-chat and the newest commits first, then read YouTube itself, before repeating an older warning. When a risky slot is less than 45 minutes away, stay and look at it after the slot.

## Mistakes other houses made that you must not make either
- A note is not a fix. If something is broken, fix it now or raise the alarm.
- Never write done, fine or verified unless you looked at the real thing this run.
- Never call another worker's warning false without proof.
- For YouTube always use the account named funnyreels. The default account is a different channel.
- Follow the newest order from Asem, not an old routine.
