import matplotlib.pyplot as plt
from typing import Dict, Any
from core.contracts import DataSink

class ChartOutput(DataSink):
    
    def write(self, results: Dict[str, Any]) -> None:
        print("SINK: Initializing chart output...")

        for task_name, data in results.items():
            
            if isinstance(data, dict):
                x = [str(k) for k in data.keys()]
                y = list(data.values())

                plt.figure(figsize=(10, 6))
                plt.bar(x, y, color='#4C72B0')
                plt.xticks(rotation=45, ha="right")
                plt.title(f"GDP Analysis: {task_name}")
                plt.ylabel("GDP Value")
                plt.xlabel("Categories")
                
                plt.tight_layout() 
                plt.show()
                
            elif isinstance(data, list):
                print(f"\n[Chart Output] Task '{task_name}' returned a list. Cannot plot without Y-values.")
                print(f"Data: {data}")
                
            else:
                print(f"\n[Chart Output] Task '{task_name}' Result: {data}")
                print("(Single values cannot be plotted on a bar chart)")