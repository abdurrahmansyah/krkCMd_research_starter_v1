# PAPER OUTLINE (10–20 Page International Q1/Q2 Journal Article)

**Candidate Title:** *Beyond Clean Accuracy: A Multi-Paradigm Benchmark for Robust Concrete Crack-Width Estimation* (pending researcher confirmation)

1. **Abstract (~250 words):** Problem-first opening, grouped benchmark on 19,098 krkCMd profiles, clean vs synthetic corruption collapse, E05/E06 robustness gains, TabICLv2 competitiveness, conditional bootstrap bounds, and key limitations.
2. **1. Introduction (~2.0 pages):** Lead with reliability of automated quantitative measurement under degraded visual conditions; avoid dataset-first opening or 'we' overuse; define 6 bounded research questions.
3. **2. Materials and Methods (~3.5 pages):** Dataset (`x1–x501`, `6,400 dpi`, `3.96875 µm/px`, `MANwidth`, 4 Series / 36 Images / 3,183 Gridlines), 32-ID registry vs 22 unique pipelines (`FM03=TabICLv2`, `SG06=MultiROCKET-HYDRA`), Protocol A vs 3-fold / 5-fold / LOSO, `RP00–RP05`, `AU00–AU04`, `P01–P16`, `HY03 v1.1` (`E06` 63,169 vs `E11` V06 132,481), raw vs `max(0, y_raw)`, historical `RF03–RF05`, and `M08C` 7-endpoint cluster bootstrap.
4. **3. Results (~4.5 pages):** Clean accuracy (`E01`, `B02`, `TabICLv2 B09`), P01–P16 collapse (`>127 µm` on `P10`), enhancement & 2D Pareto frontier (`E05` `-38.32%`, `E06` `-37.38%`, `E10` worst-case `29.770 µm`), ZW/PW & nonnegative clipping (`E06` `9.195%` neg, `B11` `11.111%` neg), 5-fold (`FM03` `G08` & `15,264` common support) & LOSO (`C2` reversal), historical `AED/DLM`, and `C1a–C6` conditional intervals.
5. **4. Discussion (~2.5 pages):** Why clean accuracy misleads, tree/TabICLv2 vs HY03 trade-offs, diversity vs 2x exposure confounding, context-dependent LOSO ordering, and provenance of stored DLM/AED.
6. **5. Limitations & 6. Conclusion (~1.5 pages):** All 27 documented limitations + bounded conclusions without safety certification or formal significance claims.
