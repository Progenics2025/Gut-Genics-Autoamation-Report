import matplotlib
matplotlib.use('Agg')
import pandas as pd
import matplotlib.pyplot as plt

# ---- File Paths ----
ref_path = "/mnt/d/ONTrun13/DG250618093754/Downstream_analysis/alpha_diversity_results.csv"
sample_path = "/mnt/d/ONTrun13/Pinky_Mumbai/Downstream_analysis/Pinky_relative_abundance.xlsx"

# ---- Load Reference Data Once ----
ref_df = pd.read_csv(ref_path)

# Reference indices
ref_shannon = ref_df['Shannon'].dropna().values
ref_simpson = ref_df['Simpson'].dropna().values
ref_richness = ref_df['Observed_OTUs'].dropna().values

# ---- Load Sample Data Once ----
indices_df = pd.read_excel(sample_path, sheet_name='Indices')

# Extract Sample Indices by Label
# Shannon
shannon_row = indices_df[indices_df['Indices'].str.lower().str.contains('shannon')]
sample_shannon = pd.to_numeric(shannon_row['total'], errors='coerce').dropna().values
# Simpson
simpson_row = indices_df[indices_df['Indices'].str.strip().str.lower() == "simpson's index"]
sample_simpson = pd.to_numeric(simpson_row['total'], errors='coerce').dropna().values
# Richness
richness_row = indices_df[indices_df['Indices'].str.strip().str.lower() == "richness"]
sample_richness = pd.to_numeric(richness_row['total'], errors='coerce').dropna().values

# ---- Plotting Function (Reusable) ----
def plot_box(data, labels, ylabel, title, filename, box_colors):
    fig, ax = plt.subplots(figsize=(6, 4))
    bp = ax.boxplot(
        data,
        patch_artist=True,
        tick_labels=labels,
        boxprops=dict(facecolor=box_colors[0], edgecolor='black', linewidth=1.2),
        whiskerprops=dict(color='black', linewidth=1),
        capprops=dict(color='black', linewidth=1),
        medianprops=dict(color=box_colors[2], linewidth=2),
        flierprops=dict(marker='o', markerfacecolor=box_colors[3], markersize=6, markeredgecolor=box_colors[4], alpha=0.7)
    )
    # Custom color for Sample box
    bp['boxes'][1].set_facecolor(box_colors[1])
    bp['boxes'][1].set_edgecolor('black')
    bp['boxes'][1].set_linewidth(1.2)
    ax.grid(False)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()

# ---- Generate Each Boxplot ----
# Shannon Index
plot_box(
    [ref_shannon, sample_shannon],
    ['Reference', 'Sample'],
    'Shannon Diversity Index',
    'Shannon Diversity Index',
    'shannon_diversity_boxplot_enhanced.png',
    ['#d0f0c0', '#b6e0fe', '#d7263d', '#ffa600', '#ff7c43']
)
# Simpson Index
plot_box(
    [ref_simpson, sample_simpson],
    ['Reference', 'Sample'],
    'Simpson Diversity Index',
    'Simpson Diversity Index',
    'simpson_diversity_boxplot.png',
    ['#a6cee3', '#b2df8a', '#e31a1c', '#fb9a99', '#f768a1']
)
# Richness Index
plot_box(
    [ref_richness, sample_richness],
    ['Reference', 'Sample'],
    'Richness (Observed OTUs)',
    'Richness (Observed OTUs)',
    'richness_diversity_boxplot.png',
    ['#f4b183', '#9bc2e6', '#c00000', '#ffd966', '#bf9000']
)
