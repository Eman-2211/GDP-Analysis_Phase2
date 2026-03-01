import json
from core.contracts import PipelineService

class JSONReader:
    def __init__(self, service: PipelineService):
        self.service = service

    def read(self, file_path: str) -> None:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            
           
            if not data:
                raise ValueError("The JSON file is completely empty.")
            
            
            if not isinstance(data, list):
                raise ValueError("The JSON data must be a list of dictionaries.")
                
           
            self.service.execute(data)
            
        except FileNotFoundError:
            print(f"INPUT ERROR: Data file not found at {file_path}")
        except json.JSONDecodeError as e:
            print(f"INPUT ERROR: The JSON file at {file_path} is invalid or corrupted. Details: {e}")
        except Exception as e:
            print(f"INPUT ERROR: Failed to read JSON. Details: {e}")