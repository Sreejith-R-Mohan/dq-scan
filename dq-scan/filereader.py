# imports
import pandas as pd
from pathlib import Path 

class FileReader:
    def __init__(self,filename:str):
        path = Path(filename)
        if not path.is_file():
            raise FileNotFoundError(f"File not found: {path}")
        self.filename = path

    def read(self):
        suffix = self.filename.suffix.lower();

        if suffix == '.csv':
            df = pd.read_csv(self.filename)
        elif suffix == '.xlsx':
            df = pd.read_excel(self.filename)
        # Will add more file types:
        else:
            raise ValueError("Unsupported file type. Only .csv and .xlsx are allowed")
        
        if df.empty:
            raise ValueError('DataFrame is empty')
        else:
            return df

    def _read_csv(self,filename):
        return pd.read_csv(filename)

    def _read_xlsx(self,filename):
        return pd.read_excel(filename)
    