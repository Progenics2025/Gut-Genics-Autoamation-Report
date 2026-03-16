import pandas as pd
import json
from datetime import datetime
import time
import random

# Define the full list of fields required for the Gut Genics Report
data = {
    'Field': [],
    'Value': []
}

def add_field(field, value):
    data['Field'].append(field)
    data['Value'].append(value)

# --- 1. Report Metadata & Patient Info ---
add_field('PatientName', 'John Doe')
add_field('PatientID', 'P-123456')
add_field('SampleID', 'S-987654')
add_field('CollectionDate', '2025-01-15')
add_field('ReportDate', '2025-02-14')
add_field('TotalSpecies', '159')
add_field('DiversityScore', '72')
add_field('GeneCount', '2.4M')
add_field('FunctionalScore', '68')

# --- 2. Gut Restoration Plan (Dynamic Text/Lists) ---
add_field('RestorationTitle', 'Personalized Gut Restoration Plan')
add_field('RestorationObjective', 'Your customized nutrition protocol based on microbiome analysis to restore balance and improve overall health.')
add_field('FoodsToIncrease', 'Fermented foods (Kimchi, Sauerkraut)\nHigh-fiber vegetables (Artichokes, Asparagus)\nPolyphenol-rich fruits (Blueberries, Pomegranates)')
add_field('FoodsToLimit', 'Processed sugars\nArtificial sweeteners\nExcessive red meat\nAlcohol')
add_field('Supplements', 'Probiotic (Lactobacillus rhamnosus GG)\nPrebiotic (Inulin fiber)\nOmega-3 Fatty Acids')
add_field('MealPlan', '<strong>Breakfast:</strong> Oatmeal with chia seeds and berries.<br><strong>Lunch:</strong> Quinoa salad with chickpeas and lemon dressing.<br><strong>Dinner:</strong> Grilled salmon with steamed broccoli.')
add_field('Lifestyle', 'Daily 30-minute walk\nStress management (Meditation/Yoga)\nAdequate sleep (7-8 hours)')

# --- 3. Chart Data (JSON Arrays or Values) ---

# Microbial Diversity & Indices (Box Plots [min, q1, median, q3, max])
# Reference data: [min, q1, median, q3, max]
# User data: [value] (e.g. [160])
add_field('alphaBetaDiversityChart_data', '[159]')
add_field('alphaBetaDiversityChart_ref_data', '[100, 140, 180, 220, 250]')

add_field('rychIndexChart_data', '[150]')
add_field('rychIndexChart_ref_data', '[80, 120, 160, 200, 240]')

add_field('shannonIndexChart_data', '[3.5]')
add_field('shannonIndexChart_ref_data', '[2.5, 3.0, 3.8, 4.2, 4.8]')

add_field('simpsonIndexChart_data', '[0.8]')
add_field('simpsonIndexChart_ref_data', '[0.6, 0.7, 0.85, 0.9, 0.99]')

# Kingdom Distribution (Doughnut)
add_field('kingdomDistributionChart_labels', "['Bacteria', 'Archaea', 'Fungi', 'Viruses', 'Eukaryota']")
add_field('kingdomDistributionChart_data', '[95, 2, 1.5, 1, 0.5]')

