# Funnyreels growth rules (the analyst writes them, production must obey them)

Every rule has evidence and a check. The **optimizer** agent edits this file after each daily report.
The **creative-director**, **animator** and **final-qa** agents must check every new video against it.
`tools/qa/gate.py` enforces the checkable rules automatically. A video that fails the gate does not get posted.

Format of each rule (from ECC growth-log): what we saw → root cause → rule → signal to watch.

## R1. Length: aim 30–40 s, hard cap 44 s (since Dec 1)
Why 44 not 42: the mid-video question adds ~2 s. Rather than cut the lines that give the other side of the story (accuracy first), the cap is 44 s. Voice speed 1.10, short question "Which side so far? Comment it."
- **Seen:** on Instagram, people watched only 11–16 s of our 60–75 s reels (about 20%). On TikTok, a 60 s+ video needs about 40% completion to keep getting pushed.
- **Root cause:** there are too many facts for how long viewers actually stay.
- **Rule:** cut to the question, 3–4 strongest facts, 1 character punchline, and the VS card. Use `tools/hist/cut.py`.
- **Signal:** IG avg watch ÷ length should be at least 45%. If we stay under 30%, cut harder.

## R2. The first 2 seconds must move and must say the spicy claim (since Dec 1)
- **Seen:** most openings are a still map plus small title text for 3–4 s, and 35–45% skip. al-Idrisi had a fast cut at 4 s, a 19.7% skip rate and 1,067 IG views, 7x our normal. (That's one data point: treat it as a lead, not proof.)
- **Rule:** frame 1 shows big text with the claim or question, and something moves within 1 s.
- **Signal:** IG skip rate. Target under 25%; our baseline is 35–45%.

## R3. Give people a reason to send it (since Dec 1)
- **Seen:** 0 shares on all 36 IG reels.
- **Rule:** every caption ends with a named-person send prompt, e.g. "send this to your friend who thinks pizza is italian". Never "like and follow".
- **Signal:** IG shares above 0. Target at least 1 share per 100 reach.

## R4. Identity / ownership questions beat neutral fun facts
- **Seen:**
  - Cleopatra "Egyptian or Greek?": 1,148 YouTube views in 10 hours.
  - Sheba "Yemen or Ethiopia": 5 comments.
  - Aladdin, a neutral fun fact: 1,512 views but 0 comments.
- **Rule:** every video ends on a side people care about (a country, a people, a religion's history), stated respectfully, with facts on both sides.

## R5. Never open on a name and a date
- **Seen:** Vikings opened "leif erikson was in canada in 1021…". It had a 40.5% skip rate and 53 IG views, the worst of the week.
- **Rule:** open on the question or the surprising claim. Dates come later.

## R6. Upload limits (operations)
- **Buffer YouTube:** at most 3 posts in any rolling 24 hours.
- **Composio YouTube Data API:** quota is about 2 direct uploads per day, and it is shared with the analytics calls. Use the YouTube Analytics API for stats (separate quota).
- **Buffer free plan:** 10 queued posts per channel.

## R7. Profile has to match the content
- **Seen:** the bios and channel description still describe GTA, Mark's glow-up and would-you-rather.
- **Rule:** the bio says what the channel is: "history battles: pick a side".
- **Status:** waiting for Asem's OK.
