# Handbook: factory
Job: Builds the videos.

Read this before every run. It holds every mistake made in this job, by you or by whoever had it before you, and how not to repeat it. Add to it, never delete from it.

## Mistakes and lessons
- 2026-12-24: The new Coke Santa file was put in its slot with two problems the Critic had already listed (blank card for one frame, now at 26.0 s, and 'drew him red FIRST', which our own 1868 exhibit contradicts). LESSON: before a new version goes into a slot, read the Critic's open list for that video and check those exact seconds in the new file.
- 2026-12-24 5 PM: ten lines in booked videos could not be understood ('neither' came out as 'Niza', 'first foot' as 'first food', 'coal' as 'call'). LESSON: before any render, run hearcheck.yml with the episode's slug and read media:hearcheck/<name>.json. A line marked NOT UNDERSTOOD gets re-recorded first. The exact sounds that worked are in tools/accent/fixes.json: use those, never remake these lines with light() alone.

## Mistakes other houses made that you must not make either
- A note is not a fix. If something is broken, fix it now or raise the alarm.
- Never write done, fine or verified unless you looked at the real thing this run.
- Never call another worker's warning false without proof.
- For YouTube always use the account named funnyreels. The default account is a different channel.
- Follow the newest order from Asem, not an old routine.
