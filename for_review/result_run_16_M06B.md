# Laporan Hasil Run 16 — M06B: Pemulihan Artifak Terkendali, Paritas Foundation & Penutupan Robustness Komparatif

- **Run ID:** `M06B_20261130_205136_DESKTOP-CQB09OU` (Lanjutan terikat dari `M06_20261130_182450_DESKTOP-CQB09OU`)
- **Status Fase:** **PARTIAL (`13 / 15` model full-sweep warisan M06 = `221` pasangan / `676.260` prediksi terverifikasi utuh; `DL02` & `RF05` berhasil mempersistensikan `.pt` namun `RECOVERED_PARITY_FAIL` terhadap prediksi M05C; `FM04` TabDPT tetap `BLOCKED_CLEAN_PARITY`; `0` kondisi korup tambahan dijalankan)**
- **Keputusan Disetujui:** `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I`, `D-014A–H` (`docs/DECISIONS.md`).

---

## 1. Verifikasi Bukti Warisan M06 & Audit Korektif (`D-014A`, `D-014G`)

1. **Bukti Warisan M06 (`M06B_INHERITED_EVIDENCE_VERIFICATION.json`):** Seluruh `13` model lengkap (`221` pasangan unik × `3.060` baris = **`676.260` baris**) terverifikasi utuh tanpa pengulangan inferensi dan tanpa paparan data test (`3.822` baris tetap terkunci).
2. **Koreksi Dokumentasi Zero-Width (`M06B_ZERO_WIDTH_DOCUMENTATION_CORRECTION.md`):** Diverifikasi langsung dari `M06_VALIDATION_MANIFEST.csv` dan `M06_CONSOLIDATED_ROBUSTNESS_PREDICTIONS.csv.gz` bahwa validasi Protocol A (`n=3.060`) terdiri atas **`796` observasi zero-width** (`MANwidth == 0`) dan **`2.264` observasi positive-width** (`MANwidth > 0`). Angka `770 / 2.290` pada narasi handoff Run 15 adalah kesalahan dokumentasi saja; seluruh tabel metrik M06 (`M06_ZERO_WIDTH_ROBUSTNESS.csv`) sudah memakai `796`.
3. **Rekonsiliasi Keanggotaan `DL04` TabR (`M06B_TABR_TRAINING_MEMBERSHIP_AUDIT.json`):** Diverifikasi identik di `m04a_data.py`, `M04A_DL04_scientific_v1_s42/worker_result.json`, dan `m06_train_context_only.npz` bahwa keanggotaan inner-training & retrieval database `DL04` adalah **`9.774` baris** (`2.442` baris early-stopping, `0` tumpang tindih dengan validasi maupun test).
4. **Provenance Sumber & Sumber Daya Historis:** Seluruh `60` file Python (`src/`, `scripts/`, `tests/`, serta snapshot skrip M06B) dikumpulkan ke `source_snapshots/`. Rekonsiliasi `M06_RESOURCE_USAGE.csv` (`M06B_HISTORICAL_RESOURCE_RECONCILIATION.csv`) memisahkan metrik terukur di `worker_result.json` dari kolom outer yang `NOT_RECORDED` tanpa fabrikasi.

---

## 2. Pemulihan Artifak Neural (`DL02`, `RF05`) & Investigasi Paritas `FM04`

1. **Perbaikan Persistensi & Gerbang Sintetis (`M06B_SYNTHETIC_PERSISTENCE_TEST_RESULTS.json`):**
   - `src/evaluation/m06b_neural_recovery.py` menyimpan `state_dict` PyTorch lengkap beserta `x_mean`, `x_std`, `y_mean`, `y_std`, `best_epoch`, dan `config` secara atomik.
   - Uji round-trip sintetis **PASS** untuk `DL02` (`684.029 B`, `53` tensor, `max_pred_diff=0,0`, `max_tensor_diff=0,0`) dan `RF05` (`290.413 B`, `23` tensor, `max_pred_diff=0,0`, `max_tensor_diff=0,0`).
