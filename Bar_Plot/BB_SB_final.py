import matplotlib
matplotlib.use('Agg')

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

file_path = '/mnt/d/bubble_plot/Barplot/metagenomics_summary_output.xlsx'

# Read BB and SB sheets
bb_df = pd.read_excel(file_path, sheet_name='BB')
sb_df = pd.read_excel(file_path, sheet_name='SB')

# Strip whitespace from columns (good practice)
bb_df.columns = bb_df.columns.str.strip()
sb_df.columns = sb_df.columns.str.strip()

# Extract values and references for both ratios using correct column names
bb_your = bb_df['value'].values[:3]
bb_ref = bb_df['Reference'].values[:3]
sb_your = sb_df['value'].values[:3]
sb_ref = sb_df['Reference'].values[:3]

# Labels for each segment (from your sheets)
labels_bb = bb_df['Bacteroidetes/Bacillota ratio'].values[:3]
labels_sb = sb_df['Prevotella/Bacteroides ratio'].values[:3]

# Calculate percentages for stacking
bb_your_pct = bb_your / bb_your.sum()
bb_ref_pct = bb_ref / bb_ref.sum()
sb_your_pct = sb_your / sb_your.sum()
sb_ref_pct = sb_ref / sb_ref.sum()

# Color palettes
colors_bb = ['#008080', '#ff7f0e', '#2ca02c']  # blue, orange, green
colors_sb = ['#17becf', '#e377c2', '#7f7f7f']  # teal, magenta, grey

# Bar positions and width
bar_positions = [0, 1, 2, 3]
bar_labels = [
    'Your value',
    'Reference',
    'Your value',
    'Reference'
]
bar_width = 0.5

fig, ax = plt.subplots(figsize=(7, 8))

# Plot each bar as a stacked bar
for idx, (pct, colors, seg_labels) in enumerate([
    (bb_your_pct, colors_bb, labels_bb),
    (bb_ref_pct, colors_bb, labels_bb),
    (sb_your_pct, colors_sb, labels_sb),
    (sb_ref_pct, colors_sb, labels_sb)
]):
    bottom = 0
    for seg in range(3):
        label = seg_labels[seg]
        color = colors[seg]
        # Only add legend label for the first appearance of each segment
        legend_label = label if (idx == 0 or idx == 2) else ""
        ax.bar(bar_positions[idx], pct[seg], bottom=bottom, color=color, width=bar_width, label=legend_label)
        # Add percentage label inside each segment
        ax.text(bar_positions[idx], bottom + pct[seg]/2, f"{pct[seg]*100:.1f}%", ha='center', va='center', color='white', fontsize=11, fontweight='bold')
        bottom += pct[seg]

# Remove axes, ticks, and spines
ax.axis('off')

# Add custom legend (only unique labels)
legend_labels = list(labels_bb) + list(labels_sb)
legend_colors = colors_bb + colors_sb
legend_patches = [Patch(color=legend_colors[i], label=legend_labels[i]) for i in range(6)]
ax.legend(handles=legend_patches, loc='upper right', bbox_to_anchor=(1.3, 1), fontsize=11,frameon=False)

# Add bar group labels below each bar
for idx, label in enumerate(bar_labels):
    ax.text(bar_positions[idx], -0.08, label, ha='center', va='top', fontsize=12, fontweight='bold')

plt.xlim(-0.5, 3.5)
plt.ylim(-0.15, 1.05)
plt.tight_layout()
plt.savefig("BB_SB_Reference_value.png", dpi=300)
plt.close()
