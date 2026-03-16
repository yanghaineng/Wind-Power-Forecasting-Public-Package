# Wind Power Forecasting Public Package

This repository is a public release for reproducibility and verification.

## What is included

1. Reproducibility manifest (dataset protocol, seeds, metric definitions).
2. Parameter files for protected and baseline pipelines.
3. Public inference/evaluation entry points.
4. Protected method structure interface (inspectable) with execution-guarded core internals.
5. Conventional runnable code for cleaning baselines and general prediction baselines.

## Folder structure

- `protected_method_public/`: protected pipeline public interface.
- `baseline_models_public/`: baseline pipeline scripts and parameters.
- `cleaning_models_public/`: conventional cleaning baseline implementations.
- `prediction_models_public/`: conventional prediction implementations.
- `scripts/`: packaging and checksum tools.
- `PUBLIC_RELEASE_NOTICE.md`: IP and release scope notice.
- `reproducibility_manifest.json`: reproducibility checklist.

## Release policy

- Public: data protocol, model interfaces, hyperparameters, inference/evaluation workflows, cleaning baselines, and prediction baselines.
- Deferred: only claim-critical internals of the protected method.
- Optional: binary-only verification artifacts (without source internals).
