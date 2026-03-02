# import matplotlib.pyplot as plt
# from typing import Dict, Any

# class ChartOutput:
#     """
#     Concrete implementation of the DataSink protocol.
#     We do not need to inherit from a base class. We just need 
#     to provide the exact `write` method signature the Core expects.
#     """
#     def write(self, results: Dict[str, Any]) -> None:
#         print("SINK: Initializing chart output...")

#         # The engine passes a dictionary of task results. 
#         # Example: {"Fastest Growing Continent": "Asia", "Average Gdp By Continent": {...}}
#         for task_name, data in results.items():
            
#             # Matplotlib works best with dictionary outputs (Key = X, Value = Y)
#             if isinstance(data, dict):
#                 x = [str(k) for k in data.keys()]
#                 y = list(data.values())

#                 plt.figure(figsize=(10, 6))
#                 plt.bar(x, y, color='#4C72B0')
#                 plt.xticks(rotation=45, ha="right")
#                 plt.title(f"GDP Analysis: {task_name}")
#                 plt.ylabel("GDP Value")
#                 plt.xlabel("Categories")
                
#                 # Automatically adjusts subplots to fit into the figure area
#                 plt.tight_layout() 
#                 plt.show()
                
#             # Handle tasks that return a list (e.g., top_10_by_gdp)
#             elif isinstance(data, list):
#                 print(f"\n[Chart Output] Task '{task_name}' returned a list. Cannot plot without Y-values.")
#                 print(f"Data: {data}")
                
#             # Handle tasks that return a single string/number (e.g., fastest_growing_continent)
#             else:
#                 print(f"\n[Chart Output] Task '{task_name}' Result: {data}")
#                 print("(Single values cannot be plotted on a bar chart)")
                
                
                
                
                
                
                
                
                
                
                
import matplotlib.pyplot as plt
from typing import Dict, Any

class ChartOutput:
    """
    Concrete implementation of the DataSink protocol.
    Renders multiple visualizations (subplots) for a single dataset.
    """
    def write(self, results: Dict[str, Any]) -> None:
        print("SINK: Initializing multi-chart output...")

        for task_name, data in results.items():
            
            if isinstance(data, dict):
                x = [str(k) for k in data.keys()]
                y = list(data.values())

                # Create a figure containing 1 row and 3 columns of subplots
                # figsize=(width, height) in inches
                fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 6))
                
                # Main Title for the whole window
                fig.suptitle(f"GDP Analysis: {task_name}", fontsize=16, fontweight='bold')

                # --- 1. Vertical Bar Chart ---
                ax1.bar(x, y, color='#4C72B0')
                ax1.set_title("Magnitude (Bar)")
                ax1.set_ylabel("GDP Value")
                ax1.set_xlabel("Categories")
                ax1.tick_params(axis='x', rotation=45)
                ax1.grid(axis='y', linestyle='--', alpha=0.7)

                # --- 2. Line Chart (Great for Trends) ---
                ax2.plot(x, y, color='#55A868', marker='o', linestyle='-', linewidth=2)
                ax2.set_title("Trend (Line)")
                ax2.set_xlabel("Categories")
                ax2.tick_params(axis='x', rotation=45)
                ax2.grid(True, linestyle='--', alpha=0.7)

                # --- 3. Horizontal Bar Chart ---
                ax3.barh(x, y, color='#C44E52')
                ax3.set_title("Distribution (Horizontal Bar)")
                ax3.set_xlabel("GDP Value")
                ax3.set_ylabel("Categories")
                ax3.invert_yaxis() # Highest value at the top

                # Adjust layout so labels don't overlap
                plt.tight_layout() 
                plt.show()
                
            elif isinstance(data, list):
                print(f"\n[Chart Output] Task '{task_name}' returned a list. Cannot plot without Y-values.")
                print(f"Data: {data}")
                
            else:
                print(f"\n[Chart Output] Task '{task_name}' Result: {data}")
                print("(Single values cannot be plotted on a multi-chart visual)")               