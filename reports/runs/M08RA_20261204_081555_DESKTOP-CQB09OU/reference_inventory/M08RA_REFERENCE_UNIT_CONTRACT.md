# M08R-A Reference Unit Contract

- **Optical Calibration (`CrackWidthAED_VBA.txt` & `CrackWidthDLM_Matlab.m` & 2025 Scientific Data):** `resolution = 6400 dpi` (Epson Perfection V600 Photo CCD).
- **Pixel-to-Micrometre Factor:** `25.4 / 6400 * 1000 = 3.96875 µm/pixel`.
- **MANwidth:** Recorded directly in `µm` in `krkCMd_table.csv`.
- **AEDwidth:** `CrackWidthAED_VBA.txt` converts `(y_lower - y_upper + 1) * 25.4 / resolution * 1000` directly into `µm`.
- **DLMwidth:** `CrackWidthDLM_Matlab.m` multiplies raw network pixel prediction by `pi2mi = 1000 * 25.4 / 6400 = 3.96875`, clips `< 0` to `0`, and casts to `single` (`µm`).
- **Contract:** Stored `MANwidth`, `AEDwidth`, and `DLMwidth` are all already in `µm`; no additional unit conversion may be applied.
