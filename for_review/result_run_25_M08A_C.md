# Laporan Hasil Run 25 (M08A-C) — Penyelesaian Ruang Lingkup Disetujui & Analisis Terintegrasi Protocol B

## 1. Identitas & Status Run
- **Run ID:** `M08AC_20261202_114234_DESKTOP-CQB09OU`
- **Status Run 25 (`M08A-C`):** `COMPLETE` (`5/5` pipeline disetujui selesai, `15/15` slot fit `ACCEPTED` melalui transaksi `G16`, `255/255` evaluasi kondisi, `1,623,330` baris prediksi baru, `3,506.81 s` dari batas `10,800.0 s`, `0` kegagalan, `0` retry).
- **Status Parent Milestone (dipertahankan utuh):**
  - Run 23 (`M08A_20261201_232116_DESKTOP-CQB09OU`): `PARTIAL_WITH_PROTOCOL_DEVIATION`.
  - Run 24 (`M08AR_20261202_105208_DESKTOP-CQB09OU`): `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`D-023A`).
- **Otorisasi Peneliti (`D-023A–D-023L`):** Tercatat resmi di `docs/DECISIONS.md` bersama erratum pemetaan `D-021` (`M08AC_D021_AUTHORIZATION_MAPPING_ERRATUM.md`).

## 2. Perbaikan Infrastruktur Eksekusi & Kesiapan Pra-Eksekusi
- **Otorisasi Imutabel (`m08ac_authorization.py`):** Allowlist `5` pipeline (`E03 ML01__RP05__AU03`, `E04 ML01__RP05__AU01`, `E05 ML01__RP05__AU02`, `E09 DL03__RP05__AU03`, `E10 ML01__RP02__AU04`) dengan hash `dcd6a7ba45b955d2962cb319f75717d8648f93d159016f59b38833c119e01364` terikat pada `m08ac_budget.sqlite`.
- **Ledger, Transaksi `G16` & Isolasi Pekerja (`m08ac_budget.py`, `m08ac_acceptance.py`):**
  - Direktori `attempt_001` eksklusif (`exist_ok=False`), reservasi kapasitas eksplisit, tabel `lifecycle_events` append-only, batas waktu monotonik lengkap (`1,800 s`/attempt), pekerja inferensi *label-free* (tanpa target `y_val`), pekerja *scoring* terpisah, probe reload sintetis deterministik (`64` baris, `seed=[42, 90025]`), serta transaksi `G16` dengan verifikasi pasca-komit *read-only*.
- **Tes Integrasi Negatif (`tests/test_m08ac_governance_and_integration.py`):** `4/4` suite lulus (`12` kasus otorisasi negatif, lifecycle/eksklusivitas ledger, isolasi pekerja & `peak_vram_delta_mib`, serta `G01–G15` termasuk manipulasi `abs_diff`).
- **Kesiapan & Kelayakan Sumber Daya (`M08AC_SCIENTIFIC_START_GATE.json`):** `start_gate_passed=True`, proyeksi total `4,487.43 s < 10,800.0 s`, parity reload sintetis `<= 5.68e-14 µm`.

## 3. Data, Augmentasi Baru (`AU01–AU03`) & Re-use Matriks Kanonik
- **Augmentasi Baru (`namespace=80023`, `PCG64`, `BASE_SEED=42`):** `9` matriks (`AU01, AU02, AU03` × fold `0, 1, 2`), `114,588` salinan augmentasi baru (`229,176` total baris expanded), dibagikan bersama (`AU03` dipakai bersama oleh `E03` dan `E09`).
- **Re-use Terverifikasi:** `3` matriks `AU04` Run 23 digunakan ulang untuk `E10`, dan `51` matriks evaluasi kanonik (`CLEAN + P01–P16`) digunakan ulang melalui kontainer *label-free* tanpa regenerasi korupsinya.

## 4. Hasil Ilmiah Terintegrasi (`RAW` sebagai Kebijakan Utama, `19,098` OOF)
- **Cakupan Roster Disetujui Terintegrasi:** `20/22` pipeline unik lengkap (`11/13` Track I, `11/11` Track II lengkap; `6,493,320` baris prediksi lengkap disetujui; `SG06` parsial `2/3` fold dan `FM03` ditolak `0/3` fold tetap dipertahankan terpisah; `5` substitusi tidak disetujui Run 23 tetap dipisahkan).
- **5 Pipeline Baru (`M08AC_NEW_PIPELINE_AGGREGATE_METRICS.csv`, `RAW`):**
  - `E05 ML01__RP05__AU02` (Contrast): Clean `19.3038 µm`, Mean Corrupted **`24.0839 µm`** (terbaik di seluruh Track II!), Worst `34.2177 µm` (`P08_bright_m40`).
  - `E04 ML01__RP05__AU01` (Brightness): Clean `18.1481 µm`, Mean Corrupted `26.7822 µm`, Worst `94.7737 µm` (`P10_contrast_06`).
  - `E03 ML01__RP05__AU03` (Noise): Clean `15.1808 µm`, Mean Corrupted `37.6387 µm`, Zero-width `10.7530 / 12.7603 µm`.
  - `E09 DL03__RP05__AU03` (RealMLP Noise, 140 ep, CUDA): Clean `16.0398 µm`, Mean Corrupted `37.7926 µm`, Zero-width terbaik di enhancement (`8.6090 / 9.5737 µm`).
  - `E10 ML01__RP02__AU04` (SNV Mixed): Clean `25.5706 µm`, Mean Corrupted `26.7480 µm`, Worst-condition terendah **`29.7698 µm`** (`P11_gamma_07`), namun zero-width memburuk (`29.0170 / 28.7844 µm` vs `20.3237 / 21.1767 µm` pada `E07 ML01__RP05__AU04`).
- **Pareto Frontier C Terintegrasi (`20/22` Disetujui, `RAW`):** `6` pipeline non-dominated:
  1. `B01/E01 ML01__RP00__AU00` (`14.7992, 39.0463`)
  2. `B02 ML02__RP00__AU00` (`14.9483, 38.8854`)
  3. `E03 ML01__RP05__AU03` (`15.1808, 37.6387`)
  4. `E04 ML01__RP05__AU01` (`18.1481, 26.7822`)
  5. `E06 HY03_SINGLE_RAW__RP00__AU04_UM01` (`18.9406, 24.4514`)
  6. `E05 ML01__RP05__AU02` (`19.3038, 24.0839`)

## 5. TINDAKAN MANUAL PENELITI
1. **Otorisasi & Batas Eksekusi:** `5/5` pipeline lolos rekonsiliasi ketat; seluruh gerbang kesiapan & tes integrasi lulus; `9` matriks `AU01–AU03` dibuat; `AU04` dan `51` matriks evaluasi digunakan ulang; isolasi *label-free* diterapkan; `DL03` berjalan `140` epoch di `cuda:0` tanpa fallback CPU; `0` retry; `15/15` slot dan `1,623,330` baris baru `ACCEPTED` dalam `3,506.81 s`.
2. **Cakupan & Pelestarian:** Track II mencapai `11/11` cakupan definisi lengkap; roster unik disetujui mencapai `20/22` lengkap; `SG06`/`FM03` historis dan `9` environment Python (`env_unchanged=True`) terpelihara utuh.
3. **File Tersedia untuk Upload (`for_review/`):**
   - `for_review/result_run_25_M08A_C.md`
   - `for_review/M08AC_review_package.zip` (`1,315,802` B, `244` entri, SHA-256 `1145df6624fecaf5602538d920f4538339d66c44d05d0b314ebd8804def11beb`)
   - `for_review/M08AC_execution_evidence.zip` (`204,460` B, `174` entri, SHA-256 `b56f98df0e58d1147a4963c75ed0e79ce46a5b1307929f9f94ed0133e430953d`)
   - `for_review/M08AC_prediction_evidence_ML01.zip` (`22,193,996` B, `13` entri, SHA-256 `52cd80468ae4ad271255c6fda9cc3f6e9e310818906f7ec38fe1322ef81c62c4`)
   - `for_review/M08AC_prediction_evidence_DL03.zip` (`4,938,222` B, `4` entri, SHA-256 `d226579f78e815996ae759ee480c07cc5e677967f366e7816aaa795105b9f371`)
   - `for_review/M08AC_SHA256SUMS.txt`
   - `notebooks/12_M08AC_approved_scope_completion_and_integrated_protocol_b_analysis.ipynb` & `.html`
4. **Keputusan Peneliti Selanjutnya:** Meninjau proposal terpisah (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`) sebelum mengotorisasi pemulihan `SG06`/`FM03`, `M08B` (5-fold / LOSO), Reference Track, `M08C` (analisis statistik klaster), atau `M09`.