2. **Hasil Refit Pemulihan `DL02` (`D-014B`, `1` percobaan, `.venv-deep`):**
   - Tersimpan: `DL02_M06B_recovered_attempt_001.pt` (`reload_probe_max_diff=0,0`), `best_epoch=20` (vs `17` di M05C).
   - Paritas bersih vs M05C (kontrak beku `0,05 µm`): `recovered_mae=16,9424 µm` vs `hist_mae=18,3181 µm`, `max_abs_diff=75,7179 µm`, `mean_abs_diff=8,6680 µm`, `3.023 / 3.060` di luar toleransi -> **`RECOVERED_PARITY_FAIL`**.
3. **Hasil Refit Pemulihan `RF05` (`D-014C`, `1` percobaan, `.venv-deep`):**
   - Tersimpan: `RF05_M06B_recovered_attempt_001.pt` (seluruh loss & gradien finite, `reload_probe_max_diff=0,0`), `best_epoch=20` (vs `2` di M05C).
   - Paritas bersih vs M05C (kontrak beku `0,05 µm`): `recovered_mae=46,9649 µm` vs `hist_mae=23,8665 µm`, `max_abs_diff=194,1591 µm`, `mean_abs_diff=44,5344 µm`, `3.058 / 3.060` di luar toleransi -> **`RECOVERED_PARITY_FAIL`**.
4. **Audit & Retry Terkontrol `FM04` TabDPT (`D-014E`, `1` percobaan, `.venv-foundation`):**
   - **Akar Masalah Terbukti:** `TabDPTRegressor.fit()` memanggil `torch.pca_lowrank(train_x, q=128)` menggunakan global PyTorch RNG yang tidak di-seed oleh `predict(..., seed=42)`. Pada uji sintetis, seeding sebelum `fit()` membuat pengulangan identik (`0,0`), namun proyeksi PCA acak tak-terseed milik M04B tidak pernah disimpan.
   - **Hasil Retry Terkontrol (`seed=42` sebelum `fit()`):** `retry_mae=24,0424 µm` vs `hist_mae=23,9026 µm`, `max_abs_diff=52,6437 µm`, `mean_abs_diff=4,8306 µm`, `3.049 / 3.060` di luar toleransi `0,01 µm` -> **`BLOCKED_CLEAN_PARITY`**.
5. **Konsekuensi Tata Kelola (`D-014D`, `D-014E`, `D-014F`):** Tidak ada kondisi korup tambahan yang dijalankan; seluruh `9.180` prediksi diagnostik disimpan terpisah pada `M06B_DIAGNOSTIC_PARITY_PREDICTIONS.csv.gz` dan tidak masuk ke peringkat diterima.

---

## 3. Ringkasan Konsolidasi, Verifikasi Independen & Paket Review

- **Peringkat Robustness Diterima (`13` Model Lengkap × `16` Perturbasi = `221` Pasangan / `676.260` Baris):** Tetap identik dengan M06 — #1 `DL04` TabR (`36,92 µm` mean corrupted MAE, `+54,16%`), #2 `ML05` LightGBM (`39,46 µm`), #3 `ML02` Random Forest (`39,52 µm`), #4 `ML04` XGBoost (`39,74 µm`), #5 `ML01` Extra Trees (`39,75 µm`), #8 `FM03` TabICLv2 (`41,80 µm`).
- **Rekomputasi NumPy Independen (`M06B_METRIC_RECOMPUTATION.json`):** **PASS** (`221` pasangan / `676.260` baris; `max_mae_diff = 2,84e-14`, `max_rmse_diff = 2,84e-14`, `max_clipped_mae_diff = 2,84e-14`; `796` zero-width / `2.264` positive-width).
- **Unit Tests (`M06B_UNIT_TEST_RESULTS.txt`):** **`56 / 56` PASS** (`OK` dalam `6,118 dtk`).
- **Integritas Before/After (`M06B_BEFORE_AFTER_INTEGRITY.json`):** `all_environments_unchanged = true` (`9` `.venv*`), `all_protected_files_unchanged = true` (`20` berkas).
- **Notebook & HTML:** `05_M06B_robustness_closure_analysis.ipynb` dieksekusi (`exit 0`) dan diekspor ke HTML.

