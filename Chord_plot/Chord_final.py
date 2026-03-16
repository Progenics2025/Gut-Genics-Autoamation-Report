import pandas as pd
import numpy as np
from mpl_chord_diagram import chord_diagram
import matplotlib.pyplot as plt
import matplotlib.cm as cm

# Load your Excel
df = pd.read_excel('/mnt/d/bubble_plot/Circos/Circos.xlsx')

# Explode antibiotics which are ";" separated
rows = []
for _, row in df.iterrows():
    for ab in str(row['Antibiotic']).split(';'):
        ab = ab.strip()
        if ab:
            rows.append([row['AMR_gene'], ab])
exploded = pd.DataFrame(rows, columns=['AMR_gene', 'Antibiotic'])

# Get unique ordered lists
amr_genes = exploded['AMR_gene'].unique().tolist()
antibiotics = exploded['Antibiotic'].unique().tolist()
names = amr_genes + antibiotics

# Build adjacency matrix (AMR genes x Antibiotics)
matrix = np.zeros((len(names), len(names)), dtype=int)
for _, row in exploded.iterrows():
    src = names.index(row['AMR_gene'])
    tgt = names.index(row['Antibiotic'])
    matrix[src, tgt] = 1

# Assign a unique color to each AMR gene and to each antibiotic
# Using two different colormaps for the two groups
gene_cmap = cm.get_cmap('tab20', len(amr_genes))
ab_cmap = cm.get_cmap('tab20b', len(antibiotics))

gene_colors = [gene_cmap(i) for i in range(len(amr_genes))]
ab_colors = [ab_cmap(i) for i in range(len(antibiotics))]
colors = gene_colors + ab_colors

plt.figure(figsize=(14, 14))
chord_diagram(
    matrix,
    names=names,
    colors=colors,
    pad=5,               # Increase if needed to reduce overlap
    width=0.09,
    fontsize=5,
    fontcolor='black',
    chordwidth=0.8,
    directed=True,
    sort='size',
    rotate_names=True
)
plt.title("AMR Genes and Their Antibiotic Resistances", fontsize=10, pad=25)
plt.tight_layout()
plt.savefig("amr_chord_unique_colors.png", bbox_inches='tight', dpi=300)
plt.show()
