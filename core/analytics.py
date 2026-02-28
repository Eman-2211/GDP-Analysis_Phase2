import pandas as pd
from typing import List, Dict, Any

def top_10_by_gdp(df: pd.DataFrame, continent: str, year: int) -> List[Dict]:

    y = str(year)
    filtered = df[(df["Continent"] == continent)
                   & (df[y].notna())]

    return filtered.nlargest(10, y)["Country Name"].tolist()

def bottom_10_by_gdp(df: pd.DataFrame, continent: str, year: int) -> List[Dict]:

    y = str(year)
    filtered = df[(df["Continent"] == continent)
                   & (df[y].notna())]
    return filtered.nsmallest(10, y)["Country Name"].tolist()

def gdp_growth_rate(df: pd.DataFrame, continent: str, start_year: int, end_year: int) -> List[Dict]:

    sy, ey = str(start_year), str(end_year)
    filtered = df[(df["Continent"] == continent) & 
                  (df[sy].notna()) & (df[ey].notna()) & (df[sy] != 0)].copy()
    
    filtered["Growth %"] = round(((filtered[ey] - filtered[sy]) / filtered[sy]) * 100, 2)

    return filtered[["Country Name", "Growth %"]].rename(columns={"Country Name": "Country"}).to_dict(orient="records")

def average_gdp_by_continent(df: pd.DataFrame, start_year: int, end_year: int) -> Dict[str, float]:

    years = [str(y) for y in range(start_year, end_year + 1)]
    df_copy = df[["Continent"] + years].copy()
    
    df_copy["CountryAvg"] = df_copy[years].mean(axis=1, skipna=True)

    return df_copy.groupby("Continent")["CountryAvg"].mean().round(2).to_dict()

def total_global_gdp_trend(df: pd.DataFrame, start_year: int, end_year: int) -> Dict[int, float]:
    years = [str(y) for y in range(start_year, end_year + 1)]
    return {int(y): float(df[y].sum(skipna=True)) for y in years}

def fastest_growing_continent(df: pd.DataFrame, start_year: int, end_year: int) -> str:
    sy, ey = str(start_year), str(end_year)
    filtered = df[(df[sy].notna()) & (df[ey].notna()) & (df[sy] != 0)].copy()
    
    filtered["Growth"] = ((filtered[ey] - filtered[sy]) / filtered[sy]) * 100
    avg_growth = filtered.groupby("Continent")["Growth"].mean()
    
    return str(avg_growth.idxmax()) if not avg_growth.empty else "None"

def consistent_decline(df: pd.DataFrame, continent: str, decline_years: int, end_year: int) -> List[str]:
    start_year = end_year - decline_years + 1
    years = [str(y) for y in range(start_year, end_year + 1)]
    
    # Keep only rows for the continent that have data for all required years
    filtered = df[(df["Continent"] == continent) & (df[years].notna().all(axis=1))]
    
    def is_declining(row):
        vals = row[years].values
        return all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
        
    declining_countries = filtered[filtered.apply(is_declining, axis=1)]
    return declining_countries["Country Name"].tolist()

def contribution_by_continent(df: pd.DataFrame, start_year: int, end_year: int) -> Dict[str, float]:
    years = [str(y) for y in range(start_year, end_year + 1)]
    df_copy = df[["Continent"] + years].copy()
    
    df_copy["TotalGDP"] = df_copy[years].sum(axis=1, skipna=True)
    continent_totals = df_copy.groupby("Continent")["TotalGDP"].sum()
    
    global_total = continent_totals.sum()
    if global_total == 0:
        return {}
        
    return ((continent_totals / global_total) * 100).round(2).to_dict()