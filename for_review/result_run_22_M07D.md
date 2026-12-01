# Hasil Run 22 — Milestone M07D: Controlled Augmentation Attribution, Reproducibility Closure & Final Candidate Selection

- **Run ID:** `M07D_20261201_210337_DESKTOP-CQB09OU`
- **Parent Runs:** `M07A`, `M07B`, `M07B-R`, `M07C` (`BLOCKED`), `M07C-R` (`M07CR_20261201_161551_DESKTOP-CQB09OU`)
- **Status Fase Aktual:** **`COMPLETE` untuk Cakupan Memenuhi Syarat (`7 / 7` varian memenuhi syarat = `21 / 21` prosedur fitting diterima oleh gerbang 16-poin atomik, `357 / 357` evaluasi kondisi, `1,453,704` baris prediksi OOF baru, `3,724.84 s` dari plafon `21,600.0 s` / `17.24%`)**; **`DL03__RP05__AU04_UM01` (70 epoch) diblokir tepat waktu (`BLOCKED_UPDATE_COUNT_MISMATCH`)** oleh audit jadwal `pytabkit==1.8.0`.
- **Tata Kelola Disetujui (`docs/DECISIONS.md`):** `D-009A–J` s.d. `D-020A–L` (`EXP-019` pada `docs/EXPERIMENT_LOG.md`).

---

## 1. Penutupan Korektif Run 21 & Perbaikan Infrastruktur (`D-020C`, `D-020D`)
- **Verifikasi Arsip & Artefak Run 21:** `M07CR_review_package.zip` (`2,783,313` bytes, `223` entri, SHA-256 `965E4CD9...`) dan `M07CR_prediction_evidence.zip` (`21,016,262` bytes, `6` entri, SHA-256 `98D8C4C7...`) terverifikasi utuh; `18 / 18` artefak `.pt` lokal (`VERIFIED_EXISTING_ARTIFACT`), `18 / 18` target transform (`RECORDED_AND_VERIFIED`), `18 / 18` reload probes (`<= 1e-5 µm`), dan `10` baseline warisan (`AB01–AB05` x `AU00/AU04`) terverifikasi; `9` temuan tinjauan tercatat di `M07D_M07CR_REVIEW_FINDINGS_REGISTER.csv`.
- **Infrastruktur Eksekusi Baru:**
  - `src/evaluation/m07d_budget.py`: Ledger SQLite transaksional (`m07d_budget.sqlite`) dengan konstrain `UNIQUE(variant_id, fold_id)`, reservasi sebelum eksekusi, dan penegakan tanpa retry otomatis.
  - `src/evaluation/m07d_acceptance.py`: Gerbang penerimaan atomik **16 poin eksplisit** (`G01–G16`).
  - `src/evaluation/m07d_provenance.py`: Verifikasi `array_sha256` & urutan `source_row_id` pada batas worker training dan inferensi.
  - **Isolasi Worker:** `scripts/m07d_training_worker.py` (hanya menerima `inputs` training) dan `scripts/m07d_inference_worker.py` (hanya menerima artefak reload + matriks evaluasi, tanpa label `MANwidth`), digabungkan terpisah oleh `scripts/run_m07d_controller.py`.
  - **Negative Tests (`M07D_UNIT_TEST_RESULTS.txt`):** `Ran 4 tests in 0.038s` — `OK` (mencakup seluruh kasus penolakan 16-poin, simulasi crash/restart SQLite, dan penolakan mismatch hash/urutan).

## 2. Audit Jadwal Efektif RealMLP (`D-020G`) & Populasi `CD01` (`D-020F`)
- **`CD01` (`M07D_CD01_POPULATION_REGISTER.csv`):** `3` matriks kanonik (`16,320 / 16,284 / 16,260` baris), blok salinan bersih identik secara byte dengan blok asli (`orig_equals_copy_sha: True`), `0` kebocoran baris held-out.
- **Audit Jadwal RealMLP (`pytabkit==1.8.0`):** `RealMLP_TD_REG` menerapkan `drop_last=True` (`floor(8160/128) = 63` batch/epoch -> `140 * 63 = 8,820` updates vs `floor(16320/128) = 127` batch/epoch -> `70 * 127 = 8,890` updates, selisih `+70` update/fold) serta jadwal `lr_sched='coslog4'` dan `wd_sched='flat_cos'` yang dinormalisasi terhadap durasi training. Oleh karena itu **`DL03__RP05__AU04_UM01` diblokir (`BLOCKED_UPDATE_COUNT_MISMATCH`)** dan tidak dijalankan.

