# Hasil Run 18 — Milestone M07B: Controlled Training-Only Augmentation & Robust Representation Learning

- **Run ID:** `M07B_20261201_113741_DESKTOP-CQB09OU`
- **Status:** `COMPLETE` (`17 / 17` varian teraugmentasi baru + `8` baseline warisan M07A `AU00` = `25` varian desain seimbang; `51 / 51` prosedur fitting inner-fold terkelompok selesai; `867 / 867` evaluasi kondisi-fold = `3,530,424` baris prediksi OOF baru; `0` kegagalan; `0` paparan partisi validasi/uji).
- **Tata Kelola Disetujui:** `D-016A` s.d. `D-016J` pada `docs/DECISIONS.md` dan `EXP-015` pada `docs/EXPERIMENT_LOG.md`.

## 1. Penutupan Korektif M07A (`D-016A`)
- `M07B_M07A_DOCUMENTATION_ERRATUM.md` memverifikasi bahwa kondisi terburuk `DL03__RP04` pada M07A adalah `P06_gnoise_10` (`104.22 µm`).
- `M07B_M07A_SOURCE_PROVENANCE.csv` dan `M07B_M07A_EXECUTION_SOURCE_COVERAGE.csv` melengkapi rantai sumber eksekusi M07A.

## 2. Ringkasan Hasil Ilmiah M07B (`n = 12,216` OOF Inner CV; `3,167` zero-width / `9,049` positive-width)
1. **Sinergi `RP05` (Raw+SNV) + `AU04` (Mixed Augmentation) Unggul Secara Simultan:**
   - **`ML05__RP05__AU04`**: Clean MAE **`20.9586 µm`**, Mean Corrupted MAE **`24.1771 µm`**, Worst-Condition MAE **`31.2303 µm`**.
   - **`ML01__RP05__AU04`**: Clean MAE **`20.9307 µm`**, Mean Corrupted MAE **`24.2740 µm`**, Worst-Condition MAE **`31.3248 µm`**.
   - Keduanya mengalahkan varian terbaik M07A (`DL03__RP02`: `23.7357 µm` clean / `25.9545 µm` corrupted) pada **kedua** metrik (clean MAE dan mean corrupted MAE) secara bersamaan.
2. **Pareto Frontier B (Desain Seimbang, `n = 25`, 7 varian non-dominated):**
   - `ML05__RP05__AU04` (`20.9586 / 24.1771`, worst `31.2303`)
   - `ML01__RP05__AU04` (`20.9307 / 24.2740`, worst `31.3248`)
   - `ML01__RP05__AU02` (`19.7732 / 24.5190`, worst `35.2987`)
   - `ML01__RP05__AU01` (`18.1797 / 26.4322`, worst `91.1074`)
   - `ML01__RP05__AU03` (`15.2459 / 37.2545`, worst `129.7107`)
   - `ML05__RP00__AU00` (`14.8746 / 38.8506`, worst `136.3972`)
   - `ML01__RP00__AU00` (`14.6841 / 38.9663`, worst `132.3368`)
3. **Top-8 Balanced Design (berdasarkan Mean Corrupted MAE):**
   - `ML05__RP05__AU04` (`24.1771`), `ML01__RP05__AU04` (`24.2740`), `ML01__RP05__AU02` (`24.5190`), `DL03__RP05__AU01` (`24.6029`), `DL03__RP00__AU04` (`24.7413`), `ML01__RP00__AU04` (`24.8603`), `ML05__RP05__AU02` (`24.9504`), `ML05__RP00__AU04` (`25.0051`).

## 3. Verifikasi & Integritas
- **Rekomputasi Independen NumPy:** `PASS` (`3,530,424` baris baru diverifikasi; `max_mae_diff = 1.421e-14`, `max_rmse_diff = 1.421e-14`).
- **Unit Tests:** `Ran 63 tests in 6.263s` — `OK` (`verification/M07B_UNIT_TEST_RESULTS.txt`).
- **Integritas Lingkungan & Berkas Terlindungi:** `9` `.venv*` dan `16` berkas terlindungi (`all_unchanged: true`, `mismatches: []` pada `verification/M07B_BEFORE_AFTER_INTEGRITY.json`).
- **Notebook & Figur:** `notebooks/07_M07B_training_augmentation_analysis.ipynb` dieksekusi bersih; `7` figur publikasi (`PNG` + `SVG`) dihasilkan di `reports/runs/M07B_20261201_113741_DESKTOP-CQB09OU/figures/`.
- **Cakupan Sumber Eksekusi Arsip:** `12 / 12` sumber wajib tercakup (`status: PASS`, `M07B_ARCHIVE_SOURCE_COVERAGE_VERIFICATION.json`).

## 4. Artefak Review & Checksum SHA-256
- `for_review/M07B_review_package.zip` (`2,136,373` bytes, `76` entri, SHA-256: `66df4046c41ea0a8f9d5a5d7e7a21bc0808a3f0bc84529eb1dd92dc7fcbb94c1`)
- `for_review/M07B_prediction_evidence_ML01.zip` (`18,947,138` bytes, SHA-256: `fe1cb25685d9412a996f67f638a4327aaa9c5acafe4dd58f876ec9e8067d082a`)
- `for_review/M07B_prediction_evidence_ML05.zip` (`17,099,778` bytes, SHA-256: `9ab335c687b21e3eb906a3704bd2ab5e3f38da35cf687c209f82e0a1cc078b33`)
- `for_review/M07B_prediction_evidence_DL03.zip` (`17,036,207` bytes, SHA-256: `e51a1f7e63b62b8aa52dc236c4f36476f2152ab820fe0dd4206dc7fe743b9fbe`)

## 5. Stop-Gate Checklist & TINDAKAN MANUAL PENELITI
- **Stop-Gate Run 18 Terpenuhi:** Tidak ada pengulangan M07A/M06/M06B, tidak ada HPO, tidak ada pengembangan hybrid/custom (`M07C`), tidak ada evaluasi Protocol A val/test atau Protocol B/C, tidak ada Reference Track, tidak ada perubahan `.venv*`, dan tidak ada `git commit`/`git push`.
- **TINDAKAN MANUAL PENELITI:**
  1. Tinjau `for_review/result_run_18_M07B.md`, `M07B_review_package.zip`, dan `handoff/M07C_HYBRID_DEVELOPMENT_PLAN.md` serta `handoff/M07D_ABLATION_AND_FREEZE_PLAN.md`.
  2. Jika hasil M07B disetujui, berikan otorisasi eksplisit untuk **M07C** (pengembangan arsitektur hybrid/custom terkontrol di inner CV menggunakan anchor `ML05__RP05__AU04`, `ML01__RP05__AU04`, `ML01__RP05__AU02`, dan `ML01__RP00__AU00`).
  3. Lakukan `git commit` / `git push` secara manual apabila perubahan telah selesai ditinjau.
