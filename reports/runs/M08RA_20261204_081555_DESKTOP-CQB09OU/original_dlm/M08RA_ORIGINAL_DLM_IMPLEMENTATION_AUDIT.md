# Original Pretrained DLM Implementation Audit (`CrackWidthDLM_Matlab.m` & `krknet.mat`)

- **Script:** `data/interim/krkCMd_scripts/CrackWidthDLM_Matlab.m` (`956` bytes, CC BY 4.0).
- **Input:** `Bet{:, 7:507}` reshaped as `reshape(XBet', 501, 1, 1, height(Bet))` (raw 0–255 brightness, 4D MATLAB tensor).
- **Model:** `krknet.mat` (`267,805` bytes, MATLAB 5.0 MAT-file, `SeriesNetwork` MCOS object created `Fri Dec 27 18:32:01 2024`).
- **Verified MCOS Layer Tokens:** `imageinput` (`ImageInputLayer` with `AverageImage`), `conv_1/2/3`, `batchnorm_1/2/3`, `relu_1/2/3`, `maxpool_1/2`, `dropout`, `fc`, `regressionoutput`.
- **Post-processing:** `pi2mi = 1000 * 25.4 / 6400` (`3.96875`), `DLMwidth = single(max(0, pi2mi * predict(krknet, XBet)))`.
