# Laporan Hasil Run 24 (M08A-R) — Rekonsiliasi Protokol, Koreksi Metrik & Penutupan Reproduksibilitas (Read-Only)

## 1. Identitas & Status Run Korektif
- **Run ID Korektif:** `M08AR_20261202_105208_DESKTOP-CQB09OU`
- **Status Milestone Korektif (`M08A-R`):** `COMPLETE` (Audit *read-only*, **0** fitting baru, **0** inferensi baru, **0** reload-probe baru, **0** generasi augmentasi baru).
- **Parent Run ID:** `M08A_20261201_232116_DESKTOP-CQB09OU` (Run 23).
- **Status Ilmiah Parent Milestone (`D-022B`):** `PARTIAL_WITH_PROTOCOL_DEVIATION` (dokumen asli `result_run_23_M08A.md` dan seluruh artefak Run 23 dipertahankan utuh tanpa modifikasi; addendum penerimaan peneliti dibuat terpisah di `governance/M08AR_RUN23_RESEARCHER_ACCEPTANCE_ADDENDUM.md`).
- **Otorisasi Peneliti (`D-022A–D-022L`):** Tercatat resmi di `docs/DECISIONS.md`.

## 2. Integritas Arsip & Bukti Numerik Run 23
- **5/5 Arsip Parent Run 23 Terverifikasi Utuh (`M08AR_PARENT_ARCHIVE_INTEGRITY.csv`):**
  - `M08A_review_package.zip`: `748,362` B, `44` entri, SHA-256 `098d9f6d1b18957124656c34103b75a9de51e2a046014cee6d483b5f09a33a76`.
  - `M08A_prediction_evidence_tree_boost.zip`: `46,728,171` B, `30` entri, SHA-256 `e4e1fdf9836402b21bd53604b1f00c7b0300473f1f6f2c9dbd99cef6f3f32bcd`.
  - `M08A_prediction_evidence_deep_tabular.zip`: `23,712,607` B, `15` entri, SHA-256 `ee64b464a90c1ed8281a954b3ede94d0502920b364b930aca2429287dc3178d7`.
  - `M08A_prediction_evidence_hy03.zip`: `21,625,278` B, `12` entri, SHA-256 `c7cfd8db4b70c6a2bd51005e725fc9f19e6d7859a4a71d4cd3ed382d514c709f`.
  - `M08A_prediction_evidence_signal_foundation.zip`: `7,922,743` B, `5` entri, SHA-256 `49998b17f8d46c585c9ea3875ebdd0dab33e475c7381a52ce606df53be637c63`.
- **Integritas Numerik (`D-022A`):** `6,711,804` baris prediksi tersimpan pada `62` file `.csv.gz` terverifikasi: `0` duplikat canonical key, `0` nilai NaN/non-finite, nilai `MANwidth` tepat, clipping `y_pred_nonneg = max(0, y_pred_raw)` tepat `100%`, dan urutan held-out `Protocol B` tepat.

## 3. Rekonsiliasi Roster Disetujui (`D-021E`/`D-021F`) vs Eksekusi Aktual
- **Roster Disetujui (`22` pipeline unik):** `13` baseline Track I (`B01–B13`) + `11` finalis Track II (`E01–E11`, dengan `E01=B01` dan `E02=B04`).
- **Hasil Rekonsiliasi (`M08AR_APPROVED_ACTUAL_ROSTER_RECONCILIATION.csv`):**
  - **16 definisi pipeline cocok** (termasuk `E07 ML01__RP05__AU04`, `E08 ML05__RP05__AU04`, `E06 HY03_SINGLE_RAW__RP00__AU04_UM01`, serta `B01–B13` di mana `SG06` parsial `2/3` fold dan `FM03` gagal `G08` pada `3/3` fold).
  - **1 identitas `E11` terselesaikan via audit `.pt`:** `HY03_DUAL_CONCAT__RP05__AU04` di Run 23 secara aktual memanggil `build_hy03_v11_model("HY03-V06")` (`variant_id='HY03-V06'`, `132,481` parameter terlatih + `4,000` buffer pooling = `136,481`, `has_gate_params=True`, `100` epoch). Label `HY03_DUAL_CONCAT` pada ID pipeline hanyalah kesalahan penamaan (*naming error only*); arsitektur dan prosedur aktual cocok dengan `E11` (`HY03_DUAL_GATED__AU04`).
  - **5 pipeline disetujui HILANG (belum dieksekusi):** `E03 ML01__RP05__AU03`, `E04 ML01__RP05__AU01`, `E05 ML01__RP05__AU02`, `E09 DL03__RP05__AU03`, `E10 ML01__RP02__AU04`.
  - **5 pipeline substitusi TIDAK DISETUJUI (`UNAUTHORIZED_EXECUTION_EVIDENCE`, dipisahkan dari ranking utama):** `ML01__RP02__AU00`, `DL03__RP05__AU00`, `DL03__RP05__AU04`, `HY03_SINGLE_RAW__RP00__AU04` (100 epoch), `HY03_DUAL_CONCAT__RP05__AU04_UM01` (50 epoch) = `15` slot (`1,623,330` baris).

