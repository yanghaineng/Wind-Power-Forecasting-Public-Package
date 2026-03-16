import numpy as np
import pandas as pd
from sklearn.svm import OneClassSVM
import argparse
from pathlib import Path

import yaml


def iqr_clean(df, col, k=1.5):
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    low = q1 - k * iqr
    high = q3 + k * iqr
    return df[(df[col] >= low) & (df[col] <= high)].copy()


def density_clean(df, col, bins=40, min_bin_count=5):
    values = df[col].to_numpy()
    hist, edges = np.histogram(values, bins=bins)
    idx = np.digitize(values, edges[1:-1], right=False)
    keep = np.array([hist[min(i, len(hist) - 1)] >= min_bin_count for i in idx])
    return df[keep].copy()


def svm_clean(df, cols):
    model = OneClassSVM(kernel="rbf", nu=0.05, gamma="scale")
    x = df[cols].to_numpy()
    y = model.fit_predict(x)
    return df[y == 1].copy()


def load_cfg(cfg_path: Path) -> dict:
    with cfg_path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def resolve_cols(df: pd.DataFrame, wind_col: str, power_col: str):
    if wind_col not in df.columns:
        raise ValueError(f"missing wind column: {wind_col}")
    if power_col not in df.columns:
        raise ValueError(f"missing power column: {power_col}")
    return wind_col, power_col


def run(method: str, cfg: dict) -> None:
    data_cfg = cfg["data"]
    input_file = Path(data_cfg["input_file"])
    if not input_file.exists():
        raise FileNotFoundError(f"input not found: {input_file}")

    df = pd.read_csv(input_file)
    wind_col, power_col = resolve_cols(df, data_cfg["wind_col"], data_cfg["power_col"])

    if method == "iqr":
        out_df = iqr_clean(df, power_col, k=float(cfg["iqr"]["k"]))
    elif method == "density":
        out_df = density_clean(
            df,
            power_col,
            bins=int(cfg["density"]["bins"]),
            min_bin_count=int(cfg["density"]["min_bin_count"]),
        )
    elif method == "svm":
        out_df = svm_clean(df, [wind_col, power_col])
    else:
        raise ValueError("method must be one of: iqr, density, svm")

    out_dir = Path("outputs")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"cleaned_{method}.csv"
    out_df.to_csv(out_file, index=False, encoding="utf-8-sig")

    kept = len(out_df)
    total = len(df)
    removed = total - kept
    print(f"[cleaning:{method}] total={total}, kept={kept}, removed={removed}")
    print(f"[OK] saved: {out_file}")


def main():
    parser = argparse.ArgumentParser(description="Run cleaning baseline models")
    parser.add_argument("--method", choices=["iqr", "density", "svm"], required=True)
    parser.add_argument("--config", default="params_cleaning_public.yaml")
    args = parser.parse_args()

    cfg = load_cfg(Path(args.config))
    run(args.method, cfg)


if __name__ == "__main__":
    main()
