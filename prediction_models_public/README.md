# Prediction Models Public

This module provides conventional, runnable prediction baselines (excluding protected core model internals).

Included methods:
- Random Forest
- CNN-only baseline
- GRU-only baseline
- LSTM baseline
- Transformer baseline

Config file:
- `params_prediction_public.yaml`

Run examples:
- `python main.py --model rf --config params_prediction_public.yaml`
- `python main.py --model cnn --config params_prediction_public.yaml`
- `python main.py --model gru --config params_prediction_public.yaml`
- `python main.py --model lstm --config params_prediction_public.yaml`
- `python main.py --model transformer --config params_prediction_public.yaml`

Input/Output:
- Train/Test CSV paths are configured at `data.train_file` and `data.test_file`.
- Results are saved to `outputs/result_<model>.csv` and `outputs/metrics_<model>.csv`.
