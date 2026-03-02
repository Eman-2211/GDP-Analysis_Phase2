from typing import Dict, Any
from core.contracts import DataSink

class ConsoleWriter(DataSink):
    """
    Console output plugin.git 
    Implements the DataSink protocol by providing write(results: Dict[str, Any]).
    """

    def write(self, results: Dict[str, Any]) -> None:
        print("\n" + "=" * 50)
        print(" GDP ANALYTICS RESULTS ".center(50, "="))
        print("=" * 50 + "\n")

        for key, value in results.items():
            print(f"--- {key} ---")

            if isinstance(value, list) and value:
                for item in value:
                    print(item)
            elif isinstance(value, dict) and value:
                for subkey, subval in value.items():
                    print(f"{subkey}: {subval}")
            elif not value:  # Catches empty lists, dicts, or None
                print("No data available.")
            else:
                print(value)

            print()  # Extra line for readability