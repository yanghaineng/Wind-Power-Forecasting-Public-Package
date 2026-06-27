# Wind Power Forecasting Public Package

This repository is a public release for reproducibility and verification.

## What is included

1. Reproducibility manifest (dataset protocol, seeds, metric definitions).
2. Parameter files for protected and baseline pipelines.
3. Public inference/evaluation entry points.
4. Protected method structure interface (inspectable) with execution-guarded core internals.
5. Conventional runnable code for cleaning baselines and general prediction baselines.
6. Data schema, dependency list, and reviewer code-availability note.

## Folder structure

- `protected_method_public/`: protected pipeline public interface.
- `baseline_models_public/`: baseline pipeline scripts and parameters.
- `cleaning_models_public/`: conventional cleaning baseline implementations.
- `prediction_models_public/`: conventional prediction implementations.
- `scripts/`: packaging and checksum tools.
- `PUBLIC_RELEASE_NOTICE.md`: IP and release scope notice.
- `DATA_SCHEMA.md`: expected public data format and local file placement.
- `REVIEWER_CODE_AVAILABILITY_NOTE.md`: reviewer-facing release-scope note.
- `requirements.txt`: Python dependency list for public scripts.
- `reproducibility_manifest.json`: reproducibility checklist.

## Release policy

- Public: data protocol, model interfaces, hyperparameters, inference/evaluation workflows, cleaning baselines, and prediction baselines.
- Deferred: only claim-critical internals of the protected method.
- Optional: binary-only verification artifacts (without source internals).

## Quick start

```bash
pip install -r requirements.txt
python main.py
python cleaning_models_public/main.py --method iqr
python prediction_models_public/main.py --model rf
```

Before running the baseline scripts, place compatible user-owned or public data files under `data/` or edit the YAML configuration files to point to local data paths. See `DATA_SCHEMA.md` for the expected columns.

## Patent-protection note

The protected method folder intentionally exposes only public interfaces and guarded entry points. Claim-critical source internals are not released during the patent application process. The public package is therefore intended for reviewer inspection of the experimental protocol, parameters, baseline code, and data requirements, while avoiding premature disclosure of protected technical claims.
