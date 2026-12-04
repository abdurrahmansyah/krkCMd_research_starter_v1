# Original AED Algorithm Specification (`CrackWidthAED_VBA.txt`)

- **Source:** `data/interim/krkCMd_scripts/CrackWidthAED_VBA.txt` (`11,414` bytes, CC BY 4.0).
- **Parameters:** `k = 6` (images in temporal stack / stages per Gridline), `resolution = 6400` dpi (`3.96875 µm/px`), `accuracy = 5`, `step = 10`, `brightness_increment = 5`, `rel_increment_threshold = 0`.
- **Input Layout:** Worksheet rows starting at `i = 2`; columns `7..507` hold `x1..x501` (1-based worksheet column index `7 + idx` for 0-based `idx in 0..500`); output written to column `510`.
- **Stage 0 Branch (`((i - 2) Mod k) = 0`):**
  1. Compute `min_brightness = min(x[0..500])`.
  2. Find first index `j` with `x[j] == min_brightness`.
  3. Expand `y_upper` leftward while `x[j - 1] - min_brightness <= accuracy`; expand `y_lower` rightward while `x[j + 1] - min_brightness <= accuracy`.
  4. Search leftward from `y_upper - 1` using `step = 10` until `x[j_upper - step] - x[j_upper] <= brightness_increment` (or `j_upper - step == 2`), then find exact argmax `j_upper` in `[j_upper - step, j_upper]`.
  5. Search rightward from `y_lower + 1` using `step = 10` until `x[j_lower + step] - x[j_lower] <= brightness_increment` (or `j_lower + step == 507`), then find exact argmax `j_lower` in `[j_lower, j_lower + step]`.
  6. Output `(y_lower - y_upper + 1) * 25.4 / resolution * 1000` µm.
- **Stage 1..5 Branch (`((i - 2) Mod k) <> 0`):**
  1. Reuses `j_upper` and `j_lower` from Stage 0 (`i1 = i - ((i - 2) Mod k)`)!
  2. Counts local extrema `lpe` inside `[j_upper, j_lower]` using half-step (`0.5 * step = 5`) forward difference checks.
  3. Finds `min_inner = min(x[j_upper..j_lower])` and expands `y_upper_inner`, `y_lower_inner` within `accuracy = 5` bounded by `[j_upper, j_lower]`.
  4. Evaluates 5 `CrackWidth0` healing-closure conditions comparing `x[y_upper_inner]`, `x[y_lower_inner]`, `local_extreme_points`, and `Average(x[j_upper..j_lower])` against Stage 0/current boundary maxima `max1_upper, max1_lower, max_upper, max_lower`.
  5. If `CrackWidth0` is True -> `0`; else recomputes inner valley bounds (using `min(local_extreme_points)` if `lpe == 0` or `lpe == 1` condition triggers) and outputs `(y_lower_inner - y_upper_inner + 1) * 25.4 / resolution * 1000` µm.
- **Observed Source Ambiguities / Edge Cases:**
  - `j_max_lower`/`j_max_upper` loop computes `j_max_upper` which is never referenced subsequently (and its `Until` condition checks `j_lower + step = 507`).
  - `Or j_upper - step = 2` and `Or j_lower + step = 507` use equality rather than `<= 2` / `>= 507`; Python faithful port guards bounds explicitly to prevent out-of-range indexing while documenting exact VBA behavior.
