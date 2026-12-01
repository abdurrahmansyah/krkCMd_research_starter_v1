"""HY03 v1.1 Dual-Stream Multiscale 1D-CNN with Deterministic Equivalent Pooling (D-019B, D-019E)."""

from __future__ import annotations

import hashlib
from typing import Tuple

import torch
import torch.nn as nn

from src.models.hy03_multiscale_cnn import (
    EXPECTED_PARAM_COUNTS,
    HY03_VARIANT_SPECS,
    init_hy03_weights_explicit,
)

ARCHITECTURE_VERSION = "HY03_v1.1_DeterministicEquivalentPooling"


def build_adaptive_pooling_matrix(
    input_size: int = 250,
    output_size: int = 8,
    *,
    dtype: torch.dtype = torch.float32,
) -> torch.Tensor:
    """Construct exact adaptive average pooling matrix W of shape [250, 8]."""
    if input_size != 250 or output_size != 8:
        raise ValueError("Unauthorized HY03 pooling dimensions")
    weights = torch.zeros((input_size, output_size), dtype=dtype)
    for i in range(output_size):
        start = (i * input_size) // output_size
        end = ((i + 1) * input_size + output_size - 1) // output_size
        weights[start:end, i] = 1.0 / (end - start)
    return weights


class FixedLengthAdaptiveAvgPool1d(nn.Module):
    """Mathematically equivalent deterministic AdaptiveAvgPool1d(8) on length 250."""

    def __init__(self, input_size: int = 250, output_size: int = 8) -> None:
        super().__init__()
        self.input_size = input_size
        self.output_size = output_size
        self.register_buffer(
            "pooling_weights",
            build_adaptive_pooling_matrix(input_size, output_size, dtype=torch.float32),
            persistent=True,
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if x.ndim != 3:
            raise ValueError("Expected input shape [B, C, L]")
        if x.shape[-1] != self.input_size:
            raise ValueError(f"Unexpected spatial input length {x.shape[-1]} != {self.input_size}")
        if x.dtype != self.pooling_weights.dtype:
            raise TypeError(f"Pooling input/buffer dtype mismatch: {x.dtype} vs {self.pooling_weights.dtype}")
        if x.device != self.pooling_weights.device:
            raise RuntimeError(f"Pooling input/buffer device mismatch: {x.device} vs {self.pooling_weights.device}")
        return torch.matmul(x, self.pooling_weights)


class HY03CommonBranchV11(nn.Module):
    """Approved common multiscale spatial branch with deterministic equivalent pooling (61,056 params)."""

    def __init__(self) -> None:
        super().__init__()
        self.stem_k3 = nn.Conv1d(1, 16, kernel_size=3, stride=1, padding=1, dilation=1, groups=1, bias=True, padding_mode="zeros")
        self.stem_k7 = nn.Conv1d(1, 16, kernel_size=7, stride=1, padding=3, dilation=1, groups=1, bias=True, padding_mode="zeros")
        self.stem_k15 = nn.Conv1d(1, 16, kernel_size=15, stride=1, padding=7, dilation=1, groups=1, bias=True, padding_mode="zeros")
        self.act = nn.GELU(approximate="none")
        self.enc_conv1 = nn.Conv1d(48, 64, kernel_size=5, stride=1, padding=2, dilation=1, groups=1, bias=True)
        self.maxpool = nn.MaxPool1d(kernel_size=2, stride=2, padding=0, dilation=1, ceil_mode=False, return_indices=False)
        self.enc_conv2 = nn.Conv1d(64, 64, kernel_size=3, stride=1, padding=1, dilation=1, groups=1, bias=True)
        self.adapool = FixedLengthAdaptiveAvgPool1d(input_size=250, output_size=8)
        self.flatten = nn.Flatten(start_dim=1)
        self.proj = nn.Linear(512, 64, bias=True)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h3 = self.act(self.stem_k3(x))
        h7 = self.act(self.stem_k7(x))
        h15 = self.act(self.stem_k15(x))
        h = torch.cat([h3, h7, h15], dim=1)
        h = self.act(self.enc_conv1(h))
        h = self.maxpool(h)
        h = self.act(self.enc_conv2(h))
        h = self.adapool(h)
        h = self.flatten(h)
        return self.act(self.proj(h))


class HY03SingleStreamCNNv11(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.branch = HY03CommonBranchV11()
        self.head_fc1 = nn.Linear(64, 32, bias=True)
        self.act = nn.GELU(approximate="none")
        self.head_out = nn.Linear(32, 1, bias=True)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.branch(x)
        return self.head_out(self.act(self.head_fc1(h)))


class HY03DualConcatCNNv11(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.raw_branch = HY03CommonBranchV11()
        self.snv_branch = HY03CommonBranchV11()
        self.head_fc1 = nn.Linear(128, 32, bias=True)
        self.act = nn.GELU(approximate="none")
        self.head_out = nn.Linear(32, 1, bias=True)

    def forward(self, x_raw: torch.Tensor, x_snv: torch.Tensor) -> torch.Tensor:
        h_raw = self.raw_branch(x_raw)
        h_snv = self.snv_branch(x_snv)
        return self.head_out(self.act(self.head_fc1(torch.cat([h_raw, h_snv], dim=1))))


class HY03DualGatedCNNv11(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.raw_branch = HY03CommonBranchV11()
        self.snv_branch = HY03CommonBranchV11()
        self.gate_proj = nn.Linear(128, 64, bias=True)
        self.sigmoid = nn.Sigmoid()
        self.head_fc1 = nn.Linear(64, 32, bias=True)
        self.act = nn.GELU(approximate="none")
        self.head_out = nn.Linear(32, 1, bias=True)

    def forward_with_gate(self, x_raw: torch.Tensor, x_snv: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        h_raw = self.raw_branch(x_raw)
        h_snv = self.snv_branch(x_snv)
        g = self.sigmoid(self.gate_proj(torch.cat([h_raw, h_snv], dim=1)))
        h_fused = g * h_raw + (1.0 - g) * h_snv
        return self.head_out(self.act(self.head_fc1(h_fused))), g

    def forward(self, x_raw: torch.Tensor, x_snv: torch.Tensor) -> torch.Tensor:
        pred, _ = self.forward_with_gate(x_raw, x_snv)
        return pred


def build_hy03_v11_model(variant_id: str) -> nn.Module:
    if variant_id not in HY03_VARIANT_SPECS:
        raise ValueError(f"Unauthorized HY03 variant: {variant_id}")
    mode = HY03_VARIANT_SPECS[variant_id]["stream_mode"]
    if mode in {"raw", "snv"}:
        model: nn.Module = HY03SingleStreamCNNv11()
    elif mode == "dual_concat":
        model = HY03DualConcatCNNv11()
    elif mode == "dual_gated":
        model = HY03DualGatedCNNv11()
    else:
        raise ValueError(f"Unsupported stream mode: {mode}")
    init_hy03_weights_explicit(model)
    n_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    if n_params != EXPECTED_PARAM_COUNTS[variant_id]:
        raise RuntimeError(f"Parameter count mismatch for {variant_id}: got {n_params}, expected {EXPECTED_PARAM_COUNTS[variant_id]}")
    return model


def trainable_state_sha256(model: nn.Module) -> str:
    h = hashlib.sha256()
    for name, p in sorted(model.named_parameters(), key=lambda kv: kv[0]):
        h.update(name.encode("utf-8"))
        h.update(p.detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest().upper()


def full_state_sha256(model: nn.Module) -> str:
    h = hashlib.sha256()
    sd = model.state_dict()
    for k in sorted(sd.keys()):
        h.update(k.encode("utf-8"))
        h.update(sd[k].detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest().upper()

