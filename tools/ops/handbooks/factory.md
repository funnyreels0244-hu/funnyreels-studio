# Handbook: factory
Job: Builds the videos.

Read this before every run. It holds every mistake made in this job, by you or by whoever had it before you, and how not to repeat it. Add to it, never delete from it.

## Mistakes and lessons
- 2026-12-24: The new Coke Santa file was put in its slot with two problems the Critic had already listed (blank card for one frame, now at 26.0 s, and 'drew him red FIRST', which our own 1868 exhibit contradicts). LESSON: before a new version goes into a slot, read the Critic's open list for that video and check those exact seconds in the new file.
- 2026-12-24 5 PM: ten lines in booked videos could not be understood ('neither' came out as 'Niza', 'first foot' as 'first food', 'coal' as 'call'). LESSON: before any render, run hearcheck.yml with the episode's slug and read media:hearcheck/<name>.json. A line marked NOT UNDERSTOOD gets re-recorded first. The exact sounds that worked are in tools/accent/fixes.json: use those, never remake these lines with light() alone.
- 2026-12-25: The Swiss video was booked for Saturday noon with no written yes and no line in the posting queue, so two workers couldn't tell if it was allowed. LESSON: before booking, write Asem's words and the time in approval.json and add the post to postqueue.json in the same go.

## Mistakes other houses made that you must not make either
- A note is not a fix. If something is broken, fix it now or raise the alarm.
- Never write done, fine or verified unless you looked at the real thing this run.
- Never call another worker's warning false without proof.
- For YouTube always use the account named funnyreels. The default account is a different channel.
- Follow the newest order from Asem, not an old routine.

## Fast render for long episodes (Dec 24, 2026)
Use cb3drender3.yml (inputs: slug, audio) for anything over 35 s. It draws the picture in 8 pieces at once and joins them: 65 s took about 22 minutes instead of nearly 2 hours. Output is the same place: media:cc2/cc_<slug>.mp4.

## Movement, light and sound (motion v3, Dec 25)
Asem said no to the first Swiss video. What fixed it: tools/cb3d/scenes/xmas_ep/swissinvasion.js and emuwar.js show how. In the scene file: `motion: 3`, `c.soft(ball, hat, {...})` for anything loose, `dust` colour and `dark` per shot, `after()` for things that follow a body. In the .3d.json: `audio.moves` (jumps, one list for picture and drum) and `audio.beds` (rain, march, city, gust, gallop, putt, crickets, clap, fire). A new place every 2 to 3 lines, never two balls on a phone for half the video. Emus: _animals.js.
Before a render: a sheet with every line, one jump frame by frame, and the listening test on the finished mix.
cutout.yml cuts a stretch out of a finished posting copy without a new render.
swissinvasion (The Worst Invasion Ever, new version) and emuwar (The War Against Birds) WAIT FOR ASEM: never book or post them until he says yes to the finished videos.
