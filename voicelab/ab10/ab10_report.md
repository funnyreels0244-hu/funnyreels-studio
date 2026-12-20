# ab10 voice A/B - automatic gates

Variant names shown here because gates are objective; the listening judges only see blind reel_N / tree_N names.

| variant | gates | WER | max WER | WER phone | reel WER phone+music | max dur ratio | UTMOSv2 | min MOS | rival w/s | judge w/s | liveliness | pitch range st | min pair st | edges ok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_control | 4/7 | 0.071 | 0.5 | 0.078 | 0.029 | 1.07 | 3.406 | 2.77 | 3.406 | 2.995 | 8.8 | 10.241 | 1.15 | 18/18 |
| D_design_cbx | 3/7 | 0.025 | 0.2 | 0.041 | 0.029 | 1.58 | 2.881 | 1.38 | 2.772 | 3.27 | 9.139 | 10.926 | 0.5 | 18/18 |
| C_design_qwen | 3/7 | 0.037 | 0.5 | 0.037 | 0.029 | 1.22 | 3.347 | 1.68 | 3.129 | 3.225 | 8.783 | 10.226 | 1.62 | 18/18 |
| B_design_turbo | 3/7 | 0.047 | 0.25 | 0.056 | 0.029 | 1.38 | 2.936 | 1.53 | 3.019 | 3.29 | 8.717 | 10.699 | 1.25 | 18/18 |

| variant | gate | pass |
|---|---|---|
| A_control | wer_clean (mean<=0.08, max<=0.15) | False |
| A_control | wer_phone (mean<=0.12) | True |
| A_control | hallucination (dur ratio<=1.6) | True |
| A_control | utmosv2 floor (mean>=3.0, min>=2.8) | False |
| A_control | pitch gap (every scene pair>=3 st) | False |
| A_control | pace (rivals 3.0-3.6, judge 2.6-3.0 w/s) | True |
| A_control | clip edges (raw first/last 10 ms <= -45 dB, >=90% lines) | True |
| D_design_cbx | wer_clean (mean<=0.08, max<=0.15) | False |
| D_design_cbx | wer_phone (mean<=0.12) | True |
| D_design_cbx | hallucination (dur ratio<=1.6) | True |
| D_design_cbx | utmosv2 floor (mean>=3.0, min>=2.8) | False |
| D_design_cbx | pitch gap (every scene pair>=3 st) | False |
| D_design_cbx | pace (rivals 3.0-3.6, judge 2.6-3.0 w/s) | False |
| D_design_cbx | clip edges (raw first/last 10 ms <= -45 dB, >=90% lines) | True |
| C_design_qwen | wer_clean (mean<=0.08, max<=0.15) | False |
| C_design_qwen | wer_phone (mean<=0.12) | True |
| C_design_qwen | hallucination (dur ratio<=1.6) | True |
| C_design_qwen | utmosv2 floor (mean>=3.0, min>=2.8) | False |
| C_design_qwen | pitch gap (every scene pair>=3 st) | False |
| C_design_qwen | pace (rivals 3.0-3.6, judge 2.6-3.0 w/s) | False |
| C_design_qwen | clip edges (raw first/last 10 ms <= -45 dB, >=90% lines) | True |
| B_design_turbo | wer_clean (mean<=0.08, max<=0.15) | False |
| B_design_turbo | wer_phone (mean<=0.12) | True |
| B_design_turbo | hallucination (dur ratio<=1.6) | True |
| B_design_turbo | utmosv2 floor (mean>=3.0, min>=2.8) | False |
| B_design_turbo | pitch gap (every scene pair>=3 st) | False |
| B_design_turbo | pace (rivals 3.0-3.6, judge 2.6-3.0 w/s) | False |
| B_design_turbo | clip edges (raw first/last 10 ms <= -45 dB, >=90% lines) | True |

