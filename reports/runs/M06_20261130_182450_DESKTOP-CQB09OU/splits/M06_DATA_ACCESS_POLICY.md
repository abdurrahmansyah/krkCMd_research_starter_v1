# M06 Data Access & Partition Isolation Policy

- Evaluation population: Protocol A `validation` (`3,060` rows, `510` gridline groups, `35` image groups).
- Context population (only for `FM03`, `FM04`, and `DL04` retrieval DB): Protocol A `train` (`12,216` rows; `9,772` inner-train rows for `DL04`).
- Historical `test` (`3,822` rows): **STRICTLY LOCKED** and excluded from all worker-accessible arrays.
- Local `.npz` arrays under `authorized_corruptions/` are excluded from `M06_review_package.zip` and Git.
