# M06B Recovery Protocol Deviation Record (`D-015B`)

- **Status:** `RECOVERY_PROCEDURE_MEMBERSHIP_MISMATCH`
- **Historical M05C Epoch Selection:** `10,212` training / `2,004` early-stopping observations (`refit_worker_result.json`).
- **M06B Recovery Epoch Selection:** `8,160` training (`inner_fold != 0`) / `4,056` early-stopping (`inner_fold == 0`).
- **Implication:** Both eventually refitted on `12,216` rows, so M06B's `RECOVERED_PARITY_FAIL` (`DL02` `best_epoch=20` vs `17`; `RF05` `best_epoch=20` vs `2`) reflects BOTH the proven epoch-selection membership difference AND CUDA non-determinism. Recovered artifacts remain preserved separately and deferred (`D-015C`).
