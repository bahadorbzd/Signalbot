import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import RobustScaler
from tensorflow.keras.models import load_model as keras_load_model
import warnings
warnings.filterwarnings('ignore')

def get_repo_root(current_file: str, levels_up=0) -> Path:
    return Path(current_file).resolve().parents[levels_up]

REPO_ROOT = get_repo_root(__file__)
model = keras_load_model(REPO_ROOT / "lstm_forecast_model.keras")
model.load_weights(REPO_ROOT / "lstm_forecast_model.h5")

def interpolate_missing_values(df: pd.DataFrame, method='linear') -> pd.DataFrame:
    df = df.copy()
    if df.isnull().values.any():
        print("Missing values detected. Interpolating...")
        df = df.interpolate(method=method, limit_direction='both')
    else:
        print("No missing values found.")
    return df


def preprocess_volume_amount(df: pd.DataFrame):
    df = df.copy()

    df['volume_log'] = np.log1p(pd.to_numeric(df['volume'], errors='coerce'))
    df['amount_log'] = np.log1p(pd.to_numeric(df['amount'], errors='coerce'))
    df['close_price_log'] = np.log1p(pd.to_numeric(df['close_price'], errors='coerce'))

    scaler_vol_amt = RobustScaler()
    df[['volume_scaled', 'amount_scaled']] = scaler_vol_amt.fit_transform(
        df[['volume_log', 'amount_log']]
    )

    scaler_close_price = RobustScaler()
    df[['close_price_scaled']] = scaler_close_price.fit_transform(
        df[['close_price_log']]
    )

    return df, scaler_vol_amt, scaler_close_price


def predict_unscaled_close_price(df_raw):
    df_proc, _, scaler_close_price = preprocess_volume_amount(df_raw)
    feature_cols = ["close_price_scaled", "volume_scaled", "amount_scaled"]
    input_seq = df_proc[feature_cols].tail(20).values
    X_input = np.expand_dims(input_seq, axis=0)


    y_pred_scaled = model.predict(X_input)
    y_pred_log = scaler_close_price.inverse_transform(y_pred_scaled.reshape(-1, 1))
    y_pred_unscaled = np.expm1(y_pred_log)
    return y_pred_unscaled.flatten()