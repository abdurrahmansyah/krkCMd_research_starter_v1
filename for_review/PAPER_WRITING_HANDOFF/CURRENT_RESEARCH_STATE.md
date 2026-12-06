# CURRENT RESEARCH STATE — krkCMd Research Project

**Last Inspected Timestamp:** 2026-12-06  
**Project:** `krkCMd_research_starter_v1`  
**Researcher:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)

---

## 1. Latest Completed Milestones & Dispositions

| Milestone | Run Sequence / ID | Agent-Reported Status | Researcher Review / Verification Status | Notes |
|---|---|---|---|---|
| **M00–M07D** | Runs 01–22 | Closed | Accepted | Baseline, 32-ID registry, frozen splits (`M03`), screening/HPO (`M05C`), representations `RP00–05` (`M07A`), augmentations `AU00–04` (`M07B`), HY03 v1.1 (`M07C-R`), attribution (`M07D`) |
| **M08A / A-R / A-C / A-F / A-FR** | Runs 23–27 | Closed | Accepted (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`) | Primary 3-fold Protocol B: `22/22` unique pipelines, `66/66` outer slots, `7,142,652` prediction rows |
| **M08B1 / B1-R** | Runs 28–29 | Closed | Accepted (`PARTIAL` for FM03 & HY03) | 5-fold sensitivity: `10/12` complete + `FM03` `4/5` (`Fold 0` failed `G08` `0.1241 > 0.10 µm`) + `HY03` `0/5` (`5` loader failures + schema recovery failure); `54` slots, `3,506,148` rows |
| **M08B2** | Run 30 (`M08B2_20261204_020217_DESKTOP-CQB09OU`) | Closed | Accepted | Protocol C 4-Series LOSO: `8/8` complete, `32` slots, `2,597,328` rows |
| **M08R-A / R-B** | Runs 31–32 (`M08RB_20261204_110854_DESKTOP-CQB09OU`) | Closed | Accepted (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`) | Stored `RF03` (`AEDwidth`) & `RF04` (`DLMwidth`); prospective `RF03` V2 CLEAN reproduction `FAILED` (`295` mismatches, `78` unsupported, max `234.15625 µm`); `RF05` `BLOCKED_PROCEDURE_IDENTITY` |
| **M08C** | Run 33 (`M08C_20261204_121442_DESKTOP-CQB09OU`) | Closed | Accepted with Run 34 errata (`D-032A–C`) | Cluster-aware bootstrap: `7` approved endpoints (`C1a–C6`), `20,000` saved draws (`10,000` Series-stratified + `10,000` unstratified) |
| **M09** | Run 34 (`M09_20261204_135127_DESKTOP-CQB09OU`) | `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` | Researcher disposition: `PARTIAL_WITH_DOCUMENTED_LIMITATIONS` (`D-033B`); `v1.0` manuscripts: `MAJOR_REVISION_REQUIRED` | `6` verified ZIPs, `125` entries, `119` checksums, `152/152` prediction SHA-256 matches; `v1.0` manuscripts had critical identity/statistical errors |
| **M09-R** | Run 35 (`M09R_20261204_190524_DESKTOP-CQB09OU`) | `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` | **PENDING RESEARCHER REVIEW** (not yet independently accepted) | Corrected `v1.1` EN/ID DOCX manuscripts, canonical fact gate (`PASS`), `7`-endpoint editorial gate (`PASS`), `8` tables, `11` redesigned `300 dpi` figures, `5` verified ZIPs; **visual PDF rendering `UNAVAILABLE`** |

---

## 2. Scientific & Manuscript Readiness Summary
- **Closed Scientific Execution:** All model training, HPO, inference, corruption/augmentation generation, and bootstrap resampling cycles are **formally closed** (`13,246,128` combined outer AI prediction records across `152` logical slots over `N = 19,098` profiles — repeated observations, not independent samples).
- **Independent Numerical Verification:** Primary `22`-pipeline metrics, `20,000`-draw `M08C` replay (`max_replay_disc_um = 3.55e-15 µm`), and Run 35 `15`-anchor numerical claim audit (`0.0` rounding discrepancy) are verified against canonical CSVs.
- **Manuscript Readiness:** `v1.1` manuscripts (`manuscript/final/v1.1/krkCMd_paper_{en,id}_v1.1.docx`) resolve the `16` critical/major `v1.0` errors, but **remain pending**: (1) researcher visual inspection / PDF export in Microsoft Word or LibreOffice (`UNAVAILABLE` in this environment), (2) researcher confirmation of title, author/ORCID/corresponding email, CRediT, competing interests, funding, AI disclosure, data/code release scope, and target journal, and (3) final journal-specific 10–20 page Q1/Q2 editorial crafting.
