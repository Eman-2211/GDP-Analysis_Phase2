import matplotlib.pyplot as plt
from typing import Dict, Any

class ChartOutput:
    """
    Concrete implementation of the DataSink protocol.
    We do not need to inherit from a base class. We just need 
    to provide the exact `write` method signature the Core expects.
    """
    def write(self, results: Dict[str, Any]) -> None:
        print("SINK: Initializing chart output...")

        # The engine passes a dictionary of task results. 
        # Example: {"Fastest Growing Continent": "Asia", "Average Gdp By Continent": {...}}
        for task_name, data in results.items():
            
            # Matplotlib works best with dictionary outputs (Key = X, Value = Y)
            if isinstance(data, dict):
                x = [str(k) for k in data.keys()]
                y = list(data.values())

                plt.figure(figsize=(10, 6))
                plt.bar(x, y, color='#4C72B0')
                plt.xticks(rotation=45, ha="right")
                plt.title(f"GDP Analysis: {task_name}")
                plt.ylabel("GDP Value")
                plt.xlabel("Categories")
                
                # Automatically adjusts subplots to fit into the figure area
                plt.tight_layout() 
                plt.show()
                
            # Handle tasks that return a list (e.g., top_10_by_gdp)
            elif isinstance(data, list):
                print(f"\n[Chart Output] Task '{task_name}' returned a list. Cannot plot without Y-values.")
                print(f"Data: {data}")
                
            # Handle tasks that return a single string/number (e.g., fastest_growing_continent)
            else:
                print(f"\n[Chart Output] Task '{task_name}' Result: {data}")
                print("(Single values cannot be plotted on a bar chart)")