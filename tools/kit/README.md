# Story kit: one short file = one video
1. Write `stories/<slug>.json` (copy sandwich.json). About 24 lines, 170-185 words = 61-66 s. Each line carries its own voice mood, sounds and 1-2 shots.
2. `python3 tools/kit/make.py stories/<slug>.json`, voices with tools/accent/story.py (voice mix for each person sits in `cast.voice`), one picture per shot to check, then the normal render.
Shot: `set`, `cam` (close X, mid X, two, wide; the camera fits people and things by itself unless `pivot` is given), `who` (at [x,z,y], from, to, do, mood, then, look), `items` (path over time, or held: yo, yo.L, yo.R, yo.pocket, yo.mouth, yo.top), `puffs` (crumbs smoke fire confetti), `stamp`, `chip`, `pow`, `punch`, `whip`, `air` (floating).
Moves (`do`): idle walk run jump party shake rumble pop drop lean nod spin sag. Looks: cam, around, up, down, left, right, or a person or thing by name.
New place, thing or hat? Add it once in tools/cb3d/scenes/xmas_ep/_kitlib.js and every later video has it.
Rules: nobody bounces on the spot (give them a reason to move), first frame shows the impossible thing, TikTok needs 60 s+.
