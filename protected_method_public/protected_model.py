"""Protected method architecture (public skeleton, non-runnable core)."""

from dataclasses import dataclass

import torch
import torch.nn as nn


class ProtectedCoreMissingError(RuntimeError):
    pass


@dataclass
class ProtectedConfig:
    input_dim: int = 13
    hidden_dim: int = 64
    seq_length: int = 24


class PreprocessInterface(nn.Module):
    """Public preprocessing interface; proprietary logic removed."""

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise ProtectedCoreMissingError(
            "Protected preprocessing core is not included in the public package."
        )


class TemporalBackboneInterface(nn.Module):
    """Public temporal backbone interface; proprietary logic removed."""

    def __init__(self, cfg: ProtectedConfig):
        super().__init__()
        self.input_proj = nn.Linear(cfg.input_dim, cfg.hidden_dim)
        self.output_proj = nn.Linear(cfg.hidden_dim, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        _ = self.input_proj(x)
        raise ProtectedCoreMissingError(
            "Protected temporal backbone core is not included in the public package."
        )


class ProtectedMethodModel(nn.Module):
    """
    Public, inspectable high-level structure:
    1) preprocess interface
    2) temporal backbone interface
    3) regression head interface

    Note: core internals are intentionally unavailable.
    """

    def __init__(self, cfg: ProtectedConfig):
        super().__init__()
        self.cfg = cfg
        self.preprocess = PreprocessInterface()
        self.backbone = TemporalBackboneInterface(cfg)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.preprocess(x)
        x = self.backbone(x)
        return x
