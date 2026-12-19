# Voice bake-off (auto)

| cand | n | mean WER | lines WER<=0.1 | liveliness | pitch range st | words/s | LUFS | CPU s/line | distinct pairs | reel s |
|---|---|---|---|---|---|---|---|---|---|---|
| bake_cbturbo | 8 | 0.11 | 4 | 8.66 | 25.14 | 2.61 | -28.01 | 16.85 | 4/6 | 31.1 |
| bake_current | 8 | 0.08 | 6 | 8.5 | 25.51 | 2.66 | -28.76 | None | 5/6 | 30.0 |
| bake_gemini | 8 | 0.02 | 8 | 8.5 | 11.15 | 1.89 | -17.49 | 3.99 | 6/6 | 38.8 |
| bake_kokoro | 8 | 0.1 | 5 | 7.78 | 8.5 | 3.09 | -20.77 | 0.85 | 6/6 | 24.8 |
| bake_qwen | 8 | 0.11 | 6 | 8.43 | 12.41 | 2.09 | -20.36 | 58.69 | 5/6 | 37.5 |
| bake_zonos | 8 | 0.03 | 7 | 8.26 | 12.88 | 2.25 | -19.44 | 44.28 | 5/6 | 37.5 |

| cand | slug | pair | semitones | timbre dist | judge self dist | distinct |
|---|---|---|---|---|---|---|
| bake_cbturbo | christmastreegz | left-right | 2.1 | 48.2 | 10.6 | True |
| bake_cbturbo | christmastreegz | left-judge | 15.35 | 33.2 | 10.6 | True |
| bake_cbturbo | christmastreegz | right-judge | 13.25 | 35.9 | 10.6 | True |
| bake_cbturbo | bestcars | left-right | 1.9 | 41.4 | 40.5 | False |
| bake_cbturbo | bestcars | left-judge | 3.27 | 61.4 | 40.5 | True |
| bake_cbturbo | bestcars | right-judge | 1.37 | 27.2 | 40.5 | False |
| bake_current | christmastreegz | left-right | 1.81 | 48.3 | 13.6 | True |
| bake_current | christmastreegz | left-judge | 2.09 | 26.9 | 13.6 | True |
| bake_current | christmastreegz | right-judge | 3.9 | 41.7 | 13.6 | True |
| bake_current | bestcars | left-right | 3.4 | 41.4 | 37.2 | True |
| bake_current | bestcars | left-judge | 5.19 | 60.4 | 37.2 | True |
| bake_current | bestcars | right-judge | 1.8 | 28.8 | 37.2 | False |
| bake_gemini | christmastreegz | left-right | 0.6 | 31.7 | 17.7 | True |
| bake_gemini | christmastreegz | left-judge | 13.5 | 59.9 | 17.7 | True |
| bake_gemini | christmastreegz | right-judge | 12.9 | 68.6 | 17.7 | True |
| bake_gemini | bestcars | left-right | 4.7 | 60.7 | 29.6 | True |
| bake_gemini | bestcars | left-judge | 12.98 | 60.1 | 29.6 | True |
| bake_gemini | bestcars | right-judge | 8.28 | 32.7 | 29.6 | True |
| bake_kokoro | christmastreegz | left-right | 2.31 | 52.8 | 10.4 | True |
| bake_kokoro | christmastreegz | left-judge | 3.94 | 47.7 | 10.4 | True |
| bake_kokoro | christmastreegz | right-judge | 6.25 | 63.9 | 10.4 | True |
| bake_kokoro | bestcars | left-right | 3.76 | 42.0 | 18.3 | True |
| bake_kokoro | bestcars | left-judge | 8.73 | 79.5 | 18.3 | True |
| bake_kokoro | bestcars | right-judge | 4.98 | 44.8 | 18.3 | True |
| bake_qwen | christmastreegz | left-right | 14.8 | 87.2 | 46.4 | True |
| bake_qwen | christmastreegz | left-judge | 22.71 | 90.2 | 46.4 | True |
| bake_qwen | christmastreegz | right-judge | 7.91 | 44.6 | 46.4 | True |
| bake_qwen | bestcars | left-right | 11.51 | 51.9 | 45.7 | True |
| bake_qwen | bestcars | left-judge | 9.47 | 44.6 | 45.7 | True |
| bake_qwen | bestcars | right-judge | 2.03 | 40.6 | 45.7 | False |
| bake_zonos | christmastreegz | left-right | 8.75 | 46.7 | 22.3 | True |
| bake_zonos | christmastreegz | left-judge | 11.1 | 64.8 | 22.3 | True |
| bake_zonos | christmastreegz | right-judge | 2.35 | 58.9 | 22.3 | True |
| bake_zonos | bestcars | left-right | 7.1 | 44.3 | 51.7 | True |
| bake_zonos | bestcars | left-judge | 5.03 | 69.4 | 51.7 | True |
| bake_zonos | bestcars | right-judge | 2.07 | 46.0 | 51.7 | False |

