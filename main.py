import json
from core.engine import TransformationEngine
from plugins.inputs.json_reader import JsonReader
from plugins.outputs.console_writer import ConsoleWriter


def main():
    with open("config.json") as f:
        config = json.load(f)

    sink = ConsoleWriter()
    engine = TransformationEngine(sink, config)
    reader = JsonReader(engine)

    reader.read("data/gdp_data.json")


if __name__ == "__main__":
    main()