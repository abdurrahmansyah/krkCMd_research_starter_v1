# Hasil Run 19 — Milestone M07B-R: Corrective Reproducibility Closure & HY03 Architecture Design Preparation

- **Run ID Korektif:** `M07BR_20261201_150550_DESKTOP-CQB09OU`
- **Parent Runs:** `M07A_20261201_092725_DESKTOP-CQB09OU`, `M07B_20261201_113741_DESKTOP-CQB09OU`
- **Tata Kelola Disetujui (`docs/DECISIONS.md`):** `D-009A–J` s.d. `D-017A–J` (`EXP-016` pada `docs/EXPERIMENT_LOG.md`)
- **Status Penerimaan Numerik (`D-017A`):** `ACCEPTED_EXPLORATORY_NUMERICAL_EVIDENCE`
- **Status Penutupan Audit Korektif (`D-017G`):** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
- **Status Kesiapan Desain HY03 (`D-017H–I`):** `DESIGN_READY_FOR_RESEARCHER_REVIEW` (bukan `IMPLEMENTATION_AUTHORIZED` atau `TRAINING_AUTHORIZED`)
- **Eksekusi Ilmiah Baru:** Fitting: `0`, Inferensi: `0`, Prediksi Baru: `0`, Implementasi Model `HY03` Eksekutabel: `0`

---

## 1. Integritas Arsip Historis & Inventaris Bukti
- **Arsip Review Run 18 (`M07BR_ORIGINAL_ARCHIVE_INTEGRITY.csv`):** Keempat arsip asli terverifikasi utuh:
  - `M07B_review_package.zip`: `76` entri, SHA-256 `66df4046c41ea0a8f9d5a5d7e7a21bc0808a3f0bc84529eb1dd92dc7fcbb94c1` (`VERIFIED_HASH_MATCH`)
  - `M07B_prediction_evidence_ML01.zip`: `1` entri CSV.gz, SHA-256 `fe1cb25685d9412a996f67f638a4327aaa9c5acafe4dd58f876ec9e8067d082a` (`VERIFIED_HASH_MATCH`)
  - `M07B_prediction_evidence_ML05.zip`: `1` entri CSV.gz, SHA-256 `9ab335c687b21e3eb906a3704bd2ab5e3f38da35cf687c209f82e0a1cc078b33` (`VERIFIED_HASH_MATCH`)
  - `M07B_prediction_evidence_DL03.zip`: `1` entri CSV.gz, SHA-256 `e51a1f7e63b62b8aa52dc236c4f36476f2152ab820fe0dd4206dc7fe743b9fbe` (`VERIFIED_HASH_MATCH`)
- **Inventaris Bukti Wajib (`M07BR_REQUIRED_EVIDENCE_INVENTORY.csv`):** `32` item historis M07A/M07B terinventarisasi dan terverifikasi sebagai `HISTORICAL_ORIGINAL_AVAILABLE`.

## 2. Koreksi Dokumentasi Augmentasi (`D-017B`)
- **Status:** `DOCUMENTATION_ERROR_CONFIRMED` (`M07BR_AUGMENTATION_DOCUMENTATION_ERRATUM.md`, `M07BR_AUGMENTATION_PROTOCOL_RECONCILIATION.csv`).
- **Temuan:** Laporan asli `M07B_SCIENTIFIC_REPORT.md` (SHA-256 `E6B70C85BD46B7BC89AC26D9A63A4C1A378567144727AECB0C0B9959E387648B`, dipertahankan utuh) keliru menulis `AU02` sebagai *Structural/Blur+Downsample* dan `AU04` sebagai *Mixed Photometric+Structural+Noise*. Bukti eksekusi aktual (`M07B_FROZEN_AUGMENTATION_REGISTER.yaml`, `M07B_AUGMENTATION_GENERATION_MANIFEST.csv`, `M07B_AUGMENTATION_DIAGNOSTICS.csv`, dan `M07B_AUGMENTATION_FINGERPRINTS.json`) membuktikan `AU01` = Brightness `U(-40, 40)`, `AU02` = Contrast `U(0.6, 1.4)`, `AU03` = Gaussian noise `sigma ~ U(0, 10)`, dan `AU04` = Mixed photometric (`contrast -> brightness -> noise -> single clip`), tanpa blur atau downsampling pada training. Versi terkoreksi diterbitkan di `M07B_SCIENTIFIC_REPORT_CORRECTED_v1.md`.
- **Erratum M07A:** `DL03__RP04` kondisi terburuk terverifikasi sebagai `P06_gnoise_10` (`104.2180 µm`).

