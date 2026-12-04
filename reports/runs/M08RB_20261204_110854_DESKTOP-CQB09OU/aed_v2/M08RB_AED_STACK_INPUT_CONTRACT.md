# M08R-B AED Stack Input Contract

- Stacks are constructed per condition by joining canonical fold evaluation matrices on `source_row_id` with original `(Series, Image, Gridline, Stage)` metadata.
- Each stack must have exactly `6` unique `Stage` values ordered `[1, 2, 3, 4, 5, 6]`.
- No `MANwidth`, `AEDwidth`, or `DLMwidth` may enter the worker.
