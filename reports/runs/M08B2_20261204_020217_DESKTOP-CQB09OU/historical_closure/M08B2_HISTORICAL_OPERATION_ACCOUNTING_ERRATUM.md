# Historical Operation Accounting Erratum (`D-028C`)

- **Run 29 Ledger Counters:** Recorded `loads_started=10` and `probe_calls_started=10` (reserved capacity upon worker spawn), `loads_completed=0`, `probe_calls_completed=0`.
- **Inspected Execution Path:** `5` `Load A` invocations returned and failed inside `_verify_loaded_state` (`KeyError: 'mean'`); `0` `Load B` invocations and `0` synthetic probe calls were actually reached.
- **Expected HY03 Steps:** `59,800` 5-fold optimizer steps is a calculated expectation, not a measured count.