## 3. Provenance Sumber & Cakupan Dependensi (`D-017C`, `D-017F`)
- **`src/features/m07a_representations.py`:** SHA-256 aktual `ED7B46475C4F12B571B780A5867690B0DF2B94A0D31D6C8EC0FE6A07582884DE` cocok persis dengan register beku historis → diklasifikasikan sebagai `CURRENT_SOURCE_MATCHES_HISTORICAL_HASH` (`M07BR_REPRESENTATION_HASH_RECONCILIATION.json`).
- **Sumber Lain (`M07BR_HISTORICAL_SOURCE_PROVENANCE.csv`):** Sumber M07B cocok dengan snapshot preflight M07B; beberapa sumber eksekusi M07A tidak memiliki hash eksekusi historis sehingga tetap berstatus `CURRENT_SOURCE_HISTORICAL_IDENTITY_UNRESOLVED`.
- **Dependensi Statis (`M07BR_EXECUTION_SOURCE_DEPENDENCY_REGISTER.csv`):** `15` dependensi lokal proyek unik (`src.*` / `scripts.*`) dipetakan lengkap dari titik masuk M07A/M07B.

## 4. Audit Keanggotaan, 12 Matriks Augmentasi & 51 Matriks Evaluasi (`D-017E`)
- **Keanggotaan Inner CV M05 (`M07BR_INNER_CV_IDENTITY_REPORT.json`):** `12,216` observasi (`3,167` zero-width, `9,049` positive-width, `36` grup `Series+Image`), `3` fold (`8,160/4,056`, `8,142/4,074`, `8,130/4,086`), `0` overlap baris maupun grup, validasi/uji historis terkecuali penuh.
- **12 Matriks Augmentasi (`M07BR_AUGMENTATION_MATRIX_INVENTORY.csv`, `M07BR_AUGMENTATION_ARRAY_HASH_VERIFICATION.json`):** `12 / 12` file `.npz` ada (`97,728` salinan teraugmentasi, `195,456` baris ekspansi), `12 / 12` cocok persis dengan `array_sha256` historis, `100%` pelestarian target `MANwidth`, dan `0` kebocoran baris held-out. Parameter berada dalam batas yang disetujui; realisasi `z` acak tidak disimpan terpisah (tidak diregenerasi sesuai kebijakan read-only).
- **51 Matriks Evaluasi M07A (`M07BR_EVALUATION_MATRIX_HASH_VERIFICATION.csv`, `M07BR_EVALUATION_ROW_ORDER_VERIFICATION.csv`):** `51 / 51` cocok persis dengan `array_sha256` historis (`M07A_CORRUPTION_FINGERPRINTS.json`) dan `51 / 51` memenuhi kesamaan urutan array persis `np.array_equal(P_k_ids, CLEAN_ids)` — menyelesaikan potensi risiko row-alignment pada kode historis tanpa menemukan ketidaksesuaian aktual.

