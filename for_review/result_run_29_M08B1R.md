# Laporan Hasil Run 29 (`M08B1-R`) — Pemulihan Terbatas Artefak Eksisting HY03, Penutupan Korektif Eksekutabel, dan Analisis Sensitivitas Lima-Lipat Terintegrasi

- **Run ID:** `M08B1R_20261204_012925_DESKTOP-CQB09OU`
- **Run Induk:** `M08B1_20261203_163201_DESKTOP-CQB09OU` (`PARTIAL_SCIENTIFIC_COVERAGE`)
- **Klasifikasi Status Akhir (Bagian 126):**
  - **Infrastruktur Korektif:** `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`
  - **Eligibilitas Artefak (Pre-Load):** `ALL_FIVE_ELIGIBLE`
  - **Cakupan Pemulihan HY03:** `FAILED` (`0/5` fold diterima, `0` prediksi baru)
  - **Cakupan Lima-Lipat Terintegrasi:** `ORIGINAL_RUN28_COVERAGE_PRESERVED` (`10/12` pipeline lengkap `3,246,660` baris + `4/5` `FM03` `259,488` baris = `3,506,148` baris diterima)
  - **Status Keseluruhan Run 29:** `FAILED`
- **Tata Kelola:** `D-027A`–`D-027L` verbatim (`docs/DECISIONS.md`), `EXP-026` (`docs/EXPERIMENT_LOG.md`)

---

## A. Ringkasan Eksekutif

- **Artefak Eligibel / Dicoba / Diterima:** `5/5` artefak `.pt` `HY03_SINGLE_RAW__RP00__AU04_UM01` dari Run 28 memenuhi syarat *pre-load* (`ALL_FIVE_ELIGIBLE`). Seluruh `5` slot pemulihan (`E06-F0..F4`) dicoba, **`0/5` diterima** (`BLOCKED_FITTED_STATE`), `10/10` operasi load native dimulai (`loads_started = 2`/slot, `loads_completed = 0`), **`0` scientific fit**, **`0` prediksi ilmiah baru**, dan total waktu gagal terukur **`17.595 s`** (`<= 3,000.0 s` batas kumulatif).
- **Akar Penyebab Kegagalan:** Pada `scripts/m08b1r_hy03_worker.py` baris 64 (`_verify_loaded_state`), pengecekan `TargetStandardizer.to_dict()` mengakses kunci `"mean"`, padahal implementasi historis `TargetStandardizer` (`src/features/m07c_hy03_inputs.py`) menggunakan `"mu_train"` dan `"sd_train"`. Selain itu, `systemic_halt` pada pengendali hanya memicu penghentian berantai untuk `TypeError`/`load_hy03_v11_artifact`, bukan `KeyError`. Sesuai `D-027J`, `D-027L`, dan Bagian 37/38/45/127, **tidak ada perbaikan paksa atau retry otomatis** selama siklus Run 29.

## B. Penerimaan Historis Run 28

- **Bukti Numerik Diterima (`D-027A`, `D-027B`):** `3,506,148` prediksi terverifikasi independen (`54/60` slot, `918/1,020` evaluasi kondisi), terdiri atas `10/12` pipeline lengkap (`3,246,660` baris) dan `4/5` fold `FM03` (`259,488` baris). Status Run 28 dipertahankan sebagai `PARTIAL_SCIENTIFIC_COVERAGE` dengan infrastruktur korektif `PARTIAL_WITH_DOCUMENTED_LIMITATIONS` (`M08B1R_RUN28_RESEARCHER_ACCEPTANCE_ADDENDUM.md`).
- **Verifikasi Arsip Induk:** Seluruh `10` arsip ZIP Run 28 (`1,501` entri ZIP, `1,491` entri checksum internal) terverifikasi cocok byte-per-byte (`M08B1R_PARENT_ARCHIVE_VERIFICATION.json`).

## C. Rekonsiliasi Anggaran & Fitting Historis Run 28

