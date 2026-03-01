from typing import List, Dict, Any
from functools import reduce
from collections import defaultdict

to_year = lambda y: str(y)


# 1
def top_10_by_gdp(data: List[Dict], continent: str, year: int) -> List[str]:

    y = to_year(year)
    filtered = filter(lambda row: row.get("Continent") == continent and row.get(y) is not None, data)
    sorted_data = sorted(filtered, key=lambda row: row[y], reverse=True)
    return list(map(lambda row: row["Country Name"], sorted_data))[:10]

# 2
def bottom_10_by_gdp(data: List[Dict], continent: str, year: int) -> List[str]:

    y = to_year(year)
    filtered = filter(lambda row: row.get("Continent") == continent and row.get(y) is not None, data)
    sorted_data = sorted(filtered, key=lambda row: row[y])
    return list(map(lambda row: row["Country Name"], sorted_data))[:10]


# 3
def gdp_growth_rate(data: List[Dict], continent: str, start_year: int, end_year: int) -> List[Dict]:

    sy, ey = map(to_year, (start_year, end_year))
    valid_rows = filter(lambda row: row.get("Continent") == continent and row.get(sy) and row.get(ey) and row.get(sy) != 0, data)
    
    return list(map(lambda row: {
        "Country": row["Country Name"], 
        "Growth %": round(((row[ey] - row[sy]) / row[sy]) * 100, 2)
    }, valid_rows))


# 4
def average_gdp_by_continent(data: List[Dict], start_year: int, end_year: int) -> Dict[str, float]:

    years = list(map(to_year, range(start_year, end_year + 1)))
    
    def country_avg(row):
        vals = list(filter(None, map(row.get, years)))
        return (row["Continent"], sum(vals) / len(vals)) if vals else None

    valid = filter(None, map(country_avg, data))
    
    def reducer(acc, item):
        cont, avg = item
        acc[cont] = acc.get(cont, []) + [avg]
        return acc
        
    grouped = reduce(reducer, valid, {})
    return {cont: round(sum(vals) / len(vals), 2) for cont, vals in grouped.items() if len(vals) > 0}


# 5
def total_global_gdp_trend(data: List[Dict], start_year: int, end_year: int) -> Dict[int, float]:

    return {
        year: sum(filter(None, map(lambda row: row.get(to_year(year)), data))) 
        for year in range(start_year, end_year + 1)
    }

# 6
def fastest_growing_continent(data: List[Dict], start_year: int, end_year: int) -> str:

    sy, ey = map(to_year, (start_year, end_year))
    valid = filter(lambda row: row.get(sy) and row.get(ey) and row.get(sy) != 0, data)
    
    def reducer(acc, row):
        cont = row["Continent"]
        growth = ((row[ey] - row[sy]) / row[sy]) * 100
        acc[cont] = acc.get(cont, []) + [growth]
        return acc
        
    grouped = reduce(reducer, valid, {})
    if not grouped: 
        return "No Data Available"
    
    avg_growth = {cont: sum(vals) / len(vals) for cont, vals in grouped.items() if len(vals) > 0}
    return max(avg_growth, key=avg_growth.get) if avg_growth else "No Data Available"


# 7
def consistent_decline(data: List[Dict], continent: str, decline_years: int, end_year: int) -> List[str]:

    start_year = end_year - decline_years + 1
    years = list(map(to_year, range(start_year, end_year + 1)))
    
    is_declining = lambda vals: all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
    
    valid = filter(lambda row: row.get("Continent") == continent and len(list(filter(None, map(row.get, years)))) == decline_years, data)
    declining = filter(lambda row: is_declining(list(map(row.get, years))), valid)
    
    return list(map(lambda row: row["Country Name"], declining))

# 8
def contribution_by_continent(data: List[Dict], start_year: int, end_year: int) -> Dict[str, float]:

    years = list(map(str, range(start_year, end_year + 1)))
    
    def reducer(acc, row):
        cont = row["Continent"]
        total = sum(filter(None, map(row.get, years)))
        if total: 
            acc[cont] += total
        return acc
        
    continent_totals = reduce(reducer, data, defaultdict(float))
    global_total = sum(continent_totals.values())
    
    if not global_total or global_total == 0: 
        return {}
        
    return {k: round((v / global_total) * 100, 2) for k, v in continent_totals.items()}