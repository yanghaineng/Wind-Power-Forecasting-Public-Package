import numpy as np
import pandas as pd
import argparse
from pathlib import Path

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

import yaml

from sequence_baselines import CNNOnly, GRUOnly, LSTMBaseline, TransformerBaseline


def evaluate(y_true, y_pred, name):
    mse = mean_squared_error(y_true, y_pred)
    rmse = float(np.sqrt(mse))
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    print(f"[{name}] MSE={mse:.4f}, RMSE={rmse:.4f}, MAE={mae:.4f}, R2={r2:.4f}")
    return {"model": name, "MSE": float(mse), "RMSE": rmse, "MAE": float(mae), "R2": float(r2)}


def run_rf(train_df, test_df, features, target):
    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=16,
        min_samples_split=4,
        min_samples_leaf=2,
        random_state=33,
        n_jobs=-1,
    )
    model.fit(train_df[features], train_df[target])
    pred = model.predict(test_df[features])
    metrics = evaluate(test_df[target], pred, "RandomForest")
    return pred, metrics


def create_sequences(x, y, seq_length):
    xs, ys = [], []
    for i in range(len(x) - seq_length):
        xs.append(x[i:i + seq_length])
        ys.append(y[i + seq_length])
    return np.array(xs, dtype=np.float32), np.array(ys, dtype=np.float32)


def train_and_predict_seq(model_name, train_df, test_df, features, target, cfg):
    seq_cfg = cfg["sequence_models"]
    seq_length = int(seq_cfg["seq_length"])
    hidden_size = int(seq_cfg["hidden_size"])
    cnn_out_channels = int(seq_cfg["cnn_out_channels"])
    kernel_size = int(seq_cfg["kernel_size"])
    epochs = int(seq_cfg["epochs"])
    batch_size = int(seq_cfg["batch_size"])
    lr = float(seq_cfg["learning_rate"])
    dropout = float(seq_cfg["recurrent_dropout"])

    x_train = train_df[features].to_numpy(dtype=np.float32)
    y_train = train_df[target].to_numpy(dtype=np.float32)
    x_test = test_df[features].to_numpy(dtype=np.float32)
    y_test = test_df[target].to_numpy(dtype=np.float32)

    x_train_seq, y_train_seq = create_sequences(x_train, y_train, seq_length)
    x_test_seq, y_test_seq = create_sequences(x_test, y_test, seq_length)

    if len(x_train_seq) == 0 or len(x_test_seq) == 0:
        raise ValueError("dataset too small for configured seq_length")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    if model_name == "cnn":
        model = CNNOnly(in_dim=x_train_seq.shape[2], cnn_out_channels=cnn_out_channels, kernel_size=kernel_size, seq_len=seq_length)
    elif model_name == "gru":
        model = GRUOnly(in_dim=x_train_seq.shape[2], hidden_size=hidden_size, dropout=dropout)
    elif model_name == "lstm":
        model = LSTMBaseline(in_dim=x_train_seq.shape[2], hidden_size=hidden_size, dropout=dropout)
    elif model_name == "transformer":
        trans_cfg = cfg.get("transformer", {})
        model = TransformerBaseline(
            in_dim=x_train_seq.shape[2],
            d_model=int(trans_cfg.get("d_model", 64)),
            nhead=int(trans_cfg.get("nhead", 4)),
            num_layers=int(trans_cfg.get("num_layers", 2)),
            dim_feedforward=int(trans_cfg.get("dim_feedforward", 128)),
            dropout=float(trans_cfg.get("dropout", 0.2)),
        )
    else:
        raise ValueError("model must be one of: rf, cnn, gru, lstm, transformer")

    model = model.to(device)
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)

    train_ds = TensorDataset(torch.from_numpy(x_train_seq), torch.from_numpy(y_train_seq).unsqueeze(-1))
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)

    model.train()
    for epoch in range(epochs):
        last_loss = 0.0
        for xb, yb in train_loader:
            xb = xb.to(device)
            yb = yb.to(device)
            optimizer.zero_grad()
            pred = model(xb)
            loss = criterion(pred, yb)
            loss.backward()
            optimizer.step()
            last_loss = float(loss.item())
        print(f"[{model_name}] epoch={epoch + 1}/{epochs}, loss={last_loss:.6f}")

    model.eval()
    with torch.no_grad():
        pred = model(torch.from_numpy(x_test_seq).to(device)).cpu().numpy().reshape(-1)

    y_true = y_test_seq.reshape(-1)
    metrics = evaluate(y_true, pred, model_name.upper())
    return pred, y_true, metrics


def load_cfg(cfg_path: Path) -> dict:
    with cfg_path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    parser = argparse.ArgumentParser(description="Run prediction baseline models")
    parser.add_argument("--model", choices=["rf", "cnn", "gru", "lstm", "transformer"], required=True)
    parser.add_argument("--config", default="params_prediction_public.yaml")
    args = parser.parse_args()

    cfg = load_cfg(Path(args.config))
    data_cfg = cfg["data"]
    train_file = Path(data_cfg["train_file"])
    test_file = Path(data_cfg["test_file"])
    features = list(data_cfg["feature_cols"])
    target = data_cfg["target_col"]

    if not train_file.exists() or not test_file.exists():
        raise FileNotFoundError("train/test file not found, please check config paths")

    train_df = pd.read_csv(train_file)
    test_df = pd.read_csv(test_file)

    out_dir = Path("outputs")
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.model == "rf":
        pred, metrics = run_rf(train_df, test_df, features, target)
        y_true = test_df[target].to_numpy(dtype=np.float32)
    else:
        pred, y_true, metrics = train_and_predict_seq(args.model, train_df, test_df, features, target, cfg)

    result_df = pd.DataFrame({"actual": y_true[: len(pred)], "pred": pred})
    result_path = out_dir / f"result_{args.model}.csv"
    metric_path = out_dir / f"metrics_{args.model}.csv"
    result_df.to_csv(result_path, index=False, encoding="utf-8-sig")
    pd.DataFrame([metrics]).to_csv(metric_path, index=False, encoding="utf-8-sig")

    print(f"[OK] saved: {result_path}")
    print(f"[OK] saved: {metric_path}")


if __name__ == "__main__":
    main()
