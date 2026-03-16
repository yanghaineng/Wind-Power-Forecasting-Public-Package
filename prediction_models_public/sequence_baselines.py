import torch
import torch.nn as nn


class CNNOnly(nn.Module):
    def __init__(self, in_dim, cnn_out_channels=32, kernel_size=3, seq_len=24):
        super().__init__()
        self.conv = nn.Conv1d(in_channels=in_dim, out_channels=cnn_out_channels, kernel_size=kernel_size, padding=1)
        self.fc = nn.Linear(cnn_out_channels * seq_len, 1)

    def forward(self, x):
        x = x.permute(0, 2, 1)
        x = torch.relu(self.conv(x))
        x = x.flatten(start_dim=1)
        return self.fc(x)


class GRUOnly(nn.Module):
    def __init__(self, in_dim, hidden_size=64, dropout=0.2):
        super().__init__()
        self.gru = nn.GRU(in_dim, hidden_size, num_layers=2, batch_first=True, dropout=dropout)
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x):
        _, h = self.gru(x)
        return self.fc(h[-1])


class LSTMBaseline(nn.Module):
    def __init__(self, in_dim, hidden_size=64, dropout=0.2):
        super().__init__()
        self.lstm = nn.LSTM(in_dim, hidden_size, num_layers=2, batch_first=True, dropout=dropout)
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x):
        _, (h, _) = self.lstm(x)
        return self.fc(h[-1])


class TransformerBaseline(nn.Module):
    def __init__(self, in_dim, d_model=64, nhead=4, num_layers=2, dim_feedforward=128, dropout=0.2):
        super().__init__()
        # Ensure d_model is divisible by nhead
        if d_model % nhead != 0:
            d_model = d_model + (nhead - d_model % nhead)
        self.input_fc = nn.Linear(in_dim, d_model)
        self.transformer = nn.Transformer(
            d_model=d_model,
            nhead=nhead,
            num_encoder_layers=num_layers,
            num_decoder_layers=num_layers,
            dim_feedforward=dim_feedforward,
            dropout=dropout,
            batch_first=True,
        )
        self.fc = nn.Linear(d_model, 1)

    def forward(self, x):
        x = self.input_fc(x)
        x = self.transformer(x, x)
        return self.fc(x[:, -1, :])
