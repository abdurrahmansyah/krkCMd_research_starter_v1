# M06 Clean-Prediction Parity Diagnostics

- Active models audited: `16`
- Ready for corruption sweep: `13` (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL03`, `DL04`, `DL05`, `SG04`, `SG06`, `FM03`, `RF01`, `RF02`)
- Clean-parity PASS: `13 / 14`
- `RF02` Linear Regression: `max_abs_diff=3.81e-4 µm` (`mae_diff=-9.7e-7 µm`), within `1e-3 µm` float32 BLAS tolerance (`PASS`).
- `FM04` TabDPT: `BLOCKED_CLEAN_PARITY` (`max_abs_diff=51.74 µm`, `mean_abs_diff=4.75 µm`, `outside_tol=3042/3060` despite `mae_diff=-0.0156 µm`). Excluded from corruption inference per Section 10.
- `DL02` & `RF05`: `BLOCKED_ARTIFACT_MISSING` (M05C saved metadata JSON only, no PyTorch `.pt` state_dict weights).
