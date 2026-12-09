# PW08C.1 — Technical QA checkpoint

Compared actual EN/ID DOCX Tables 4–6 to the accepted canonical CSVs in PAPER_HANDOFF_02_RESULTS.zip. Numeric tolerance is half the final displayed decimal unit.

- 390 cells checked: 390 PASS, 0 FAIL.
- Table 4: 22 pipelines × 6 metrics/condition labels × 2 languages.
- Table 5: seven endpoints × four protocol effects × two languages, including missing entries.
- Table 6: seven endpoints × five numeric values × two languages.
- This is a table-level reconciliation, not a reproduction of 13 million prediction rows or a proof of external validity.

## Remaining actions
- RP00 English table: replace Raw / mentah with Raw.
- Finalize Figure 3 and 4 in draw.io; clarify separate encoder weights and inverse scaling of standardized target in caption.
- Reduce internal log codes in running prose while retaining traceable labels in supplement.
- Verify all corruption transformations and source code before finalizing exact formula claims.
- Add primary SNV, Optuna and cluster bootstrap references; review all candidate citations.
- Explicitly differentiate E05's model-specific worst condition P08 (34.22) from E05's P10 performance (33.17), verify the latter before use.
- Retain C2 = E06 − E07; C4 compares model-specific maxima; C5 zero-width subset.
- No equality/superiority claims from intervals including zero.
- Finalize declarations with researcher and supervisor; check ITS requirements and target journal's active indexing.
- No experiment reopened; no manuscript changed in this checkpoint.
