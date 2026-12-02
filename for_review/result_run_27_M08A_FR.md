# Laporan Hasil Run 27 (`M08A-FR`) — Pemulihan Terbatas Foundation & Signal, Penutupan Penerimaan Eksekutabel, dan Evaluasi Terintegrasi Protocol B

- **Run ID:** `M08AFR_20261202_150110_DESKTOP-CQB09OU`
- **Status Akhir:** `COMPLETE_FULL_APPROVED_PROTOCOL_B_CLOSURE`
- **Keputusan Tata Kelola:** `D-025A`–`D-025L` (`docs/DECISIONS.md`), `EXP-024` (`docs/EXPERIMENT_LOG.md`)
- **Run Induk:** `M08A_20261201_232116_DESKTOP-CQB09OU`, `M08AR_20261202_105208_DESKTOP-CQB09OU`, `M08AC_20261202_114234_DESKTOP-CQB09OU`, `M08AF_20261202_141256_DESKTOP-CQB09OU`

---

## 1. Penerimaan Run 26 & Erratum Interpretasi Numerik (`D-025A`)

- Run 26 (`M08A-F`) diterima secara resmi dengan status `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`11/12` job sintetis `COMPLETED`, `1/12` `FM-D06` `FAILED` karena `use_amp=False` yang tidak diizinkan, total `796.88 s`, `4` arsip ZIP terverifikasi SHA-256).
- **Erratum Interpretasi Numerik:** Perbedaan probe historis `SG06` fold `0` sebesar `3.0517578125e-05 µm` pada magnitudo `~72.88937 µm` setara dengan **4 local Float32 ULPs** (`1` ULP lokal = `7.62939453125e-6 µm`), mengonfirmasi pengulangan model Float32 yang konsisten di bawah toleransi prospektif `<= 1e-4 µm`.

## 2. Infrastruktur Pengendali Korektif & Start Gate (`D-025E`)

- Diimplementasikan siklus hidup 11-state (`REGISTERED` → `FINALIZATION_VERIFIED`) pada `src/evaluation/m08afr_ledger.py` dengan batas ketat (`4` slot, `0` refit `SG06`, maks `6` konstruksi konteks `FM03`, `1` replay historis `SG06`, `68` evaluasi kondisi, `430,848` prediksi baru, batas kumulatif `23,400 s`, `0` retry otomatis), deadline monotonik, artefak gerbang imutabel (`gate_precommit.json`, `acceptance_transaction_record.json`, `gate_postcommit_verification.json`, `publication_verification.json`), dan publikasi idempoten.
- Pengujian integrasi berbasis fixture (`tests/test_m08afr_controller_integration.py`) lulus **`5/5` grup uji** (`Ran 5 tests in 1.076s — OK`) dan menghasilkan `M08AFR_CORRECTIVE_START_GATE.json` sebelum eksekusi ilmiah dimulai.

## 3. Hasil Pemulihan Ilmiah Terbatas (`4/4` Slot `FINALIZATION_VERIFIED`)

| Slot ID | Pipeline & Fold | Mode Pemulihan | G08 Probe Max Diff (µm) | Toleransi (µm) | Durasi (s) | Prediksi Baru | Status |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `SG06-F0-SA` | `SG06__RP00__AU00` f0 | `ARTIFACT_RELOAD` (`0` refit, `1` replay) | Sintetis `0.000000` / Replay `3.0518e-05` | `1e-4` | `540.02` | `106,182` | `FINALIZATION_VERIFIED` |
| `FM03-F0-FB` | `FM03__RP00__AU00` f0 | `OPTION_FB` (`2` ctx, `Context B` live) | `0.000000` | `0.10` | `1,625.83` | `106,182` | `FINALIZATION_VERIFIED` |
| `FM03-F1-FB` | `FM03__RP00__AU00` f1 | `OPTION_FB` (`2` ctx, `Context B` live) | `0.008667` | `0.10` | `1,604.69` | `109,548` | `FINALIZATION_VERIFIED` |
| `FM03-F2-FB` | `FM03__RP00__AU00` f2 | `OPTION_FB` (`2` ctx, `Context B` live) | `0.009163` | `0.10` | `1,606.70` | `108,936` | `FINALIZATION_VERIFIED` |

- **Total Eksekusi:** `4/4` slot diterima (`430,848` baris prediksi baru, total waktu `5,377.24 s` dari batas `23,400 s`).
- **Kepatuhan Lingkungan & Larangan:** `env_unchanged = True` (`9/9` virtual environment tidak berubah) dan `prohibited_operations_count = 0`.

## 4. Penutupan Terintegrasi Protocol B (`22/22` Pipeline Lengkap)

- **Cakupan Terintegrasi:** `22/22` pipeline unik yang disetujui lengkap (`13/13` Track I, `11/11` Track II, total **`7,142,652` baris prediksi**).
- **Metrik Pipeline Pulih (RAW & Nonnegative, `19,098` observasi × `17` kondisi):**
  - `FM03__RP00__AU00` (`B09`, Track I): `RAW CLEAN MAE = 14.9588 µm` (`CCC = 0.9728`, `RMSE = 32.6860 µm`), `RAW Mean Corrupted MAE = 41.6852 µm`, `Worst = 127.9792 µm` (`P10_contrast_06`); `NONNEG CLEAN MAE = 14.9538 µm`.
  - `SG06__RP00__AU00` (`B11`, Track I): `RAW CLEAN MAE = 23.8174 µm` (`CCC = 0.9673`, `RMSE = 35.9127 µm`), `RAW Mean Corrupted MAE = 50.5938 µm`, `Worst = 105.1170 µm` (`P06_gnoise_10`); `NONNEG CLEAN MAE = 21.9588 µm`.
- **Pareto Frontier C (`RAW` Primary, tidak berubah dari `6` pemenang):**
  1. `ML01__RP00__AU00` (`14.7992 µm` CLEAN, `39.0463 µm` Mean Corrupted)
  2. `ML02__RP00__AU00` (`14.9483 µm`, `38.8854 µm`)
  3. `ML01__RP05__AU03` (`15.1808 µm`, `37.6387 µm`)
  4. `ML01__RP05__AU01` (`18.1481 µm`, `26.7822 µm`)
  5. `HY03_SINGLE_RAW__RP00__AU04_UM01` (`18.9406 µm`, `24.4514 µm`)
  6. `ML01__RP05__AU02` (`19.3038 µm`, `24.0839 µm`)

## 5. Artefak, Visualisasi, Notebook, Rencana Lanjutan & Arsip ZIP Terverifikasi

- **Figur & Notebook:** 4 figur publikasi (`PNG` + `SVG`) serta `notebooks/14_M08AFR_protocol_b_recovery_and_integrated_closure.ipynb` dan ekspor `.html` (`286,716` B) telah dibuat dan dieksekusi.
- **Rencana Lanjutan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`):** Verifikasi manifes `protocol_b_series_image_5fold.csv` & `protocol_c_leave_one_series_out.csv` serta dokumen rencana `M08B1`, `M08B2`, `Reference Track`, dan `M08C` disiapkan tanpa eksekusi (`D-025J`, `D-025L`).
- **Arsip ZIP Terverifikasi (`for_review/`):**
  - `M08AFR_review_package.zip` (`961,546` B, `52` entri, SHA-256 `5ae6f0fe61840b6fa894783039b35c799957d307556e1f7f71097cc44510c574`)
  - `M08AFR_execution_evidence.zip` (`35,953` B, `62` entri, SHA-256 `c6b29ff5a0f88d1d93827ea13e1ae9568542187eaf0e59842f86d59cdb9fe9cf`)
  - `M08AFR_prediction_evidence_SG06.zip` (`1,783,995` B, `2` entri, SHA-256 `3bc6e543395130259c2122e0d91b8f6edee3ac9715493d6cb2bff2b718b488e6`)
  - `M08AFR_prediction_evidence_FM03.zip` (`5,489,570` B, `4` entri, SHA-256 `3daeb05282ce686e604e81897316e3efdf5fe2c719d3dc2a6df8d5da829ac48a`)
  - `M08AFR_numerical_probe_evidence.zip` (`10,545` B, `14` entri, SHA-256 `843d4ae43e9a26806a9cfba0dda8f3c3cb5d3193a561cf3a70549c70e9233931`)
  - Daftar checksum lengkap tercatat di `for_review/M08AFR_SHA256SUMS.txt`.

## 6. Gerbang Henti Wajib (`D-025L`)

Run 27 (`M08A-FR`) berhenti bersih sesuai `D-025L`. Tidak ada eksekusi `M08B1`, `M08B2`, `Reference Track`, `M08C`, refit, HPO, atau adaptasi domain yang dilakukan. Menunggu otorisasi peneliti sebelum tahap berikutnya.
