# Hasil Run 21 — Milestone M07C-R: Deterministic Equivalent Pooling Recovery & Bounded HY03 Scientific Continuation

- **Run ID Pemulihan:** `M07CR_20261201_161551_DESKTOP-CQB09OU`
- **Parent Run (Dipertahankan Utuh):** `M07C_20261201_154448_DESKTOP-CQB09OU` (`BLOCKED_DETERMINISM`, `M07C_review_package.zip` SHA-256 `85FC0DB18ECDF298C34548362E6BA3EB9E53677FCD3A89B5412E4473698A8B27`)
- **Status Fase Aktual:** **`COMPLETE`**
- **Tata Kelola Disetujui (`docs/DECISIONS.md`):** `D-009A–J` s.d. `D-019A–L` (`EXP-018` pada `docs/EXPERIMENT_LOG.md`)
- **Eksekusi Ilmiah Aktual:** `18 / 18` prosedur fitting diterima oleh gerbang 16-poin (`100` epoch, `192,000` optimizer updates total), `306 / 306` evaluasi kondisi, `1,246,032` baris prediksi OOF baru, `18 / 18` artefak `.pt` tersimpan & terverifikasi reload (`<= 1e-5 µm`), total waktu komputasi **`4,525.37 s`** dari plafon `32,400.0 s` (`13.97%`).

---

## 1. Pemulihan Pooling Ekuivalen Deterministik (`HY03_v1.1_DeterministicEquivalentPooling`)
- **Implementasi (`src/models/hy03_multiscale_cnn_v1_1.py`):** Mengganti `nn.AdaptiveAvgPool1d(8)` pada panjang `250` dengan `FixedLengthAdaptiveAvgPool1d(250, 8)` berbasis matriks tetap non-trainable `[250, 8]` (`torch.matmul`, `256` elemen nonzero bernilai `1/32`, `8,000` byte FP32 per cabang, jendela adaptif persis: `[0:32], [31:63], [62:94], [93:125], [125:157], [156:188], [187:219], [218:250]`).
- **Gerbang Ekuivalensi (`M07CR_POOLING_EQUIVALENCE_GATE.json` = `PASS`):**
  - CPU float64 (`rtol=1e-10, atol=1e-12`): `max_fwd_diff = 2.842e-14`, `max_grad_diff = 0.0` (`0` pelanggaran).
  - CUDA FP32 (`rtol=1e-5, atol=1e-6`, `torch.use_deterministic_algorithms(True, warn_only=False)`): `max_fwd_diff = 3.052e-05`, `max_grad_diff = 1.490e-08` (`0` pelanggaran).
- **Parameter & Inisialisasi (`M07CR_INITIALIZATION_PROVENANCE_AND_PARITY.csv`):** Parameter trainable tetap `61,056` (per cabang), `63,169` (`V01–V03`), `126,273` (`V04–V05`), `132,481` (`V06`); paritas inisialisasi parameter trainable terhadap Run 20 (`HY03-V01`..`V06`) `100%` cocok.

## 2. Kesiapan Sintetis & Profiling Representatif (`.venv-deep`, `cuda:0`)
- **Kesiapan Sintetis (`M07CR_SYNTHETIC_READINESS_MATRIX.csv`):** `6 / 6` varian **`SYNTHETIC_READY`** (determinisme CUDA ketat berulang `init` & `final` SHA-256 identik; paritas reload sintetis `<= 1e-5 µm`).
- **Profiling Representatif (`M07CR_SYNTHETIC_RESOURCE_PROFILING.csv`):** DataLoader-backed `batch_size=128` (`5` warmup + `30` measured updates). Proyeksi total 18 fold dengan headroom 25% = `6,634.93 s` (`<= 32,400.0 s`); aktual terukur = `4,525.37 s`.

## 3. Hasil Ilmiah Utama (`n = 12,216` OOF Inner CV per Kondisi; `3,167` zero-width / `9,049` positive-width)
| Variant | Arsitektur & Policy | Clean MAE (µm) | Mean Corrupted MAE (µm) | Worst-Condition MAE (µm) | Worst Condition |
|---|---|---:|---:|---:|---|
| `HY03-V05` | Dual Concat + `AU04` | `23.2967` | `26.4306` | `32.8748` | `P08_bright_m40` |
| `HY03-V02` | Single Raw + `AU04` | `22.0692` | `26.7493` | `34.2710` | `P08_bright_m40` |
| `HY03-V06` | Dual Gated + `AU04` | `21.2789` | `26.7580` | `35.5077` | `P10_contrast_06` |
| `HY03-V03` | Single SNV + `AU04` | `27.4834` | `29.3602` | `36.9812` | `P14_impulse_002` |
| `HY03-V01` | Single Raw + `AU00` | `17.0088` | `41.1822` | `137.7592` | `P10_contrast_06` |
| `HY03-V04` | Dual Concat + `AU00` | `17.1536` | `41.2779` | `125.8581` | `P10_contrast_06` |

- **Perbandingan Terkontrol Internal (`M07CR_CONTROLLED_VARIANT_COMPARISONS.csv`):**
  - `AU04` secara substansial menurunkan Mean Corrupted MAE (`V02 vs V01`: `-14.4328 µm`; `V05 vs V04`: `-14.8473 µm`) dengan trade-off Clean MAE (`+5.0604 µm` dan `+6.1430 µm`).
  - `HY03-V06` (Dual Gated) menurunkan Clean MAE terhadap `HY03-V05` (`-2.0178 µm`: `21.2789 vs 23.2967 µm`) pada Mean Corrupted MAE yang hampir setara (`+0.3274 µm`: `26.7580 vs 26.4306 µm`).
