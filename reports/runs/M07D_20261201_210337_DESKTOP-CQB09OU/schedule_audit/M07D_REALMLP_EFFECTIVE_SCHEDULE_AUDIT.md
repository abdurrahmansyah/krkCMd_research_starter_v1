# M07D RealMLP Effective Schedule Audit

- **Outcome:** **`DL03__RP05__AU04_UM01` (70 epochs) is BLOCKED** (`BLOCKED_UPDATE_COUNT_MISMATCH` & `BLOCKED_EFFECTIVE_SCHEDULE_CONFOUNDING`).
- **Evidence:**
  1. `pytabkit` enforces `drop_last=True`, giving `floor(8160/128) = 63` batches/epoch (`140 * 63 = 8,820` updates) for `AU00`, versus `floor(16320/128) = 127` batches/epoch (`70 * 127 = 8,890` updates) for `AU04_UM01` (`+70` mismatch on every fold).
  2. `lr_sched='coslog4'` and `wd_sched='flat_cos'` normalize progress `t` over training length, confounding 70-epoch vs 140-epoch comparisons.
- **Eligible M07D Scope:** `7` new variants (`21` primary fits, `357` evaluations, `1,453,704` new prediction rows).
