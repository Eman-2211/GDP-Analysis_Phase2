import plotly.graph_objects as go
from plotly.subplots import make_subplots
import webbrowser
from typing import Dict, Any
import math

class ChartOutput:
    """
    Concrete implementation of the DataSink protocol using Plotly.
    Generates an interactive HTML dashboard dynamically based on the tasks executed.
    """
    def write(self, results: Dict[str, Any]) -> None:
        print("SINK: Generating Plotly Interactive Dashboard...")

        num_tasks = len(results)
        if num_tasks == 0:
            print("No results to plot.")
            return

        # 1. Determine Grid Layout (2 columns, dynamic rows)
        cols = 2
        rows = math.ceil(num_tasks / cols)
        
        # 2. Build subplot specs based on data types
        tasks = list(results.items())
        specs = []
        for r in range(rows):
            row_specs = []
            for c in range(cols):
                idx = r * cols + c
                if idx < num_tasks:
                    _, data = tasks[idx]
                    
                    # ONLY Tables (lists of strings) need the "domain" type.
                    # Bars, Lines, and Text (Scatters) all need "xy".
                    if isinstance(data, list) and (not data or isinstance(data[0], str)):
                        row_specs.append({"type": "domain"})
                    else:
                        row_specs.append({"type": "xy"})
                else:
                    row_specs.append(None)
            specs.append(row_specs)

        # 3. Create the Figure layout
        fig = make_subplots(
            rows=rows, cols=cols, 
            specs=specs, 
            subplot_titles=[f"<b>{t[0]}</b>" for t in tasks],
            vertical_spacing=0.1,
            horizontal_spacing=0.05
        )

        # 4. Populate the Dashboard
        for idx, (task_name, data) in enumerate(tasks):
            row = (idx // cols) + 1
            col = (idx % cols) + 1

            # --- SCENARIO A: Dictionary (Bar or Line Chart) ---
            if isinstance(data, dict):
                x_vals = list(data.keys())
                y_vals = list(data.values())
                
                if "trend" in task_name.lower():
                    fig.add_trace(go.Scatter(
                        x=x_vals, y=y_vals, mode="lines+markers",
                        line=dict(color="lightgreen", width=3),
                        marker=dict(size=7, color="lightgreen", line=dict(color="white", width=1)),
                        hovertemplate="<b>%{x}</b><br>Value: %{y:,.2f}<extra></extra>",
                        showlegend=False
                    ), row=row, col=col)
                else:
                    fig.add_trace(go.Bar(
                        x=x_vals, y=y_vals,
                        marker=dict(color="lightsalmon", line=dict(color="white", width=1.2)),
                        hovertemplate="<b>%{x}</b><br>Value: %{y:,.2f}<extra></extra>",
                        showlegend=False
                    ), row=row, col=col)

            # --- SCENARIO B: Lists (Tables or Bar Charts) ---
            elif isinstance(data, list):
                if data and isinstance(data[0], dict):
                    keys = list(data[0].keys())
                    x_vals = [str(d.get(keys[0], "Unknown")) for d in data]
                    y_vals = [float(d.get(keys[1], 0)) for d in data]
                    fig.add_trace(go.Bar(
                        x=x_vals, y=y_vals, marker=dict(color="#4C72B0", line=dict(color="white", width=1)),
                        showlegend=False
                    ), row=row, col=col)
                    
                elif data and isinstance(data[0], str):
                    fig.add_trace(go.Table(
                        header=dict(values=["<b>Rank</b>", "<b>Country</b>"], 
                                    fill_color='rgba(0,0,0,0.6)', font=dict(color='white', size=14)),
                        cells=dict(values=[list(range(1, len(data)+1)), data], 
                                   fill_color='rgba(0,0,0,0.3)', font=dict(color='white', size=12), height=25)
                    ), row=row, col=col)

            # --- SCENARIO C: Single Values (Text KPIs) ---
            elif isinstance(data, (int, float, str)):
                fig.add_trace(go.Scatter(
                    x=[0.5], y=[0.5], text=[f"<span style='font-size:40px; color:lightgreen;'><b>{data}</b></span>"],
                    mode="text", showlegend=False, hoverinfo="none"
                ), row=row, col=col)
                fig.update_xaxes(visible=False, row=row, col=col)
                fig.update_yaxes(visible=False, row=row, col=col)

        # 5. Apply Custom Styling
      # 5. Apply Custom Styling
        fig.update_layout(
            template="plotly_dark",
            title=dict(
                text="<span style='letter-spacing:2px;'><b>COMPREHENSIVE GDP ANALYSIS</b></span>",
                font=dict(size=30, color="white", family="Arial Black"),
                x=0.5, y=0.98, xanchor='center', yanchor='top'
            ),
            height=max(800, rows * 400),
            
            # -> I REMOVED 'width=1600' here so the dashboard auto-centers <-
            
            # -> I INCREASED 'l' and 'r' to 150 to squeeze the canvas inward <-
            margin=dict(t=120, b=50, l=150, r=150), 
            
            paper_bgcolor="rgb(17,17,17)",
            plot_bgcolor="rgb(17,17,17)"
        )
        fig.update_xaxes(showgrid=False, tickfont=dict(color="white"))
        fig.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,0.15)", tickfont=dict(color="white"))

        # 6. Render and Open
        file_name = "dashboard.html"
        fig.write_html(file_name)
        webbrowser.open(file_name)