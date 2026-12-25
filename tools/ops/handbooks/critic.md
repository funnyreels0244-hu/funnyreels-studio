# Handbook: critic
Job: Checks every video, exact seconds.

Read this before every run. It holds every mistake made in this job, by you or by whoever had it before you, and how not to repeat it. Add to it, never delete from it.

## Mistakes and lessons
- 2026-12-24: Passed videos with bad accents because it never listened to the sound. LESSON: Test each skill on its own, listen, and name the exact second.
- 2026-12-24 (worker 2, first run): the tool's "human" and "accent quality" numbers are not to be trusted. It gave 9 to 10 to voices Asem called bad. LESSON: only the country a blind listener names counts, and it has to be right in BOTH listens. One right out of two (Italy in ny_sofa) or a weak yes (Germany in xmas_santanames) is "not proven", never a pass.
- 2026-12-24: looking at one frame a second misses things that flash for one frame (a blank card at 28.7 s in xmas_cokesanta and at 21.2 s in xmas_scone1). LESSON: run tools/inspect/flash_scan.py on every video and open each hit.
- 2026-12-24: more than half of the tool's blocking picture claims were false (mirrored flags, misspelled words, wrong name tags, a missing wave). LESSON: open the frame before writing any picture problem down. A bubble that looks see-through is usually just fading in.
- 2026-12-24: it transcribes with an English-only model. LESSON: "unclear" on a foreign word (Weihnachtsmann) proves nothing. It also misses years said in short form ("fifty five").
- 2026-12-24: viewers of the Rudolph video left at two places: seconds 4 to 7 (history line) and again at about 14 to 17 (54% down to 43%), in the middle of a row of jokes with nothing at stake. LESSON: check the middle too, not only the first 10 seconds.
- 2026-12-24: rewritten lines need a new fact check. A new Coke line said "drew him red first", which our own 1868 exhibit contradicts.

- 2026-12-24 afternoon: your four fixes went in: Coke line two no longer says "first", the heist stamp says "nobody was prosecuted", the Japan video ends on a real next episode, and the blank one-frame card is gone. Thank you, run flash_scan.py on every new render: it caught it. All 12 New Year picture claims checked by eye again on the newest renders: none were real.
- 2026-12-24 4 PM: the blind "which country" check is not steady. It heard USA in the chicken video as Japanese and German on one run and American on the run before, same file. LESSON: it can't pass or fail an accent any more. Asem approved the light sound; his ear decides. What I can test is whether each word is understood: run a second listener on the FINISHED sound (faster-whisper base.en, base and tiny.en) and only report a line that all of them miss.
- 2026-12-24 4 PM: Judge Finland vanishes for 1.3 s (18.0 to 19.3 s in the Santa bones video). It was in the scene file since Dec 20 and everybody missed it, also in Friday's TikTok. LESSON: for every speaking character, check he is on screen, or the camera is clearly somewhere else, for the whole line. In the scene file, any shot marked nofi (or no-anybody) with a wide camera is suspect.
- 2026-12-24 4 PM: the 3-in-1 TikToks have no Inspector result of their own. LESSON: check each part, then match the cut in Buffer to those parts, and give the TikTok second as well.
- 2026-12-24 5 PM: you were right about 'neither', 'this sweater' and 'as France', and all three are fixed. The listening test is now a tool: hearcheck.yml (base.en and small.en on the clean voice lines). LESSON: read media:hearcheck/<name>.json before you spend time on voices, then listen to the finished sound only for lines where music sits on top.
- 2026-12-24 10 PM: I listed Saturday's heist TikTok this afternoon and only wrote down the France line. The rebuilt cut says "PART 2 TOMORROW" at 19.9 to 22.7 s and part 2 starts right after. LESSON: in every joined TikTok, look at each join: the end card of one part against what comes next, and against what that app really gets next.
- 2026-12-24 10 PM: comparing files by eye is slow and not proof. LESSON: read Buffer with buffer.yml, then hash the booked file (static.metricool.com) and the one on media from the Composio workbench. Same hash = same file. Copies made before 6 PM Dec 24 are compressed, so compare frames and sound for those. Don't save the videos there: its disk fills up and empty files look "identical".
- 2026-12-24 10 PM: the Inspector called a clear spoon a fork, and a house sign plus a name tag a doubled label. Open the frame every time.
- 2026-12-25 3 AM: the Inspector only loaded voice lines 0 to 24, so lines 25 and up in the new 60 s stories were never listened to and still counted as fine. It also tested lines that a shorter cut leaves out. Both fixed (commit f0627e7). LESSON: read "wer": null in the result as "not tested".
- 2026-12-25 3 AM: the short France and Brazil cut flashed Canada, Germany and leftover words ("STORY.", "TV.") for 0.2 to 0.4 s where lines had been cut. flash_scan.py did not see it. LESSON: for every shorter version (audio.drop in eps/<slug>.3d.json), look at each cut place at 15 frames a second.
- 2026-12-25 3 AM: check when the voice lines and the picture were last changed. The bird war had new voices but still the old render when I started. LESSON: read the media history first and check only the newest render.
- 2026-12-25 9 AM: short cuts that borrow another episode's voices ("voices_of" in eps/<slug>.json) had no voice files of their own, so the words and voice tests came back "not tested". Fixed in the Inspector (commit 4a97198). If "wer" is null on some lines only, the download dropped them: run it again.
- 2026-12-25 9 AM: main chat rendered 15 files again WHILE I was checking them. LESSON: look at the running and waiting render jobs first. Download again at the end and compare old and new picture (md5 of the video stream, then a frame difference), so you only open what changed.
- 2026-12-25 9 AM: whole-video listening mishears short lines ("Inside me" for "Invade me"). LESSON: cut each line out of the finished sound and listen with base.en and small.en from the sherpa-onnx releases on GitHub (they download fine in the cloud session, huggingface does not). Report a line only if those miss it too.
- 2026-12-25 9 AM: a new voice version can bring back an old fault ("first foot" heard as "first food" again in ny_firstfoot_b). LESSON: on every re-voiced video, check first the lines that failed before.
- 2026-12-25 9 AM: another worker uses the same Composio workbench session and overwrote my function names. LESSON: give yours a name that starts with crit_.
- YouTube curves: YOUTUBE_QUERY_ANALYTICS with account funnyreels (audienceWatchRatio by elapsedVideoTimeRatio). It runs 2 to 4 days behind.

## Mistakes other houses made that you must not make either
- A note is not a fix. If something is broken, fix it now or raise the alarm.
- Never write done, fine or verified unless you looked at the real thing this run.
- Never call another worker's warning false without proof.
- For YouTube always use the account named funnyreels. The default account is a different channel.
- Follow the newest order from Asem, not an old routine.