## 5. Audit Baseline AU00, Konfigurasi, Artefak, Reload, Percobaan & Sumber Daya (`D-017G`)
- **8 Pipeline `AU00` Warisan (`M07BR_AU00_BASELINE_VERIFICATION.json`):** `24 / 24` artefak `.pkl` M07A ada dan di-hash sebagai byte mentah, `24 / 24` ledger percobaan M07A `COMPLETE`, `1,661,376` baris prediksi M07A terjaga tanpa penghitungan ganda. Diklasifikasikan `VERIFIED_WITH_DOCUMENTED_LIMITATION` (bobot internal tidak di-unpickle).
- **Konfigurasi Beku (`M07BR_FROZEN_CONFIGURATION_RECONCILIATION.csv`):** `ML01`, `ML05`, `DL03` cocok dengan `M05C_CONFIGURATION_FREEZE.json` (`DL03` tetap `140` epoch, early stopping nonaktif).
- **51 Artefak & Reload M07B (`M07BR_FITTED_ARTIFACT_IDENTITY_AUDIT.csv`, `M07BR_EXISTING_RELOAD_EVIDENCE_AUDIT.csv`):** `51 / 51` file `.pkl` berstatus `PRESENT_HASH_MATCH`; `51 / 51` bukti reload historis berstatus `HISTORICAL_RELOAD_NUMERIC_EVIDENCE_VERIFIED`.
- **Akuntansi Percobaan & Resume Gate (`M07BR_SCIENTIFIC_ATTEMPT_RECONCILIATION.csv`, `M07BR_HISTORICAL_RESUME_GATE_LIMITATIONS.md`):** `51 / 51` `worker_result.json` ada dan `COMPLETE` (`exit_code=0`, `0` hit `RESUME_COMPLETE`). Kelemahan potensial `if wres_path.exists():` pada `scripts/run_m07b_experiment.py` baris 59 didokumentasikan tanpa dampak historis.
- **Sumber Daya & Exposure (`M07BR_RESOURCE_RECORD_RECONCILIATION.csv`, `M07BR_TRAINING_EXPOSURE_LIMITATIONS.md`):** Total waktu worker `96.47 menit` (`91.06 menit` fitting); log monitor kontinu & waktu inferensi terpisah `NOT_RECORDED`. Exposure `2x` baris (`~8,960` vs `~17,920` update terestimasi pada `DL03`) dicatat sebagai confounder untuk kontrol M07D.
- **Verifikasi Prediksi & Rekomputasi Metrik (`M07BR_INDEPENDENT_METRIC_VERIFICATION.json`):** `3,530,424` baris baru (`ML01: 1,246,032`, `ML05: 1,038,360`, `DL03: 1,246,032`), `289` pasangan varian-kondisi, `867` evaluasi, kunci kanonik unik, rekomputasi NumPy `PASS` (`max_mae_diff = 1.421e-14 µm`, `max_rmse_diff = 2.842e-14 µm`). `20` keterbatasan dikonsolidasikan di `M07BR_CONSOLIDATED_LIMITATIONS_REGISTER.csv`.

