import pandas as pd


def analyze(items: list[dict]) -> float:
    df = pd.DataFrame(items)
    return df["value"].mean()
