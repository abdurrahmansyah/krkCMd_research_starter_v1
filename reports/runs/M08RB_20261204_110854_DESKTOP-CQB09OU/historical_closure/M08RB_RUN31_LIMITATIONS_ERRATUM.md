# M08R-B Run 31 Limitations Erratum

1. Original AED native VBA parity remains unverified.
2. AED Port V1 contains identified semantic differences (addressed in V2).
3. Actual dataset Stage labels are `1–6` (internal `0–5` requires explicit mapping).
4. Original DLM MATLAB runtime unavailable (`BLOCKED_MATLAB_RUNTIME`).
5. `krknet.mat` inspection was metadata/MCOS-token only.
6. Exact original DLM training membership unresolved (`EXACT_TRAINING_MEMBERSHIP_UNVERIFIED`).
7. Exact stored `DLMwidth`-to-`krknet.mat` linkage unresolved (`STORED_OUTPUT_ARTIFACT_LINKAGE_UNRESOLVED`).
8. Stored `DLMwidth` is method-native clipped output (not verified unclipped neural output).
9. `RF05` synthetic readiness does not prove 50-epoch training stability.
10. Run 31 matched-reference roster contained unauthorized definitions and omitted `RF01`/`RF02`/`E11` (corrected in Run 32 Stage B).
11. Notebook 18 relied partly on precomputed summaries.
