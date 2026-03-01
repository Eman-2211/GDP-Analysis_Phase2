import pycountry
import math  
from typing import Dict, Any, List
from core.contracts import DataSink
from core import analytics

class TransformationEngine:
    def __init__(self, sink: DataSink, config: Dict[str, Any]):
        self.sink = sink
        self.config = config

    def clean_data_functionally(self, raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        if not raw_data or not isinstance(raw_data, list):
            raise ValueError("Engine received empty or invalid data format.")

        try:
            valid_iso = {country.alpha_3 for country in pycountry.countries}
        except Exception as e:
            print(f"WARNING: Could not load pycountry ({e}). Proceeding without region filtering.")
            valid_iso = None

        def is_valid_country(row):
            if not isinstance(row, dict): 
                return False
                
            if not row.get('Country Name') or not row.get('Continent'):
                return False
            
            if valid_iso:
                return row.get('Country Code') in valid_iso
            return True

        real_countries = filter(is_valid_country, raw_data)
        
        def format_row(row):
            clean = {}
            for k, v in row.items():
                if str(k).isdigit():
                    try:
                        val = float(v)
                        # If the float is 'nan', force it to None so filter() can catch it
                        clean[k] = None if math.isnan(val) else val
                    except (ValueError, TypeError):
                        clean[k] = None
                else:
                    clean[k] = v
            return clean
                    
        return list(map(format_row, real_countries))
    

    def execute(self, raw_data: List[Dict[str, Any]]) -> None:
        try:
            clean_list = self.clean_data_functionally(raw_data)
            
            params = self.config.get("parameters", {})
            tasks_to_run = self.config.get("tasks", [])

            if not tasks_to_run:
                print("WARNING: 'tasks' list in config.json is empty. Nothing to execute.")
                return

            continent = params.get("continent", "Unknown")
            year = params.get("year", 2023)
            start_year = params.get("start_year", 2000)
            end_year = params.get("end_year", 2023)
            top_n = params.get("top_n", 10)
            bottom_n = params.get("bottom_n", 10)
            decline_years = params.get("decline_years", 5)

           
            dispatch_map = {
                "top_10_by_gdp": lambda: analytics.top_10_by_gdp(clean_list, continent, year),
                "bottom_10_by_gdp": lambda: analytics.bottom_10_by_gdp(clean_list, continent, year),
                "gdp_growth_rate": lambda: analytics.gdp_growth_rate(clean_list, continent, start_year, end_year),
                "average_gdp_by_continent": lambda: analytics.average_gdp_by_continent(clean_list, start_year, end_year),
                "total_global_gdp_trend": lambda: analytics.total_global_gdp_trend(clean_list, start_year, end_year),
                "fastest_growing_continent": lambda: analytics.fastest_growing_continent(clean_list, start_year, end_year),
                "consistent_decline": lambda: analytics.consistent_decline(clean_list, continent, decline_years, end_year),
                "contribution_by_continent": lambda: analytics.contribution_by_continent(clean_list, start_year, end_year)
            }

            results = {}
            for task in tasks_to_run:
                if task in dispatch_map:
                    display_name = task.replace("_", " ").title()
                    try:
                        results[display_name] = dispatch_map[task]()
                    except Exception as e:
                        results[display_name] = f"Error calculating metric: {e}"
                else:
                    print(f"WARNING: Task '{task}' not recognized.")

            #writing .output
            self.sink.write(results)
            
        except ValueError as e:
            print(f"TRANSFORMATION ERROR: {e}")
        except Exception as e:
            print(f"ENGINE EXECUTION ERROR: {e}")