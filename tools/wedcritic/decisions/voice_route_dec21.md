# DECISION v2 (Dec 21, voice fix): Wednesday (posts Dec 23) stays on the current route; idx50 is NOT rejected - it gets one decisive re-test with the stronger judge, and becomes production from Thursday only if it wins
(critic round 1 scored v1 6.8: 'rejects idx50 without the judge model it needs'. Fixed: the decision is now time-bound and conditional.)
Current route ("cur") = per-country designed reference (Qwen3 VoiceDesign, text only, nobody real) -> Chatterbox Turbo with tags,
5-8 takes per line, Whisper gate + free Gemini listening pick (workflow voicecx3). Asem's complaint (Dec 21 3:12 AM): "the voices
are still bad". Goal: find a FREE route that a blind judge clearly prefers AND that keeps each character's voice (the same
countries already spoke in Monday/Tuesday videos, so a character must not suddenly sound like a different person).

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

## Why no switch
1. The only clear win (idx, round 1) came from ONE judge model (flash-preview); the second model saw a tie, and the SAME idx files
   scored below current in round 2 (4.94 vs 5.74, reel 5.4 vs 9.1). A win that flips between sessions is not a win.
2. idx's acting comes with an identity break: +8.6 semitones vs the current takes on average (judge an octave up). Viewers who
   heard Tuesday's judge/Germany would hear different people. Not acceptable mid-week.
3. The identity-safe versions (idx50/idx25) only tie or lose to current on the available judge (5.53/5.47 vs 5.74).
4. (Not a reason, a note: IndexTTS-2 costs ~2.5 free runner-minutes per take; it is free and parallel, so cost does not decide anything.)
5. Time: Wednesday must be voiced, rendered and checked today (2 days before posting). The only evidence available today says
   idx50 = cur (5.53 vs 5.74, reel tie 9.1/9.1, inside the panel noise). With a tie, the route that already matches Monday/Tuesday's
   voices (zero identity risk, already rendered) wins for Wednesday.
So: Wednesday = current route (voicecx3). This is reversible: the IndexTTS-2 production workflow (voiceidx.yml + voice_idx.py,
emotion x0.5, pitch-identity guard) is built and ready.

## The re-test that decides Thursday onward (pre-registered, so it cannot be cherry-picked)
- Routes: cur vs idx50 only, same 6 lines, same files, judged by gemini-3-flash-preview AND gemini-3.5-flash-lite, each line asked
  twice with new labels/order (A/B swapped), after the free quota resets (after 08:00 UTC Dec 22).
- Switch to idx50 from Thursday's videos only if ALL hold: (a) both models give idx50 a higher mean line score, (b) idx50 gets
  more best-votes than cur in both label orders, (c) mean pitch shift vs the current takes <= 4 st with no line > 6 st.
- Otherwise stay on cur, and the next voice work is new source acting (not settings).

## Weak points (written to be argued with)
- Judges are machines from one family; flash-preview (the more discriminating judge) was unavailable in round 2, so idx50 vs cur
  was never judged by it. Follow-up queued: rerun cur vs idx50 with flash-preview when its free quota resets (after 08:00 UTC).
- 6 lines only; no human listeners (dropped by Asem's scope cut Dec 20).
- The panel itself swings: cur reel 4.5 in round 1 vs 9.1 in round 2 with identical files.
