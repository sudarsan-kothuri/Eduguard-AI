import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def preprocess_data(df):
    df = df.dropna()

    X = df.drop("dropout", axis=1)
    y = df["dropout"]

    return X, y