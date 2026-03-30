# data.py
import pandas as pd
import numpy as np

def generate_data():
    time = pd.date_range("2024-01-01", periods=100)
    actual = np.sin(np.linspace(0, 10, 100))
    predicted = actual + np.random.normal(0, 0.2, 100)

    return pd.DataFrame({
        "time": time,
        "actual": actual,
        "predicted": predicted
    })