## 3. Hasil Ilmiah & Dekomposisi Atribusi (`n = 12,216` OOF per Kondisi; `3,167` zero-width / `9,049` positive-width)
| Variant | Clean MAE (µm) | Mean Corrupted MAE (µm) | Worst-Condition MAE (µm) | Zero-Width Corrupted MAE (µm) |
|---|---:|---:|---:|---:|
| `HY03_SINGLE_RAW__AU04_UM01` (50 ep, 6,400 upd) | `20.4120` | `24.3435` | `32.4598` | `23.0033` |
| `HY03_DUAL_CONCAT__AU04_UM01` (50 ep, 6,400 upd) | `23.7167` | `26.6568` | `32.5456` | `23.3452` |
| `DL03__RP05__CD01` (140 ep) | `16.3168` | `38.6602` | `132.3034` | `10.0118` |
| `ML01__RP05__CD01` | `15.2858` | `39.0539` | `130.2221` | `12.7846` |
| `ML05__RP05__CD01` | `15.2325` | `39.4220` | `134.8347` | `12.2795` |
| `HY03_DUAL_CONCAT__CD01` (100 ep) | `17.6705` | `41.2389` | `128.4648` | `14.8793` |
| `HY03_SINGLE_RAW__CD01` (100 ep) | `18.0876` | `43.2532` | `140.9316` | `16.3038` |

- **Kontras A — Duplikasi Bersih (`CD01 - AU00`):** Efek pada ketahanan sangat kecil atau negatif (`+0.0454` `ML01`, `-0.2721` `ML05`, `-0.4755` `DL03`, `+2.0710` `HY03_SINGLE`, `-0.0391 µm` `HY03_DUAL` pada Mean Corrupted MAE).
- **Kontras B — Diversitas Augmentasi (`AU04 - CD01` pada ukuran `2N` setara):** Menjelaskan hampir seluruh peningkatan ketahanan (`-14.7799` `ML01`, `-15.2449` `ML05`, `-13.6217` `DL03`, `-16.5039` `HY03_SINGLE`, `-14.8082 µm` `HY03_DUAL` pada Mean Corrupted MAE; penurunan error terburuk `-95.59` s.d. `-106.66 µm`), disertai trade-off Clean MAE (`+3.98` s.d. `+6.88 µm`) dan Zero-Width (`+6.18` s.d. `+11.40 µm`).
- **Kontras D — Update-Matched (`AU04_UM01 - AU00`, `6,400 == 6,400` updates):** Pada `HY03_SINGLE_RAW__AU04_UM01` (`50` epoch), ketahanan tetap tercapai (`-16.8387 µm` corrupted MAE vs `AU00`) dan bahkan mengungguli `HY03-V02` 100-epoch (`20.4120 / 24.3435 µm` vs `22.0692 / 26.7493 µm`), sehingga **masuk ke Global Pareto Frontier C** (`54` varian unik, `11,214,288` baris gabungan)!

