# DECISION v5 (Dec 21, voice fix): NO free route tested beats the current one. Production stays on the current route (voicecx3)
for Wednesday and after. No switch is planned on machine evidence alone; any future switch needs Asem's own blind listen.
(critic history: r1 6.8 -> made conditional; r2 6.2 -> round 3, CIs, pitch-corrected idx; r3 6.8 -> UTMOS22; r4 5.2: 'UTMOS has cur
ahead of idx50, yet the doc still plans a Thursday switch; reel metric unstable; Asem never listened'. Fixed in v5: the
Thursday switch is dropped, the reel metric is no longer used as evidence, and the human gate is Asem.)

Honest summary for Asem: we tried 5 free ways to make the voices sound more human. One (IndexTTS-2) sounded more 'acted' to one
AI judge, but it changed who the characters sound like (the judge went up an octave), the win did not repeat in two later blind
sessions, and the human-rating model scored it worst. Making it keep the character's voice removed the gain. So today's voices stay.
Evidence used: line-level blind scores with paired bootstrap CIs (reel scores are listed but NOT used: identical files swung 4.5 -> 9.1),
pitch identity, and UTMOS22.

## Test design (same for every route)
- Same 6 real Tuesday lines (England angry, Massachusetts deflated punchline, Germany objection, USA shocked, UK judge verdict,
  Turkey smug). Current = the exact production takes already used Tuesday (picked from 5-8 takes, so cur had MORE takes than the
  new routes, which had 3-5 = a handicap for the new routes, not for cur).
- New routes: cbx = Chatterbox original exaggeration 1.0 / cfg 0.3; qvc = Qwen VoiceDesign acts each line from a direction, then
  Chatterbox voice conversion to the stored ref; idx = IndexTTS-2 cloning the stored ref + an emotion vector per line;
  round 2 added idx50 / idx25 = IndexTTS-2 with the emotion vector scaled x0.5 / x0.25.
- Same pick (Whisper gate WER <= 0.15 + Gemini lite listening pick) and same clip post (trim, -16 LUFS) for every route.
- Blind panel (listen-style, free Gemini): every route's take of the same line in one request, random letter labels, random
  order, asked twice per model with new labels/order: "which sounds most like a real voice actor and why" + 1-10 scores; plus a
  6-line reel per route judged alone, and a human-voice-cast cartoon as calibration.
- Voice identity check (pyin median pitch) vs the stored reference and vs the current take.

## Results
Round 1 (run 50760396563; judges gemini-3-flash-preview 15 line comparisons + gemini-3.5-flash-lite 12):
| route | line voice_actor | line overall | best votes /27 | reel overall | shift vs current take |
|---|---|---|---|---|---|
| cur | 5.09 | 5.64 | 4 | 4.5 | 0 |
| cbx | 5.36 | 5.67 | 2 | 5.5 | (5.5 st vs ref) |
| qvc | 6.49 | 6.87 | 7 | 6.35 | (6.1 st vs ref) |
| idx | 7.04 | 7.35 | 14 | 8.05 | 8.6 st (England 117->289 Hz, Germany 126->262, UK judge 89->177) |
Per model, line overall cur vs idx: flash-preview 5.49 vs 8.34; flash-lite 5.83 vs 6.12 (inside the ~+/-0.5 panel noise).
Round 2 (run 50777620216; flash-preview returned errors all run, so ONLY flash-lite judged, 12 comparisons + 5 reels):
| route | line overall | best votes /12 | reel overall | mean shift vs ref | shift vs current take |
|---|---|---|---|---|---|
| cur | 5.74 | 4 | 9.1 | 3.48 st | 0 |
| idx (same files as round 1) | 4.94 | 2 | 5.4 | 10.97 st | 8.57 st |
| idx50 | 5.53 | 4 | 9.1 | 4.23 st | 3.36 st |
| idx25 | 5.47 | 2 | 5.0 | 2.57 st | 2.39 st |