| cand | key | role | WER | dur | words/s | f0 med Hz | range st | LUFS | live | cpu s | heard |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bake_cbturbo | bc00 | left | 0.143 | 5.9 | 2.46 | 117.3 | 32.5 | -28.2 | 9.4 | 16.5 | Best cars? Bro, ye invented the car.  Carl Benz 1886, sit down. |
| bake_cbturbo | bc03 | right | 0.091 | 3.26 | 3.64 | 105.1 | 9.06 | -26.7 | 7.7 | 10.4 | Huh. Your car's in the shop again. Mine started this morning. |
| bake_cbturbo | bc07 | judge | 0.333 | 1.6 | 2.27 | 93.6 | 35.1 | -30.7 | 8.8 | 6.4 | Hm, 2008. |
| bake_cbturbo | bc09 | judge | 0.0 | 5.92 | 3.33 | 100.6 | 6.69 | -26.9 | 7.3 | 16.8 | Ruling, Germany built the first gas car, Japan built it to last, Italy built the |
| bake_cbturbo | ct00 | left | 0.125 | 6.62 | 2.49 | 110.7 | 15.4 | -25.8 | 8.5 | 32.4 | First Christmas tree ever, Tallinn 1441. Then we lit it on fire.  Heh heh. No ca |
| bake_cbturbo | ct01 | right | 0.2 | 6.46 | 2.4 | 125.0 | 32.5 | -27.0 | 9.4 | 17.9 | Nah, nah, nah. That's straight C-A-P. Riga, 15-10. We got a plaque, bro! |
| bake_cbturbo | ct06 | judge | 0.0 | 6.6 | 2.06 | 437.6 | 35.3 | -28.7 | 8.8 | 18.4 | Two guilds, same name, same idea. Both trees burned. It's giving arson. |
| bake_cbturbo | ct11 | judge | 0.0 | 5.96 | 2.26 | 99.7 | 34.56 | -30.1 | 9.4 | 16.0 | Alsace. 1521. They paid a guard to watch the trees. Receipts. |
| bake_current | bc00 | left | 0.143 | 5.9 | 2.46 | 117.3 | 32.5 | -28.2 | 9.4 | None | Best cars? Bro, ye invented the car.  Carl Benz 1886, sit down. |
| bake_current | bc03 | right | 0.091 | 3.46 | 3.51 | 96.4 | 11.88 | -29.2 | 7.9 | None | Heh, your car's in the shop again. Mine started this morning. |
| bake_current | bc07 | judge | 0.333 | 1.72 | 2.22 | 90.9 | 35.34 | -28.8 | 8.8 | None | Hm.  2008. |
| bake_current | bc09 | judge | 0.053 | 6.16 | 3.2 | 82.9 | 34.3 | -31.2 | 6.8 | None | Ruling, Germany built the first gas car. Japan built it to last. Italy built a p |
| bake_current | ct00 | left | 0.0 | 5.62 | 2.96 | 115.2 | 8.6 | -26.4 | 8.0 | None | First Christmas tree ever. Tallinn 1441. Then we lit it on fire. No cap. |
| bake_current | ct01 | right | 0.0 | 5.94 | 2.63 | 127.9 | 9.95 | -26.2 | 8.8 | None | Nah, nah, nah. That's straight CAP. Riga, 1510. We got a plaque, bro. |
| bake_current | ct06 | judge | 0.0 | 6.84 | 1.96 | 101.8 | 35.25 | -30.1 | 8.9 | None | Two guilds. Same name. Same idea. Both trees. Burned. It's giving arson. |
| bake_current | ct11 | judge | 0.0 | 5.84 | 2.33 | 102.4 | 36.23 | -30.0 | 9.4 | None | Alsace. 1521. They paid a guard to watch the trees. Receipts. |
| bake_gemini | bc00 | left | 0.071 | 5.95 | 2.36 | 245.6 | 10.0 | -16.5 | 9.3 | 3.9 | Best cars?  Bro, we invented the car.  Carl Benz, 1886, sit down. |
| bake_gemini | bc03 | right | 0.0 | 4.3 | 2.56 | 187.2 | 8.0 | -17.4 | 7.9 | 3.3 | Your car's in the shop again?  Mine started this morning. |
| bake_gemini | bc07 | judge | 0.0 | 2.78 | 1.09 | 115.9 | 6.18 | -19.5 | 6.2 | 3.2 | 2008. |
| bake_gemini | bc09 | judge | 0.0 | 14.12 | 1.36 | 116.2 | 11.9 | -17.1 | 8.6 | 5.4 | Ruling, Germany built the first gas car.  Japan built it to last.  Italy built t |
| bake_gemini | ct00 | left | 0.062 | 6.92 | 2.31 | 229.2 | 15.1 | -16.3 | 9.3 | 3.5 | first Christmas tree ever? Tallon, 1441. Then we lit it on fire. No cap. |
| bake_gemini | ct01 | right | 0.0 | 5.32 | 2.82 | 221.4 | 7.28 | -14.7 | 8.3 | 3.7 | Nah nah nah, that's straight cap. Riga. 15-10? We got a plaque, bro. |
| bake_gemini | ct06 | judge | 0.0 | 11.49 | 1.13 | 105.7 | 15.32 | -18.2 | 9.2 | 4.4 | Two guilds. Same name. Same idea. Both trees burned. It's giving arson. |
| bake_gemini | ct11 | judge | 0.0 | 8.75 | 1.49 | 104.5 | 15.4 | -20.2 | 9.2 | 4.5 | Alsace, 1521. They paid a guard to watch the trees. Receipts. |
| bake_kokoro | bc00 | left | 0.143 | 4.89 | 2.89 | 141.5 | 9.67 | -19.0 | 8.0 | 0.92 | Best Cars Bro We Invented the Car, Carl Bentz 1886, Sit Down |
| bake_kokoro | bc03 | right | 0.091 | 3.07 | 3.89 | 113.9 | 9.72 | -18.1 | 8.6 | 0.59 | Your car is in the shop again.  Mine started this morning. |
| bake_kokoro | bc07 | judge | 0.333 | 1.79 | 1.76 | 84.1 | 8.16 | -19.5 | 7.9 | 0.35 | in 2008. |
| bake_kokoro | bc09 | judge | 0.0 | 6.53 | 3.22 | 86.8 | 6.36 | -23.9 | 6.5 | 1.2 | Ruling Germany built the first gas car, Japan built it to last, Italy built the  |
| bake_kokoro | ct00 | left | 0.062 | 5.18 | 3.13 | 110.0 | 10.4 | -19.1 | 8.1 | 1.12 | First Christmas tree ever, Talon 1441, then we lit it on fire, no cap. |
| bake_kokoro | ct01 | right | 0.2 | 3.97 | 3.85 | 125.7 | 11.92 | -21.3 | 9.4 | 0.78 | Nah, nah, nah, that's straight C.A.P.  Riga 1510, we got a plaque, bro. |
| bake_kokoro | ct06 | judge | 0.0 | 4.93 | 3.01 | 86.8 | 6.08 | -22.6 | 6.6 | 0.97 | Two guilds, same name, same idea, both trees, burned, it's giving arson. |
| bake_kokoro | ct11 | judge | 0.0 | 4.91 | 3.0 | 88.4 | 5.7 | -22.7 | 7.1 | 0.89 | Alsace 1521, they paid a guard to watch the trees, receipts. |
| bake_qwen | bc00 | left | 0.071 | 6.8 | 2.11 | 258.7 | 9.64 | -19.5 | 9.0 | 61.5 | Best cars? Bro we invented the car. Carl Benz 1886. Sit down. |
| bake_qwen | bc03 | right | 0.0 | 4.24 | 2.63 | 133.1 | 14.82 | -21.2 | 8.7 | 38.9 | Your car's in the shop again. Mine started this morning. |
| bake_qwen | bc07 | judge | 0.0 | 2.24 | 1.4 | 131.6 | 9.82 | -18.2 | 7.9 | 21.0 | 2008. |
| bake_qwen | bc09 | judge | 0.0 | 9.12 | 2.15 | 167.8 | 19.23 | -19.3 | 8.8 | 83.0 | RULING  Germany built the first gas car  Japan built it to last  Italy built the |
| bake_qwen | ct00 | left | 0.0 | 6.4 | 2.59 | 432.6 | 5.6 | -19.9 | 7.9 | 58.4 | First Christmas tree ever? Tallinn 1441? Then we lit it on fire. No cap. |
| bake_qwen | ct01 | right | 0.133 | 6.16 | 2.48 | 184.0 | 11.48 | -21.2 | 8.7 | 56.0 | Nah, nah, nah, nah. That straight cap, Riga. 15-10. We got a plaque, bro. |
| bake_qwen | ct06 | judge | 0.0 | 10.32 | 1.28 | 78.3 | 13.0 | -21.7 | 7.1 | 92.4 | Two guilds, same name, same idea, both trees burned, it's giving arson. |
| bake_qwen | ct11 | judge | 0.692 | 6.48 | 2.05 | 154.7 | 15.7 | -21.9 | 9.3 | 58.3 | Alsace, 1521. |
| bake_zonos | bc00 | left | 0.143 | 7.2 | 2.18 | 162.0 | 14.35 | -16.9 | 9.1 | 41.9 | best cars bro we I invented the car Carl Benz 1886 sit down |
| bake_zonos | bc03 | right | 0.0 | 8.13 | 2.15 | 107.5 | 26.8 | -11.2 | 8.8 | 41.5 | Your car's in the shop again.  Mine started this morning. |
| bake_zonos | bc07 | judge | 0.0 | 1.4 | 3.57 | 125.0 | 11.06 | -19.6 | 8.1 | 37.2 | 2008 |
| bake_zonos | bc09 | judge | 0.0 | 7.93 | 2.63 | 117.3 | 9.05 | -18.7 | 8.0 | 41.8 | Ruling, Germany built the first gas car. Japan built it to last. Italy built the |
| bake_zonos | ct00 | left | 0.062 | 8.07 | 2.1 | 233.2 | 9.22 | -12.5 | 6.9 | 59.6 | First Christmas tree ever?  Tallon, 1441.  Then we lit it on fire.  No cap. |
| bake_zonos | ct01 | right | 0.0 | 8.13 | 2.02 | 140.7 | 6.77 | -42.0 | 6.6 | 46.3 | nah nah nah that's straight cap Riga 1510 we got a plaque bro |
| bake_zonos | ct06 | judge | 0.0 | 8.73 | 1.62 | 132.4 | 11.6 | -19.7 | 9.3 | 43.2 | Two guilds. Same name. Same idea. Both trees, burned. It's giving arson. |
| bake_zonos | ct11 | judge | 0.0 | 8.4 | 1.69 | 113.3 | 14.2 | -14.9 | 9.3 | 42.7 | Alsace. 1521. They paid a guard to watch the trees. Receipts. |