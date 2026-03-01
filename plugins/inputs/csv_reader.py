import pandas as pd
from core.contracts import PipelineService

class CSVReader:
    def __init__(self, service: PipelineService):
        self.service = service

    def read(self, file_path: str) -> None:
        try:
            df = pd.read_csv(file_path)
            if df.empty:
                raise ValueError("The CSV file is completely empty.")
            # exccution
            self.service.execute(df.to_dict(orient="records"))
        except FileNotFoundError:
            print(f"INPUT ERROR: Data file not found at {file_path}")
        except pd.errors.EmptyDataError:
            print(f"INPUT ERROR: The CSV file at {file_path} is empty or unreadable.")
        except Exception as e:
            print(f"INPUT ERROR: Failed to read CSV. Details: {e}")