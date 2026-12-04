# Hasil Run 31 — M08R-A: Audit Provenans Referensi Asli, Analisis Deskriptif Referensi Tersimpan, dan Kesiapan Reproduksi Terbatas

**Run ID:** `M08RA_20261204_081555_DESKTOP-CQB09OU`  
**Tanggal:** 2026-12-04  
**Peneliti:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)  
**Parent Run:** `M08B2_20261204_020217_DESKTOP-CQB09OU` (Run 30)  
**Status Akhir (Section 100):**
- **Historical Closure:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
- **Stored Reference Analysis:** `COMPLETE`
- **RF03 Technical Readiness:** `READY_AS_QUALIFIED_PORT_CANDIDATE` (`SOURCE_CONFORMANT_PORT_CANDIDATE`)
- **RF04 Technical Readiness:** `BLOCKED` (`BLOCKED_MATLAB_RUNTIME`)
- **RF05 Technical Readiness:** `SYNTHETIC_READY` / `PROCEDURE_REQUIRES_RESEARCHER_DECISION`
- **Overall Run 31:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`

---

## TINDAKAN MANUAL PENELITI
- **D-029A–D-029L Verbatim:** Tercatat di `docs/DECISIONS.md` dan `governance/M08RA_RESEARCHER_AUTHORIZATION.md`.
- **Penutupan Formal Benchmark AI:** Seluruh `M00–M08B2` ditutup (`13.246.128` baris prediksi AI diterima; `32` ID model permanen dipertahankan).
- **Bukti & DB Historis Run 30:** Tidak diubah (`m08b2_scientific_budget.sqlite` & `10` ZIP Run 30 terverifikasi + sidecar `M08RA_HISTORICAL_ARCHIVE_MEMBER_HASH_REGISTER.csv`).
- **Ketersediaan & Hash Sumber Asli:** `CrackWidthAED_VBA.txt` (`11.414 B`), `CrackWidthDLM_Matlab.m` (`956 B`), `Crack_Multi_Intersection_ROI_ImagJ.txt` (`3.665 B`), `krknet.mat` (`267.805 B`), `krkCMd_scripts.zip`, `krkCMd_table.csv` (`ccca7965b225f77d35567573bb557a6e0476122c381e14ab1bda898df9f9b909`) terverifikasi.
- **Identitas Dataset & Referensi Tersimpan:** `19.098` observasi (`36` `Series+Image`, `3.183` `Gridline`, `6` stage/Gridline, `4.900` zero-width, `14.198` positive-width), alignment `MANwidth` 100% eksak, unit semua dalam `µm` (`25,4 / 6400 * 1000 = 3,96875 µm/px`).
- **Cakupan Perbandingan CLEAN:** Protocol B 3-fold (`23` entri AI + `2` ref), 5-fold (`11` AI + `2` ref), LOSO (`8` AI + `2` ref).
- **Verifikasi Metrik Independen:** `0,0 µm` diskrepansi maksimum antara perhitungan utama dan independen.
- **Interpretasi Algoritma AED & Runtime:** `k=6` adalah jumlah stage temporal per Gridline (`Stage 1..5` bergantung pada `j_upper/j_lower` `Stage 0`); runtime Excel VBA tidak tersedia (`cscript` hanya WSH VBScript).
- **Struktur `krknet.mat`, MATLAB & DLT:** `krknet.mat` terinspeksi read-only sebagai MATLAB 5.0 MCOS `SeriesNetwork` (15 layer terverifikasi: `imageinput` + 3x `conv/bn/relu` + 2x `maxpool` + `dropout` + `fc` + `regressionoutput`, dibuat `27 Des 2024`); `matlab` & `Deep Learning Toolbox` tidak terinstal (`BLOCKED_MATLAB_RUNTIME`).
- **Provenans Training DLM Asli:** `TRAINING_OVERLAP_DOCUMENTED` (Jakubowski & Tomczak 2024 melatih/menguji DLM pada dataset `19.098` observasi yang sama).
- **Arsitektur & Kontrak RF05:** `RF05_DLM_RETRAIN_ADAPTER_V1` (15-layer 1D-CNN, `70.113` parameter, SGDM `lr=1e-3`, zero-center training-only, target `y/3,96875`); kebijakan epoch (`50` fixed vs monitor) memerlukan keputusan peneliti.
- **Job Kesiapan Sintetis:** `5/5` job terdaftar (`RR01–RR05`), `2 FINALIZED` (`RR01`, `RR05`), `3 BLOCKED` (`RR02`, `RR03`, `RR04`), `0 FAILED`, total `4,171 s <= 1.800,0 s` cap, `0` actual-data fit/inference, `0` retry, `0` inferential analysis.
- **Notebook 18, Sumber, Arsip & Lingkungan:** `18_M08RA_original_reference_provenance_and_readiness.ipynb` (+ `.html`) dieksekusi bersih pada `krkcmd-research-newpc`; `9/9` venv identik; `13/13` berkas terlindungi yang ada cocok; `5/5` ZIP terverifikasi dengan `INTERNAL_SHA256_MANIFEST.csv` & `M08RA_SHA256SUMS.txt`.
- **Otorisasi Berikutnya:** Menunggu keputusan peneliti untuk `M08R-B` (`RF03`/`RF05`) dan `M08C` (`C1–C6`).

---

## A. Ringkasan Eksekutif
Run 31 (`M08R-A`) menyelesaikan audit provenans referensi asli (`RF03` AED, `RF04` DLM pretrained, `RF05` DLM retrained), analisis deskriptif lengkap `AEDwidth` dan `DLMwidth` tersimpan pada `19.098` observasi asli, perbandingan clean terpadu dengan benchmark AI (`Protocol B`, `5-fold`, `LOSO`), penyiapan adapter berversi, serta uji kesiapan sintetis terbatas tanpa menyentuh inferensi/training data aktual.

## B. Penutupan Formal Historis (`D-029A`–`D-029F`)
Run 30 (`M08B2`) diterima sebagai `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`2.597.328` prediksi, `32/32` slot, `15.168,004 s`), errata kesiapan sintetis (`1.504,890 s`, `SR01/04/05/07/08`) & keterbatasan eksekusi (termasuk `44.850` expected optimizer steps `HY03` & sidecar hash member `M08RA_HISTORICAL_ARCHIVE_MEMBER_HASH_REGISTER.csv`) dicatat read-only. Seluruh siklus benchmark AI `M00–M08B2` (`13.246.128` baris prediksi) ditutup formal.

