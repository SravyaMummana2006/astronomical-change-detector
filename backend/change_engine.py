import pandas as pd
import numpy as np


def load_data(file_path):
    return pd.read_csv(file_path)


def compute_brightness_change(df):
    df = df.sort_values(["object_id", "observation_date"])

    df["previous_brightness"] = df.groupby("object_id")["brightness"].shift(1)

    df["brightness_change"] = (
        df["brightness"] - df["previous_brightness"]
    )

    df["percent_change"] = (
        df["brightness_change"] / df["previous_brightness"]
    ) * 100

    return df


def flag_significant_changes(df, threshold=10):
    df["significant"] = df["percent_change"].abs() > threshold
    return df


def compute_confidence(df, epsilon=1e-6):
    if "noise_level" not in df.columns:
        df["noise_level"] = 1

    df["confidence_score"] = (
        df["brightness_change"].abs() /
        (df["noise_level"] + epsilon)
    )

    conditions = [
        df["confidence_score"] > 5,
        df["confidence_score"] > 2
    ]

    choices = ["High", "Medium"]

    df["confidence_level"] = np.select(
        conditions,
        choices,
        default="Low"
    )

    return df


def generate_explanation(df):
    explanations = []

    for _, row in df.iterrows():
        if pd.isna(row["brightness_change"]):
            explanations.append("Initial observation")
        elif row["brightness_change"] > 0:
            explanations.append("Sudden spike")
        elif row["brightness_change"] < 0:
            explanations.append("Gradual decrease")
        else:
            explanations.append("No change")

    df["explanation"] = explanations
    return df
