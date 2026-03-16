# Cleaning Models Public

This module provides conventional, runnable cleaning baseline implementations.

Included methods:
- IQR-based filtering
- Density threshold filtering
- One-class SVM filtering

Config file:
- `params_cleaning_public.yaml`

Run examples:
- `python main.py --method iqr --config params_cleaning_public.yaml`
- `python main.py --method density --config params_cleaning_public.yaml`
- `python main.py --method svm --config params_cleaning_public.yaml`

Input/Output:
- Input CSV path is configured at `data.input_file` in `params_cleaning_public.yaml`.
- Output files are saved to `outputs/cleaned_<method>.csv`.