## 4. Audit Provenance Prosedur, Data, Reload & Ledger (Read-Only)
- **HY03 Preprocessing & Target Transform:** `M08A_MODEL_PROCEDURE_CONTRACT_REGISTER.csv` salah melabeli `train_only_channel_zscore`, namun kode pekerja aktual (`train_hy03_v11_fixed_epochs -> prepare_hy03_inputs`) menggunakan kontrak historis `HY03 v1.1` (`X / 255.0` + `RP02`). Statistik `target_standardizer` (`mu_train`, `scale_train`, `ddof=0`, `epsilon=1e-08`, `float64`) cocok `12/12` artefak `.pt` dengan populasi fitting `AU04`.
- **TabR (`DL04`) & TabM (`DL05`):** Commit repositori `TabR` terverifikasi `17baa9082506f8e7a0f8d11bb1e08212926a1507`; `inner_train_mask` (split grup `image_group` 20% seed `42`) tersimpan pada `fold_{0,1,2}_train_clean.npz` dan digunakan hanya dari populasi fitting Protocol B.
- **Data & Matriks:** Dataset mentah (`CCCA7965B225F77D35567573BB557A6E0476122C381E14AB1BDA898DF9F9B909`, `19,098` baris: `4,900` zero-width / `14,198` positive-width), manifest Protocol B (`0` overlap `image_group`), `3` matriks `AU04` (`namespace=80023`), dan `51/51` matriks evaluasi kanonik terverifikasi. `AU01–AU03` belum pernah digenerasi (`9` matriks hilang).
- **Kegagalan `G08_RELOAD_PARITY` Dipertahankan (`M08AR_G08_FAILURE_REGISTER.csv`):**
  - `SG06__RP00__AU00` fold 0: `0.000030518 µm` (`> 1e-5 µm`; fold 1–2 diterima, cakupan parsial `12,852` observasi / `218,484` baris).
  - `FM03__RP00__AU00` fold 0–2: `0.000061035 µm`, `0.017395 µm`, `0.004593 µm` (`> 1e-5 µm` di bawah CUDA AMP).
- **Ledger SQLite (`m08a_budget.sqlite`, dibuka mode `ro`):** `integrity_check = ok`, `66` baris (`62 ACCEPTED`, `4 FAILED`), `18,400.47 s` dari batas `57,600.0 s`, `6,711,804` baris prediksi, `1,056` catatan evaluasi gate (`66 × 16`) diaudit.

