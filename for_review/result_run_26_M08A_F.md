# Laporan Hasil Run 26 (M08A-F) — Diagnostik Numerik Sintetis SG06 & FM03, Penutupan Infrastruktur Korektif & Rencana Pemulihan Prospektif

## A. Ringkasan Eksekutif
- **Run ID:** `M08AF_20261202_141256_DESKTOP-CQB09OU`
- **Status Keseluruhan (`M08A-F`):** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`11/12` job diagnostik sintetis `COMPLETED`, `1` `FAILED` [`FM-D06` Tier R `use_amp=False` gagal dalam `13.81 s`], total waktu `796.88 s` dari batas `3,600.0 s`).
- **Counter Eksekusi Ilmiah:** `0` fitting data aktual, `0` inferensi *held-out* aktual, `0` pengulangan *reload-probe* historis, `0` augmentasi baru, `0` perubahan toleransi ilmiah.

## B. Tata Kelola & Pelestarian Bukti Historis
- **Otorisasi Peneliti (`D-024A–D-024L`):** Tercatat resmi di `docs/DECISIONS.md`.
- **Penerimaan Run 25 (`M08AF_RUN25_RESEARCHER_ACCEPTANCE_ADDENDUM.md`):** Run 25 diterima sebagai `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`5` pipeline lengkap, `15` fit, `1,623,330` baris baru; `20/22` definisi unik lengkap; Pareto C `6` anggota tetap dipertahankan).
- **Integritas Arsip Run 25:** `4/4` arsip ZIP Run 25 (`431` entri manifest internal) cocok SHA-256 `100%`.

## C. Infrastruktur Korektif (`m08af_budget.py`, `m08af_acceptance.py`)
- **Audit Hash Gate Run 25 (`M08AF_HISTORICAL_GATE_HASH_AUDIT.csv`):** `15/15` hash prediksi cocok dengan SQLite, namun `0/15` hash `gate_report.json` cocok karena `run_m08ac_controller.py` menimpa `gate_report.json` setelah komit (`HISTORICAL_PRECOMMIT_BYTES_UNAVAILABLE`).
- **Perbaikan Diimplementasikan & Diuji (`tests/test_m08af_corrective_infrastructure.py`, `4/4 OK`):**
  1. Pemisahan imutabel `gate_precommit.json`, `acceptance_transaction_record.json`, `gate_postcommit_verification.json`, `publication_verification.json` (`write_immutable_json` menolak overwrite).
  2. Publikasi *idempotent* saat *restart* (`publish_idempotent`) dan pencatatan `FINALIZATION_OVERRUN` tanpa mengubah status terminal `ACCEPTED`.
  3. Verifikasi `ordered_membership_exact` & `heldout_contamination` berbasis data nyata (tanpa *hard-code*).
  4. Pemisahan `observed_epochs` / `measured_optimizer_updates` (`NOT_RECORDED` bila tidak terinstrumentasi).
  5. Penegakan **G08-before-scientific-inference** (`verify_g08_before_inference`).

## D. Inventaris Historis SG06 & FM03 (Read-Only)
- **SG06 Fold 0:** `SG06__RP00__AU00__fold_0.pkl` ada di disk; rekomputasi probe historis menunjukkan `63/64` baris identik (`0.0 µm`) dan hanya `1/64` baris berbeda `3.0517578125e-5 µm` (`1` ULP `float32`). Fold 1–2 (`218,484` baris) tetap dipertahankan sebagai bukti parsial.
- **FM03 Folds 0–2:** `3/3` bundel konteks `.npz` dan checkpoint lokal `tabicl-regressor-v2-20260212.ckpt` (`114,324,594` B) terverifikasi; rekomputasi probe historis mengonfirmasi `max_diff = 6.1035e-5`, `0.017395`, dan `0.004593 µm`.

## E–H. Hasil Diagnostik Sintetis (`namespace=26026`, Tier S `1,024/64`, Tier R `12,852/128`)
- **SG06 (`SG-D01–SG-D06`, `6/6 COMPLETED`):** Seluruh `9` perbandingan berpasangan (*same-object*, *reloaded*, *Tier S/R orig-vs-reloaded*, `float32/float64`, layout `C/F`, `n_jobs=16` vs `1`) menghasilkan deviasi **`0.000000 µm`** (`0` di atas `1e-5 µm`).
- **FM03 (`FM-D01–FM-D06`, `5/6 COMPLETED`, `1 FAILED`):**
  - *Same-context repeatability* (`FM-D01`, `FM-D02`, `FM-D05`): **`0.000000 µm`**.
  - *Tier R Context Reconstruction* (`FM-D05`, `12,852` baris, `use_amp='auto'`): `max_abs_diff = 0.063560 µm`, `mean_abs_diff = 0.011038 µm`, `117/128` baris `> 1e-5 µm` (`2,082.75` ULP `float32`) — sejalan dengan skala historis (`0.0046–0.0174 µm`).
  - *Tier R `use_amp=False`* (`FM-D06`, `12,852` baris): **`FAILED` dalam `13.81 s`** di bawah batasan VRAM `24 GiB` (dan bahkan pada Tier S `1,024` baris `FM-D04`, rekonstruksi `use_amp=False` masih menyisakan `4.58e-5 µm`, `22/64 > 1e-5 µm`, sedangkan `use_amp='auto'` vs `False` berbeda `0.407669 µm`).

## I–L. Pemulihan Prospektif (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`) & TINDAKAN MANUAL PENELITI
- **Proposal Pemulihan (`M08AF_PROPOSED_M08AFR_EXECUTION_PLAN.md`, max `430,848` prediksi):**
  - `SG06` Fold 0 (`Option S-A`): Pemulihan berbasis artefak `.pkl` dengan kontrak prospektif `<= 1e-4 µm` (konsisten dengan historis M06 `SG06`), atau fallback `Option S-D` (parsial).
  - `FM03` Folds 0–2 (`Option F-B`): Rekonstruksi konteks dengan `use_amp='auto'` di bawah kontrak `context_reconstruction_reproducibility` prospektif (`<= 0.10 µm`), atau fallback `Option F-D`.
- **TINDAKAN MANUAL PENELITI:**
  1. Tes infrastruktur korektif lulus `4/4`; `0` fitting/inferensi ilmiah; `9/9` environment Python dan seluruh file historis tidak berubah (`env_unchanged=True`).
  2. File siap upload di `for_review/`: `result_run_26_M08A_F.md`, `M08AF_review_package.zip` (`399,075` B, `65` entri), `M08AF_execution_evidence.zip` (`53,010` B, `37` entri), `M08AF_synthetic_prediction_evidence.zip` (`22,781` B, `13` entri, berlabel `SYNTHETIC_TECHNICAL_DIAGNOSTIC_EVIDENCE_ONLY`), `M08AF_historical_readonly_evidence.zip` (`20,466` B, `17` entri), `M08AF_SHA256SUMS.txt`, dan `notebooks/13_M08AF_foundation_signal_numerical_diagnostics.ipynb` / `.html`.
  3. **Keputusan Diperlukan:** Apakah peneliti menyetujui kontrak numerik prospektif dan otorisasi terpisah untuk **`M08A-FR`** (`SG06` fold 0 & `FM03` folds 0–2), atau langsung melanjutkan ke perencanaan `M08B1` / `M08B2` / `M08C`.
