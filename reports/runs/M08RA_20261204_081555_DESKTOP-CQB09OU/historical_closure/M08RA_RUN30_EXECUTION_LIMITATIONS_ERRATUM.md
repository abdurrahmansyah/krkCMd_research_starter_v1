# M08R-A Run 30 Execution Limitations Erratum (D-029E)

Preserved read-only without modifying historical files:
1. Hard-coded acceptance caller flags.
2. Incomplete evidence-driven `G01–G16` linkage.
3. Incomplete `G08` model-state and numerical-vector linkage.
4. Before/after VRAM differences mislabeled as peak VRAM delta.
5. Incomplete continuous watchdog evidence.
6. Incomplete process-tree peak RSS evidence.
7. Expected optimizer counts mislabeled as measured counts (`HY03` expected optimizer steps across 4 LOSO folds = `44,850`).
8. `HY03` model ID naming inconsistency (canonical permanent ID: `HY03`; pipeline descriptor: `HY03_SINGLE_RAW`).
9. Incomplete recursive source coverage.
10. Missing augmentation and evaluation identity registers from uploaded review archives.
11. Missing internal archive checksum manifests (addressed retrospectively via external sidecar).
12. Notebook analysis relying partly on precomputed tables.
