import json
from core.contracts import PipelineService

class JSONReader:
    def __init__(self, service: PipelineService):
        self.service = service

    def read(self, file_path: str) -> None:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.service.execute(data)