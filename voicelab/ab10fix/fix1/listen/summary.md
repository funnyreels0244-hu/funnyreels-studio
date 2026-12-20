# AI listening panel (Gemini, blind)
models: flash, gemini-3.5-flash-lite, pro; personas: scroller, animator, director

| item | overall_audio | sounds_human_not_ai | real_people_acting | characters_distinct | energy_fits_line | punchlines_land | music_sfx_never_cover_words | glitch_free | predicted_average_viewer_rating | watched_to_end_share | median_swipe_second | model_spread | n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tree_1 | 5.42 | 4.08 | 4.6 | 6.3 | 6.17 | 5.62 | 7.52 | 7.15 | 5.95 | 1.0 | None | 0.7 | 6 |
| tree_2 | 4.78 | 3.42 | 3.4 | 6.02 | 6.0 | 5.58 | 7.72 | 6.9 | 5.66 | 1.0 | None | 1.12 | 5 |

best tree (gates + panel): tree_2; Monday baseline: tree_1; opponent: ref_ai_2

| head-to-head | ours votes | other votes | ties/errors | models winning in BOTH orders | models losing in both | models |
|---|---|---|---|---|---|---|
| vs_B_design_turbo/natural | 0 | 1 | 3 | 0 | 0 | 2 |
| vs_B_design_turbo/keep_watching | 0 | 1 | 3 | 0 | 0 | 2 |
| vs_B_design_turbo/human | 1 | 0 | 3 | 0 | 0 | 3 |
| vs_other_channel/natural | 3 | 1 | 0 | 1 | 0 | 3 |
| vs_other_channel/keep_watching | 3 | 1 | 0 | 1 | 0 | 2 |
| vs_other_channel/human | 2 | 2 | 0 | 0 | 0 | 2 |

Unblinded key (read after scoring): {"tree": {"tree_2": "FIX_fix1", "tree_1": "B_design_turbo"}}
