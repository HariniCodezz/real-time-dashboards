import numpy as np

def detect_anomaly(df):

    if len(df) < 10:
        return False

    prices = df["price"].values

    mean = np.mean(prices)
    std = np.std(prices)

    latest = prices[-1]

    # 2 standard deviation rule
    if abs(latest - mean) > 2 * std:
        return True

    return False