- **Audit SQLite Read-Only (`M08B1R_RUN28_SQLITE_AUDIT.json`):** `60` attempt terdaftar, `54` `FINALIZATION_VERIFIED` (`20,053.23 s`), `5` `FAILED_FITTING_OR_CONTEXT` (`HY03` F0–F4), `1` `FAILED_G08` (`FM03` F0).
- **Rekonsiliasi Waktu Gagal (`M08B1R_RUN28_FAILED_ATTEMPT_TIME_RECONCILIATION.csv`):** Waktu slot gagal direkonstruksi secara read-only dari stempel waktu `lifecycle_events` (`DERIVED_FROM_RECORDED_TIMESTAMPS`) tanpa mengubah `complete_elapsed_sec = 0.0` pada database historis.
- **Audit Penyelesaian Fitting HY03 (`M08B1R_RUN28_HY03_FITTING_COMPLETION_AUDIT.csv`):** Kelima fold Run 28 diklasifikasikan sebagai `FITTED_ARTIFACT_PERSISTED_RELOAD_INVOCATION_FAILED` (`probe_orig.csv` tidak tersedia: `ORIGINAL_FITTED_OBJECT_PROBE_NOT_AVAILABLE`).

## D. Provenance Artefak Asli HY03

- Kelima file `.pt` Run 28 (`HY03_SINGLE_RAW__RP00__AU04_UM01__F0..F4.pt`) terverifikasi keberadaan, ukuran, SHA-256 biner, `worker_spec.json`, `variant_id = HY03-V01`, matriks `AU04` (`namespace=80028`, SHA-256 `X_tr_full` dan `y_tr_full` cocok `5/5`), serta statistik ekspektasi `TargetStandardizer` (`float64`, `ddof=0`, `floor=1e-8`) di `artifact_inventory/`.

## E. Infrastruktur Pengendali Korektif

- **Perbaikan yang Diterapkan (`D-027E`):** `src/evaluation/m08b1r_ledger.py` (15-state `m08b1r_recovery_budget.sqlite`, pencatatan waktu gagal non-nol berbasis `finally`, transaksi & disposisi imutabel), `src/evaluation/m08b1r_gates.py` (`G01–G16` berbasis bukti tanpa flag `True` hard-coded, tautan `G16` pasca-commit), `scripts/m08b1r_hy03_worker.py` (tanpa jalur training/optimizer), dan `scripts/run_m08b1r_controller.py` dengan pemanggilan `load_hy03_v11_artifact(art_path, variant_id=variant_id, device=device)`.
- **Uji Integrasi Fixture:** `tests/test_m08b1r_controller_integration.py` lulus **`5/5`** (`Ran 5 tests in 2.843s — OK`) sebelum eksekusi (`M08B1R_CORRECTIVE_RECOVERY_START_GATE.json`).

## F. Verifikasi Numerik (`G08`)

- Karena `_verify_loaded_state` gagal pada `KeyError: 'mean'` sebelum menghasilkan `probe_A.csv` / `probe_B.csv`, tidak ada klaim paritas numerik `Load A` vs `Load B` yang dibuat (`G08` dan inferensi ilmiah tidak pernah dijalankan).
- Keterbatasan historis `ORIGINAL_FITTED_OBJECT_PROBE_NOT_AVAILABLE` tetap dipertahankan.

## G. Pemulihan Ilmiah

- **`0/5` slot diterima**, `0` prediksi baru (`M08B1R_ZERO_PREDICTION_MANIFEST.json`). Waktu gagal terukur pada `m08b1r_recovery_budget.sqlite` tercatat non-nol untuk kelima slot (`3.641s`, `3.610s`, `3.516s`, `3.422s`, `3.406s`; total **`17.595 s`**).
- `85` matriks evaluasi kanonik Run 28 terverifikasi tetap utuh tanpa regenerasi korupsinya.

## H. Analisis Sensitivitas Terintegrasi (Cakupan Run 28 Dipertahankan)

