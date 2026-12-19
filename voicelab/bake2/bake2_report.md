# Voice bake-off round 2 (auto): bestcars2 + christmastree2, all lines

| cand | n | mean WER | lines WER<=0.1 | liveliness | pitch range st | words/s | judge words/s | LUFS | s/line | distinct pairs | >=3st pairs | f0 L/R/3rd/J Hz | reel s | MOS (reel lines) | MOS<2.8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bake2_cbfactory | 18 | 0.08 | 14 | 8.25 | 15.39 | 2.78 | 2.98 | -27.47 | None | 8/9 | 6/9 | 119.3/132.1/112.6/93.6 | 29.1 | 3.62 | 0 |
| bake2_cbfactory_post | 18 | 0.08 | 14 | 8.29 | 15.33 | 2.77 | 2.98 | -27.91 | None | 7/9 | 6/9 | 126.4/137.4/133.9/93.6 | 29.1 | 2.91 | 5 |
| bake2_cbtags | 18 | 0.1 | 13 | 7.22 | 12.96 | 2.69 | 2.72 | -27.73 | 7.98 | 7/9 | 5/9 | 126.4/116.6/109.3/92.0 | 30.7 | 3.58 | 0 |
| bake2_gemduo | 18 | 0.03 | 15 | 8.46 | 14.08 | 2.14 | 2.01 | -16.96 | 0.96 | 7/9 | 6/9 | 225.2/214.8/120.4/129.0 | 38.4 | 3.23 | 1 |
| bake2_gemduo_post | 18 | 0.05 | 14 | 8.42 | 13.93 | 2.14 | 2.02 | -18.41 | None | 8/9 | 7/9 | 230.5/210.8/134.2/108.2 | 38.5 | 2.19 | 9 |
| bake2_gemini | 18 | 0.04 | 14 | 8.26 | 14.29 | 2.11 | 2.11 | -18.99 | 1.67 | 8/9 | 8/9 | 241.4/193.2/122.0/129.4 | 39.9 | 3.1 | 1 |
| bake2_kokoro | 18 | 0.04 | 15 | 7.73 | 8.74 | 3.11 | 2.67 | -20.29 | 0.96 | 9/9 | 6/9 | 139.4/123.0/118.1/87.3 | 27.9 | 3.48 | 0 |
| bake2_qwen | 18 | 0.02 | 17 | 8.18 | 11.62 | 2.46 | 2.05 | -21.35 | 25.73 | 6/9 | 6/9 | 349.4/198.1/276.6/177.2 | 32.8 | 3.25 | 2 |
| bake2_qwen2 | 18 | 0.02 | 17 | 8.63 | 11.66 | 2.46 | 2.26 | -20.86 | 31.79 | 8/9 | 8/9 | 201.8/156.1/214.3/143.1 | 33.1 | 3.62 | 0 |
| bake2_qwen2_post | 18 | 0.02 | 17 | 8.57 | 11.4 | 2.46 | 2.27 | -21.58 | None | 9/9 | 9/9 | 201.8/156.1/214.3/115.2 | 33.1 | 3.29 | 4 |
| bake2_zonos | 18 | 0.34 | 12 | 7.94 | 11.29 | 2.04 | 1.86 | -19.02 | 37.09 | 7/9 | 7/9 | 385.4/83.7/187.5/89.4 | 46.5 | 3.29 | 0 |

