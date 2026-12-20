# AI listening panel (Gemini, blind)
models: gemini-3-flash-preview, gemini-3.5-flash-lite, pro; personas: scroller, animator, director

| item | overall_audio | sounds_human_not_ai | real_people_acting | characters_distinct | energy_fits_line | punchlines_land | music_sfx_never_cover_words | glitch_free | predicted_average_viewer_rating | watched_to_end_share | median_swipe_second | model_spread | n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ref_human_1 | 7.5 | 7.38 | 7.6 | 8.08 | 7.75 | 7.25 | 8.32 | 7.72 | 7.37 | 0.83 | 23.0 | 0.74 | 6 |
| tree_1 | 5.88 | 4.52 | 4.63 | 6.93 | 6.65 | 6.08 | 7.95 | 7.23 | 6.37 | 0.83 | 12.0 | 2.67 | 6 |
| tree_5 | 5.77 | 4.32 | 4.33 | 6.73 | 6.5 | 6.13 | 7.93 | 7.4 | 6.57 | 1.0 | None | 0.47 | 6 |
| tree_4 | 5.53 | 3.73 | 4.3 | 6.68 | 6.7 | 6.17 | 8.3 | 7.38 | 6.55 | 1.0 | None | 2.1 | 6 |
| tree_3 | 5.32 | 3.6 | 3.85 | 6.62 | 6.32 | 5.97 | 8.0 | 7.4 | 6.18 | 1.0 | None | 2.13 | 6 |
| tree_2 | 4.9 | 3.2 | 4.0 | 6.08 | 6.13 | 5.58 | 7.43 | 6.25 | 5.68 | 1.0 | None | 1.0 | 6 |
| reel_1 | 4.8 | 2.75 | 3.25 | 6.0 | 5.75 | 5.25 | 9.0 | 9.0 | 5.5 | 0.5 | 14.0 | 1.4 | 2 |
| reel_3 | 4.65 | 4.0 | 4.65 | 5.1 | 5.25 | 4.2 | 7.9 | 5.25 | 4.9 | 0.5 | 12.0 | 2.3 | 2 |
| ref_ai_2 | 4.43 | 2.88 | 3.07 | 5.6 | 6.12 | 4.47 | 6.45 | 6.03 | 4.93 | 0.17 | 14.0 | 0.78 | 6 |
| reel_4 | 4.25 | 3.05 | 3.45 | 5.1 | 4.85 | 3.9 | 7.85 | 7.95 | 4.65 | 0.5 | 9.0 | 0.9 | 2 |
| reel_2 | 4.0 | 2.75 | 2.75 | 4.75 | 4.75 | 4.0 | 8.75 | 7.0 | 4.25 | 0.5 | 11.0 | 3.0 | 2 |

best tree (gates + panel): tree_1; Monday baseline: tree_2; opponent: ref_ai_1

| head-to-head | ours votes | other votes | ties/errors | models winning in BOTH orders | models losing in both | models |
|---|---|---|---|---|---|---|
| vs_monday/natural | 4 | 0 | 0 | 2 | 0 | 2 |
| vs_monday/keep_watching | 3 | 1 | 0 | 1 | 0 | 2 |
| vs_other_channel/natural | 0 | 0 | 4 | 0 | 0 | 2 |
| vs_other_channel/keep_watching | 0 | 0 | 4 | 0 | 0 | 2 |
| vs_other_channel/human | 0 | 0 | 4 | 0 | 0 | 2 |

Unblinded key (read after scoring): {"reels": {"reel_1": "D_design_cbx", "reel_2": "A_control", "reel_3": "B_design_turbo", "reel_4": "C_design_qwen"}, "tree": {"tree_1": "B_design_turbo", "tree_2": "M_monday", "tree_3": "A_control", "tree_4": "D_design_cbx", "tree_5": "C_design_qwen"}}