- Cakupan tetap `ORIGINAL_RUN28_COVERAGE_PRESERVED`: `10/12` pipeline lengkap (`3,246,660` baris) + `4/5` `FM03` (`259,488` baris) = `3,506,148` baris.
- Seluruh metrik lengkap `10/12` pipeline, perbandingan 3-lipat vs 5-lipat, zero/positive-width, toleransi analitik, subgrup, dan **Pareto Frontier C5 (`E01/B01`, `B02`, `E03`, `E04`, `E05`)** dipertahankan persis tanpa perubahan (`scientific_analysis/` dan `sensitivity_analysis/`).

## I. Pelestarian Penolakan FM03

- Penolakan `FM03` fold 0 (`FAILED_G08`, max diff `0.124099731 µm > 0.10 µm`) dan `4/5` fold diterima (`F1–F4`, `259,488` baris) dipertahankan sepenuhnya dengan `0` operasi `FM03` pada Run 29 (`M08B1R_FM03_REJECTION_PRESERVATION.md`).

## J. Keterbatasan Ilmiah & Reproduksibilitas

- Pemulihan `HY03` Run 29 gagal pada `_verify_loaded_state` (`KeyError: 'mean'` vs `mu_train`/`sd_train`); `HY03` dan `FM03` tetap tidak lengkap di evaluasi 5-lipat; evaluasi tetap bersifat sensitivitas internal berkelompok (bukan validasi eksternal).

## K. Rencana Berikutnya (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)

- Seluruh artefak perencanaan `M08B2` (LOSO), `Reference Track`, dan `M08C` (statistik *cluster-aware*) disimpan di `future_planning/` dengan status `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.
- **Otorisasi Peneliti Diperlukan:** Diperlukan keputusan peneliti untuk (a) mengotorisasi siklus perbaikan terarah `HY03` (`mu_train`/`sd_train` pada `_verify_loaded_state` + `systemic_halt` untuk seluruh exception berulang), atau (b) melanjutkan ke `M08B2` (LOSO) sesuai roster yang disetujui.

---

## TINDAKAN MANUAL PENELITI

- `D-027A–L` dicatat verbatim di `docs/DECISIONS.md`: **YA**.
- Laporan asli Run 28 & `m08b1_scientific_budget.sqlite` tidak diubah: **YA** (`all_protected_unchanged = True`).
- Waktu gagal Run 28 direkonsiliasi & penyelesaian fitting HY03 diaudit read-only: **YA**.
- Jumlah artefak asli HY03 ditemukan & eligibel pre-load: **`5/5`** (`0` diblokir pre-load; **`5/5` gagal load-time `BLOCKED_FITTED_STATE`**).
- Tanda tangan loader `load_hy03_v11_artifact(artifact_path, variant_id, device)` & koreksi diverifikasi: **YA**.
- Uji integrasi fixture lulus sebelum eksekusi (`tests/test_m08b1r_controller_integration.py`, `5/5` OK): **YA**.
- Jumlah load model native dimulai / selesai: **`10` dimulai / `0` selesai**; panggilan probe: **`10` dimulai / `0` selesai**.
- Hasil diskrepansi `Load A` vs `Load B`: **TIDAK DIEKSEKUSI** (gagal di `_verify_loaded_state` sebelum `probe_A.csv`); `G08` tidak diloloskan dan **inferensi ilmiah `0` baris**.
- Waktu gagal aktual tercatat non-nol (`17.595 s <= 3,000.0 s`): **YA**.
- `0` scientific fit, `0` operasi `FM03`, `0` regenerasi augmentasi/korupsi, `0` retry otomatis: **YA**.
- `9/9` virtual environment tetap tidak berubah (`env_unchanged = True`): **YA**.
- Eksekusi substantif `notebooks/16_M08B1R_hy03_artifact_recovery_and_integrated_sensitivity.ipynb` (`krkcmd-research-newpc` + `.html`) & `6` arsip ZIP (`for_review/M08B1R_SHA256SUMS.txt`, termasuk `M08B1R_rejected_evidence.zip` & `.py` aktual): **LULUS**.
