# M07D RealMLP Actual Training Procedure (`pytabkit==1.8.0`)

- **Frozen M05C Config (`selected_models.DL03.config`):** `{"batch_size": 128, "device": "cuda:0", "hidden_sizes": [512, 256, 128], "lr": 0.08, "n_epochs": 140, "random_state": 42, "use_early_stopping": false, "val_fraction": 0.0}`
- **Resolved `DefaultParams.RealMLP_TD_REG` Schedules:** `lr_sched='coslog4'`, `wd_sched='flat_cos'`, `p_drop_sched='flat_cos'`, `drop_last=True` (`pytabkit/models/realmlp/train.py:203` & `pytabkit/models/training/nn_creator.py:234`).
