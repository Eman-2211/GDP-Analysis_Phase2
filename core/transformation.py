from typing import List, Dict, Any
from core.contracts import DataTransformer

class GDPTransformer(DataTransformer):

    def transform(self, raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        clean_data = []

        for row in raw_data:

            if all(not row.get(str(year)) for year in range(1960, 2025)):
                continue

            for key, value in row.items():
                if key.isdigit():  
                    try:
                        row[key] = float(value) if value not in (None, '') else None
                    except (ValueError, TypeError):
                        row[key] = None

            clean_data.append(row)

        return clean_data