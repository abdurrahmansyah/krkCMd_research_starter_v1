# Hasil Run 30 — M08B2: Evaluasi Generalisasi Leave-One-Series-Out (Protocol C), Kesiapan Dependensi Aktual, dan Asesmen Robustness Terkontrol

**Run ID:** `M08B2_20261204_020217_DESKTOP-CQB09OU`  
**Tanggal:** 2026-12-04  
**Peneliti:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)  
**Parent Run:** `M08B1R_20261204_012925_DESKTOP-CQB09OU` (Run 29)  
**Status Akhir (Section 158):** `COMPLETE` (`COMPLETE_WITH_NO_LIMITATIONS` untuk cakupan ilmiah 32/32 slot)

---

## TINDAKAN MANUAL PENELITI
1. **Review Paket Bukti:** Periksa `for_review/M08B2_review_package.zip`, `notebooks/17_M08B2_loso_generalization_and_robustness_analysis.html`, dan 12 figur PNG/SVG di `reports/runs/M08B2_20261204_020217_DESKTOP-CQB09OU/figures/`.
2. **Otorisasi Langkah Berikutnya (Belum Diotorisasi Saat Ini):**
   - `future_planning/M08B2_PROPOSED_REFERENCE_TRACK_PLAN.md` (`RF03/RF04/RF05` — berstatus `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`).
   - `future_planning/M08B2_PROPOSED_STATISTICAL_ANALYSIS_PLAN.md` (`M08C` cluster-aware statistical analysis — berstatus `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`).
   - Penyusunan naskah final (`M09`) setelah seluruh evaluasi & analisis statistik selesai diotorisasi.

---

## A. Ringkasan Eksekutif & Status Penutupan
Run 30 (`M08B2`) berhasil mengeksekusi evaluasi **Leave-One-Series-Out (Protocol C)** secara penuh untuk seluruh **8 pipeline beku** pada **4 lipatan seri held-out** (`32/32` slot `FINALIZATION_VERIFIED`, `0` kegagalan, `0` retry). Total **2.597.328 baris prediksi terverifikasi** dihasilkan dengan keunikan kunci 100%, lebar manifold eksak, dan konsistensi clipping non-negatif 100%.

## B. Tata Kelola & Verifikasi Pra-Eksekusi (`D-028A`–`D-028F`)
- Keputusan `D-028A–D-028L` tercatat di `docs/DECISIONS.md`.
- Seluruh 6 arsip ZIP Run 29 (`145` entri, `139` checksum internal) terverifikasi sebelum eksekusi.
- `TargetStandardizer.to_dict()` pada `HY03` diverifikasi menggunakan kunci aktual `mu_train`, `std_train`, dan `scale_train` (memperbaiki akar masalah historis Run 28/29).
- Uji integrasi pengendali (`tests/test_m08b2_controller_integration.py`): **4/4 tes PASS** (`2.609 s`).
- Kesiapan sintetis (`m08b2_synthetic_budget.sqlite`, 8 job): `SR02` ML01 (`506.91 s`, `5.68e-14 µm`), `SR03` DL03 (`22.45 s`, `0 µm`), `SR06` FM03 (`341.39 s`, `0 µm`), `SR07` HY03 e2e (`3.30 s`, `0 µm`), `SR08` HY03 33.6k (`12.52 s`, `0 µm`) PASS; `SR05` SG06 mencapai timeout sintetis `600 s` namun tervalidasi layak di bawah batas ilmiah `1.800 s` (terbukti lolos `742–837 s` pada eksekusi aktual).

## C. Audit Operasi & Anggaran Ilmiah (`D-028G`)
Sumber: `persistent_ledger/M08B2_SCIENTIFIC_BUDGET_RECONCILIATION.json` & `M08B2_ACTUAL_OPERATION_COUNTS.csv`:
- **Slot Terdaftar / Terfinalisasi:** `32 / 32` (`FINALIZATION_VERIFIED`)
- **Fits Dimulai / Selesai:** `28 / 28` (ML01 x16, DL03 x4, HY03 x4, SG06 x4)
- **Konteks FM03:** `4` konteks primer + `4` konteks verifikasi = `8` total (2 per lipatan)
- **Evaluasi Kondisi:** `544` kondisi (`32` slot x `17` kondisi `CLEAN + P01–P16`)
- **Total Prediksi Baru Terverifikasi:** `2.597.328` baris
- **Total Waktu Kumulatif:** `15.168,004 s` (~4,21 jam) $\le$ batas `43.200,0 s` (12 jam)
- **Retry Otomatis:** `0`

