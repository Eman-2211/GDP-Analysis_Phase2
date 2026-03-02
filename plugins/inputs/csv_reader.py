import pandas as pd
from core.contracts import PipelineService

class CSVReader:
    def __init__(self, service: PipelineService):
        self.service = service

    def read(self, file_path: str) -> None:
        df = pd.read_csv(file_path)
        self.service.execute(df.to_dict(orient="records"))

 