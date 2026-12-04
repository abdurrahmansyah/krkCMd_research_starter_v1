# M08C Run 32 Infrastructure & Terminology Erratum (D-031E)

1. `19,098` AED records are diagnostic records (`19,020` valid numerical outputs; `78` unsupported sentinel/NaN records).
2. Recorded scientific time `2.0 s` is partial-attempt timing.
3. `4` synthetic jobs finalized; `RF05` synthetic readiness used limited epochs.
4. Latent `RF03` success branch included `CLEAN` in continuation loop (never executed because `CLEAN` gate failed).
5. `RF05` blocked before scientific fitting (`BLOCKED_PROCEDURE_IDENTITY`).
