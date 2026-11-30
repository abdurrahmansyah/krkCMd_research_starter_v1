# Ringkasan Eksekutif M06 — Benchmark Robustness Komparatif (M06_20261130_182450_DESKTOP-CQB09OU)

- **Cakupan:** Evaluasi inferensi beku pada validasi Protocol A (`n=3.060`, data test `3.822` baris tetap terkunci).
- **Kelengkapan:** `13` model full-sweep lulus readiness & clean-parity dan menyelesaikan `16` perturbasi sintetis (`221` pasangan = `676.260` prediksi, `0` gagal). `DL02` dan `RF05` diblokir (`BLOCKED_ARTIFACT_MISSING`); `FM04` TabDPT diblokir (`BLOCKED_CLEAN_PARITY`, drift bersih `51,74 µm`).
- **Temuan Utama:** Model dengan akurasi bersih terbaik (`FM03` `14,37 µm`, `ML01` `14,41 µm`) mengalami degradasi relatif besar (`+190,87%` dan `+175,79%`) terutama pada `P10_contrast_06` (`130,97` & `136,16 µm`). **`DL04` TabR** mencatat rata-rata MAE terkorupsi terendah (**`36,92 µm`**, degradasi `+54,16%`), diikuti `ML05` (`39,46 µm`), `ML02` (`39,52 µm`), `ML04` (`39,74 µm`), dan `ML01` (`39,75 µm`).
