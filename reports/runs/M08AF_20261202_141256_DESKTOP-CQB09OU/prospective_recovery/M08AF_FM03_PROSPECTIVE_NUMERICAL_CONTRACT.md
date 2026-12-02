# FM03 Prospective Numerical Acceptance Contract (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)

- **Diagnostic Evidence:** Context reconstruction on Tier R (`12,852` rows) with `use_amp='auto'` (`FM-D05`) exhibits `0.063560 µm` max / `0.011038 µm` mean reconstruction variance; `use_amp=False` (`FM-D06`) **FAILED** on `12,852` rows within `24 GiB` VRAM.
- **Proposed Prospective Contract:** Separate `context_reconstruction_reproducibility` contract (`<= 0.10 µm` or researcher-approved `1e-2` / `1e-1 µm` contract) rather than `1e-5 µm` same-artifact serialization parity.
