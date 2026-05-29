import os
import pandas as pd


def save_csv(rows: list[dict], file_path: str) -> None:
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    dataframe = pd.DataFrame(rows)
    dataframe.to_csv(file_path, index=False)
