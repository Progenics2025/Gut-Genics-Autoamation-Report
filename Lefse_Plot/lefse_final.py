import matplotlib
matplotlib.use('Agg')

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load data
file_path = "/mnt/d/bubble_plot/Scatter_plot/metagenomics_summary_output.xlsx"

# Functional Keystone
keystone_df = pd.read_excel(file_path, sheet_name='Functional_keystone')
keystone_df = keystone_df.rename(columns={
    'Functional Keystone species Identification': 'Species',
    'Your sample value range': 'Value'
})
keystone_df['Group'] = 'Functional Keystone'

# Dysbiotic
dysbiotic_df = pd.read_excel(file_path, sheet_name='Dysbiotic')
dysbiotic_df = dysbiotic_df.rename(columns={
    'Dysbiotic Microbiota': 'Species',
    'Your sample value': 'Value'
})
dysbiotic_df['Group'] = 'Dysbiotic'

# Ensure values are numeric
keystone_df['Value'] = pd.to_numeric(keystone_df['Value'], errors='coerce')
dysbiotic_df['Value'] = pd.to_numeric(dysbiotic_df['Value'], errors='coerce')

# Sort for aesthetics
keystone_df = keystone_df.sort_values('Value', ascending=True)
dysbiotic_df = dysbiotic_df.sort_values('Value', ascending=True)

# Create y positions for both groups
keystone_y = np.arange(len(keystone_df))
dysbiotic_y = np.arange(len(dysbiotic_df))

# Set up the plot (smaller size if needed)
fig, ax = plt.subplots(figsize=(7, max(5, (len(keystone_df) + len(dysbiotic_df)) * 0.12)))

# Plot Functional Keystone species to the LEFT (negative direction, but positive values)
bars_left = ax.barh(keystone_y, -keystone_df['Value'], color='#1f77b4', label='Functional Keystone')

# Plot Dysbiotic species to the RIGHT (positive direction)
bars_right = ax.barh(dysbiotic_y + len(keystone_df) + 1, dysbiotic_df['Value'], color='#d62728', label='Dysbiotic')

# Remove y-tick labels (we'll add species names at baseline instead)
ax.set_yticks([])

# Add vertical separation line at zero
ax.axvline(0, color='gray', lw=1.5, linestyle='--')

# Set x-ticks as positive values only
xticks = ax.get_xticks()
ax.set_xticklabels([str(abs(int(x))) for x in xticks])

# Add species names at the baseline, on the opposite side of their bars (black, italic, not bold, small font)
for bar, label in zip(bars_left, keystone_df['Species']):
    y = bar.get_y() + bar.get_height() / 2
    ax.text(0.02 * ax.get_xlim()[1], y, label, va='center', ha='left',
            fontsize=7, color='black', fontstyle='italic', clip_on=True)

for bar, label in zip(bars_right, dysbiotic_df['Species']):
    y = bar.get_y() + bar.get_height() / 2
    ax.text(-0.02 * ax.get_xlim()[1], y, label, va='center', ha='right',
            fontsize=7, color='black', fontstyle='italic', clip_on=True)

# Add legend and labels
ax.legend(loc='best')
ax.set_xlabel('Sample Value')
ax.set_title('Functional vs Dysbiosis ')

plt.tight_layout()
plt.savefig("lefse.png", dpi=300)
plt.close()