## 6. Spesifikasi Desain HY03 Dual-Stream Multiscale CNN (Desain Saja, `D-017H–I`)
- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION` (`0` kode eksekutabel dibuat).
- **6 Varian Perencanaan (`M07C_HY03_VARIANT_REGISTER_PROPOSED.csv`):** `HY03-V01` (Single Raw, `AU00`), `V02` (Single Raw, `AU04`), `V03` (Single SNV, `AU04`), `V04` (Dual Concat, `AU00`), `V05` (Dual Concat, `AU04`), `V06` (Dual Gated, `AU04`).
- **Bentuk Tensor & Jumlah Parameter Analitik (`M07C_HY03_TENSOR_SHAPE_REGISTER.csv`, `M07C_HY03_PARAMETER_COUNT_REGISTER.csv`):**
  - Per cabang: **`61,056`** parameter (`Stem k=3,7,15 -> [B,48,501] -> Conv5 -> MaxPool2 [B,64,250] -> Conv3 -> AAP8 [B,64,8] -> Flatten 512 -> Linear 64`).
  - Single-stream (`V01–V03`): **`63,169`** | Dual Concat (`V04–V05`): **`126,273`** | Dual Gated (`V06`): **`132,481`**.
  - *Catatan koreksi transparan:* Perhitungan analitik eksak menghasilkan `61,056 / 63,169 / 126,273 / 132,481` (berbeda `3,328` per cabang dari perkiraan naratif awal `64,384 / 66,497 / 132,929 / 139,137`).
- **15 Diagram Desain (`figures/fig01..fig15`):** Tersimpan dalam format `PNG` (`300 dpi`) dan `SVG`, beserta rancangan kontrak training (`M07C_PROPOSED_TRAINING_CONTRACT.yaml`), gerbang penerimaan 16-poin (`M07C_PROPOSED_SCIENTIFIC_ACCEPTANCE_GATE.md`), kontrak persistensi, isolasi worker, rencana komputasi (`18` fit maks), dan kontrol ablasi M07D (`Controls A–G`).

## 7. Arsip Review Baru & Verifikasi Integritas
- **`for_review/M07BR_corrective_review_package.zip`:** `161,275` bytes, `77` entri (`76` entri dalam `SHA256SUMS.txt`), SHA-256: `78E9A39490F880719E144E4BF8BDD368804EB96080B79CD8C3C2C8035C41ED92` (`byte_verified: true`).
- **`for_review/M07C_HY03_design_review_package.zip`:** `1,358,865` bytes, `48` entri (`47` entri dalam `SHA256SUMS.txt`), SHA-256: `EDF111A73A7DA2AF25F881FDC818CF22D9B75940E1B55642B4D183434C2004CC` (`byte_verified: true`).
- **Audit-Only Tests (`M07BR_AUDIT_ONLY_TEST_RESULTS.txt`):** `Ran 5 tests in 0.035s` — `OK`.
- **Integritas Before/After:** `9 / 9` `.venv*` dan `23 / 23` berkas terlindungi `all_unchanged: true`.

---

## TINDAKAN MANUAL PENELITI
- **Kesalahan dokumentasi augmentasi terkonfirmasi sebagai documentation-only:** Ya (`DOCUMENTATION_ERROR_CONFIRMED`), nol deviasi protokol material.
- **12 matriks augmentasi & hash historis:** Ya, `12 / 12` ada dan `12 / 12` `array_sha256` cocok.
- **Keanggotaan fitting ekspansi & pelestarian `MANwidth`:** Ya, `100%` tepat (`195,456` baris, `0` kebocoran).
- **51 matriks evaluasi, hash & urutan `source_row_id`:** Ya, `51 / 51` ada, `51 / 51` `array_sha256` cocok, dan `51 / 51` urutan `source_row_id` identik dengan `CLEAN`.
- **Konsumsi worker historis:** Terverifikasi secara tidak langsung melalui `worker_result.json` + keselarasan `source_row_id` OOF (tanpa dump tensor perantara).
- **8 referensi `AU00`:** Ya, `24 / 24` artefak `.pkl` ada & `1,661,376` prediksi terjaga (`VERIFIED_WITH_DOCUMENTED_LIMITATION`).
- **51 artefak M07B & bukti reload:** Ya, `51 / 51` `.pkl` `PRESENT_HASH_MATCH` dan `51 / 51` `HISTORICAL_RELOAD_NUMERIC_EVIDENCE_VERIFIED`.
- **Log runner & bukti sumber daya:** `51 / 51` `worker_result.json` & ledger `COMPLETE`; log monitor kontinu & waktu inferensi terpisah tetap `NOT_RECORDED`.
- **Penghalang untuk M07C & kesiapan desain HY03:** Tidak ada isu pemblokir; desain `HY03` berstatus `DESIGN_READY_FOR_RESEARCHER_REVIEW`.
- **Status lingkungan & eksekusi:** `0` instalasi paket, `0` modifikasi dependensi, `0` training model, `0` inferensi, `0` prediksi ilmiah baru; pengaturan daya komputer tidak perlu diubah.
- **Berkas untuk diunggah ke ChatGPT:**
  1. `for_review/result_run_19_M07BR.md`
  2. `for_review/M07BR_corrective_review_package.zip` (`161,275` bytes, `77` entri, SHA-256 `78E9A39490F880719E144E4BF8BDD368804EB96080B79CD8C3C2C8035C41ED92`)
  3. `for_review/M07C_HY03_design_review_package.zip` (`1,358,865` bytes, `48` entri, SHA-256 `EDF111A73A7DA2AF25F881FDC818CF22D9B75940E1B55642B4D183434C2004CC`)
  4. `reports/runs/M07BR_20261201_150550_DESKTOP-CQB09OU/m07c_design/M07C_HY03_DESIGN_SPECIFICATION_v1.md`
  5. *(Opsional)* `reports/runs/M07BR_20261201_150550_DESKTOP-CQB09OU/m07c_design/M07C_PROPOSED_TRAINING_CONTRACT.yaml`
  *(Arsip prediksi M07B sebelumnya tidak perlu diunggah ulang karena seluruh hash dan isinya terverifikasi tidak berubah.)*

## Mandatory Final Stop Gate (Section 69)
- `D-017A`–`D-017J` tercatat di `docs/DECISIONS.md`; seluruh keputusan & log historis terjaga; manuskrip tidak diubah; `9` `.venv*` terjaga; `0` `git commit`/`git push` otomatis.
- **New scientific fitting procedures:** `0`
- **New scientific inference procedures:** `0`
- **New scientific predictions:** `0`
- **Executable HY03 models created:** `0`
- **Status:** Berhenti setelah Run 19 (`M07B-R`) dan menunggu persetujuan eksplisit peneliti sebelum implementasi atau eksekusi M07C.
