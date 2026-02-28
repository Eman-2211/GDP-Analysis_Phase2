import pandas as pd
from typing import Dict, Any, List
from core.contracts import DataSink
from core import analytics

class TransformationEngine:
    def __init__(self, sink: DataSink, config: Dict[str, Any]):
        self.sink = sink
        self.config = config

    def transform_to_dataframe(self, raw_data: List[Dict[str, Any]]) -> pd.DataFrame:
        clean_data = []
        for row in raw_data:
            if all(not row.get(str(year)) for year in range(1960, 2025)):
                continue

            clean_row = {}
            for key, value in row.items():
                if key.isdigit():
                    try:
                        clean_row[key] = float(value) if value not in (None, '') else None
                    except (ValueError, TypeError):
                        clean_row[key] = None
                else:
                    clean_row[key] = value
            clean_data.append(clean_row)
            
        return pd.DataFrame(clean_data)

    

    def execute(self, raw_data: List[Dict[str, Any]]) -> None:
        df = self.transform_to_dataframe(raw_data)
        
        exclusion_keywords = [
            "income", "IDA", "IBRD", "dividend", "World", 
            "Asia", "Africa", "Middle East", "Pacific", "Euro area"
        ]
    
        pattern = '|'.join(exclusion_keywords)

        df = df[~df['Country Name'].str.contains(pattern, case=False, na=False)]
        # ----------------------------------------------

       
        params = self.config.get("parameters", {})
        tasks_to_run = self.config.get("tasks", [])
        dispatch_map = {
            "top_10_by_gdp": lambda: analytics.top_10_by_gdp(df, params["continent"], params["year"]),
            "bottom_10_by_gdp": lambda: analytics.bottom_10_by_gdp(df, params["continent"], params["year"]),
            "gdp_growth_rate": lambda: analytics.gdp_growth_rate(df, params["continent"], params["start_year"], params["end_year"]),
            "average_gdp_by_continent": lambda: analytics.average_gdp_by_continent(df, params["start_year"], params["end_year"]),
            "total_global_gdp_trend": lambda: analytics.total_global_gdp_trend(df, params["start_year"], params["end_year"]),
            "fastest_growing_continent": lambda: analytics.fastest_growing_continent(df, params["start_year"], params["end_year"]),
            "consistent_decline": lambda: analytics.consistent_decline(df, params["continent"], params["decline_years"], params["end_year"]),
            "contribution_by_continent": lambda: analytics.contribution_by_continent(df, params["start_year"], params["end_year"])
        }

        results = {}

        for task in tasks_to_run:
            if task in dispatch_map:
                display_name = task.replace("_", " ").title()
                results[display_name] = dispatch_map[task]()
            else:
                print(f"Warning: Task '{task}' not recognized by engine.")

        self.sink.write(results)