# M07C Proposed Grouped Evaluation Protocol

- **Population:** Exact M05 3-fold `Series + Image` inner CV (`12,216` rows: `4,056 / 4,074 / 4,086`), zero Protocol A val/test exposure, zero Protocol B/C.
- **Training:** `AU00` (`8,160 / 8,142 / 8,130`) or existing verified `AU04` (`16,320 / 16,284 / 16,260`).
- **Evaluation:** Reuse `51` canonical M07A evaluation matrices (`CLEAN` + `P01–P16`), asserting exact `np.array_equal` on `source_row_id`.
