import pandas as pd
import plotly.graph_objects as go
import random
from matplotlib.colors import to_hex
import matplotlib.cm as cm

# Load your data
df = pd.read_csv('DG250523120136.csv')

# Filter to only include Bacteria and Count >= 0.01
df = df[(df['Kingdom'] == 'Bacteria') & (df['Count'] >= 0.01)]

# Group by taxonomic levels and sum the Count values
grouped = df.groupby(['Kingdom', 'Phylum', 'Class', 'Order', 'Family'])['Count'].sum().reset_index()

# Create unique identifiers for each node at each level
all_labels = (
    grouped['Kingdom'].unique().tolist() +
    grouped['Phylum'].unique().tolist() +
    grouped['Class'].unique().tolist() +
    grouped['Order'].unique().tolist() +
    grouped['Family'].unique().tolist()
)

label_to_id = {label: i for i, label in enumerate(all_labels)}

# Create source, target, and value lists for the Sankey diagram
sources = []
targets = []
values = []

# Kingdom to Phylum connections
for _, row in grouped.groupby(['Kingdom', 'Phylum'])['Count'].sum().reset_index().iterrows():
    sources.append(label_to_id[row['Kingdom']])
    targets.append(label_to_id[row['Phylum']])
    values.append(row['Count'])

# Phylum to Class connections
for _, row in grouped.groupby(['Phylum', 'Class'])['Count'].sum().reset_index().iterrows():
    sources.append(label_to_id[row['Phylum']])
    targets.append(label_to_id[row['Class']])
    values.append(row['Count'])

# Class to Order connections
for _, row in grouped.groupby(['Class', 'Order'])['Count'].sum().reset_index().iterrows():
    sources.append(label_to_id[row['Class']])
    targets.append(label_to_id[row['Order']])
    values.append(row['Count'])

# Order to Family connections
for _, row in grouped.groupby(['Order', 'Family'])['Count'].sum().reset_index().iterrows():
    sources.append(label_to_id[row['Order']])
    targets.append(label_to_id[row['Family']])
    values.append(row['Count'])

# Generate vibrant colors for each taxonomic level using colormaps
def generate_colors(n, colormap_name='viridis'):
    colormap = cm.get_cmap(colormap_name)
    return [to_hex(colormap(i/n)) for i in range(n)]

kingdom_colors = generate_colors(len(grouped['Kingdom'].unique()), 'tab20')
phylum_colors = generate_colors(len(grouped['Phylum'].unique()), 'tab20b')
class_colors = generate_colors(len(grouped['Class'].unique()), 'tab20c')
order_colors = generate_colors(len(grouped['Order'].unique()), 'Set3')
family_colors = generate_colors(len(grouped['Family'].unique()), 'Pastel2')

node_colors = []
for label in all_labels:
    if label in grouped['Kingdom'].unique():
        node_colors.append(kingdom_colors[list(grouped['Kingdom'].unique()).index(label)])
    elif label in grouped['Phylum'].unique():
        node_colors.append(phylum_colors[list(grouped['Phylum'].unique()).index(label)])
    elif label in grouped['Class'].unique():
        node_colors.append(class_colors[list(grouped['Class'].unique()).index(label)])
    elif label in grouped['Order'].unique():
        node_colors.append(order_colors[list(grouped['Order'].unique()).index(label)])
    else:
        node_colors.append(family_colors[list(grouped['Family'].unique()).index(label)])

# Create connection colors - blend source and target node colors
link_colors = []
for src, tgt in zip(sources, targets):
    # Get the source and target node colors
    src_color = node_colors[src]
    tgt_color = node_colors[tgt]
    
    # Convert hex to RGB and blend
    def hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    src_rgb = hex_to_rgb(src_color)
    tgt_rgb = hex_to_rgb(tgt_color)
    
    # Blend colors (50-50 mix)
    blended = tuple(int((src_rgb[i] + tgt_rgb[i])/2) for i in range(3))
    
    # Convert back to hex with some transparency
    link_colors.append(f'rgba({blended[0]}, {blended[1]}, {blended[2]}, 0.6)')

# Create the Sankey diagram with enhanced features
fig = go.Figure(go.Sankey(
    node=dict(
        pad=30,
        thickness=25,
        line=dict(color="black", width=1),
        label=all_labels,
        color=node_colors,
        hovertemplate='%{label}<br>Count: %{value}<extra></extra>'
    ),
    link=dict(
        source=sources,
        target=targets,
        value=values,
        color=link_colors,  # Use our blended colors
        hovertemplate='Source: %{source.label}<br>Target: %{target.label}<br>Count: %{value}<extra></extra>'
    )
))

# Customize the layout
fig.update_layout(
    title_text="<b>Bacterial Taxonomic Hierarchy</b><br><sup>Count ≥ 0.01</sup>",
    font=dict(
        family="Arial",
        size=12,
        color="black"
    ),
    hoverlabel=dict(
        bgcolor="white",
        font_size=12,
        font_family="Arial"
    ),
    height=1400,
    width=1400,
    margin=dict(l=150, r=150, t=150, b=150),
    plot_bgcolor='rgba(240, 240, 240, 0.8)'
)

# Save as HTML with full interactivity
fig.write_html("colored_taxonomy_sankey.html", include_plotlyjs='cdn')
print("Colored Sankey diagram saved as colored_taxonomy_sankey.html")

# Save as high-quality PNG image
try:
    fig.write_image(
        "colored_taxonomy_sankey.png",
        scale=3,  # Higher scale for better quality
        width=1400,
        height=1400,
        engine="kaleido"
    )
    print("High-quality PNG saved as colored_taxonomy_sankey.png")
except Exception as e:
    print(f"PNG export failed: {e}")
    print("Install kaleido with: pip install kaleido")