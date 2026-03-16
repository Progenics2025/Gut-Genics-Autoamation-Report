import matplotlib
matplotlib.use('Agg')
import pandas as pd
import matplotlib.pyplot as plt

# Load Reference Shannon Index Values
ref_path = "/mnt/d/bubble_plot/Alphadiversity/alpha_diversity_results.csv"
ref_df = pd.read_csv(ref_path)
ref_shannon = ref_df['Shannon'].dropna()

# Load Sample Shannon Index Value from Excel
sample_path = "/mnt/d/bubble_plot/Alphadiversity/metagenomics_summary_output.xlsx"
indices_df = pd.read_excel(sample_path, sheet_name='Indices')
shannon_row = indices_df[indices_df['Indices'].str.lower().str.contains('shannon')]
sample_shannon = pd.to_numeric(shannon_row['total'], errors='coerce').dropna()

# Prepare Data for Box Plot
data = [ref_shannon.values, sample_shannon.values]
labels = ['Reference', 'Sample']

fig, ax = plt.subplots(figsize=(6, 4))

# Draw the boxplot
bp = ax.boxplot(
    data,
    patch_artist=True,
    tick_labels=labels,
    boxprops=dict(facecolor='#d0f0c0', edgecolor='black', linewidth=1.2),  # Reference box style (will override for Sample below)
    whiskerprops=dict(color='black', linewidth=1),
    capprops=dict(color='black', linewidth=1),
    medianprops=dict(color='#d7263d', linewidth=2),
    flierprops=dict(marker='o', markerfacecolor='#ffa600', markersize=6, markeredgecolor='#ff7c43', alpha=0.7)
)

# Set Sample box color (second box) and border
bp['boxes'][1].set_facecolor('#b6e0fe')   # Soft blue fill for Sample
bp['boxes'][1].set_edgecolor('black')     # Black border for Sample
bp['boxes'][1].set_linewidth(1.2)         # Thinner border for Sample

# Remove grid lines
ax.grid(False)

ax.set_ylabel('Shannon Diversity Index')
ax.set_title('Shannon Diversity Index')

plt.tight_layout()
plt.savefig("shannon_diversity_boxplot_enhanced.png", dpi=300)
plt.close()