# Taxonomy Sankey Chart (Kingdom -> Genus Flow)
# Format: { labels: [], nodeColors: [], flows: [{s: source_idx, t: target_idx, v: value}, ...] }
sankey_data = {
    "labels": ["Bacteria", "Firmicutes", "Bacteroidetes", "Faecalibacterium", "Bacteroides", "Prevotella"],
    "nodeColors": ["#1f77b4", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2"],
    "flows": [
        {"s": 0, "t": 1, "v": 60},
        {"s": 0, "t": 2, "v": 40},
        {"s": 1, "t": 3, "v": 25},
        {"s": 2, "t": 4, "v": 20},
        {"s": 2, "t": 5, "v": 15}
    ]
}
add_field('taxonomySankeyData_data', json.dumps(sankey_data))

# Phylum Distribution (Doughnut)
add_field('phylumDistributionChart_data', '[45, 30, 10, 10, 5]') # Firmicutes, Bacteroidetes, Proteobacteria, Actinobacteria, Others

# Family Distribution (Bar)
add_field('familyDistributionChart_data', '[15, 20, 10, 5, 25, 25]') # Your Sample
add_field('familyDistributionChart_ref_data', '[20, 15, 15, 10, 20, 20]') # Healthy Reference

# Microbiome Baseline Box Plot
# 10 species: ['B. uniformis', 'B. vulgatus', 'B. ovatus', 'B. obeum', 'E. rectale', 'B. theta', 'B. longum', 'R. hominis', 'F. prausnitzii', 'E. coli']
add_field('microbiomeBaselineBoxPlot_data', '[10.5, 8.2, 5.5, 4.1, 9.8, 3.2, 2.1, 1.5, 8.5, 0.5]') # Your values
add_field('microbiomeBaselineBoxPlot_ref_data', '[12.0, 7.5, 6.0, 5.0, 11.0, 4.0, 3.0, 2.0, 10.0, 0.2]') # Healthy Medians



# Beneficial vs Harmful (Bar)
# ['E. coli', 'C. difficile', 'Salmonella', 'Campylobacter', 'S. aureus']
add_field('beneficialHarmfulChart_data', '[5, 0, 0, 0, 2]') # Your Level
add_field('beneficialHarmfulChart_ref_data', '[10, 1, 1, 1, 5]') # Max Allowed

# Ratio Charts (Bar - Stacked)
add_field('ratioFBChart_data', '[45, 55]') # Your: Firmicutes, Bacteroidetes
add_field('ratioFBChart_ref_data', '[40, 60]') # Ref: Firmicutes, Bacteroidetes

add_field('ratioPAChart_data', '[60, 40]') # Your: Proteobacteria, Actinobacteria
add_field('ratioPAChart_ref_data', '[30, 70]') # Ref: Proteobacteria, Actinobacteria

add_field('ratioPBChart_data', '[30, 70]') # Your: Prevotella, Bacteroides
add_field('ratioPBChart_ref_data', '[20, 80]') # Ref: Prevotella, Bacteroides

# SCFA Charts (Line) -> 5 points: Min, Q1, Median, Q3, Max
add_field('acetateChart_data', '[10, 20, 35, 50, 60]')
add_field('propionateChart_data', '[5, 10, 15, 20, 30]')
add_field('butyrateChart_data', '[2, 5, 12, 18, 25]')

# Vitamins (Sparklines) -> [Your Value] (Single value in array)
# Reference data -> [Base, Std] (Used for the line points before 'You')
vitamins = [
    'vitaminB1Chart', 'vitaminB2Chart', 'vitaminB3Chart', 'vitaminB5Chart', 
    'vitaminB6Chart', 'vitaminB7Chart', 'vitaminB9Chart', 'vitaminB12Chart', 
    'vitaminK2Chart'
]
for v in vitamins:
    add_field(f'{v}_data', '[75]') # Your value
    add_field(f'{v}_ref_data', '[50, 75]') # Base, Standard visualization points

# Functional Keystone Microbes (Complex JSON)
keystone_data = [
    {"species": "Akkermansia muciniphila", "value": 3.5, "ref": 4.0},
    {"species": "Faecalibacterium prausnitzii", "value": 8.2, "ref": 10.0},
    {"species": "Bifidobacterium longum", "value": 2.1, "ref": 3.0},
    {"species": "Roseburia intestinalis", "value": 1.8, "ref": 2.5},
    {"species": "Eubacterium rectale", "value": 9.5, "ref": 11.0},
    {"species": "Ruminococcus bromii", "value": 0.5, "ref": 1.0},
    {"species": "Bacteroides fragilis", "value": 4.5, "ref": 5.0},
    {"species": "Lactobacillus acidophilus", "value": 0.2, "ref": 0.5}
]
add_field('functionalKeystoneData_data', json.dumps(keystone_data))

# Gut-Organ Axis Nodes (Scatter Plot Coordinates)
# Structure: {x: [], y: [], text: [], marker: {size: [], color: []}}
# Simplified JSON for simplicity in template
# Gut-Organ Axis Nodes (List of node names for Star Topology)
# Array of strings: ["Metabolite A", "Pathway B", "Enzyme C"]
axis_nodes_example = ["Metabolite A", "Pathway B", "Enzyme C", "Gene D", "Bacteria X"]
axes = ['gutBrainAxisNodes', 'gutLungAxisNodes', 'gutLiverAxisNodes', 'gutMuscleAxisNodes', 'gutJointAxisNodes', 'gutAgingAxisNodes']
for axis in axes:
    add_field(f'{axis}_data', str(axis_nodes_example).replace("'", '"')) # Convert to JSON-compatible list string

# Disease Risk Chart (Bar/Lollipop)
add_field('diseaseRiskChart_data', '[45, 30, 70, 25, 55, 20, 60, 40, 80, 35]') # Risk scores

# Food Intolerance Chart (Bar)
add_field('foodIntoleranceChart_data', '[60, 40, 40, 40, 20, 20]') # Sensitivity Levels

# AMR Charts
add_field('amrDistributionChart_data', '[30, 20, 15, 15, 10, 10]')
add_field('amrGeneBurdenChart_data', '[5, 3, 2, 2, 1, 1, 0]')

# Dysbiosis Index (Line)
add_field('dysbiosisIndexChart_data', '[8, 7, 6, 5, 4, 3]')

# Infection Resistance (Radar)
add_field('infectionResistanceChart_data', '[70, 75, 80, 65, 70, 85]') # Your Profile
add_field('infectionResistanceChart_ref_data', '[75, 75, 75, 75, 75, 75]') # Reference

# Nutrition Intake (Doughnut)
add_field('nutritionIntakeChart_data', '[50, 25, 15, 10]')

# Create DataFrame
df = pd.DataFrame(data)

def safe_save_excel(df, base_path, max_retries=5):
    """Safely save Excel file with unique timestamp to avoid EBUSY errors."""
    for attempt in range(max_retries):
        try:
            # Generate unique filename with timestamp and random suffix
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            random_suffix = str(random.randint(100, 999))
            
            if base_path.endswith('.xlsx'):
                unique_excel = base_path.replace('.xlsx', f'_{timestamp}_{random_suffix}.xlsx')
            else:
                unique_excel = f"{base_path}_{timestamp}_{random_suffix}.xlsx"
                
            # Try to save
            df.to_excel(unique_excel, index=False)
            print(f"✅ Excel template created successfully: {unique_excel}")
            return unique_excel
            
        except PermissionError as e:
            print(f"⚠️ Attempt {attempt + 1}: File locked, trying different name...")
            time.sleep(0.5)  # Brief delay
            continue
        except Exception as e:
            print(f"❌ Error on attempt {attempt + 1}: {e}")
            if attempt == max_retries - 1:
                print("💡 Tip: Close Excel if you have the template file open!")
                return None
            time.sleep(0.5)
            continue
    
    return None

# Save Excel with error handling
base_excel_path = '/home/progenics-bioinfo/GUT Genics Report Automation/GUT_Report_Full_Data_Template'
excel_result = safe_save_excel(df, base_excel_path)

# Save CSV backup (less likely to have locking issues)
try:
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    csv_path = f'/home/progenics-bioinfo/GUT Genics Report Automation/GUT_Report_Full_Data_Template_{timestamp}.csv'
    df.to_csv(csv_path, index=False)
    print(f"📋 CSV backup created: {csv_path}")
except Exception as e:
    print(f"⚠️ CSV backup failed: {e}")

if excel_result:
    print(f"\n🎉 SUCCESS! Template ready: {excel_result.split('/')[-1]}")
    print("📥 You can now download this file without EBUSY errors!")
else:
    print("\n❌ Excel creation failed. Please close any open Excel files and try again.")
