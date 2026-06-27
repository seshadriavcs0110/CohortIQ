import pandas as pd

from config import EXCEL_FILES


class ExcelIngestion:

    def __init__(self):

        self.dataframes = {}

    def load_excel(self):

        for name, file in EXCEL_FILES.items():

            print(f"Loading {file}")

            df = pd.read_excel(file)

            self.dataframes[name] = df

            print(f"{name} loaded successfully")

            print(df.shape)

        return self.dataframes