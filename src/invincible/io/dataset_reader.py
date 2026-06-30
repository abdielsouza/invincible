from pathlib import Path
import pandas as pd

class DatasetReader:
    @staticmethod
    def read(path: str):
        extension = Path(path).suffix.lower()

        match extension:
            case ".csv":
                return pd.read_csv(path)
            
            case ".xlsx" | ".xls":
                return pd.read_excel(path)
            
            case ".parquet":
                return pd.read_parquet(path)
            
            case _:
                raise ValueError("file format not supported")