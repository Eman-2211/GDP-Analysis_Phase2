from plugins.inputs.csv_reader import CSVReader
from plugins.inputs.json_reader import JSONReader
from plugins.outputs.console_writer import ConsoleWriter 
from plugins.outputs.chart_writer import ChartOutput

import json
from core.engine import TransformationEngine
from plugins.outputs.console_writer import ConsoleWriter 

INPUT_DRIVERS = {"json": JSONReader, "csv": CSVReader}
OUTPUT_DRIVERS = {"console": ConsoleWriter , "chart" : ChartOutput }

def bootstrap():
    with open('config.json', 'r') as f:
        config = json.load(f)

    # Instantiate Sink
    out_type = config['output']['type']
    sink = OUTPUT_DRIVERS[out_type]()

    # Instantiate Engine with Sink injected
    engine = TransformationEngine(sink=sink, config=config)

    # Instantiate Source with Engine injected
    in_type = config['input']['type']
    in_path = config['input']['path']
    source = INPUT_DRIVERS[in_type](service=engine)

    # Fire the execution
    source.read(in_path)

if __name__ == "__main__":
    bootstrap()
