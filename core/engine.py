# connecting - takes data from datasink(calling )function,and takes fucntions from analytics 
from core.contracts import DataSink
from core import analytics

class TransformationEngine:
    def __init__(self, sink: DataSink, config: dict):
        self.sink = sink
        self.config = config

    def execute(self, raw_data):
        # 1. Clean / transform if needed
        data = raw_data

        # 2. Call analytics functions
        results = {
            "top_10": analytics.top_10_by_gdp(
                data,
                self.config["continent"],
                self.config["year"]
            )
        }

        # 3. Send results to output
        self.sink.write(results) 