| variant | scene | pair | semitones |
|---|---|---|---|
| A_control | cokesanta | us-de | 2.46 |
| A_control | cokesanta | us-uk | 4.01 |
| A_control | cokesanta | de-uk | 1.55 |
| A_control | whatif_tree | us-de | 2.46 |
| A_control | whatif_tree | us-tr | 4.21 |
| A_control | whatif_tree | de-tr | 1.75 |
| A_control | tree | lv-ee | 4.15 |
| A_control | tree | lv-de | 1.15 |
| A_control | tree | ee-de | 3.0 |
| D_design_cbx | cokesanta | us-de | 3.6 |
| D_design_cbx | cokesanta | us-uk | 10.38 |
| D_design_cbx | cokesanta | de-uk | 6.79 |
| D_design_cbx | whatif_tree | us-de | 3.6 |
| D_design_cbx | whatif_tree | us-tr | 4.1 |
| D_design_cbx | whatif_tree | de-tr | 0.5 |
| D_design_cbx | tree | lv-ee | 9.41 |
| D_design_cbx | tree | lv-de | 11.9 |
| D_design_cbx | tree | ee-de | 2.5 |
| C_design_qwen | cokesanta | us-de | 8.12 |
| C_design_qwen | cokesanta | us-uk | 14.15 |
| C_design_qwen | cokesanta | de-uk | 6.02 |
| C_design_qwen | whatif_tree | us-de | 8.12 |
| C_design_qwen | whatif_tree | us-tr | 5.6 |
| C_design_qwen | whatif_tree | de-tr | 2.52 |
| C_design_qwen | tree | lv-ee | 14.7 |
| C_design_qwen | tree | lv-de | 16.33 |
| C_design_qwen | tree | ee-de | 1.62 |
| B_design_turbo | cokesanta | us-de | 8.75 |
| B_design_turbo | cokesanta | us-uk | 13.23 |
| B_design_turbo | cokesanta | de-uk | 4.49 |
| B_design_turbo | whatif_tree | us-de | 8.75 |
| B_design_turbo | whatif_tree | us-tr | 7.5 |
| B_design_turbo | whatif_tree | de-tr | 1.25 |
| B_design_turbo | tree | lv-ee | 10.5 |
| B_design_turbo | tree | lv-de | 16.3 |
| B_design_turbo | tree | ee-de | 5.8 |

