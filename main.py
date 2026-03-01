import json
import os
import sys
from core.engine import TransformationEngine
from plugins.inputs.csv_reader import CSVReader
from plugins.inputs.json_reader import JSONReader
from plugins.outputs.console_writer import ConsoleWriter
from plugins.outputs.chart_writer import GraphicsChartWriter

INPUT_DRIVERS = {"json": JSONReader, "csv": CSVReader}
OUTPUT_DRIVERS = {
    "console": ConsoleWriter, 
    "chart": GraphicsChartWriter
}
def bootstrap():

    base_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(base_dir, 'config.json')

    # config.json reading
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
    except FileNotFoundError:
        print(f"CRITICAL ERROR: config.json not found at {config_path}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"CRITICAL ERROR: config.json is completely invalid. Check your syntax. ({e})")
        sys.exit(1)

    try:
       
        out_type = config.get('output', {}).get('type')
        if out_type not in OUTPUT_DRIVERS:
            raise ValueError(f"Output type '{out_type}' is not registered in OUTPUT_DRIVERS.")
        # output object creation
        sink = OUTPUT_DRIVERS[out_type]()
      
        engine = TransformationEngine(sink=sink, config=config)
       
        in_type = config.get('input', {}).get('type')
        if in_type not in INPUT_DRIVERS:
            raise ValueError(f"Input type '{in_type}' is not registered in INPUT_DRIVERS.")
        
        raw_in_path = config['input'].get('path')
        if not raw_in_path:
            raise ValueError("No input 'path' specified in config.json.")
            
        absolute_in_path = os.path.join(base_dir, raw_in_path) 
        # input object
        source = INPUT_DRIVERS[in_type](service=engine)

        source.read(absolute_in_path)

    except KeyError as e:
        print(f"CONFIGURATION ERROR: Missing required configuration key: {e}")
    except ValueError as e:
        print(f"INITIALIZATION ERROR: {e}")
    except Exception as e:
        print(f"UNEXPECTED ERROR during bootstrap: {e}")

if __name__ == "__main__":
    bootstrap()