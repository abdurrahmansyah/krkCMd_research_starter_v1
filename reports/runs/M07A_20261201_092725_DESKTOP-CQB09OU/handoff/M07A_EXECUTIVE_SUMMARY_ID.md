# Ringkasan Eksekutif M07A — Benchmark Preprocessing Terkontrol (M07A_20261201_092725_DESKTOP-CQB09OU)

- **Kelengkapan:** `24 / 24` varian (`72 / 72` prosedur fold; `1.224` evaluasi kondisi; `4.984.128` baris OOF) **COMPLETE** (`0` gagal; `0` paparan validasi/test).
- **Temuan Utama:** Standard Normal Variate (`RP02`) menurunkan Mean Corrupted MAE sebesar **`29,16%–36,67%`** dan Worst MAE sebesar `~100 µm` di seluruh 4 model (terbaik: `DL03__RP02` `25,95 µm`, `ML01__RP02` `26,01 µm`), namun disertai trade-off akurasi bersih `+7,30` hingga `+11,86 µm` (`IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF`).
- **`RP04` pada `DL03`:** Turunan ternormalisasi Gaussian (`DL03__RP04`) menjaga Clean MAE `18,81 µm` sekaligus menurunkan Mean Corrupted MAE (`40,99 -> 36,73 µm`, `-10,40%`), masuk ke Global Pareto Frontier.
- **`RP05` (Raw+SNV, 1.002 fitur):** Menjaga Clean MAE (`15,27–16,45 µm`), tetapi tanpa augmentasi training model tetap bergantung pada blok raw sehingga perbaikan korupsinya kecil (`-4,51%` pada `DL03`).