| cand | slug | pair | semitones | timbre dist | same-char spread | distinct |
|---|---|---|---|---|---|---|
| bake2_cbfactory | bestcars2 | left-right | 4.7 | 40.0 | 32.2 | True |
| bake2_cbfactory | bestcars2 | left-third | 4.21 | 48.6 | 32.2 | True |
| bake2_cbfactory | bestcars2 | left-judge | 5.78 | 76.5 | 32.2 | True |
| bake2_cbfactory | bestcars2 | right-third | 0.49 | 32.3 | 32.2 | False |
| bake2_cbfactory | bestcars2 | right-judge | 1.08 | 70.2 | 32.2 | True |
| bake2_cbfactory | bestcars2 | third-judge | 1.57 | 89.3 | 32.2 | True |
| bake2_cbfactory | christmastree2 | left-right | 7.74 | 44.4 | 28.2 | True |
| bake2_cbfactory | christmastree2 | left-judge | 3.85 | 42.1 | 28.2 | True |
| bake2_cbfactory | christmastree2 | right-judge | 11.58 | 70.7 | 28.2 | True |
| bake2_cbfactory_post | bestcars2 | left-right | 4.46 | 40.1 | 32.2 | True |
| bake2_cbfactory_post | bestcars2 | left-third | 2.31 | 48.1 | 32.2 | False |
| bake2_cbfactory_post | bestcars2 | left-judge | 6.89 | 79.2 | 32.2 | True |
| bake2_cbfactory_post | bestcars2 | right-third | 2.15 | 38.9 | 32.2 | False |
| bake2_cbfactory_post | bestcars2 | right-judge | 2.43 | 72.2 | 32.2 | True |
| bake2_cbfactory_post | bestcars2 | third-judge | 4.58 | 94.6 | 32.2 | True |
| bake2_cbfactory_post | christmastree2 | left-right | 7.74 | 44.4 | 28.2 | True |
| bake2_cbfactory_post | christmastree2 | left-judge | 3.85 | 42.1 | 28.2 | True |
| bake2_cbfactory_post | christmastree2 | right-judge | 11.58 | 70.7 | 28.2 | True |
| bake2_cbtags | bestcars2 | left-right | 5.72 | 41.8 | 38.5 | True |
| bake2_cbtags | bestcars2 | left-third | 5.72 | 39.2 | 38.5 | True |
| bake2_cbtags | bestcars2 | left-judge | 6.95 | 73.8 | 38.5 | True |
| bake2_cbtags | bestcars2 | right-third | 0.0 | 28.1 | 38.5 | False |
| bake2_cbtags | bestcars2 | right-judge | 1.23 | 62.4 | 38.5 | True |
| bake2_cbtags | bestcars2 | third-judge | 1.23 | 78.2 | 38.5 | True |
| bake2_cbtags | christmastree2 | left-right | 1.46 | 32.0 | 29.0 | False |
| bake2_cbtags | christmastree2 | left-judge | 3.9 | 39.8 | 29.0 | True |
| bake2_cbtags | christmastree2 | right-judge | 5.36 | 53.1 | 29.0 | True |
| bake2_gemduo | bestcars2 | left-right | 4.37 | 42.2 | 50.2 | True |
| bake2_gemduo | bestcars2 | left-third | 3.98 | 42.1 | 50.2 | True |
| bake2_gemduo | bestcars2 | left-judge | 1.41 | 42.7 | 50.2 | False |
| bake2_gemduo | bestcars2 | right-third | 8.35 | 36.4 | 50.2 | True |
| bake2_gemduo | bestcars2 | right-judge | 2.96 | 32.0 | 50.2 | False |
| bake2_gemduo | bestcars2 | third-judge | 5.39 | 17.1 | 50.2 | True |
| bake2_gemduo | christmastree2 | left-right | 1.48 | 40.6 | 24.6 | True |
| bake2_gemduo | christmastree2 | left-judge | 11.05 | 48.1 | 24.6 | True |
| bake2_gemduo | christmastree2 | right-judge | 9.57 | 42.0 | 24.6 | True |
| bake2_gemduo_post | bestcars2 | left-right | 3.4 | 39.9 | 49.2 | True |
| bake2_gemduo_post | bestcars2 | left-third | 3.33 | 41.4 | 49.2 | True |
| bake2_gemduo_post | bestcars2 | left-judge | 3.67 | 45.6 | 49.2 | True |
| bake2_gemduo_post | bestcars2 | right-third | 6.72 | 34.2 | 49.2 | True |
| bake2_gemduo_post | bestcars2 | right-judge | 7.06 | 44.3 | 49.2 | True |
| bake2_gemduo_post | bestcars2 | third-judge | 0.34 | 43.1 | 49.2 | False |
| bake2_gemduo_post | christmastree2 | left-right | 2.99 | 42.4 | 27.5 | True |
| bake2_gemduo_post | christmastree2 | left-judge | 14.89 | 61.5 | 27.5 | True |
| bake2_gemduo_post | christmastree2 | right-judge | 11.9 | 56.4 | 27.5 | True |
| bake2_gemini | bestcars2 | left-right | 0.58 | 37.3 | 46.8 | False |
| bake2_gemini | bestcars2 | left-third | 8.77 | 36.7 | 46.8 | True |
| bake2_gemini | bestcars2 | left-judge | 4.18 | 42.3 | 46.8 | True |
| bake2_gemini | bestcars2 | right-third | 8.19 | 19.5 | 46.8 | True |
| bake2_gemini | bestcars2 | right-judge | 3.59 | 27.9 | 46.8 | True |
| bake2_gemini | bestcars2 | third-judge | 4.59 | 27.6 | 46.8 | True |
| bake2_gemini | christmastree2 | left-right | 3.85 | 38.5 | 23.3 | True |
| bake2_gemini | christmastree2 | left-judge | 10.9 | 54.4 | 23.3 | True |
| bake2_gemini | christmastree2 | right-judge | 7.05 | 55.0 | 23.3 | True |
| bake2_kokoro | bestcars2 | left-right | 2.46 | 37.0 | 13.3 | True |
| bake2_kokoro | bestcars2 | left-third | 3.31 | 33.4 | 13.3 | True |
| bake2_kokoro | bestcars2 | left-judge | 8.98 | 73.7 | 13.3 | True |
| bake2_kokoro | bestcars2 | right-third | 0.84 | 27.0 | 13.3 | True |
| bake2_kokoro | bestcars2 | right-judge | 6.52 | 47.1 | 13.3 | True |
| bake2_kokoro | bestcars2 | third-judge | 5.67 | 64.2 | 13.3 | True |
| bake2_kokoro | christmastree2 | left-right | 0.93 | 56.7 | 12.5 | True |
| bake2_kokoro | christmastree2 | left-judge | 4.91 | 48.2 | 12.5 | True |
| bake2_kokoro | christmastree2 | right-judge | 5.84 | 64.5 | 12.5 | True |
| bake2_qwen | bestcars2 | left-right | 8.52 | 50.5 | 36.0 | True |
| bake2_qwen | bestcars2 | left-third | 2.75 | 51.8 | 36.0 | False |
| bake2_qwen | bestcars2 | left-judge | 9.13 | 64.1 | 36.0 | True |
| bake2_qwen | bestcars2 | right-third | 5.77 | 31.8 | 36.0 | True |
| bake2_qwen | bestcars2 | right-judge | 0.61 | 42.6 | 36.0 | False |
| bake2_qwen | bestcars2 | third-judge | 6.38 | 44.1 | 36.0 | True |
| bake2_qwen | christmastree2 | left-right | 12.14 | 56.6 | 27.3 | True |
| bake2_qwen | christmastree2 | left-judge | 12.95 | 64.4 | 27.3 | True |
| bake2_qwen | christmastree2 | right-judge | 0.81 | 38.1 | 27.3 | False |
| bake2_qwen2 | bestcars2 | left-right | 8.87 | 34.2 | 30.6 | True |
| bake2_qwen2 | bestcars2 | left-third | 3.39 | 34.8 | 30.6 | True |
| bake2_qwen2 | bestcars2 | left-judge | 8.09 | 41.2 | 30.6 | True |
| bake2_qwen2 | bestcars2 | right-third | 5.49 | 43.7 | 30.6 | True |
| bake2_qwen2 | bestcars2 | right-judge | 0.78 | 29.1 | 30.6 | False |
| bake2_qwen2 | bestcars2 | third-judge | 4.71 | 59.0 | 30.6 | True |
| bake2_qwen2 | christmastree2 | left-right | 3.62 | 25.1 | 27.5 | True |
| bake2_qwen2 | christmastree2 | left-judge | 6.91 | 28.1 | 27.5 | True |
| bake2_qwen2 | christmastree2 | right-judge | 3.29 | 22.7 | 27.5 | True |
| bake2_qwen2_post | bestcars2 | left-right | 8.87 | 34.2 | 29.7 | True |
| bake2_qwen2_post | bestcars2 | left-third | 3.39 | 34.8 | 29.7 | True |
| bake2_qwen2_post | bestcars2 | left-judge | 14.71 | 85.1 | 29.7 | True |
| bake2_qwen2_post | bestcars2 | right-third | 5.49 | 43.7 | 29.7 | True |
| bake2_qwen2_post | bestcars2 | right-judge | 5.83 | 63.1 | 29.7 | True |
| bake2_qwen2_post | bestcars2 | third-judge | 11.32 | 98.6 | 29.7 | True |
| bake2_qwen2_post | christmastree2 | left-right | 3.62 | 25.1 | 27.9 | True |
| bake2_qwen2_post | christmastree2 | left-judge | 8.61 | 46.2 | 27.9 | True |
| bake2_qwen2_post | christmastree2 | right-judge | 4.99 | 39.0 | 27.9 | True |
| bake2_zonos | bestcars2 | left-right | 25.4 | 105.7 | 49.0 | True |
| bake2_zonos | bestcars2 | left-third | 11.63 | 83.9 | 49.0 | True |
| bake2_zonos | bestcars2 | left-judge | 24.45 | 126.6 | 49.0 | True |
| bake2_zonos | bestcars2 | right-third | 13.77 | 50.6 | 49.0 | True |
| bake2_zonos | bestcars2 | right-judge | 0.95 | 49.7 | 49.0 | False |
| bake2_zonos | bestcars2 | third-judge | 12.82 | 77.1 | 49.0 | True |
| bake2_zonos | christmastree2 | left-right | 26.45 | 85.1 | 29.2 | True |
| bake2_zonos | christmastree2 | left-judge | 25.3 | 84.4 | 29.2 | True |
| bake2_zonos | christmastree2 | right-judge | 1.15 | 34.4 | 29.2 | False |

