# M08A-F Historical Persistence Contract Audit

- **SG06:** Pickled `MultiRocketHydraRegressor` (`SG06__RP00__AU00__fold_0.pkl`) exists on disk; reload parity failed at `3.0518e-5 µm > 1e-5 µm`.
- **FM03:** Persisted `.npz` context bundles (`X_tr_full`, `y_tr_full`, `config_json`) require `TabICLRegressor.fit()` context reconstruction on reload; reload parity failed under `use_amp='auto'`.
