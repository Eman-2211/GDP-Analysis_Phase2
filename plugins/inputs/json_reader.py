import json

class JsonReader:
    def __init__(self, service):
        self.service = service

    def read(self, file_path):
        with open(file_path, "r") as f:
            data = json.load(f)

        self.service.execute(data)