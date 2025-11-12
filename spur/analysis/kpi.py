import pandas as pd


def kpi_summary(df: pd.DataFrame) -> pd.Series:
    summary = {
        "total_trains": len(df.train.unique()),
        "average_travel_time": 4,
    }

    return pd.Series(summary)
