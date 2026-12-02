# Run 26 Numerical Interpretation Erratum (`D-025A`)

- **Subject:** `SG06` fold `0` historical probe discrepancy (`recomputed_max_diff_um = 3.0517578125e-05 µm`).
- **Exact IEEE-754 Float32 Analysis:** At prediction magnitude `~72.88937 µm` (`2^6 <= |x| < 2^7`), local Float32 ULP spacing is `2^(6 - 23) = 2^-17 = 7.62939453125e-6 µm`.
- **Correction:** `3.0517578125e-05 / 7.62939453125e-6 = 4.0`, i.e., **4 local Float32 ULPs**.
- **Implication:** This confirms exact Float32 serialized-model repeatability well inside the Run 27 prospective tolerance `<= 1e-4 µm` (`D-025C`).