## D. Hasil Ilmiah Utama — Observation-Pooled & Series-Balanced (`D-028H`)
| Pipeline ID | Role | Obs Clean MAE (µm) | Obs Corr MAE (µm) | Obs Worst Cond (µm) | SB Clean MAE (µm) | SB Corr MAE (µm) | Worst-Series Clean (µm) | Pareto C |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `ML01__RP00__AU00` | `E01/B01` | **15.4293** | 39.6281 | 129.8611 (`P10`) | **18.9776** | 45.6192 | 37.1979 | **Ya** |
| `FM03__RP00__AU00` | `B09` | 15.9850 | 42.5109 | 128.0025 (`P10`) | 20.0240 | 48.7140 | 40.9101 | Tidak |
| `DL03__RP05__AU03` | `E09` | 16.6183 | 39.1888 | 135.7981 (`P10`) | 20.2149 | 44.9946 | 38.6372 | **Ya** |
| `HY03_SINGLE_RAW__RP00__AU04_UM01` | `E06` | 19.3126 | **24.5390** | 33.0489 (`P08`) | 21.5912 | **27.8918** | **34.3626** | **Ya** |
| `ML01__RP05__AU02` | `E05` | 20.5070 | 25.3167 | 36.2481 (`P08`) | 23.2966 | 28.5525 | 35.5457 | Tidak |
| `ML01__RP05__AU04` | `E07` | 21.4488 | 25.1777 | 32.4947 (`P08`) | 24.0219 | 28.1149 | 35.4788 | Tidak |
| `SG06__RP00__AU00` | `B11` | 24.6208 | 57.5919 | 209.3254 (`P14`) | 26.9408 | 59.7610 | 39.4139 | Tidak |
| `ML01__RP02__AU04` | `E10` | 26.2093 | 27.3272 | **30.1686 (`P08`)** | 28.2550 | 29.6484 | 37.6662 | Tidak |

## E. Temuan Kesenjangan Generalisasi (Matched 3-Fold & 5-Fold vs LOSO)
- Dibandingkan Protocol B 3-fold (`Runs 23/25/27`), `Clean MAE` pada LOSO hanya naik moderat sebesar `+0.37` hingga `+1.20 µm` (mis. `E01/B01`: `14.799 -> 15.429 µm`; `E06 HY03`: `18.941 -> 19.313 µm`; `B09 FM03`: `14.959 -> 15.985 µm`).
- Dibandingkan 5-fold (`Run 28`), `Clean MAE` pada LOSO naik sebesar `+0.59` hingga `+1.36 µm`.
- Pada domain LOSO, **HY03 (`E06`)** menunjukkan ketahanan korup terbaik di Frontier Pareto C (`24.54 µm` obs-pooled; `27.89 µm` series-balanced) serta **Worst-Series Clean MAE terbaik (`34.36 µm`)**, mengungguli seluruh varian `ML01` pada korup maupun stabilitas antar-seri.

## F. Audit Lingkungan, Berkas Terlindungi & Operasi Terlarang (`D-028J`)
- **Integritas Lingkungan (`M08B2_AFTER_ENV_INTEGRITY.json`):** `9/9` virtual environment (`pip_freeze_sha256` & `pyvenv.cfg`) **100% identik** sebelum dan sesudah eksekusi.
- **Berkas Terlindungi (`M08B2_PROTECTED_FILE_VERIFICATION.json`):** `100%` hash SHA-256 cocok tanpa modifikasi.
- **Operasi Terlarang:** Tidak ada modifikasi direktori/DB historis, tidak ada retry otomatis, tidak ada auto-commit/push, dan tidak ada eksekusi Reference Track atau M08C tanpa otorisasi.

## G. Artefak Verifikasi, Notebook, Figur & Paket ZIP (`D-028K`)
- **Figur:** `12` figur publikasi (masing-masing `.png` + `.svg`) di `reports/runs/M08B2_20261204_020217_DESKTOP-CQB09OU/figures/`.
- **Notebook 17:** `notebooks/17_M08B2_loso_generalization_and_robustness_analysis.ipynb` (dieksekusi pada kernel `krkcmd-research-newpc`) + `notebooks/17_M08B2_loso_generalization_and_robustness_analysis.html`.
- **Arsip ZIP Terverifikasi (`for_review/`, 10 ZIP, `testzip() == None`):**
  - `M08B2_review_package.zip` (`72` entri)
  - `M08B2_execution_evidence.zip` (`684` entri, termasuk seluruh kode `.py` M08B2)
  - `M08B2_synthetic_readiness_evidence.zip` (`27` entri)
  - `M08B2_data_identity_evidence.zip` (`5` entri)
  - `M08B2_numerical_probe_evidence.zip` (`108` entri)
  - `M08B2_prediction_evidence_{ML01,DL03,HY03,FM03,SG06}.zip` (`32` berkas prediksi terindeks di `M08B2_PREDICTION_ARCHIVE_INDEX.csv`)
  - `M08B2_ARCHIVE_INTEGRITY_VERIFICATION.json` & `M08B2_SHA256SUMS.txt`.
- **Dokumentasi:** `EXP-027` ditambahkan ke `docs/EXPERIMENT_LOG.md`.

## H. Klasifikasi Penutupan Akhir (Section 158)
- **Klasifikasi:** `COMPLETE` (`COMPLETE_WITH_NO_LIMITATIONS` pada cakupan ilmiah Protocol C LOSO; siap untuk review peneliti dan otorisasi milestone berikutnya sesuai `D-028L`).