---

### TINDAKAN MANUAL PENELITI

1. **Instalasi Software Tambahan:** Tidak diperlukan (semua 9 `.venv*` tetap utuh).
2. **Pencarian Artifak Hilang:** Tidak diperlukan — seluruh bobot `DL02_M06B_recovered_attempt_001.pt` dan `RF05_M06B_recovered_attempt_001.pt` sudah tersimpan aman secara lokal di workstation (`recovery/DL02/` dan `recovery/RF05/`).
3. **Status Pemulihan & Paritas:**
   - Pemulihan persistensi `DL02` & `RF05`: **Berhasil disimpan & di-reload (`0,0` diff)**, namun **keduanya gagal gerbang paritas historis `0,05 µm`** (`RECOVERED_PARITY_FAIL`) akibat non-determinisme kernel backward CUDA tanpa `deterministic_algorithms`.
   - Retry terkontrol `FM04` TabDPT: **Gagal gerbang paritas `0,01 µm`** (`BLOCKED_CLEAN_PARITY`) karena proyeksi `torch.pca_lowrank` M04B tidak di-seed dan tidak disimpan.
   - Kondisi hilang tetap **terblokir** (`0` kondisi korup baru dijalankan); pemulihan/evaluasi lanjutan memerlukan persetujuan baru peneliti (lihat `M07_RESEARCHER_APPROVAL_REQUIRED.md`).
4. **Eksekusi Notebook Manual:** Opsional — `05_M06B_robustness_closure_analysis.ipynb` sudah dieksekusi otomatis (`exit 0`, kernel `krkcmd-research-newpc`).
   - Notebook sumber: `c:\PROJECT\krkCMd_research_starter_v1\notebooks\05_M06B_robustness_closure_analysis.ipynb`
   - Notebook tereksekusi: `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M06B_20261130_205136_DESKTOP-CQB09OU\notebook\05_M06B_robustness_closure_analysis.executed.ipynb`
   - Ekspor HTML: `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M06B_20261130_205136_DESKTOP-CQB09OU\notebook\05_M06B_robustness_closure_analysis.html`
5. **Pengaturan Power, Lisensi & Git:** Tidak ada perubahan power Windows; `FM01`/`FM02` tetap `BLOCKED_LICENSE`; tidak ada `git commit`/`git push` otomatis (`git status` bersih dari data mentah/bobot `.pt`).
6. **File untuk Diunggah ke ChatGPT** *(arsip M06 terdahulu tidak perlu diunggah ulang)*:
   1. `c:\PROJECT\krkCMd_research_starter_v1\for_review\result_run_16_M06B.md`
   2. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M06B_20261130_205136_DESKTOP-CQB09OU\M06B_review_package.zip` — `2,700 MB` (`2.830.708` byte), `163` entri (`60` file `.py`), SHA-256: `9a360e668f4725aee7ded92ace2e78bc876b249472cf70fd325722d32980d6a2`
   3. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M06B_20261130_205136_DESKTOP-CQB09OU\M06B_prediction_evidence.zip` — `0,540 MB` (`566.347` byte), `7` entri, SHA-256: `f3341befdc87130544e3bf1c3637dc69e75680dcdceb1ed15666cf7fba824c75`
   4. `c:\PROJECT\krkCMd_research_starter_v1\notebooks\05_M06B_robustness_closure_analysis.ipynb`
   5. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M06B_20261130_205136_DESKTOP-CQB09OU\notebook\05_M06B_robustness_closure_analysis.html`
