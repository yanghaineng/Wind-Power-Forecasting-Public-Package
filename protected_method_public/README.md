# Protected Method (Public Version)

This folder contains the generic public interface and reproducibility parameters for the protected method.

## Included

- `main.py`: main entry.
- `train.py`: training entry with protected guard.
- `infer.py`: inference entry with protected guard.
- `evaluate.py`: evaluation entry with protected guard.
- `protected_model.py`: high-level architecture skeleton (inspectable).
- `guard.py`: execution guard (token check).
- `params_protected_public.yaml`: hyperparameters and protocol settings.

## Notes

- High-level method structure is visible for transparency.
- Core algorithmic internals are intentionally unavailable in this public release.
- Public users cannot run end-to-end protected training or inference from this folder.