| variant | key | who | WER | WER phone | w/s | f0 | live | MOS | dur ratio | edges | heard |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A_control | ab01 | us | 0.125 | 0.125 | 2.74 | 107.5 | 8.7 | 3.53 | 1.0 | -92.5/-93.3 | Coca-Cola made Santa Rit, 1931. |
| A_control | ab02 | de | 0.167 | 0.167 | 2.57 | 129.4 | 8.6 | 3.53 | 0.98 | -97.1/-93.7 | Objection! A German-born cartoonist drew Red Santa in the 1800s. |
| A_control | ab03 | us | 0.0 | 0.0 | 3.8 | 87.1 | 7.7 | 3.89 | 0.89 | -90.3/-93.3 | One guy doesn't count. |
| A_control | ab04 | us | 0.0 | 0.0 | 2.78 | 143.5 | 9.0 | 3.26 | 0.99 | -180.0/-93.3 | Candy is basically soda. |
| A_control | ab05 | uk | 0.0 | 0.0 | 2.82 | 155.6 | 9.4 | 3.43 | 1.07 | -90.3/-93.3 | Order. I have Coca-Cola's own website. |
| A_control | ab06 | uk | 0.0 | 0.0 | 3.17 | 121.7 | 10.0 | 3.65 | 1.03 | -90.3/-93.4 | Coca-Cola did not create the legend of Santa Claus. |
| A_control | ab07 | us | 0.0 | 0.0 | 3.17 | 118.6 | 9.2 | 3.09 | 0.93 | -90.3/-93.3 | They snitched on themselves. |
| A_control | ab08 | de | 0.0 | 0.0 | 2.78 | 113.3 | 7.1 | 2.82 | 1.07 | -90.3/-93.3 | Don't touch that lever. |
| A_control | ab09 | us | 0.167 | 0.167 | 4.53 | 110.0 | 7.7 | 3.43 | 1.04 | -90.4/-93.3 | My presence are under the rock. |
| A_control | ab10 | tr | 0.0 | 0.0 | 3.8 | 140.3 | 9.1 | 3.53 | 0.89 | -90.3/-93.3 | At least nobody can take my saint. |
| A_control | t00 | lv | 0.0 | 0.0 | 2.96 | 131.2 | 10.0 | 3.55 | 0.96 | -95.2/-93.3 | Me, Estonia, get off my tree. |
| A_control | t01 | ee | 0.077 | 0.077 | 2.94 | 106.6 | 7.9 | 3.87 | 0.88 | -90.5/-93.5 | Your tree, Talon claims 1441, you're 69 years late. |
| A_control | t02 | lv | 0.0 | 0.0 | 3.05 | 137.4 | 8.9 | 3.38 | 0.89 | -84.8/-93.3 | Riga claims 1510, and we have a plaque. |
| A_control | t03 | ee | 0.0 | 0.111 | 3.91 | 103.3 | 9.0 | 3.56 | 0.94 | -95.0/-93.5 | cute.  The story says you set it on fire. |
| A_control | t04 | lv | 0.0 | 0.0 | 4.65 | 135.5 | 6.8 | 2.9 | 0.83 | -90.7/-93.3 | It was a festive fire bro. |
| A_control | t05 | de | 0.25 | 0.25 | 3.04 | 136.3 | 10.0 | 3.71 | 0.93 | -92.4/-93.4 | Lot via even your historian says neither of you. |
| A_control | t06 | ee | 0.5 | 0.5 | 4.84 | 116.6 | 9.4 | 2.77 | 0.66 | -94.3/-93.3 | than who. |
| A_control | t07 | de | 0.0 | 0.0 | 2.93 | 124.2 | 9.9 | 3.4 | 0.86 | -90.3/-93.3 | Probably Germany, so this tree belongs to |
| B_design_turbo | ab01 | us | 0.0 | 0.0 | 2.72 | 227.8 | 10.0 | 3.17 | 1.0 | -98.5/-93.3 | Coca-Cola made Santa red, 1931. |
| B_design_turbo | ab02 | de | 0.167 | 0.167 | 2.39 | 100.3 | 10.0 | 2.89 | 1.05 | -90.6/-93.4 | objection. A German-born cartoonist drew red Santa in the 1800s. |
| B_design_turbo | ab03 | us | 0.0 | 0.0 | 3.77 | 172.7 | 8.1 | 3.43 | 0.89 | -90.5/-93.3 | One guy. Doesn't count. |
| B_design_turbo | ab04 | us | 0.25 | 0.25 | 1.99 | 167.8 | 9.2 | 3.63 | 1.38 | -90.6/-93.3 | Ugh, candy is basically soda. |
| B_design_turbo | ab05 | uk | 0.0 | 0.0 | 3.17 | 94.7 | 7.4 | 3.58 | 0.95 | -92.7/-93.3 | Order. I have Coca-Cola's own website. |
| B_design_turbo | ab06 | uk | 0.0 | 0.0 | 3.41 | 86.8 | 7.6 | 3.67 | 0.97 | -90.8/-93.3 | Coca-Cola did not create the legend of Santa Claus. |
| B_design_turbo | ab07 | us | 0.0 | 0.0 | 2.86 | 215.7 | 10.0 | 2.73 | 1.04 | -91.1/-93.3 | They snitched on themselves? |
| B_design_turbo | ab08 | de | 0.0 | 0.0 | 3.43 | None | 6.6 | 1.53 | 0.86 | -90.3/-93.3 | Don't touch that lever. |
| B_design_turbo | ab09 | us | 0.0 | 0.0 | 4.71 | 194.9 | 6.7 | 3.45 | 1.0 | -90.6/-93.3 | My presents are under the rock. |
| B_design_turbo | ab10 | tr | 0.143 | 0.143 | 3.05 | 126.4 | 9.7 | 3.16 | 1.11 | -92.6/-93.3 | Haha, at least nobody can take my saint. |
| B_design_turbo | t00 | lv | 0.0 | 0.167 | 2.72 | 401.3 | 6.5 | 1.77 | 1.04 | -90.7/-93.3 | Me! Estonia, get off my tree! |
| B_design_turbo | t01 | ee | 0.154 | 0.154 | 2.45 | 167.3 | 9.4 | 3.79 | 1.06 | -91.3/-93.3 | Your tree? Talon claims 1441. You are 69 years late. |
| B_design_turbo | t02 | lv | 0.125 | 0.125 | 2.35 | 301.5 | 9.4 | 2.57 | 1.15 | -90.5/-93.3 | Riga claims 15-10, and we have a pla- |
| B_design_turbo | t03 | ee | 0.0 | 0.0 | 3.69 | 149.5 | 8.5 | 3.4 | 1.0 | -114.1/-93.3 | Cute.  The story says you set it on fire. |
| B_design_turbo | t04 | lv | 0.0 | 0.0 | 4.64 | 170.7 | 9.4 | 2.7 | 0.83 | -90.6/-93.3 | It was a festive fire, bro. |
| B_design_turbo | t05 | de | 0.0 | 0.0 | 2.88 | 161.1 | 10.0 | 2.26 | 0.98 | -90.3/-93.3 | Latvia, even your historian says neither of you |
| B_design_turbo | t06 | ee | 0.0 | 0.0 | 2.33 | 164.4 | 8.4 | 2.85 | 1.38 | -91.3/-93.3 | Then who? |
| B_design_turbo | t07 | de | 0.0 | 0.0 | 2.33 | 117.6 | 10.0 | 2.26 | 1.08 | -90.9/-93.3 | Probably Germany, so this tree belongs to... |
| C_design_qwen | ab01 | us | 0.0 | 0.0 | 2.6 | 200.7 | 9.8 | 4.04 | 1.05 | -180.0/-100.0 | Coca-Cola made Santa red, 1931. |
| C_design_qwen | ab02 | de | 0.167 | 0.167 | 2.49 | 126.0 | 9.8 | 2.27 | 1.01 | -89.7/-180.0 | Objection, a German-born cartoonist drew Red Santa in the 1800s. |
| C_design_qwen | ab03 | us | 0.0 | 0.0 | 2.76 | 258.7 | 9.4 | 3.45 | 1.22 | -180.0/-180.0 | One guy doesn't count. |
| C_design_qwen | ab04 | us | 0.0 | 0.0 | 2.7 | 218.8 | 8.6 | 3.8 | 1.01 | -180.0/-180.0 | Candy is basically soda. |
| C_design_qwen | ab05 | uk | 0.0 | 0.0 | 2.88 | 99.7 | 8.8 | 4.06 | 1.05 | -180.0/-75.8 | Order. I have Coca-Cola's own website. |
| C_design_qwen | ab06 | uk | 0.0 | 0.0 | 3.57 | 93.6 | 8.7 | 3.96 | 0.92 | -109.3/-65.1 | Coca-Cola did not create the legend of Santa Claus. |
| C_design_qwen | ab07 | us | 0.0 | 0.0 | 3.08 | 220.1 | 7.4 | 3.62 | 0.96 | -180.0/-180.0 | They snitched on themselves. |
| C_design_qwen | ab08 | de | 0.0 | 0.0 | 3.17 | 157.9 | 6.2 | 1.68 | 0.93 | -90.4/-180.0 | Don't touch that lever. |
| C_design_qwen | ab09 | us | 0.0 | 0.0 | 4.76 | 209.5 | 8.6 | 3.75 | 0.99 | -104.6/-180.0 | My presents are under the rock. |
| C_design_qwen | ab10 | tr | 0.0 | 0.0 | 3.95 | 158.3 | 8.7 | 4.11 | 0.86 | -180.0/-180.0 | At least nobody can take my saint. |
| C_design_qwen | t00 | lv | 0.0 | 0.0 | 3.01 | 378.8 | 9.5 | 2.39 | 0.94 | -180.0/-100.0 | Me, Estonia, get off my tree! |
| C_design_qwen | t01 | ee | 0.0 | 0.0 | 2.54 | 150.3 | 8.5 | 3.81 | 1.02 | -180.0/-180.0 | Your tree? Tallinn claims 1441. You're 69 years late. |
| C_design_qwen | t02 | lv | 0.0 | 0.0 | 3.17 | 238.6 | 8.6 | 3.51 | 0.86 | -92.6/-87.7 | Riga claims 15-10 and we have a plaque. |
| C_design_qwen | t03 | ee | 0.0 | 0.0 | 3.7 | 139.8 | 8.3 | 4.2 | 1.0 | -180.0/-180.0 | Cute, the story says you set it on fire. |
| C_design_qwen | t04 | lv | 0.0 | 0.0 | 3.28 | 351.4 | 9.9 | 2.25 | 1.17 | -180.0/-100.1 | It was a festive fire bro! |
| C_design_qwen | t05 | de | 0.0 | 0.0 | 2.75 | 94.7 | 9.8 | 3.37 | 1.02 | -91.3/-180.0 | Latvia, even your historian says neither of you. |
| C_design_qwen | t06 | ee | 0.5 | 0.5 | 3.37 | 157.9 | 8.1 | 3.07 | 0.94 | -180.0/-86.5 | than who? |
| C_design_qwen | t07 | de | 0.0 | 0.0 | 2.74 | 147.7 | 9.4 | 2.91 | 0.92 | -89.8/-180.0 | Probably Germany, so this tree belongs to |
| D_design_cbx | ab01 | us | 0.0 | 0.0 | 2.82 | 194.9 | 9.8 | 3.4 | 0.97 | -90.6/-93.3 | Coca-Cola made Santa red, 1931. |
| D_design_cbx | ab02 | de | 0.167 | 0.167 | 2.53 | 135.5 | 10.0 | 2.6 | 0.99 | -105.1/-78.6 | Objection! A German-born cartoonist drew red Santa in the 1800s |
| D_design_cbx | ab03 | us | 0.0 | 0.0 | 3.06 | 191.6 | 7.0 | 3.45 | 1.11 | -90.6/-93.3 | One guy. Doesn't count. |
| D_design_cbx | ab04 | us | 0.0 | 0.0 | 2.87 | 176.2 | 10.0 | 3.17 | 0.95 | -90.7/-93.3 | Candy is basically soda. |
| D_design_cbx | ab05 | uk | 0.0 | 0.0 | 3.39 | 102.7 | 8.1 | 3.83 | 0.89 | -100.7/-93.3 | Order. I have Coca-Cola's own website. |
| D_design_cbx | ab06 | uk | 0.0 | 0.0 | 3.15 | 111.3 | 9.5 | 3.97 | 1.04 | -90.6/-96.0 | Coca-Cola did not create the legend of Santa Claus. |
| D_design_cbx | ab07 | us | 0.0 | 0.0 | 2.73 | 225.9 | 8.6 | 3.29 | 1.09 | -90.7/-93.3 | They snitched on themselves? |
| D_design_cbx | ab08 | de | 0.2 | 0.0 | 2.37 | 160.2 | 8.8 | 1.38 | 1.25 | -90.3/-90.4 | Don't touch that weaver. |
| D_design_cbx | ab09 | us | 0.0 | 0.0 | 4.7 | 245.6 | 7.0 | 2.97 | 1.0 | -90.7/-80.1 | My presents are under the rock! |
| D_design_cbx | ab10 | tr | 0.0 | 0.0 | 2.89 | 153.8 | 10.0 | 3.55 | 1.18 | -91.0/-79.7 | At least nobody can take my saint. |
| D_design_cbx | t00 | lv | 0.0 | 0.0 | 2.52 | 363.8 | 8.3 | 2.41 | 1.12 | -93.6/-93.6 | Me! Estonia, get off my tree! |
| D_design_cbx | t01 | ee | 0.077 | 0.077 | 2.64 | 160.2 | 9.3 | 3.59 | 0.98 | -90.6/-93.3 | Your tree?  Talam claims 1441.  You're 69 years late. |
| D_design_cbx | t02 | lv | 0.0 | 0.0 | 2.45 | 297.2 | 8.8 | 1.86 | 1.11 | -90.3/-93.4 | Riga claims 15-10, and we have a plaque! |
| D_design_cbx | t03 | ee | 0.0 | 0.0 | 2.34 | 182.9 | 9.4 | 3.65 | 1.58 | -92.0/-97.1 | Cute the story says you set it on fire |
| D_design_cbx | t04 | lv | 0.0 | 0.0 | 2.91 | 314.9 | 10.0 | 2.08 | 1.32 | -91.1/-79.0 | It was a festive fire, bro! |
| D_design_cbx | t05 | de | 0.0 | 0.0 | 2.35 | 163.9 | 9.9 | 1.72 | 1.2 | -101.8/-93.4 | Latvia, even your historian says neither of you |
| D_design_cbx | t06 | ee | 0.0 | 0.5 | 3.01 | 208.9 | 10.0 | 3.15 | 1.06 | -90.6/-79.1 | Then who? |
| D_design_cbx | t07 | de | 0.0 | 0.0 | 2.16 | 156.5 | 10.0 | 1.78 | 1.17 | -90.3/-76.2 | Probably Germany, so this tree belongs to |
