# Post-Research Paper Writing Handoff (`krkCMd_research_starter_v1`)

**Researcher:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)  
**Target:** 10–20-Page International Journal Manuscript (Q1 / Q2)  
**Mode:** Read-Only Evidence Inventory, Literature Assessment & Editorial Handoff

---

## 1. Latest Research State
- **Closed Scientific Execution (M00–M08C):** `13,246,128` accepted outer prediction records across `152` logical slots (`66` 3-fold, `54` 5-fold, `32` LOSO) over `N = 19,098` profiles (`36` images, `4` concrete Series), plus `20,000` saved `M08C` cluster-bootstrap draws across `7` endpoints (`C1a–C6`).
- **Run 34 (`M09`):** Agent-reported `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`; Researcher reviewer disposition `PARTIAL_WITH_DOCUMENTED_LIMITATIONS` (`D-033B`); `v1.0` manuscripts classified `MAJOR_REVISION_REQUIRED`.
- **Run 35 (`M09-R`):** Agent-completed `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`v1.1` bilingual DOCX, canonical fact gate `PASS`, `7`-endpoint editorial gate `PASS`, `8` tables, `11` redesigned figures, `5` verified ZIPs), **pending final researcher review & visual Word/LibreOffice inspection** (`Visual PDF rendering: UNAVAILABLE`).

## 2. Inventory & Literature Coverage
- **Workspace Inventory:** `4,447` files indexed in `MASTER_FILE_INVENTORY.csv` (large prediction `.csv.gz` & checkpoints referenced by location in `MASTER_SOURCE_LOCATION_REGISTER.csv`).
- **Literature Directory (`papers/`):** `146` total files (`145` PDFs + `1` non-PDF), `0` exact SHA-256 duplicates, `142` PDFs with extracted text via `pypdf`, `4` access/extraction limitations, `16` priority papers deeply inspected (`pp. 1–2` excerpts in `PRIORITY_PAPER_READING_NOTES.md`), and `38` verified bibliography entries (`[1]–[38]`; `33` with local PDF SHA-256s).

## 3. Strongest Supported Scientific Claims (`STRONGEST_SCIENTIFIC_FINDINGS.csv`)
1. **Clean vs Corrupted Trade-off:** `E01` Extra Trees (`14.799 µm` CLEAN) and `B09` TabICLv2 (`14.959 µm` CLEAN) lead unperturbed accuracy but collapse under `P10` `0.6x` contrast (`132.782 µm` / `127.979 µm`).
2. **Enhancement & 2D Pareto Frontier:** `E05` (`Raw+SNV + AU02` contrast) cuts mean corrupted MAE by `38.32%` (`24.084 µm`, `C3 = -14.962 µm` `[-20.568, -9.772]`), `E06` (`HY03 Single Raw AU04_UM01`, `63,169` params, `50` ep) reaches `24.451 µm` (`-37.38%`, `C1b = -14.595 µm`), and `E10` (`SNV + AU04`) bounds worst-condition MAE at `29.770 µm`.
3. **Zero-Width & Nonnegative Clipping:** `E09` (`RealMLP Raw+SNV Noise`) achieves `C5 = -2.911 µm` (`[-4.413, -1.763]`); `E06` has `9.195%` clean negative predictions (`18.941 -> 18.531 µm`) and `B11` (`SG06 MultiROCKET-HYDRA`) has `11.111%` (`50.594 -> 48.667 µm` mean corr).
4. **Cross-Protocol & Historical Boundaries:** `FM03` failed 5-fold Fold 0 (`G08 0.1241 > 0.10 µm`; matched `N=15,264` diff `+0.4396` vs 3-fold `+0.3560 µm`); `C2` (`E06−E07` MeanCorr) reverses direction in LOSO (`+0.2946 -> -0.6388 µm`); stored `DLMwidth` (`13.855 µm`) and `AEDwidth` (`34.054 µm`) are descriptive only.

## 4. Research Positioning, External Datasets & 10–20 Page Structure
- **Positioning:** Reliable AI-based quantitative measurement under degraded observations, investigated through accuracy–robustness trade-offs in concrete crack-width regression (`PAPER_OUTLINE_10_20_PAGES.md`).
- **External Datasets:** `krkCMd` raw images (`Zenodo 14568863`) support future re-extraction; `Carrasco (2021)` / segmentation datasets (`Crack500`/`DeepCrack`) / `TSER` / `NIR` are conceptual or incompatible without re-extraction (`EXTERNAL_DATASET_FEASIBILITY_REGISTER.csv`).
- **Recommended Assets:** `8` main tables (`T1–T8`) and `8` main figures (`F1–F8`), with `SF1–SF3` and full `P01–P16` condition matrices in supplementary materials (`MAIN_VS_SUPPLEMENTARY_ASSET_PLAN.csv`).

## 5. Verified Handoff Archives (`for_review/PAPER_WRITING_HANDOFF/`)
| Archive | Size (Bytes) | Members | SHA-256 (Prefix) | Verification |
|---|---:|---:|---|---|
| `PAPER_HANDOFF_01_CORE.zip` | 19,248 | 14 | `6f9ad88c6b135d52...` | VERIFIED |
| `PAPER_HANDOFF_02_RESULTS.zip` | 87,172 | 35 | `b8f5d66a235bd9c6...` | VERIFIED |
| `PAPER_HANDOFF_03_LITERATURE.zip` | 60,665 | 14 | `260079b6efd0c12c...` | VERIFIED |
| `PAPER_HANDOFF_04_VISUALS.zip` | 1,613,666 | 41 | `e45a8258b921c6c8...` | VERIFIED |
| `PAPER_HANDOFF_05_REPRODUCIBILITY.zip` | 212,663 | 9 | `c412edb3a678c66f...` | VERIFIED |

## 6. Remaining Researcher Decisions
- Confirm final title, author list, affiliation wording, corresponding email, ORCID, CRediT roles, competing interests, funding, AI disclosure, public data/code scope, target Q1/Q2 journal, and perform visual DOCX inspection in Word/LibreOffice.
