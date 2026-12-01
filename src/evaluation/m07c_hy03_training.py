"""Deterministic CUDA training engine for HY03 (D-018E, D-018F, D-018K)."""

from __future__ import annotations

import os
import random
import time
from typing import Any, Dict, List, Tuple

import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

from src.features.m07c_hy03_inputs import TargetStandardizer, prepare_hy03_inputs
from src.models.hy03_multiscale_cnn import build_hy03_model, model_state_sha256


def configure_strict_determinism(seed: int = 42) -> Dict[str, Any]:
    """Enforce strict deterministic algorithms on CUDA/CPU without silent fallback."""
    os.environ["CUBLAS_WORKSPACE_CONFIG"] = ":4096:8"
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
        torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.allow_tf32 = False
    torch.use_deterministic_algorithms(True, warn_only=False)
    return {
        "seed": seed,
        "cuda_available": bool(torch.cuda.is_available()),
        "cublas_workspace_config": os.environ.get("CUBLAS_WORKSPACE_CONFIG"),
        "cudnn_deterministic": bool(torch.backends.cudnn.deterministic),
        "cudnn_benchmark": bool(torch.backends.cudnn.benchmark),
        "deterministic_algorithms": True,
        "allow_tf32": False,
    }


def train_hy03_fixed_epochs(
    X_train_profiles: np.ndarray,
    y_train_um: np.ndarray,
    variant_id: str,
    *,
    epochs: int = 100,
    batch_size: int = 128,
    lr: float = 0.001,
    weight_decay: float = 0.0001,
    seed: int = 42,
    device: torch.device | None = None,
) -> Tuple[nn.Module, TargetStandardizer, List[Dict[str, Any]], Dict[str, Any]]:
    """Train HY03 with frozen AdamW, MSE on standardized targets, and fail-fast nonfinite checks."""
    det_info = configure_strict_determinism(seed)
    if device is None:
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA required by D-018E but not available.")
        device = torch.device("cuda:0")

    std = TargetStandardizer().fit(y_train_um)
    y_std = std.transform(y_train_um)  # [N, 1] float32
    x_inputs = prepare_hy03_inputs(X_train_profiles, variant_id)
    tensors = [torch.from_numpy(arr) for arr in x_inputs] + [torch.from_numpy(y_std)]
    dataset = TensorDataset(*tensors)

    dl_gen = torch.Generator(device="cpu")
    dl_gen.manual_seed(seed)
    loader = DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=True,
        drop_last=False,
        num_workers=0,
        generator=dl_gen,
    )

    model = build_hy03_model(variant_id).to(device)
    init_sha = model_state_sha256(model)
    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=lr,
        betas=(0.9, 0.999),
        eps=1e-8,
        weight_decay=weight_decay,
    )
    criterion = nn.MSELoss(reduction="sum")

    history: List[Dict[str, Any]] = []
    total_steps = 0
    n_rows = len(X_train_profiles)
    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats(device)

    t0 = time.monotonic()
    for epoch in range(1, epochs + 1):
        ep_t0 = time.monotonic()
        model.train()
        ep_loss_sum = 0.0
        ep_batches = 0
        ep_steps = 0
        for batch in loader:
            *x_b, y_b = batch
            x_b = [t.to(device, dtype=torch.float32) for t in x_b]
            y_b = y_b.to(device, dtype=torch.float32)

            optimizer.zero_grad(set_to_none=True)
            pred = model(*x_b)
            loss_sum = criterion(pred, y_b)
            loss = loss_sum / float(y_b.shape[0])
            if not torch.isfinite(loss):
                raise FloatingPointError(f"Non-finite loss at epoch={epoch}, step={ep_steps}")
            loss.backward()
            for pname, p in model.named_parameters():
                if p.grad is not None and not torch.isfinite(p.grad).all():
                    raise FloatingPointError(f"Non-finite gradient in {pname} at epoch={epoch}, step={ep_steps}")
            optimizer.step()
            for pname, p in model.named_parameters():
                if not torch.isfinite(p).all():
                    raise FloatingPointError(f"Non-finite parameter in {pname} at epoch={epoch}, step={ep_steps}")

            ep_loss_sum += float(loss_sum.detach().item())
            ep_batches += 1
            ep_steps += 1
            total_steps += 1

        history.append({
            "epoch": epoch,
            "n_rows": n_rows,
            "batches": ep_batches,
            "optimizer_steps": ep_steps,
            "cum_optimizer_steps": total_steps,
            "mse_std_weighted": ep_loss_sum / float(n_rows),
            "lr": lr,
            "epoch_sec": time.monotonic() - ep_t0,
            "finite_ok": True,
        })

    if torch.cuda.is_available():
        torch.cuda.synchronize(device)
    train_sec = time.monotonic() - t0
    final_sha = model_state_sha256(model)

    summary = {
        "variant_id": variant_id,
        "device": str(device),
        "epochs_completed": epochs,
        "total_optimizer_steps": total_steps,
        "n_rows": n_rows,
        "train_sec": train_sec,
        "init_state_sha256": init_sha,
        "final_state_sha256": final_sha,
        "peak_cuda_alloc_mb": float(torch.cuda.max_memory_allocated(device) / (1024 ** 2)) if torch.cuda.is_available() else 0.0,
        "peak_cuda_res_mb": float(torch.cuda.max_memory_reserved(device) / (1024 ** 2)) if torch.cuda.is_available() else 0.0,
        "determinism": det_info,
    }
    return model, std, history, summary
