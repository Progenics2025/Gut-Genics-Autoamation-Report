import matplotlib
matplotlib.use('Agg')
import pandas as pd
import matplotlib.pyplot as plt

# --- Load Reference Richness (Observed_OTUs) ---
ref_path = "/mnt/d/bubble_plot/Alphadiversity/alpha_diversity_results.csv"
ref_df = pd.read_csv(ref_path)
ref_richness = ref_df['Observed_OTUs'].dropna()

# --- Load Sample Richness from Excel ---
sample_path = "/mnt/d/bubble_plot/Alphadiversity/metagenomics_summary_output.xlsx"
indices_df = pd.read_excel(sample_path, sheet_name='Indices')

# Find the row where 'Indices' is exactly 'Richness' (case-insensitive, strip spaces)
richness_row = indices_df[indices_df['Indices'].str.strip().str.lower() == "richness"]
sample_richness = pd.to_numeric(richness_row['total'], errors='coerce').dropna()

# --- Prepare Data for Box Plot ---
data = [ref_richness.values, sample_richness.values]
labels = ['Reference', 'Sample']

# --- Create Box Plot ---
fig, ax = plt.subplots(figsize=(6, 4))

bp = ax.boxplot(
    data,
    patch_artist=True,
    tick_labels=labels,
    boxprops=dict(facecolor='#f4b183', edgecolor='black', linewidth=1.2),
    whiskerprops=dict(color='black', linewidth=1),
    capprops=dict(color='black', linewidth=1),
    medianprops=dict(color='#c00000', linewidth=2),
    flierprops=dict(marker='o', markerfacecolor='#ffd966', markersize=6, markeredgecolor='#bf9000', alpha=0.7)
)

# Optional: Different fill color for Sample box
bp['boxes'][1].set_facecolor('#9bc2e6')  # Blue for Sample

ax.grid(False)  # Remove grid lines
ax.set_ylabel("Richness (Observed OTUs)")
ax.set_title("Richness (Observed OTUs)")

plt.tight_layout()
plt.savefig("richness_diversity_boxplot.png", dpi=300)
plt.close()