- **Temuan Pareto Global (`Frontier B` & `Frontier C`):** **Nol varian `HY03` masuk ke Pareto frontier global** — baseline konvensional M07B (`ML05__RP05__AU04` `20.9586 / 24.1771 µm`, `ML01__RP05__AU04` `20.9307 / 24.2740 µm`, `ML01__RP05__AU02` `19.7732 / 24.5190 µm`, `ML01__RP05__AU01` `18.1797 / 26.4322 µm`, `DL03__RP05__AU03` `16.2804 / 37.9605 µm`, `ML01__RP00__AU00` `14.6841 / 38.9663 µm`) mendominasi seluruh `6` varian `HY03` dalam akurasi, ketahanan, dan efisiensi komputasi.

## 4. Verifikasi Kualitas, Notebook & Integritas
- **Rekomputasi Independen NumPy (`M07CR_INDEPENDENT_METRIC_RECOMPUTATION.json`):** `PASS` (`1,246,032` baris, `max_mae_diff_um = 1.421e-14`, `max_rmse_diff_um = 1.421e-14`).
- **Unit Tests (`M07CR_UNIT_TEST_RESULTS.txt`):** `Ran 3 tests in 0.038s` — `OK` (`.venv-deep`).
- **Integritas Before/After:** `9 / 9` `.venv*` dan `28 / 28` berkas terlindungi `all_unchanged: true`.
- **Notebook & HTML:** `notebooks/08_M07CR_HY03_custom_architecture_analysis.ipynb` dieksekusi (`exit=0`) dan diekspor ke `notebooks/08_M07CR_HY03_custom_architecture_analysis.html` (`exit=0`), beserta `7` figur (`PNG` + `SVG`).
- **Arsip Review & Bukti Prediksi:**
  - `for_review/M07CR_review_package.zip`: `2,783,313` bytes, `223` entri (`222` di `SHA256SUMS.txt`), `22` sumber tercakup, SHA-256: `965E4CD9956419F513268D66979CF73F152F5E9507D0A254917AE24ED6811784` (`byte_verified: true`).
  - `for_review/M07CR_prediction_evidence.zip`: `21,016,262` bytes, `6` entri (`5` di `SHA256SUMS.txt`), `1,246,032` baris prediksi, SHA-256: `98D8C4C713ADCE3253E7E9804D6AF30964F98D314D9B35B102DB3C089EF4DA79` (`byte_verified: true`).

---

## TINDAKAN MANUAL PENELITI
- **Matematika pooling ekuivalen, uji CPU f64, & CUDA fp32 deterministik ketat:** Ya, seluruhnya `PASS` (`0` pelanggaran).
- **Kesiapan sintetis 6 varian, persistensi, reload (`<= 1e-5 µm`), & profiling representatif:** Ya, `6 / 6` `SYNTHETIC_READY` dan `PROFILE_COMPLETE` (plafon `1,800 s` kredibel).
- **Eksekusi ilmiah penuh (`18 / 18` fit, `100` epoch, `18` `.pt` lokal, `306` evaluasi, `1,246,032` prediksi):** Ya, `18 / 18` diterima oleh gerbang 16-poin; seluruh `18` artefak `.pt` tersimpan lokal; `27,874.63 s` sisa anggaran tidak terpakai.
- **Lingkungan & instalasi:** `0` instalasi paket, `9 / 9` `.venv*` tidak berubah; pengaturan daya komputer dapat dikembalikan ke normal.
- **Eksekusi manual notebook:** Tidak diperlukan — notebook sudah dieksekusi dan diekspor ke HTML:
  - `notebooks/08_M07CR_HY03_custom_architecture_analysis.ipynb`
  - `notebooks/08_M07CR_HY03_custom_architecture_analysis.html`
- **Keputusan peneliti berikutnya:** Diperlukan sebelum ablasi M07D (`Controls A–G`), seleksi kandidat final (mengingat baseline konvensional `ML05__RP05__AU04` dan `ML01__RP05__AU04` mengungguli `HY03`), atau evaluasi Protocol B/C.
- **Berkas untuk diunggah ke ChatGPT:**
  1. `for_review/result_run_21_M07CR.md`
  2. `for_review/M07CR_review_package.zip` (`2,783,313` bytes, `223` entri, SHA-256 `965E4CD9956419F513268D66979CF73F152F5E9507D0A254917AE24ED6811784`)
  3. `for_review/M07CR_prediction_evidence.zip` (`21,016,262` bytes, `6` entri, `1,246,032` baris, SHA-256 `98D8C4C713ADCE3253E7E9804D6AF30964F98D314D9B35B102DB3C089EF4DA79`)
  4. `notebooks/08_M07CR_HY03_custom_architecture_analysis.ipynb`
  5. `notebooks/08_M07CR_HY03_custom_architecture_analysis.html`

## Mandatory Final Stop Gate (Section 94)
- `D-019A`–`D-019L` tercatat di `docs/DECISIONS.md`; seluruh keputusan & artefak historis terjaga (`EXP-017` tidak ditulis ulang); `9` `.venv*` & manuskrip tidak diubah; `0` `git commit`/`git push` otomatis; `0` ablasi M07D, `0` `HY01/02/04/05`, `0` HPO, `0` Protocol B/C atau Reference Track. Berhenti setelah Run 21 (`M07C-R`) dan menunggu tinjauan peneliti.