## C. Provenans Referensi Asli (`D-029G`)
- **`RF03` (`CrackWidthAED_VBA.txt`):** Makro Excel VBA (`CC BY 4.0`). `k=6` adalah ukuran stack temporal `Stage 0..5`; konversi `3,96875 µm/px`.
- **`RF04` (`CrackWidthDLM_Matlab.m` + `krknet.mat`):** `SeriesNetwork` MATLAB 15-layer (`501x1x1xN` raw `0–255`, `pi2mi = 3,96875`, clip `>= 0`, `single`). `TRAINING_OVERLAP_DOCUMENTED` pada `19.098` observasi.
- **`RF05`:** Aproksimasi PyTorch 15-layer 1D-CNN (`RF05_DLM_RETRAIN_ADAPTER_V1`, `70.113` parameter), berbeda secara arsitektural & runtime dari `krknet.mat` MATLAB.

## D. Hasil Deskriptif Referensi Tersimpan (`19.098` Observasi, `D-029H`)
| Metode | Pooled MAE (µm) | Pooled RMSE (µm) | CCC | Mean Bias (µm) | Tol ±10 µm | Zero-Width MAE (4.900) | Pos-Width MAE (14.198) | SB MAE (µm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `RF03_STORED_AEDWIDTH` | `34,0538` | `55,9866` | `0,9136` | `-23,2443` | `15,39%` | `18,8945` | `39,2855` | `38,5616` |
| `RF04_STORED_DLMWIDTH` | `13,8554` | `27,1277` | `0,9811` | `-1,1581` | `63,59%` | `10,7550` | `14,9254` | `16,6838` |

- `MANwidth` dan `AEDwidth` `100%` berada pada grid kelipatan `3,96875 µm/px`; `DLMwidth` kontinu (`7,14%` tepat nol).
- Seluruh `CORRUPTED_REFERENCE_EVIDENCE_NOT_AVAILABLE` (tidak ada data korup `P01–P16` untuk referensi tersimpan).

## E. Perbandingan Clean Terpadu dengan Benchmark AI
- Pada **Protocol B 3-Fold (`N=19.098`)**: `RF04_STORED_DLMWIDTH` (`13,8554 µm`, overlap terklasifikasi) vs AI leakage-free terbaik `ML01__RP00__AU00` (`14,7992 µm`, `OBSERVED_DESCRIPTIVE_DIFFERENCE` `+0,9438 µm` vs DLM, `-19,2545 µm` vs AED), `ML02__RP00__AU00` (`14,9483 µm`), `FM03__RP00__AU00` (`14,9588 µm`).
- Perbandingan 5-fold (`M08B1`) dan LOSO (`M08B2`) tersimpan lengkap di `M08RA_MATCHED_FIVE_FOLD_CLEAN_COMPARISON.csv` dan `M08RA_MATCHED_LOSO_CLEAN_COMPARISON.csv`.

## F–H. Temuan Teknis AED, DLM, dan RF05
- **AED (`RF03`):** Port Python `src/reference/aed_original_port_v1.py` siap (`SOURCE_CONFORMANT_PORT_CANDIDATE`), namun perbandingan native VBA terblokir (`BLOCKED_ORIGINAL_RUNTIME`).
- **DLM (`RF04`):** MATLAB & Deep Learning Toolbox tidak tersedia (`BLOCKED_MATLAB_RUNTIME`), `krknet.mat` hanya diinspeksi metadata MCOS.
- **RF05:** `RF05_DLM_RETRAIN_ADAPTER_V1` lolos uji sintetis PyTorch/CUDA (`70.113` param, `max_reload_diff_um = 0,000e+00`, `CUDA allocated = 16,80 MB`, `peak = 31,32 MB`).

## I. Eksekusi Kesiapan Sintetis & Verifikasi Batas (`D-029I`, Section 98)
- `14/14` tes integrasi/kontrak (`tests/test_m08ra_reference_readiness.py`) PASS.
- `5/5` job sintetis (`RR01–RR05`) tercatat di `m08ra_synthetic_budget.sqlite`, total waktu `4,171 s <= 1.800,0 s` cap, per-job `<= 600,0 s`, `actual_data_scientific_fits = 0`, `actual_data_scientific_inference = 0`, `automatic_retries = 0`, `environment_modifications = 0`, `new_inferential_analyses = 0`.

## J–L. Rencana M08R-B, M08C & Keputusan Peneliti (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)
- **M08R-B (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`):** Reproduksi `RF03` (`19.098 x 17 = 324.666`), kontingensi `RF04` (tetap stored-only jika MATLAB tidak tersedia), dan `RF05` 3-fold Protocol B (`3` fits, `51` evals, `324.666` preds — menunggu keputusan epoch `50` fixed vs monitor).
- **M08C (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`):** `6` kontras primer (`C1–C6`) dengan `Series+Image` cluster bootstrap (`36` klaster, `4` Series) dan koreksi Holm-Bonferroni.
- **Berhenti bersih (`D-029L`)** menunggu otorisasi peneliti.