| cand | key | role | WER | dur | words/s | f0 med Hz | range st | LUFS | live | MOS | s | heard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bake2_cbfactory | bc00 | right | 0.0 | 2.9 | 2.67 | 90.9 | 8.9 | -29.4 | 7.0 | 3.48 | None | Your car's in the shop, again. |
| bake2_cbfactory | bc01 | left | 0.25 | 4.02 | 2.09 | 167.8 | 6.78 | -25.2 | 6.9 | 3.15 | None | Bro, W.E. Invented the Car, 1886 |
| bake2_cbfactory | bc02 | right | 0.0 | 2.98 | 2.54 | 127.9 | 10.32 | -25.7 | 10.0 | 3.88 | None | Toyota sells the most, six years straight. |
| bake2_cbfactory | bc03 | judge | 0.333 | 2.6 | 2.67 | 112.0 | 13.96 | -22.7 | 8.7 | 4.1 | None | Order. Nobody's going to mention Italy. |
| bake2_cbfactory | bc04 | third | 0.0 | 3.06 | 2.14 | 124.2 | 9.22 | -25.8 | 9.2 | 3.86 | None | Ferrari, 16 F1 team titles. |
| bake2_cbfactory | bc05 | left | 0.0 | 1.9 | 2.56 | 119.3 | 10.3 | -29.0 | 9.0 | 3.55 | None | Okay, and the last one? |
| bake2_cbfactory | bc06 | third | 0.0 | 1.14 | 3.49 | 100.9 | 7.66 | -28.9 | 7.1 | 3.48 | None | 2008. |
| bake2_cbfactory | bc07 | judge | 0.0 | 3.64 | 3.2 | 93.6 | 11.46 | -28.8 | 7.4 | 4.0 | None | Ruling Japan wins. Germany, your car's still in the shop. |
| bake2_cbfactory | ct00 | left | 0.083 | 4.34 | 2.99 | 110.4 | 12.89 | -27.7 | 9.1 | None | None | Yes, we burned it. We had it first. Tallon, 1441. |
| bake2_cbfactory | ct01 | right | 0.0 | 3.18 | 2.69 | 208.9 | 28.7 | -27.6 | 9.4 | None | None | Riga, 1510.  We have a plaque bro. |
| bake2_cbfactory | ct02 | left | 0.0 | 3.26 | 2.63 | 126.4 | 8.97 | -26.2 | 8.2 | None | None | A plaque? We are 69 years ahead. |
| bake2_cbfactory | ct03 | judge | 0.0 | 2.16 | 3.08 | 137.5 | 25.0 | -25.2 | 9.4 | 3.11 | None | Order. Who put these trees up? |
| bake2_cbfactory | ct04 | right | 0.0 | 2.62 | 2.9 | 136.3 | 30.3 | -27.3 | 9.4 | 3.46 | None | a guild of single merchants, the Blackheads. |
| bake2_cbfactory | ct05 | judge | 0.0 | 1.68 | 3.47 | 80.3 | 6.15 | -29.9 | 6.1 | 3.75 | None | That's a skincare problem. |
| bake2_cbfactory | ct06 | left | 0.5 | 1.9 | 2.4 | 110.0 | 7.3 | -25.7 | 8.8 | None | None | W.E. had blackheads too. |
| bake2_cbfactory | ct07 | judge | 0.0 | 3.72 | 3.49 | 82.0 | 9.0 | -31.5 | 6.8 | None | None | Not the flex, and neither of you has a receipt that says tree. |
| bake2_cbfactory | ct08 | judge | 0.083 | 4.28 | 2.96 | 88.4 | 36.26 | -30.3 | 6.6 | None | None | Howsace, 1521. They paid a guard to watch the trees. |
| bake2_cbfactory | ct09 | judge | 0.143 | 3.72 | 2.01 | 97.2 | 33.77 | -27.6 | 9.4 | None | None | Ruling Alsace Wins, U2, Fire Extinguisher. |
| bake2_cbfactory_post | bc00 | right | 0.0 | 2.9 | 2.67 | 98.0 | 9.6 | -30.6 | 7.9 | 1.42 | None | Your car's in the shop, again. |
| bake2_cbfactory_post | bc01 | left | 0.25 | 4.02 | 2.09 | 176.7 | 6.7 | -26.1 | 7.3 | 2.05 | None | Bro, W.E. Invented the Car, 1886 |
| bake2_cbfactory_post | bc02 | right | 0.0 | 2.98 | 2.55 | 138.6 | 10.1 | -26.8 | 10.0 | 3.42 | None | Toyota sells the most, six years straight. |
| bake2_cbfactory_post | bc03 | judge | 0.333 | 2.6 | 2.67 | 112.0 | 13.96 | -22.7 | 8.7 | 3.74 | None | Order. Nobody's going to mention Italy. |
| bake2_cbfactory_post | bc04 | third | 0.0 | 3.06 | 2.12 | 148.2 | 8.9 | -28.0 | 8.8 | 2.18 | None | Ferrari, 16 F1 team titles. |
| bake2_cbfactory_post | bc05 | left | 0.0 | 1.9 | 2.56 | 129.4 | 8.94 | -29.8 | 9.2 | 2.7 | None | Okay, and the last one? |
| bake2_cbfactory_post | bc06 | third | 0.0 | 1.14 | 3.41 | 119.7 | 8.03 | -30.5 | 6.8 | 2.37 | None | 2008. |
| bake2_cbfactory_post | bc07 | judge | 0.0 | 3.64 | 3.2 | 93.6 | 11.46 | -28.8 | 7.4 | 3.69 | None | Ruling Japan wins. Germany, your car's still in the shop. |
| bake2_cbfactory_post | ct00 | left | 0.083 | 4.34 | 2.99 | 110.4 | 12.89 | -27.7 | 9.1 | None | None | Yes, we burned it. We had it first. Tallon, 1441. |
| bake2_cbfactory_post | ct01 | right | 0.0 | 3.18 | 2.69 | 208.9 | 28.7 | -27.6 | 9.4 | None | None | Riga, 1510.  We have a plaque bro. |
| bake2_cbfactory_post | ct02 | left | 0.0 | 3.26 | 2.63 | 126.4 | 8.97 | -26.2 | 8.2 | None | None | A plaque? We are 69 years ahead. |
| bake2_cbfactory_post | ct03 | judge | 0.0 | 2.16 | 3.08 | 137.5 | 25.0 | -25.2 | 9.4 | 2.94 | None | Order. Who put these trees up? |
| bake2_cbfactory_post | ct04 | right | 0.0 | 2.62 | 2.9 | 136.3 | 30.3 | -27.3 | 9.4 | 3.7 | None | a guild of single merchants, the Blackheads. |
| bake2_cbfactory_post | ct05 | judge | 0.0 | 1.68 | 3.47 | 80.3 | 6.15 | -29.9 | 6.1 | 3.79 | None | That's a skincare problem. |
| bake2_cbfactory_post | ct06 | left | 0.5 | 1.9 | 2.4 | 110.0 | 7.3 | -25.7 | 8.8 | None | None | W.E. had blackheads too. |
| bake2_cbfactory_post | ct07 | judge | 0.0 | 3.72 | 3.49 | 82.0 | 9.0 | -31.5 | 6.8 | None | None | Not the flex, and neither of you has a receipt that says tree. |
| bake2_cbfactory_post | ct08 | judge | 0.083 | 4.28 | 2.96 | 88.4 | 36.26 | -30.3 | 6.6 | None | None | Howsace, 1521. They paid a guard to watch the trees. |
| bake2_cbfactory_post | ct09 | judge | 0.143 | 3.72 | 2.01 | 97.2 | 33.77 | -27.6 | 9.4 | None | None | Ruling Alsace Wins, U2, Fire Extinguisher. |
| bake2_cbtags | bc00 | right | 0.0 | 4.22 | 1.83 | 102.7 | 4.8 | -28.6 | 7.0 | 3.56 | 19.4 | Your car's in the shop.  Again. |
| bake2_cbtags | bc01 | left | 0.25 | 3.54 | 2.4 | 149.0 | 12.09 | -27.6 | 10.0 | 3.28 | 8.0 | Bro, W.E. Invented the Car, 1886 |
| bake2_cbtags | bc02 | right | 0.0 | 3.18 | 2.45 | 115.9 | 9.16 | -25.5 | 8.0 | 3.81 | 7.8 | Toyota sells the most, six years straight. |
| bake2_cbtags | bc03 | judge | 0.5 | 2.52 | 2.69 | 103.9 | 9.48 | -24.6 | 6.4 | 4.09 | 6.5 | Order nobody's going to mention idly |
| bake2_cbtags | bc04 | third | 0.0 | 2.7 | 2.35 | 118.3 | 5.58 | -26.9 | 7.0 | 3.85 | 7.1 | Ferrari, 16 F1 team titles. |
| bake2_cbtags | bc05 | left | 0.25 | 1.78 | 2.5 | 155.2 | 13.21 | -28.5 | 9.4 | 3.58 | 5.2 | Ok, and the last one? |
| bake2_cbtags | bc06 | third | 0.0 | 0.98 | 4.48 | 100.3 | 4.8 | -27.4 | 2.9 | 3.64 | 4.1 | 2008. |
| bake2_cbtags | bc07 | judge | 0.0 | 4.08 | 2.87 | 99.7 | 5.2 | -26.6 | 4.9 | 2.95 | 9.0 | ruling japan wins germany your car's still in the shop |
| bake2_cbtags | ct00 | left | 0.0 | 4.46 | 2.81 | 112.0 | 15.1 | -28.5 | 8.5 | None | 10.0 | Yes, we burned it. We had it first. Tallinn, 1441. |
| bake2_cbtags | ct01 | right | 0.0 | 2.54 | 3.38 | 117.3 | 4.93 | -27.7 | 6.9 | None | 6.1 | Riga 1510, we have a plaque bro. |
| bake2_cbtags | ct02 | left | 0.0 | 3.3 | 2.65 | 102.1 | 7.83 | -26.3 | 6.0 | None | 7.8 | A plaque? We are 69 years ahead. |
| bake2_cbtags | ct03 | judge | 0.0 | 2.32 | 2.9 | 82.4 | 11.52 | -28.6 | 7.7 | 4.15 | 5.9 | Order. Who put these trees up? |
| bake2_cbtags | ct04 | right | 0.0 | 2.66 | 2.79 | 126.4 | 30.6 | -27.5 | 6.8 | 3.34 | 6.2 | a guild of single merchants, the Blackheads. |
| bake2_cbtags | ct05 | judge | 0.0 | 2.28 | 2.45 | 74.7 | 6.26 | -34.9 | 4.9 | 3.09 | 5.9 | That's a skincare problem. |
| bake2_cbtags | ct06 | left | 0.5 | 2.46 | 1.79 | 126.4 | 14.9 | -26.0 | 8.8 | None | 6.3 | W.E. had blackheads too. |
| bake2_cbtags | ct07 | judge | 0.083 | 3.76 | 3.45 | 94.2 | 35.96 | -25.9 | 8.6 | None | 8.5 | Not the flex, and neither of you has a receipt that says, try. |
| bake2_cbtags | ct08 | judge | 0.0 | 4.0 | 3.17 | 92.0 | 7.04 | -29.7 | 7.4 | None | 9.0 | Alsace, 1521. They paid a guard to watch the trees. |
| bake2_cbtags | ct09 | judge | 0.143 | 5.0 | 1.49 | 89.4 | 34.8 | -28.3 | 8.8 | None | 10.8 | ruling Alsace wins. You too, Fire Extinguisher. |
| bake2_gemduo | bc00 | right | 0.143 | 3.53 | 2.01 | 175.7 | 21.88 | -16.4 | 8.8 | 3.43 | 0.9 | Your car is in the shop again. |
| bake2_gemduo | bc01 | left | 0.0 | 3.95 | 2.06 | 178.8 | 15.67 | -17.0 | 9.4 | 3.44 | 0.9 | Bro, we invented the car. 1886. |
| bake2_gemduo | bc02 | right | 0.0 | 3.45 | 2.08 | 214.4 | 26.8 | -16.5 | 9.9 | 3.26 | 0.9 | Toyota sells the most.  Six years straight. |
| bake2_gemduo | bc03 | judge | 0.0 | 3.34 | 1.83 | 218.8 | 18.38 | -15.6 | 9.3 | 3.33 | 0.9 | Order. Nobody's gonna mention Italy. |
| bake2_gemduo | bc04 | third | 0.0 | 4.21 | 1.44 | 136.3 | 7.0 | -15.7 | 7.3 | 3.17 | 0.9 | Ferrari, 16 F1 team titles. |
| bake2_gemduo | bc05 | left | 0.0 | 1.9 | 2.13 | 124.2 | 10.16 | -18.7 | 9.4 | 2.61 | 0.9 | Okay, and the last one. |
| bake2_gemduo | bc06 | third | 0.0 | 0.76 | 4.29 | 104.5 | 4.48 | -19.3 | 5.4 | 3.02 | 0.9 | 2008. |
| bake2_gemduo | bc07 | judge | 0.091 | 6.51 | 1.69 | 110.0 | 22.72 | -16.1 | 9.3 | 3.79 | 0.9 | RULING. Japan wins.  Germany? Your car is still in the shop. |
| bake2_gemduo | ct00 | left | 0.0 | 6.16 | 1.96 | 244.2 | 14.42 | -16.4 | 9.1 | None | 1.0 | Yes, we burned it. We had it first. Tallinn, 1441. |
| bake2_gemduo | ct01 | right | 0.0 | 4.25 | 1.91 | 215.1 | 5.0 | -14.2 | 6.7 | None | 1.0 | Riga 1510, we have a plaque bro |
| bake2_gemduo | ct02 | left | 0.125 | 3.98 | 2.05 | 225.2 | 16.74 | -18.0 | 9.4 | None | 1.0 | plaque? We are 69 years ahead. |
| bake2_gemduo | ct03 | judge | 0.0 | 3.05 | 2.0 | 435.1 | 15.0 | -17.0 | 9.4 | 3.13 | 1.0 | Order! Who put these trees up? |
| bake2_gemduo | ct04 | right | 0.0 | 3.42 | 2.1 | 233.2 | 5.25 | -14.2 | 6.8 | 3.33 | 1.0 | a guild of single merchants, the Blackheads. |
| bake2_gemduo | ct05 | judge | 0.0 | 1.83 | 2.84 | 114.6 | 5.6 | -21.0 | 4.6 | 3.07 | 1.0 | That's a skincare problem. |
| bake2_gemduo | ct06 | left | 0.0 | 1.62 | 2.5 | 335.5 | 9.76 | -14.6 | 9.2 | None | 1.0 | We had blackheads too! |
| bake2_gemduo | ct07 | judge | 0.0 | 6.21 | 1.95 | 129.0 | 24.29 | -19.3 | 9.4 | None | 1.0 | not the flex. And neither of you has a receipt that says tree. |
| bake2_gemduo | ct08 | judge | 0.0 | 5.5 | 2.2 | 110.7 | 16.02 | -17.6 | 9.4 | None | 1.0 | Alsace 1521. They paid a guard to watch the trees. |
| bake2_gemduo | ct09 | judge | 0.143 | 4.56 | 1.55 | 161.1 | 14.3 | -17.6 | 9.4 | None | 1.0 | RULING! Alsace wins! You too? Fire Extinguisher! |
| bake2_gemduo_post | bc00 | right | 0.143 | 3.53 | 2.01 | 180.8 | 22.0 | -17.0 | 9.0 | 2.56 | None | Your car is in the shop again. |
| bake2_gemduo_post | bc01 | left | 0.0 | 3.95 | 2.06 | 189.9 | 13.89 | -17.8 | 9.4 | 3.06 | None | Bro, we invented the car. 1886. |
| bake2_gemduo_post | bc02 | right | 0.0 | 3.45 | 2.08 | 215.1 | 27.3 | -17.4 | 9.9 | 2.24 | None | Toyota sells the most.  Six years straight. |
| bake2_gemduo_post | bc03 | judge | 0.167 | 3.34 | 1.82 | 157.0 | 16.77 | -18.6 | 9.3 | 1.55 | None | Water, nobody's gonna mention Italy? |
| bake2_gemduo_post | bc04 | third | 0.0 | 4.21 | 1.44 | 151.2 | 7.86 | -17.0 | 7.6 | 1.95 | None | Ferrari, 16 F1 team titles. |
| bake2_gemduo_post | bc05 | left | 0.0 | 1.9 | 2.15 | 135.5 | 10.2 | -19.5 | 9.9 | 2.05 | None | Okay, and the last one. |
| bake2_gemduo_post | bc06 | third | 0.0 | 0.76 | 4.17 | 117.3 | 4.48 | -21.3 | 5.8 | 2.38 | None | 2008. |
| bake2_gemduo_post | bc07 | judge | 0.091 | 6.51 | 1.69 | 106.3 | 15.6 | -19.0 | 8.4 | 1.05 | None | RULING. JAPAN. WINS.  Germany? Your car is still in the shop. |
| bake2_gemduo_post | ct00 | left | 0.0 | 6.16 | 1.96 | 255.7 | 13.96 | -17.0 | 8.2 | None | None | Yes, we burned it. We had it first. Tallinn, 1441. |
| bake2_gemduo_post | ct01 | right | 0.0 | 4.25 | 1.91 | 206.5 | 4.93 | -14.8 | 6.8 | None | None | Riga 1510, we have a plaque bro |
| bake2_gemduo_post | ct02 | left | 0.25 | 3.98 | 2.05 | 230.5 | 15.06 | -18.6 | 9.4 | None | None | Black? We are 69 years ahead. |
| bake2_gemduo_post | ct03 | judge | 0.0 | 3.05 | 2.05 | 166.8 | 17.5 | -18.8 | 9.4 | 2.08 | None | Order!  Who put these trees up? |
| bake2_gemduo_post | ct04 | right | 0.0 | 3.42 | 2.1 | 223.9 | 5.45 | -15.0 | 6.7 | 3.07 | None | a guild of single merchants, the Blackheads. |
| bake2_gemduo_post | ct05 | judge | 0.0 | 1.83 | 2.87 | 95.2 | 7.31 | -23.3 | 4.3 | 2.15 | None | That's a skincare problem. |
| bake2_gemduo_post | ct06 | left | 0.0 | 1.62 | 2.5 | 351.4 | 9.5 | -15.1 | 9.2 | None | None | We had blackheads too! |
| bake2_gemduo_post | ct07 | judge | 0.0 | 6.21 | 1.96 | 108.2 | 21.92 | -21.3 | 9.4 | None | None | Not the flex.  And neither of you has a receipt that says tree. |
| bake2_gemduo_post | ct08 | judge | 0.0 | 5.5 | 2.2 | 92.5 | 13.88 | -19.8 | 9.4 | None | None | Alsace, 1521. They paid a guard to watch the trees. |
| bake2_gemduo_post | ct09 | judge | 0.286 | 4.56 | 1.55 | 147.7 | 23.15 | -20.1 | 9.4 | None | None | Ruling. Alsace wins. YouTube? Fire Extinguisher. |
| bake2_gemini | bc00 | right | 0.143 | 3.45 | 2.06 | 158.3 | 15.69 | -16.6 | 6.1 | 3.9 | 2.1 | Your car is in the shop again. |
| bake2_gemini | bc01 | left | 0.125 | 3.64 | 2.23 | 257.2 | 9.6 | -17.4 | 8.5 | 3.46 | 2.1 | we invented the car, 1886. |
| bake2_gemini | bc02 | right | 0.0 | 3.58 | 1.99 | 233.2 | 6.7 | -15.3 | 6.6 | 3.15 | 2.1 | Toyota sells the most, six years straight. |
| bake2_gemini | bc03 | judge | 0.0 | 4.14 | 1.47 | 157.9 | 13.5 | -15.2 | 9.4 | 2.95 | 2.9 | Order. Nobody's gonna mention Italy. |
| bake2_gemini | bc04 | third | 0.0 | 4.42 | 1.37 | 184.0 | 13.7 | -17.3 | 9.2 | 3.34 | 2.1 | Ferrari. 16 F1 team titles. |
| bake2_gemini | bc05 | left | 0.0 | 2.25 | 1.85 | 147.7 | 19.0 | -19.8 | 8.9 | 3.2 | 2.1 | Okay, and the last one? |
| bake2_gemini | bc06 | third | 0.0 | 2.06 | 1.52 | 60.0 | None | -27.7 | 9.4 | 1.82 | 2.1 | 2008. |
| bake2_gemini | bc07 | judge | 0.091 | 6.37 | 1.75 | 160.2 | 25.62 | -16.7 | 9.4 | 3.17 | 2.9 | Ruling, Japan wins.  Germany, your car is still in the shop. |
| bake2_gemini | ct00 | left | 0.0 | 4.41 | 2.76 | 260.2 | 12.53 | -17.6 | 8.1 | None | 1.3 | Yes, we burned it.  We had it first.  Tallinn, 1441. |
| bake2_gemini | ct01 | right | 0.0 | 4.15 | 1.95 | 193.8 | 5.1 | -17.8 | 5.2 | None | 1.6 | Riga, 1510, we have a plaque, bro. |
| bake2_gemini | ct02 | left | 0.25 | 3.41 | 2.4 | 238.6 | 13.11 | -19.2 | 8.2 | None | 1.3 | The plaque? We were 69 years ahead. |
| bake2_gemini | ct03 | judge | 0.0 | 2.53 | 2.42 | 129.4 | 22.88 | -20.9 | 9.4 | 2.98 | 0.9 | Order. Who put these trees up? |
| bake2_gemini | ct04 | right | 0.0 | 3.23 | 2.22 | 192.7 | 5.1 | -18.4 | 5.3 | 3.12 | 1.6 | a guild of single merchants, the Blackheads. |
| bake2_gemini | ct05 | judge | 0.0 | 1.8 | 2.87 | 80.1 | 3.5 | -21.9 | 6.1 | 3.05 | 0.9 | That's a skincare problem. |
| bake2_gemini | ct06 | left | 0.0 | 1.47 | 2.88 | 241.4 | 15.01 | -18.2 | 10.0 | None | 1.3 | We had blackheads too! |
| bake2_gemini | ct07 | judge | 0.0 | 4.65 | 2.61 | 128.6 | 18.66 | -19.3 | 10.0 | None | 0.9 | not the flex, and neither of you has a receipt that says tree. |
| bake2_gemini | ct08 | judge | 0.0 | 5.54 | 2.2 | 108.2 | 19.57 | -21.3 | 9.4 | None | 0.9 | Alsace, 1521.  They paid a guard to watch the trees. |
| bake2_gemini | ct09 | judge | 0.143 | 4.88 | 1.46 | 172.7 | 23.67 | -21.2 | 9.4 | None | 0.9 | Ruling, Alsace wins.  You too, Fire Extinguisher. |
| bake2_kokoro | bc00 | right | 0.143 | 1.64 | 4.58 | 117.9 | 8.9 | -17.5 | 8.1 | 3.31 | 0.67 | Your car is in the shop, again. |
| bake2_kokoro | bc01 | left | 0.0 | 2.5 | 3.25 | 146.5 | 10.55 | -19.0 | 8.9 | 3.45 | 0.91 | Bro we invented the car, 1886 |
| bake2_kokoro | bc02 | right | 0.0 | 2.37 | 3.17 | 130.1 | 7.3 | -18.0 | 7.6 | 3.09 | 1.06 | Toyota sells the most six years straight. |
| bake2_kokoro | bc03 | judge | 0.0 | 3.03 | 2.14 | 84.4 | 10.66 | -21.4 | 6.6 | 3.62 | 1.03 | Order, nobody's gonna mention Italy. |
| bake2_kokoro | bc04 | third | 0.0 | 2.77 | 2.21 | 116.2 | 6.67 | -23.6 | 8.4 | 3.48 | 1.04 | Ferrari, 16 F1 team titles. |
| bake2_kokoro | bc05 | left | 0.25 | 1.24 | 3.31 | 139.4 | 13.92 | -17.4 | 8.5 | 3.44 | 0.55 | Okay in the last one. |
| bake2_kokoro | bc06 | third | 0.0 | 1.34 | 2.88 | 120.0 | 6.94 | -20.8 | 8.6 | 3.58 | 0.55 | 2008 |
| bake2_kokoro | bc07 | judge | 0.091 | 4.07 | 2.78 | 85.8 | 6.48 | -23.0 | 6.2 | 3.68 | 1.36 | Ruling Japan wins Germany, your car is still in the shop. |
| bake2_kokoro | ct00 | left | 0.083 | 3.58 | 3.45 | 116.6 | 9.92 | -18.8 | 8.5 | None | 1.29 | Yes we burned it, we had it first, Talon 1441. |
| bake2_kokoro | ct01 | right | 0.0 | 2.26 | 3.67 | 126.8 | 12.95 | -21.0 | 9.8 | None | 0.94 | Riga 1510, we have a plaque bro. |
| bake2_kokoro | ct02 | left | 0.0 | 1.92 | 4.42 | 114.6 | 8.52 | -17.7 | 7.1 | None | 0.75 | A plaque we are 69 years ahead. |
| bake2_kokoro | ct03 | judge | 0.0 | 2.26 | 2.78 | 90.9 | 6.8 | -21.0 | 6.7 | 3.51 | 0.79 | Order who put these trees up. |
| bake2_kokoro | ct04 | right | 0.0 | 2.5 | 2.87 | 119.3 | 13.56 | -20.9 | 9.6 | 4.03 | 0.91 | A guild of single merchants, the Blackheads. |
| bake2_kokoro | ct05 | judge | 0.0 | 2.28 | 2.34 | 87.8 | 8.45 | -21.2 | 7.9 | 3.05 | 0.8 | That's a skincare problem. |
| bake2_kokoro | ct06 | left | 0.0 | 1.28 | 3.39 | 140.3 | 3.82 | -16.6 | 6.6 | None | 0.56 | We had blackheads too. |
| bake2_kokoro | ct07 | judge | 0.0 | 3.93 | 3.59 | 87.3 | 5.45 | -22.3 | 6.5 | None | 1.31 | Not the flex and neither of you has a receipt that says tree. |
| bake2_kokoro | ct08 | judge | 0.0 | 4.42 | 3.17 | 88.4 | 6.28 | -22.7 | 6.6 | None | 1.46 | Alsace 1521, they paid a guard to watch the trees. |
| bake2_kokoro | ct09 | judge | 0.143 | 3.84 | 1.9 | 84.9 | 10.24 | -22.4 | 6.9 | None | 1.3 | Ruling Alsace wins, you too, Fire Extinguisher. |
| bake2_qwen | bc00 | right | 0.0 | 2.24 | 4.02 | 192.7 | 14.6 | -23.5 | 7.9 | 3.61 | 17.1 | Your car's in the shop again? |
| bake2_qwen | bc01 | left | 0.0 | 3.6 | 2.48 | 298.9 | 13.44 | -22.7 | 9.0 | 3.04 | 23.9 | Bro, we invented the car! 1886? |
| bake2_qwen | bc02 | right | 0.0 | 2.88 | 2.75 | 203.6 | 11.55 | -22.3 | 8.4 | 3.87 | 20.8 | Toyota sells the most, six years straight. |
| bake2_qwen | bc03 | judge | 0.0 | 3.12 | 2.0 | 226.5 | 9.8 | -18.2 | 8.8 | 3.42 | 23.5 | Order! Nobody's gonna mention Italy! |
| bake2_qwen | bc04 | third | 0.0 | 3.04 | 2.07 | 271.0 | 3.85 | -21.3 | 6.0 | 3.6 | 22.4 | Ferrari 16 f1 team titles |
| bake2_qwen | bc05 | left | 0.0 | 2.32 | 2.5 | 349.4 | 17.6 | -26.1 | 9.4 | 2.68 | 17.3 | Okay, and the last one? |
| bake2_qwen | bc06 | third | 0.0 | 1.44 | 2.88 | 282.1 | 3.2 | -20.8 | 5.3 | 2.9 | 13.7 | 2008. |
| bake2_qwen | bc07 | judge | 0.0 | 6.72 | 1.79 | 156.1 | 11.6 | -19.2 | 9.1 | 3.72 | 43.1 | Ruling. Japan wins. Germany? Your car's still in the shop. |
| bake2_qwen | ct00 | left | 0.0 | 5.12 | 2.61 | 394.4 | 10.5 | -21.8 | 8.1 | None | 32.1 | Yes, we burned it. We had it first. Tallinn 1441. |
| bake2_qwen | ct01 | right | 0.0 | 3.76 | 2.61 | 151.2 | 18.4 | -25.5 | 9.2 | None | 26.2 | Riga1510, we have a plaque, bro. |
| bake2_qwen | ct02 | left | 0.0 | 3.28 | 3.02 | 374.4 | 11.1 | -21.3 | 6.4 | None | 22.9 | A plaque? We are 69 years ahead! |
| bake2_qwen | ct03 | judge | 0.0 | 2.72 | 2.25 | 234.5 | 14.64 | -19.0 | 9.4 | 2.76 | 21.7 | Order! Who put these trees up? |
| bake2_qwen | ct04 | right | 0.0 | 2.96 | 2.77 | 220.1 | 2.99 | -22.3 | 5.5 | 3.3 | 21.8 | A guild of single merchants, the Blackheads? |
| bake2_qwen | ct05 | judge | 0.4 | 2.72 | 2.34 | 147.7 | 18.56 | -20.2 | 8.6 | 2.83 | 21.6 | That's a skin care problem. |
| bake2_qwen | ct06 | left | 0.0 | 2.24 | 2.34 | 276.5 | 13.62 | -22.8 | 9.4 | None | 16.9 | We had blackheads too! |
| bake2_qwen | ct07 | judge | 0.0 | 5.28 | 2.53 | 177.2 | 13.24 | -19.0 | 9.2 | None | 36.2 | Not the flex and neither of you has a receipt that says tree |
| bake2_qwen | ct08 | judge | 0.0 | 6.56 | 2.03 | 179.8 | 10.9 | -18.6 | 8.6 | None | 43.1 | Alsace, 1521. They paid a guard to watch the trees. |
| bake2_qwen | ct09 | judge | 0.0 | 5.76 | 1.38 | 150.8 | 9.6 | -19.7 | 9.0 | None | 38.9 | Ruling, Alsace wins, you two.  Fire Extinguisher! |
| bake2_qwen2 | bc00 | right | 0.0 | 2.48 | 3.35 | 157.9 | 11.55 | -20.5 | 8.8 | 4.23 | 24.4 | Your car's in the shop, again. |
| bake2_qwen2 | bc01 | left | 0.0 | 4.0 | 2.22 | 201.8 | 9.4 | -21.5 | 8.8 | 3.78 | 32.6 | Bro, we invented the car.  1886. |
| bake2_qwen2 | bc02 | right | 0.0 | 3.52 | 2.27 | 154.3 | 8.88 | -20.4 | 7.8 | 2.92 | 31.3 | Toyota sells the most, six years straight. |
| bake2_qwen2 | bc03 | judge | 0.0 | 3.12 | 2.33 | 183.5 | 8.26 | -17.0 | 8.0 | 3.45 | 28.1 | Order! Nobody's gonna mention Italy! |
| bake2_qwen2 | bc04 | third | 0.0 | 3.6 | 1.87 | 196.1 | 14.6 | -22.5 | 9.0 | 3.77 | 30.9 | Ferrari, 16 F1 team titles. |
| bake2_qwen2 | bc05 | left | 0.0 | 2.0 | 2.56 | 319.4 | 16.07 | -23.6 | 9.4 | 3.46 | 19.5 | Okay, and the last one? |
| bake2_qwen2 | bc06 | third | 0.0 | 1.44 | 3.0 | 232.5 | 5.63 | -18.7 | 6.1 | 3.37 | 17.1 | 2008. |
| bake2_qwen2 | bc07 | judge | 0.0 | 6.16 | 1.98 | 143.1 | 12.19 | -18.2 | 8.5 | 3.71 | 50.0 | Ruling. Japan wins. Germany? Your car's still in the shop? |
| bake2_qwen2 | ct00 | left | 0.0 | 4.8 | 2.76 | 189.4 | 14.63 | -22.9 | 9.4 | None | 39.2 | Yes, we burned it. We had it first. Tallinn, 1441. |
| bake2_qwen2 | ct01 | right | 0.0 | 4.32 | 2.21 | 143.5 | 12.28 | -22.0 | 8.4 | None | 37.6 | Riga 1510, we have a plaque bro. |
| bake2_qwen2 | ct02 | left | 0.0 | 3.12 | 3.02 | 219.5 | 15.57 | -22.2 | 9.2 | None | 27.7 | A plaque? We are 69 years ahead. |
| bake2_qwen2 | ct03 | judge | 0.0 | 3.12 | 2.32 | 151.2 | 15.36 | -18.5 | 9.4 | 3.72 | 28.8 | Order! Who put these trees up? |
| bake2_qwen2 | ct04 | right | 0.0 | 2.96 | 2.5 | 163.9 | 9.36 | -22.1 | 9.3 | 3.44 | 28.7 | A guild of single merchants, the Blackheads. |
| bake2_qwen2 | ct05 | judge | 0.0 | 2.56 | 2.66 | 98.6 | 12.98 | -22.2 | 7.9 | 3.96 | 25.3 | That's a skincare problem. |
| bake2_qwen2 | ct06 | left | 0.0 | 1.92 | 2.61 | 156.1 | 11.03 | -22.7 | 8.6 | None | 19.4 | We had blackheads too. |
| bake2_qwen2 | ct07 | judge | 0.0 | 4.48 | 2.79 | 127.1 | 11.36 | -20.1 | 9.7 | None | 38.6 | Not the flex, and neither of you has a receipt that says tree. |
| bake2_qwen2 | ct08 | judge | 0.0 | 6.24 | 2.11 | 103.3 | 9.16 | -22.0 | 8.5 | None | 51.5 | Alsace, 1521. They paid a guard to watch the trees. |
| bake2_qwen2 | ct09 | judge | 0.286 | 4.88 | 1.64 | 148.2 | 11.66 | -18.4 | 8.5 | None | 41.6 | RULING! Ozas wins! You too, Fire Extinguisher! |
| bake2_qwen2_post | bc00 | right | 0.0 | 2.48 | 3.35 | 157.9 | 11.55 | -20.5 | 8.8 | 3.94 | None | Your car's in the shop, again. |
| bake2_qwen2_post | bc01 | left | 0.0 | 4.0 | 2.22 | 201.8 | 9.4 | -21.5 | 8.8 | 3.64 | None | Bro, we invented the car.  1886. |
| bake2_qwen2_post | bc02 | right | 0.0 | 3.52 | 2.27 | 154.3 | 8.88 | -20.4 | 7.8 | 4.32 | None | Toyota sells the most, six years straight. |
| bake2_qwen2_post | bc03 | judge | 0.0 | 3.12 | 2.32 | 121.4 | 9.06 | -19.2 | 8.8 | 2.04 | None | Order! Nobody's gonna mention Italy! |
| bake2_qwen2_post | bc04 | third | 0.0 | 3.6 | 1.87 | 196.1 | 14.6 | -22.5 | 9.0 | 3.9 | None | Ferrari, 16 F1 team titles. |
| bake2_qwen2_post | bc05 | left | 0.0 | 2.0 | 2.56 | 319.4 | 16.07 | -23.6 | 9.4 | 3.41 | None | Okay, and the last one? |
| bake2_qwen2_post | bc06 | third | 0.0 | 1.44 | 3.0 | 232.5 | 5.63 | -18.7 | 6.1 | 3.38 | None | 2008. |
| bake2_qwen2_post | bc07 | judge | 0.0 | 6.16 | 1.98 | 101.5 | 10.24 | -19.7 | 7.3 | 2.79 | None | Ruling. Japan wins. Germany? Your car's still in the shop? |
| bake2_qwen2_post | ct00 | left | 0.0 | 4.8 | 2.76 | 189.4 | 14.63 | -22.9 | 9.4 | None | None | Yes, we burned it. We had it first. Tallinn, 1441. |
| bake2_qwen2_post | ct01 | right | 0.0 | 4.32 | 2.21 | 143.5 | 12.28 | -22.0 | 8.4 | None | None | Riga 1510, we have a plaque bro. |
| bake2_qwen2_post | ct02 | left | 0.0 | 3.12 | 3.02 | 219.5 | 15.57 | -22.2 | 9.2 | None | None | A plaque? We are 69 years ahead. |
| bake2_qwen2_post | ct03 | judge | 0.0 | 3.12 | 2.32 | 141.1 | 13.0 | -19.8 | 9.4 | 2.67 | None | Order! Who put these trees up? |
| bake2_qwen2_post | ct04 | right | 0.0 | 2.96 | 2.5 | 163.9 | 9.36 | -22.1 | 9.3 | 3.31 | None | A guild of single merchants, the Blackheads. |
| bake2_qwen2_post | ct05 | judge | 0.0 | 2.48 | 2.73 | 93.6 | 12.3 | -24.3 | 7.8 | 2.78 | None | That's a skincare problem. |
| bake2_qwen2_post | ct06 | left | 0.0 | 1.92 | 2.61 | 156.1 | 11.03 | -22.7 | 8.6 | None | None | We had blackheads too. |
| bake2_qwen2_post | ct07 | judge | 0.0 | 4.4 | 2.82 | 115.2 | 11.06 | -21.9 | 9.4 | None | None | Not the flex, and neither of you has a receipt that says tree. |
| bake2_qwen2_post | ct08 | judge | 0.0 | 6.24 | 2.1 | 93.1 | 8.93 | -24.2 | 8.2 | None | None | Alsace, 1521. They paid a guard to watch the trees. |
| bake2_qwen2_post | ct09 | judge | 0.286 | 4.88 | 1.63 | 130.1 | 11.6 | -20.2 | 8.6 | None | None | RULING! Ozas wins! You too, Fire Extinguisher? |
| bake2_zonos | bc00 | right | 0.286 | 3.73 | 2.2 | 77.8 | 6.9 | -19.3 | 6.2 | 3.63 | 81.7 | Your cars in the shop, again. |
| bake2_zonos | bc01 | left | 4.25 | 11.47 | 0.75 | 466.3 | 9.3 | -24.8 | 9.1 | 2.99 | 41.8 | Bro, W.E. invented the car! 1886!  Oh, Mac! What's up with the six in his series |
| bake2_zonos | bc02 | right | 0.0 | 5.0 | 1.53 | 91.5 | 9.4 | -16.9 | 6.8 | 2.97 | 34.2 | Toyota sells the most, six years straight. |
| bake2_zonos | bc03 | judge | 0.0 | 3.93 | 1.74 | 94.2 | 11.34 | -18.6 | 8.6 | 3.58 | 50.8 | Order. Nobody's gonna mention Italy. |
| bake2_zonos | bc04 | third | 0.0 | 3.27 | 2.17 | 205.3 | 9.05 | -22.9 | 8.2 | 3.12 | 27.5 | Ferrari, 16 F1 team titles. |
| bake2_zonos | bc05 | left | 0.0 | 1.6 | 3.74 | 267.8 | 9.72 | -20.3 | 8.5 | 3.04 | 32.2 | Okay, and the last one? |
| bake2_zonos | bc06 | third | 0.0 | 1.8 | 2.75 | 169.7 | 16.51 | -24.2 | 8.9 | 3.18 | 32.1 | 2008 |
| bake2_zonos | bc07 | judge | 0.182 | 7.27 | 1.64 | 84.6 | 15.5 | -15.7 | 8.5 | 3.5 | 34.7 | ruling Japan wins Germany your cars still in the shop |
| bake2_zonos | ct00 | left | 0.083 | 5.07 | 2.64 | 435.1 | 8.0 | -16.0 | 6.7 | None | 33.6 | Yes, we burned it! We had it first! Talon, 1441! |
| bake2_zonos | ct01 | right | 0.0 | 5.4 | 1.63 | 83.9 | 4.7 | -18.4 | 5.4 | None | 33.7 | Riga, 15-10. We have a plaque, bro. |
| bake2_zonos | ct02 | left | 0.0 | 3.33 | 3.05 | 385.4 | 10.17 | -13.8 | 7.7 | None | 32.8 | A plaque! We are 69 years ahead! |
| bake2_zonos | ct03 | judge | 0.0 | 3.33 | 2.12 | 101.8 | 19.5 | -20.0 | 9.4 | 3.55 | 32.5 | Order! Who put these trees up? |
| bake2_zonos | ct04 | right | 0.0 | 5.13 | 1.48 | 83.4 | 11.1 | -16.9 | 7.3 | 3.31 | 33.3 | A guild of single merchants, the Blackheads. |
| bake2_zonos | ct05 | judge | 0.4 | 3.0 | 2.22 | 89.4 | 9.68 | -23.8 | 7.4 | 3.27 | 32.4 | That's a skin care problem. |
| bake2_zonos | ct06 | left | 0.75 | 3.27 | 1.67 | 322.2 | 13.74 | -14.2 | 9.0 | None | 32.5 | I had blackheads too! Blackheads too! |
| bake2_zonos | ct07 | judge | 0.083 | 6.67 | 1.91 | 87.3 | 15.84 | -18.7 | 8.8 | None | 34.2 | Not the flex, and neither of you has a receipt that says T. |
| bake2_zonos | ct08 | judge | 0.0 | 6.8 | 1.99 | 98.9 | 10.4 | -19.3 | 7.9 | None | 34.0 | Alsace, 1521. They paid a guard to watch the trees. |
| bake2_zonos | ct09 | judge | 0.143 | 5.47 | 1.41 | 86.8 | 12.4 | -18.5 | 8.5 | None | 33.6 | Ruling, Alsace wins. U2, Fire Extinguisher. |
