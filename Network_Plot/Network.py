import pandas as pd
import networkx as nx
from pyvis.network import Network
import matplotlib.colors as mcolors

df = pd.read_excel("/mnt/d/bubble_plot/Cytoscape_plot/GBA_2.xlsx")
G = nx.Graph()

# Unique, bright color for each bacteria node
bacteria_list = df['Bacteria'].unique()
bright_colors = list(mcolors.TABLEAU_COLORS.values()) + list(mcolors.BASE_COLORS.values())
bacteria_color_map = {bac: bright_colors[i % len(bright_colors)] for i, bac in enumerate(bacteria_list)}

# Define group node colors
node_colors = {
    'Healthy': 'lightgreen',
    'Patient': '#f08080'
}

# Fixed colors for Metabolite and Outcome
metabolite_color = 'deepskyblue'
outcome_color = 'orange'

# Edge colors for Healthy/Patient group nodes
edge_colors = {
    'Healthy': 'green',
    'Patient': 'red'
}

for idx, row in df.iterrows():
    bacteria = row['Bacteria']
    group = row['Group']
    metabolite = row['Metabolite']
    outcome = row['Outcome']
    percent = row['Percentage']

    # Bacteria labels in bold font with assigned unique colors
    G.add_node(
        bacteria, 
        label=bacteria, 
        title=f"Percent: {percent}%", 
        color=bacteria_color_map[bacteria],
        font={'bold': True, 'size': 14}
    )

    # Group nodes (Healthy/Patient) labels larger and bold
    G.add_node(
        group, 
        label=group, 
        color=node_colors[group],
        font={'bold': True, 'size': 18}
    )

    # Metabolite nodes (fixed color, default fonts)
    G.add_node(metabolite, label=metabolite, color=metabolite_color)
    # Outcome nodes (fixed color, default fonts)
    G.add_node(outcome, label=outcome, color=outcome_color)

    # Edges from bacteria to group with dashed line for Patient
    dashes = group == 'Patient'
    G.add_edge(
        bacteria, group,
        label=str(percent),
        color=edge_colors[group],
        font={'size': 12},
        dashes=dashes
    )
    # Edges from bacteria to metabolite (always solid)
    G.add_edge(
        bacteria, metabolite,
        label="Metabolite",
        color=metabolite_color,
        font={'size': 10},
        dashes=False
    )
    # Edges from bacteria to outcome (always solid)
    G.add_edge(
        bacteria, outcome,
        label="Outcome",
        color=outcome_color,
        font={'size': 10},
        dashes=False
    )

net = Network(height="800px", width="100%", notebook=True)
net.from_nx(G)

for edge in net.edges:
    edge['title'] = edge['label']
    edge['color'] = edge['color']
    edge['dashes'] = edge.get('dashes', False)

net.show("bacteria_cytoscape_perc_edge_style_mod_bold.html")
print("Network saved as bacteria_cytoscape_perc_edge_style_mod_bold.html. Open in your browser to view the network.")
print("PNG image saved as network.png")
