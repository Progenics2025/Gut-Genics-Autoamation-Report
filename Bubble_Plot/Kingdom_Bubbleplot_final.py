import matplotlib
matplotlib.use("Agg")  # Use non-GUI backend

import pandas as pd
import plotly.express as px
import numpy as np
from math import sqrt

# Load data
file_path = "/mnt/d/bubble_plot/metagenomics_summary_output.xlsx"
df = pd.read_excel(file_path, sheet_name="Kingdom_Relative_Abundance")

# Filter and format percentages
df = df[df["Percent"] > 0].copy()
df["Percent"] = df["Percent"].round(2)  # Round to 2 decimal places
df["Percent_Text"] = df["Percent"].apply(lambda x: f"{x:.2f}%")  # Format with 2 decimals

# Sort descending
df = df.sort_values(by="Percent", ascending=False).reset_index(drop=True)

# Enhanced bubble sizing
min_size = 25  # Increased minimum size
max_size = 100  # Maximum size
df["BubbleSize"] = min_size + (max_size - min_size) * (df["Percent"] / df["Percent"].max())**0.7

# === Force-directed bubble packing ===
def pack_bubbles(sizes):
    positions = []
    padded_sizes = [s * 1.2 for s in sizes]  # Small padding
    
    for i, size in enumerate(padded_sizes):
        if i == 0:
            positions.append((0, 0))  # Center largest bubble
            continue
            
        # Spiral placement initialization
        angle = 2 * np.pi * (i / len(sizes))**0.7
        distance = padded_sizes[0]/2 + size/2
        x = distance * np.cos(angle)
        y = distance * np.sin(angle)
        
        # Force-directed adjustment with cooling
        for iteration in range(200):
            total_dx, total_dy = 0, 0
            overlap_count = 0
            
            for j in range(len(positions)):
                dx = x - positions[j][0]
                dy = y - positions[j][1]
                dist = sqrt(dx*dx + dy*dy)
                min_dist = padded_sizes[j]/2 + size/2
                
                if dist < min_dist:
                    overlap_count += 1
                    force = (min_dist - dist) * (0.9 ** iteration)  # Cooling factor
                    total_dx += dx * force
                    total_dy += dy * force
            
            if overlap_count == 0:
                break
                
            # Normalize movement
            move_magnitude = sqrt(total_dx**2 + total_dy**2)
            if move_magnitude > 0:
                scale = min(1, size/4 / move_magnitude)
                x += total_dx * scale
                y += total_dy * scale
                
        positions.append((x, y))
    
    return positions

# Get packed positions
positions = pack_bubbles(df["BubbleSize"].values)
df["x"] = [pos[0] for pos in positions]
df["y"] = [pos[1] for pos in positions]

# Create plot
fig = px.scatter(
    df,
    x="x",
    y="y",
    size="BubbleSize",
    color="Kingdom",
    hover_name="Kingdom",
    hover_data={"Percent": True, "x": False, "y": False, "BubbleSize": False},
    text="Percent_Text",
    size_max=max_size,
    color_discrete_sequence=px.colors.qualitative.Dark2
)

# Enhanced styling
fig.update_traces(
    textposition="middle center",
    textfont=dict(size=14, color="white", family="Arial Black"),
    marker=dict(
        line=dict(width=2, color="white"),
        opacity=0.95
    ),
    hovertemplate="<b>%{hover_name}</b><br>%{text}<extra></extra>"
)

fig.update_layout(
    title=dict(
        text="<b>Microbial Kingdom Composition</b>",
        x=0.5,
        xanchor="center",
        font=dict(size=24, family="Arial")
    ),
    xaxis=dict(visible=False, range=[-max_size*1.8, max_size*1.8]),
    yaxis=dict(visible=False, range=[-max_size*1.8, max_size*1.8]),
    showlegend=True,
    legend=dict(
        title=None,
        orientation="v",
        yanchor="middle",
        y=0.5,
        xanchor="left",
        x=0.82,
        font=dict(size=14),
        bgcolor="rgba(255,255,255,0.8)",
        bordercolor="lightgray",
        borderwidth=1
    ),
    height=300,
    width=300,
    plot_bgcolor="white",
    margin=dict(t=100, b=20, l=20, r=180),
    uniformtext_minsize=10,
    uniformtext_mode='hide'
)

# Add bounding circle
fig.add_shape(
    type="circle",
    xref="x", yref="y",
    x0=-max_size*1.1, y0=-max_size*1.1, x1=max_size*1.1, y1=max_size*1.1,
    line=dict(color="lightgray", width=1),
    fillcolor="white",
    opacity=0.1
)

# Save outputs
fig.write_image("kingdom_bubble_cluster.png", scale=3, width=950, height=750)

print("Final clustered bubble visualization created successfully!")