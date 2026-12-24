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
## Mistakes other houses made that you must not make either
- A note is not a fix. If something is broken, fix it now or raise the alarm.
- Never write done, fine or verified unless you looked at the real thing this run.
- Never call another worker's warning false without proof.
- For YouTube always use the account named funnyreels. The default account is a different channel.
- Follow the newest order from Asem, not an old routine.
