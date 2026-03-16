"""Protected training entry: inspectable structure, non-runnable core."""

import torch

from guard import require_release_token
from protected_model import ProtectedConfig, ProtectedMethodModel, ProtectedCoreMissingError


def train():
    # Layer 1: access guard blocks public direct execution.
    require_release_token()

    # Layer 2: structure is visible for transparency.
    cfg = ProtectedConfig()
    model = ProtectedMethodModel(cfg)
    print("[Protected] model structure loaded:", model.__class__.__name__)

    # Layer 3: protected core is intentionally missing, so training cannot proceed.
    sample = torch.randn(2, cfg.seq_length, cfg.input_dim)
    try:
        _ = model(sample)
    except ProtectedCoreMissingError as exc:
        raise RuntimeError(
            "Protected core is unavailable in public package. Training is intentionally disabled."
        ) from exc
