# Data Schema and File Placement

This public package does not redistribute the proprietary wind-farm data used in the submitted manuscript. To run the public baseline scripts, place user-owned or public wind-power data files under a local `data/` folder.

## Expected files

The default configuration files refer to the following local paths:

- `data/raw_power.csv`
- `data/train_raw.csv`
- `data/train_processed.csv`
- `data/test_public.csv`

The exact filenames can be changed in the corresponding YAML configuration files.

## Minimum columns

For the public baseline scripts, the following columns are expected by default:

| Column | Meaning | Used by |
|---|---|---|
| `Wspd` | Wind speed | Cleaning and forecasting baselines |
| `Wdir` | Wind direction | Forecasting baselines |
| `Etmp` | Environmental temperature | Forecasting baselines |
| `Patv` | Active power / target wind power | Cleaning and forecasting baselines |

Users may rename the columns by editing:

- `cleaning_models_public/params_cleaning_public.yaml`
- `prediction_models_public/params_prediction_public.yaml`
- `baseline_models_public/params_baselines_public.yaml`

## Time-series split policy

For time-series forecasting, data should be split in chronological order. Random shuffling before the train/validation/test split is not recommended because it can leak future information into model development.

The manuscript experiments used chronological splitting and sliding-window sample construction. This public package exposes the data protocol and public baseline interfaces, while the claim-critical protected-method internals are not released during the patent application process.
