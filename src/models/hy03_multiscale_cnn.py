"""HY03 Dual-Stream Multiscale 1D-CNN architectures (D-018C, D-018D, D-018F)."""

from __future__ import annotations

import hashlib
import math
from typing import Dict, Tuple

import torch
import torch.nn as nn

HY03_VARIANT_SPECS: Dict[str, Dict[str, str]] = {
    "HY03-V01": {"architecture_id": "HY03_SINGLE_RAW", "stream_mode": "raw", "augmentation_code": "AU00"},
    "HY03-V02": {"architecture_id": "HY03_SINGLE_RAW", "stream_mode": "raw", "augmentation_code": "AU04"},
    "HY03-V03": {"architecture_id": "HY03_SINGLE_SNV", "stream_mode": "snv", "augmentation_code": "AU04"},
    "HY03-V04": {"architecture_id": "HY03_DUAL_CONCAT", "stream_mode": "dual_concat", "augmentation_code": "AU00"},
    "HY03-V05": {"architecture_id": "HY03_DUAL_CONCAT", "stream_mode": "dual_concat", "augmentation_code": "AU04"},
    "HY03-V06": {"architecture_id": "HY03_DUAL_GATED", "stream_mode": "dual_gated", "augmentation_code": "AU04"},
}

EXPECTED_PARAM_COUNTS: Dict[str, int] = {
    "HY03-V01": 63169,
    "HY03-V02": 63169,
    "HY03-V03": 63169,
    "HY03-V04": 126273,
    "HY03-V05": 126273,
    "HY03-V06": 132481,
}


def init_hy03_weights_explicit(module: nn.Module) -> None:
    """Apply explicit PyTorch-equivalent Kaiming uniform weights and fan-in uniform bias (D-018F)."""
    for m in module.modules():
        if isinstance(m, (nn.Conv1d, nn.Linear)):
            nn.init.kaiming_uniform_(m.weight, a=math.sqrt(5), mode="fan_in", nonlinearity="leaky_relu")
            if m.bias is not None:
                fan_in, _ = nn.init._calculate_fan_in_and_fan_out(m.weight)
                bound = 1.0 / math.sqrt(fan_in) if fan_in > 0 else 0.0
                nn.init.uniform_(m.bias, -bound, bound)


class HY03CommonBranch(nn.Module):
    """Approved common multiscale spatial branch (exact 61,056 trainable parameters)."""

    def __init__(self) -> None:
        super().__init__()
        self.stem_k3 = nn.Conv1d(1, 16, kernel_size=3, stride=1, padding=1, dilation=1, groups=1, bias=True, padding_mode="zeros")
        self.stem_k7 = nn.Conv1d(1, 16, kernel_size=7, stride=1, padding=3, dilation=1, groups=1, bias=True, padding_mode="zeros")
        self.stem_k15 = nn.Conv1d(1, 16, kernel_size=15, stride=1, padding=7, dilation=1, groups=1, bias=True, padding_mode="zeros")
        self.act = nn.GELU(approximate="none")
        self.enc_conv1 = nn.Conv1d(48, 64, kernel_size=5, stride=1, padding=2, dilation=1, groups=1, bias=True)
        self.maxpool = nn.MaxPool1d(kernel_size=2, stride=2, padding=0, dilation=1, ceil_mode=False, return_indices=False)
        self.enc_conv2 = nn.Conv1d(64, 64, kernel_size=3, stride=1, padding=1, dilation=1, groups=1, bias=True)
        self.adapool = nn.AdaptiveAvgPool1d(output_size=8)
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


class HY03SingleStreamCNN(nn.Module):
    """Single-stream multiscale CNN (63,169 trainable parameters)."""

    def __init__(self) -> None:
        super().__init__()
        self.branch = HY03CommonBranch()
        self.head_fc1 = nn.Linear(64, 32, bias=True)
        self.act = nn.GELU(approximate="none")
        self.head_out = nn.Linear(32, 1, bias=True)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.branch(x)
        return self.head_out(self.act(self.head_fc1(h)))


class HY03DualConcatCNN(nn.Module):
    """Dual-stream concatenation multiscale CNN (126,273 trainable parameters)."""

    def __init__(self) -> None:
        super().__init__()
        self.raw_branch = HY03CommonBranch()
        self.snv_branch = HY03CommonBranch()
        self.head_fc1 = nn.Linear(128, 32, bias=True)
        self.act = nn.GELU(approximate="none")
        self.head_out = nn.Linear(32, 1, bias=True)

    def forward(self, x_raw: torch.Tensor, x_snv: torch.Tensor) -> torch.Tensor:
        h_raw = self.raw_branch(x_raw)
        h_snv = self.snv_branch(x_snv)
        h_cat = torch.cat([h_raw, h_snv], dim=1)
        return self.head_out(self.act(self.head_fc1(h_cat)))


class HY03DualGatedCNN(nn.Module):
    """Dual-stream feature-wise gated multiscale CNN (132,481 trainable parameters)."""

    def __init__(self) -> None:
        super().__init__()
        self.raw_branch = HY03CommonBranch()
        self.snv_branch = HY03CommonBranch()
        self.gate_proj = nn.Linear(128, 64, bias=True)
        self.sigmoid = nn.Sigmoid()
        self.head_fc1 = nn.Linear(64, 32, bias=True)
        self.act = nn.GELU(approximate="none")
        self.head_out = nn.Linear(32, 1, bias=True)

    def forward_with_gate(self, x_raw: torch.Tensor, x_snv: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        h_raw = self.raw_branch(x_raw)
        h_snv = self.snv_branch(x_snv)
        h_cat = torch.cat([h_raw, h_snv], dim=1)
        g = self.sigmoid(self.gate_proj(h_cat))
        h_fused = g * h_raw + (1.0 - g) * h_snv
        pred = self.head_out(self.act(self.head_fc1(h_fused)))
        return pred, g

    def forward(self, x_raw: torch.Tensor, x_snv: torch.Tensor) -> torch.Tensor:
        pred, _ = self.forward_with_gate(x_raw, x_snv)
        return pred


def build_hy03_model(variant_id: str) -> nn.Module:
    if variant_id not in HY03_VARIANT_SPECS:
        raise ValueError(f"Unauthorized HY03 variant: {variant_id}")
    mode = HY03_VARIANT_SPECS[variant_id]["stream_mode"]
    if mode in {"raw", "snv"}:
        model: nn.Module = HY03SingleStreamCNN()
    elif mode == "dual_concat":
        model = HY03DualConcatCNN()
    elif mode == "dual_gated":
        model = HY03DualGatedCNN()
    else:
        raise ValueError(f"Unsupported stream mode: {mode}")
    init_hy03_weights_explicit(model)
    n_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    if n_params != EXPECTED_PARAM_COUNTS[variant_id]:
        raise RuntimeError(f"Parameter count mismatch for {variant_id}: got {n_params}, expected {EXPECTED_PARAM_COUNTS[variant_id]}")
    return model


def model_state_sha256(model: nn.Module) -> str:
    h = hashlib.sha256()
    sd = model.state_dict()
    for k in sorted(sd.keys()):
        h.update(k.encode("utf-8"))
        h.update(sd[k].detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest().upper()