## 4. Verifikasi, Notebook & Usulan Finalis / Rencana M08
- **Rekomputasi Independen NumPy (`M07D_INDEPENDENT_METRIC_RECOMPUTATION.json`):** `PASS` (`1,453,704` baris, `max_mae_diff_um = 2.842e-14`, `max_rmse_diff_um = 2.842e-14`, `max_decomp_err = 0.0`).
- **Integritas Before/After:** `9 / 9` `.venv*` dan seluruh berkas historis terlindungi `all_unchanged: true`.
- **Notebook & HTML:** `notebooks/09_M07D_controlled_augmentation_attribution_analysis.ipynb` dieksekusi (`exit=0`) dan diekspor ke `.html` (`exit=0`), beserta `8` figur (`PNG` + `SVG`).
- **Usulan Finalis & Rencana M08 (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`):** Tersedia di `finalist_proposals/M07D_PROPOSED_FINALIST_ROSTER.md` (`ML05__RP05__AU04`, `ML01__RP05__AU04`, `HY03_SINGLE_RAW__AU04_UM01`, `ML01__RP05__AU02`, `ML01__RP00__AU00`, `DL03__RP05__AU03`, `ML01__RP02__AU04`) dan `m08_planning/M08_RESEARCHER_APPROVAL_REQUIRED.md`.

---

## TINDAKAN MANUAL PENELITI
- **Audit korektif Run 21, gerbang 16-poin, budget SQLite, & no-retry:** Ya, seluruhnya lengkap dan lulus uji negatif/positif (`4 / 4` test suite `OK`).
- **Matriks `CD01`, `AU04`, & `51` matriks evaluasi:** Ya, seluruhnya cocok secara eksak (`0` kebocoran held-out).
- **Kelayakan RealMLP update-matching (`DL03__RP05__AU04_UM01`):** **TIDAK MEMENUHI SYARAT (`BLOCKED_UPDATE_COUNT_MISMATCH`)** akibat `drop_last=True` (`8,890 != 8,820` updates/fold) dan jadwal `coslog4`/`flat_cos`; `7 / 8` varian lainnya memenuhi syarat dan selesai **`21 / 21`** (`3,724.84 s` terpakai; `17,875.16 s` sisa anggaran tidak terpakai).
- **Artefak lokal, reload probes (`<= 1e-5 µm`), & lingkungan:** Seluruh `21` artefak tersimpan lokal; `9 / 9` `.venv*` tidak berubah; pengaturan daya komputer dapat dikembalikan ke normal.
- **Eksekusi manual notebook:** Tidak diperlukan (sudah dieksekusi & diekspor ke HTML).
- **Persetujuan peneliti berikutnya:** Diperlukan untuk menyetujui `M07D_PROPOSED_FINALIST_ROSTER.md` dan mengotorisasi M08 (Protocol B, 5-fold sensitivity, Protocol C LOSO, dan Reference Track).
- **Berkas untuk diunggah ke ChatGPT:**
  1. `for_review/result_run_22_M07D.md`
  2. `for_review/M07D_review_package.zip` (`2,766,402` bytes, `245` entri, `244` di `SHA256SUMS.txt`, SHA-256 `17BDC148CD9BCA4006D6C16BAFA463B295140C59FEDB0869701590FB1E03629B`)
  3. `for_review/M07D_prediction_evidence.zip` (`23,067,415` bytes, `6` entri, `5` di `SHA256SUMS.txt`, `1,453,704` baris, SHA-256 `F1083BD16641A489BFB0FF7B4DA2F9BCB54515A5EB7025FFA1237BEB970F956A`)
  4. `notebooks/09_M07D_controlled_augmentation_attribution_analysis.ipynb`
  5. `notebooks/09_M07D_controlled_augmentation_attribution_analysis.html`
  6. `reports/runs/M07D_20261201_210337_DESKTOP-CQB09OU/verification/M07D_INDEPENDENT_METRIC_RECOMPUTATION.json`
  7. `reports/runs/M07D_20261201_210337_DESKTOP-CQB09OU/finalist_proposals/M07D_PROPOSED_FINALIST_ROSTER.md`
  8. `reports/runs/M07D_20261201_210337_DESKTOP-CQB09OU/m08_planning/M08_RESEARCHER_APPROVAL_REQUIRED.md`
  9. `docs/DECISIONS.md` & `docs/EXPERIMENT_LOG.md`

## Mandatory Final Stop Gate (Section 108)
- `D-020A`–`D-020L` tercatat di `docs/DECISIONS.md`; seluruh keputusan & artefak historis terjaga; `9` `.venv*` & manuskrip tidak diubah; `0` `git commit`/`git push` otomatis; `0` HPO, `0` `HY01/02/04/05`, `0` refit final, `0` Protocol A val/test, `0` Protocol B/C atau Reference Track. Berhenti setelah Run 22 (`M07D`) dan menunggu persetujuan peneliti sebelum M08.
