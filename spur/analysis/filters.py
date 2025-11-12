import pandas as pd

STATION_COMPONENTS = ["MultiTrackStation", "SimpleStation"]


def stations_only(df: pd.DataFrame) -> pd.DataFrame:
    df = df[df.time > 0]
    return df[df.component_type.isin(STATION_COMPONENTS)]
