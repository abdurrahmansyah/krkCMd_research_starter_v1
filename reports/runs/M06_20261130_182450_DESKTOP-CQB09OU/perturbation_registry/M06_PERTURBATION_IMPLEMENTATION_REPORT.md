# M06 Perturbation Implementation Report

- Verified `src/features/perturbations.py` against `M03_PERTURBATION_REGISTER.yaml` (`16` conditions across `9` families, `seed=42`, `[0.0, 255.0]`, `float32`, length `501`).
- Controlled synthetic stress-test assumption: `MANwidth` labels are held invariant; smoothing/downsampling and extreme brightness clipping can remove physical crack-boundary signal.
