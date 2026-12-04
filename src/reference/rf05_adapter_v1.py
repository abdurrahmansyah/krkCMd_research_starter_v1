"""RF05 Versioned Synthetic Readiness Adapter (15-layer 1D-CNN, PyTorch).

Identifier: RF05_DLM_RETRAIN_ADAPTER_V1 (beneath permanent model ID RF05).
Strictly for bounded synthetic-only readiness verification in Run 31 (M08R-A).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np


class RF05DLMRetrainAdapterV1:
    adapter_id = "RF05_DLM_RETRAIN_ADAPTER_V1"
    permanent_model_id = "RF05"
    pi2mi = 1000.0 * 25.4 / 6400.0  # 3.96875 um/px

    def __init__(self, seed: int = 42, epochs: int = 2, batch_size: int = 16, output_unit: str = "um") -> None:
        if output_unit != "um":
            raise ValueError(f"Invalid output unit: {output_unit!r}. Must be 'um'.")
        self.seed = seed
        self.epochs = epochs
        self.batch_size = batch_size
        self.output_unit = output_unit
        self.train_input_mean: float | None = None
        self.model: Any = None
        self.device: str = "cpu"

    def _build_model(self) -> Any:
        import torch.nn as nn
        return nn.Sequential(
            nn.Conv1d(1, 64, kernel_size=4, stride=1, padding="same"),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.MaxPool1d(kernel_size=4, stride=2, padding=0),
            nn.Conv1d(64, 32, kernel_size=16, stride=1, padding="same"),
            nn.BatchNorm1d(32),
            nn.ReLU(),
            nn.MaxPool1d(kernel_size=4, stride=2, padding=0),
            nn.Conv1d(32, 32, kernel_size=32, stride=1, padding="same"),
            nn.BatchNorm1d(32),
            nn.ReLU(),
            nn.Dropout(p=0.2),
            nn.Flatten(),
            nn.LazyLinear(1),
        )

    def fit_synthetic(self, X: np.ndarray, y_um: np.ndarray) -> dict[str, Any]:
        import torch
        from torch.utils.data import DataLoader, TensorDataset

        arr_x = np.asarray(X, dtype=np.float32)
        arr_y = np.asarray(y_um, dtype=np.float32)
        if arr_x.ndim != 2 or arr_x.shape[1] != 501:
            raise ValueError(f"Expected shape (N, 501), got {arr_x.shape}.")
        if arr_y.ndim != 1 or len(arr_y) != len(arr_x):
            raise ValueError(f"Target shape mismatch: {arr_y.shape} vs {arr_x.shape[0]}.")
        if not (np.all(np.isfinite(arr_x)) and np.all(np.isfinite(arr_y))):
            raise FloatingPointError("Non-finite synthetic input or target.")

        torch.manual_seed(self.seed)
        self.device = "cuda:0" if torch.cuda.is_available() else "cpu"
        self.model = self._build_model().to(self.device)
        with torch.no_grad():
            _ = self.model(torch.zeros((2, 1, 501), device=self.device))

        self.train_input_mean = float(arr_x.mean())
        x_zc = (arr_x - self.train_input_mean)[:, None, :]
        y_px = arr_y / float(self.pi2mi)

        dl = DataLoader(TensorDataset(torch.from_numpy(x_zc), torch.from_numpy(y_px)), batch_size=self.batch_size, shuffle=True)
        opt = torch.optim.SGD(self.model.parameters(), lr=1e-3, momentum=0.9)
        loss_fn = torch.nn.MSELoss()

        final_loss = float("nan")
        self.model.train()
        for _ in range(self.epochs):
            for xb, yb in dl:
                xb, yb = xb.to(self.device), yb.to(self.device)
                opt.zero_grad(set_to_none=True)
                loss = loss_fn(self.model(xb).squeeze(-1), yb)
                if not torch.isfinite(loss):
                    raise FloatingPointError("Non-finite RF05 synthetic loss.")
                loss.backward()
                opt.step()
                final_loss = float(loss.detach().cpu().item())

        return {
            "device": self.device,
            "param_count": sum(p.numel() for p in self.model.parameters()),
            "train_input_mean": self.train_input_mean,
            "final_loss": final_loss,
        }

    def predict(self, X: np.ndarray) -> np.ndarray:
        if self.model is None or self.train_input_mean is None:
            raise ValueError("Missing required preprocessing metadata (train_input_mean) or fitted model.")
        import torch
        arr_x = np.asarray(X, dtype=np.float32)
        if arr_x.ndim != 2 or arr_x.shape[1] != 501:
            raise ValueError(f"Expected shape (N, 501), got {arr_x.shape}.")
        if not np.all(np.isfinite(arr_x)):
            raise FloatingPointError("Non-finite input to predict.")

        x_zc = torch.from_numpy((arr_x - self.train_input_mean)[:, None, :]).to(self.device)
        self.model.eval()
        with torch.no_grad():
            out_px = self.model(x_zc).squeeze(-1).detach().cpu().numpy()
        out_um = out_px.astype(np.float64) * self.pi2mi
        if not np.all(np.isfinite(out_um)):
            raise FloatingPointError("Non-finite RF05 prediction output.")
        return out_um

    def save_and_reload(self, ckpt_path: Path, X: np.ndarray) -> dict[str, Any]:
        import torch
        before = self.predict(X)
        torch.save({"state_dict": self.model.state_dict(), "train_input_mean": self.train_input_mean, "pi2mi": self.pi2mi}, ckpt_path)
        ckpt = torch.load(ckpt_path, map_location=self.device, weights_only=False)
        if "train_input_mean" not in ckpt:
            raise KeyError("Missing required preprocessing metadata: train_input_mean")
        reloaded = RF05DLMRetrainAdapterV1(seed=self.seed, epochs=self.epochs, batch_size=self.batch_size)
        reloaded.device = self.device
        reloaded.model = reloaded._build_model().to(self.device)
        with torch.no_grad():
            _ = reloaded.model(torch.zeros((2, 1, 501), device=self.device))
        reloaded.model.load_state_dict(ckpt["state_dict"])
        reloaded.train_input_mean = float(ckpt["train_input_mean"])
        after = reloaded.predict(X)
        return {
            "artifact_size_bytes": ckpt_path.stat().st_size,
            "max_reload_diff_um": float(np.max(np.abs(before - after))),
            "before": before.tolist(),
            "after": after.tolist(),
        }