Round 3 (run 50790608699, critic asks, no new generation; flash-preview hit its audio quota, so flash-lite judged; new label seed):
| route | line overall | best votes /12 | reel overall | paired diff vs cur [95% bootstrap CI] | shift vs current take |
|---|---|---|---|---|---|
| cur | 6.45 | 6 | 5.0 | - | 0 |
| idx50 | 6.15 | 5 | 9.1 | -0.30 [-2.02, +1.45] | 3.36 st |
| idxpc (round-1 idx takes pitch-shifted onto the current takes' pitch, formant kept) | 3.96 | 1 | 3.2 | -2.49 [-3.60, -0.91] | 0.27 st |

Noise floor (bootstrap 95% CI of the paired difference vs cur, same request = same line/model/rep):
- round 1 idx: flash-preview +2.85 [1.21, 4.30]; flash-lite +0.29 [-1.74, 2.38]; pooled +1.71 [0.36, 3.05]
- round 1 qvc: pooled +1.24 [0.28, 2.11] but moves voices 6.1 st vs refs (same identity problem)
- round 2 idx50 -0.21 [-2.19, 1.67]; round 3 idx50 -0.30 [-2.02, 1.45] -> two independent sessions, both a tie with cur.
- Pitch correction (the critic's idea) makes idx clearly WORSE (-2.49, CI excludes 0): the acting win of idx came with the higher
  pitch itself, so it cannot be kept while keeping the character's voice.

Independent non-Google check (critic r3 ask): UTMOS22 'strong' (open model trained on thousands of human naturalness ratings,
VoiceMOS 2022; humancheck.yml run 50792909920), mean predicted MOS 1-5 over the same 6 finals (worst line in brackets):
cur 3.95 (3.32) > idx25 3.69 (2.12) > idx50 3.65 (2.43) > qvc 3.64 (2.94) > cbx 3.46 (2.58) > idx 2.97 (1.34).
It is biased toward calm read speech (so it under-rates shouted acting), but it is a different model family from the panel and
it puts the current route first and the round-1 'winner' last, with a 1.34 'clearly synthetic' line.

Why 4 semitones: our casting rule already keeps different characters >= 3 st apart (Tuesday: Germany 103-125 Hz vs Turkey +2.5 st
shift). A character moved by more than ~3-4 st lands on another character's pitch. The current takes themselves sit 3.5 st from
their references on shouted lines, so 4 st = 'no further than today'.

## Why no switch
1. The only clear win (idx, round 1) came from ONE judge model (flash-preview); the second model saw a tie, and the SAME idx files
   scored below current in round 2 (line 4.94 vs 5.74). A win that flips between sessions is not a win.
2. idx's acting comes with an identity break: +8.6 semitones vs the current takes on average (judge an octave up). Viewers who
   heard Tuesday's judge/Germany would hear different people. Not acceptable mid-week.
3. The identity-safe versions (idx50/idx25) only tie or lose to current on line scores (r2 idx50 -0.21 [-2.19, 1.67]; r3 -0.30 [-2.02, 1.45]).
4. (Not a reason, a note: IndexTTS-2 costs ~2.5 free runner-minutes per take; it is free and parallel, so cost does not decide anything.)
5. Time: Wednesday must be voiced, rendered and checked today (2 days before posting). The only evidence available today says
   idx50 = cur on line scores (CIs above include 0) and idx50 < cur on UTMOS22 (3.65 vs 3.95). With a tie, the route that already matches Monday/Tuesday's
   voices (zero identity risk, already rendered) wins for Wednesday.
So: Wednesday = current route (voicecx3). This is reversible: the IndexTTS-2 production workflow (voiceidx.yml + voice_idx.py,
emotion x0.5, pitch-identity guard) is built and ready.

## What would change this decision (not scheduled)
- Routes: cur vs idx50 only, same 6 lines, same files, judged by gemini-3-flash-preview AND gemini-3.5-flash-lite, each line asked
  twice with new labels/order (A/B swapped), after the free quota resets (after 08:00 UTC Dec 22).
- Only if a future blind test shows ALL of: (a) both models give idx50 a higher mean line score, (b) idx50 gets
  more best-votes than cur in both label orders, (c) mean pitch shift vs the current takes <= 4 st with no line > 6 st.
  AND Asem picks it in a blind listen of the 6-line reels, AND UTMOS22 is not lower than cur. Until then: cur.
- Next voice work idea (separate task): better source acting/delivery in the scripts, not engine settings.

## Weak points (written to be argued with)
- The stronger judge (gemini-3-flash-preview) was out of free audio quota in rounds 2-3, so idx50 was never scored by it; a rerun after the Dec 22 quota reset can be added, but by the rule above it cannot switch the route without Asem's blind listen anyway.
- Judges are machines from one family (no free non-Google audio judge exists in our toolset; a human check = Asem listening to the reels media:voicelab/wed_r1..r2/reel_*.wav); flash-preview (the more discriminating judge) was unavailable in round 2, so idx50 vs cur
  was never judged by it. Follow-up queued: rerun cur vs idx50 with flash-preview when its free quota resets (after 08:00 UTC).
- 6 lines only; no human listeners (dropped by Asem's scope cut Dec 20).
- The reel score swings on identical files (4.5 vs 9.1), so it is shown in the tables for completeness and used nowhere in the reasoning.