## 5. Koreksi Metrik Utama (`RAW` vs `NONNEGATIVE`) & Pareto Eksak
- **Erratum Kebijakan Metrik (`D-022D`):** Laporan asli Run 23 secara keliru menggunakan `y_pred_nonneg` sebagai metrik utama. Setelah dikoreksi ke **RAW (`y_pred_raw`)** sebagai kebijakan utama (`M08AR_ORIGINAL_METRIC_DISCREPANCY_REGISTER.csv`):
  - **Track I Baseline Terbaik (RAW Clean MAE):** `B01 ML01__RP00__AU00` (`14.7992 µm` clean, `CCC = 0.9737`, `39.0463 µm` mean corrupted MAE), diikuti `B02 ML02__RP00__AU00` (`14.9483 / 38.8854 µm`).
  - **Robustness Terbaik Terobservasi (RAW Mean Corrupted MAE):** `ML01__RP05__AU04` (`24.1568 µm` mean corrupted MAE, `20.6025 µm` clean MAE) mengungguli `ML05__RP05__AU04` (`24.3160 µm` mean corrupted MAE, `20.8631 µm` clean MAE) dan `HY03_SINGLE_RAW__RP00__AU04_UM01` (`24.4514 µm` mean corrupted MAE, `18.9406 µm` clean MAE). Klaim awal bahwa `HY03` memiliki *raw mean corrupted MAE* terbaik dikoreksi.
  - **Toleransi Analitis & Terminologi Zero-Width:** Dipulihkan ke `±5/±10/±20/±50 µm` (tanpa `30 µm` di tabel utama); statistik zero-width dilabeli `zero_width_prediction_above_5um_rate` (bukan *false positive*).
- **Pareto Frontier Eksak (`M08AR_ACTUAL_OBSERVED_PARETO_FRONTIER.csv`, `RAW`):** `4` titik non-dominated pada `20` pipeline lengkap: `ML01__RP00__AU00` (`14.7992, 39.0463`), `ML02__RP00__AU00` (`14.9483, 38.8854`), `HY03_SINGLE_RAW__RP00__AU04_UM01` (`18.9406, 24.4514`), dan `ML01__RP05__AU04` (`20.6025, 24.1568`).

## 6. Rencana Kelengkapan Usulan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)
- **Usulan `M08A-C`:** `5` pipeline hilang (`E03`, `E04`, `E05`, `E09`, `E10`) × `3` fold = `15` fit, `255` evaluasi, `1,623,330` baris prediksi, dan `9` matriks augmentasi (`AU01–AU03` × `3` fold, `namespace=80023`), menggunakan ulang `51` matriks evaluasi kanonik yang ada (`~4,000 s` estimasi compute). Opsi pemulihan `SG06` fold 0 dan `FM03` fold 0–2 didokumentasikan terpisah tanpa eksekusi.

## 7. TINDAKAN MANUAL PENELITI
1. **Pelestarian Bukti Run 23:** Seluruh file, ledger, dan `5` arsip ZIP Run 23 terpelihara utuh (`all_protected_unchanged=True`, `env_unchanged=True`).
2. **Status Eksekusi Read-Only:** `0` fitting baru, `0` inferensi baru, `0` reload-probe baru, `0` augmentasi baru; tes analisis aman (`tests/test_m08ar_analysis_only.py`) lulus `2/2`.
3. **File Tersedia untuk Review/Upload (`for_review/`):**
   - `for_review/result_run_24_M08A_R.md`
   - `for_review/M08AR_review_package.zip` (`1,677,272` B, `115` entri termasuk `INTERNAL_SHA256_MANIFEST.csv`, SHA-256 `c3fda19740caf957e9dee0f94c858e2561447f44690f81e83565f513fe2ea432`)
   - `for_review/M08AR_historical_execution_evidence.zip` (`686,378` B, `559` entri termasuk `INTERNAL_SHA256_MANIFEST.csv`, SHA-256 `148ebdf4c6e4cf442bfd72c62767926a6ef5805c2b2d1619cc58c1778cc3257d`)
   - `for_review/M08AR_SHA256SUMS.txt`
   - `notebooks/11_M08AR_protocol_reconciliation_and_corrected_analysis.ipynb` & `.html`
4. **Keputusan Peneliti yang Diperlukan Sebelum Langkah Berikutnya:**
   - Menyetujui atau menunda otorisasi eksekusi **`M08A-C`** (`5` pipeline yang hilang: `E03, E04, E05, E09, E10`).
   - Memutuskan apakah pemulihan kondisional **`SG06` fold 0** dan/atau **`FM03` fold 0–2** akan diotorisasi secara terpisah (`M08AR_SG06_RECOVERY_OPTIONS.md`, `M08AR_FM03_RECOVERY_OPTIONS.md`).
   - Meninjau sebelum mengotorisasi `M08B` (5-fold / LOSO), `M08C` (inferensi statistik), atau `M09`.
