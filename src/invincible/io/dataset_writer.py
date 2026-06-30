from pathlib import Path
import pandas as pd

class DatasetWriter:
    @staticmethod
    def write(df: pd.DataFrame, path: str):
        extension = Path(path).suffix.lower()

        match extension:
            case ".csv":
                df.to_csv(path, index=False)
            
            case ".xlsx" | ".xls":
                df.to_excel(path, index=False)
            
            case ".parquet":
                df.to_parquet(path, index=False)
            
            case _:
                raise ValueError("file format not supported")