import pandas as pd
import json

# Define the data map
data = {
    # --- Patient Info ---
    "patient-name": "John Doe",
    "patient-id": "PG-12345",
    "sample-id": "S-998877",
    "report-date": "05 Feb 2026",
    "patient-age": "35",
    "patient-gender": "Male",

    # --- Diversity & Indices ---
    "evennessIndexChart_data": json.dumps([0.75]), # Typical Evenness value (0-1 range)
    "evennessIndexChart_ref_data": json.dumps([0.4, 0.5, 0.6, 0.7, 0.8, 0.9]), # Healthy reference range
    "rychIndexChart_data": json.dumps([65]),
    "shannonIndexChart_data": json.dumps([3.2]),
    "PartE_Shannon_Index": "3.2",
    "simpsonIndexChart_data": json.dumps([0.9]),
    
    # --- Distribution Charts (Arrays must match label counts in HTML) ---
    # Phylum (Top 5+Others): Firmicutes, Bacteroidetes, Proteobacteria, Actinobacteria, Verrucomicrobia, Others
    "phylumDistributionChart_data": json.dumps([45, 30, 10, 8, 5, 2]),
    
    # Bacteria (Genus - Top 10): Bacteroides, Faecalibacterium, Prevotella, etc.
    "bacteriaDistributionChart_data": json.dumps([25, 20, 15, 10, 8, 5, 5, 4, 4, 4]),
    
    # Kingdom & Family (Plotly Sunburst/Bar)
    # For Sunburst, Plotly expects specific hierarchy, but here we might just be passing values if simple
    # or the code expects a JSON object. The HTML suggests "updateChartData" handles simple arrays for Chart.js
    # or specific logic for Plotly. Let's provide an array for generic compatibility or specific object if needed.
    "kingdomDistributionChart_data": json.dumps([100]), # 100% Bacteria usually
    "familyDistributionChart_data": json.dumps([30, 20, 15, 10, 10, 15]), # Top families

    # --- Ratios (Stacked Bars: [Ref_Value, Your_Value]) ---
    "ratioFBChart_data": json.dumps([40, 60]), # Your F/B is high
    "Ratio_FB_Value": "1.5",
    
    "ratioPAChart_data": json.dumps([10, 25]), # Your P/A
    "Ratio_PA_Value": "2.5",
    
    "ratioPBChart_data": json.dumps([30, 10]), # Your P/B
    "Ratio_PB_Value": "0.33",

    # --- Dysbiosis & Infection ---
    "dysbiosisIndexChart_data": json.dumps([15, 25, 30, 45, 65]), # Trend over time, last is current (65 - Severe)
    "PartE_Dysbiosis_Index": "65",
    
    # Infection Resistance [Barrier, Immune, PathRes, Mucin, AntiPep, Diversity]
    "infectionResistanceChart_data": json.dumps([40, 50, 60, 45, 55, 30]),
    
    # Dysbiosis Table
    "PartE_Table_Richness": "450", # Low
    "PartE_Table_PathogenLoad": "15%", # High
    "PartE_Table_SCFA": "25%", # Low
    "PartE_Table_Ratio": "2.5", # Low

    # --- Biochemical / SCFA ---
    # Chart format depends on config. Assuming simple bars/gauges
    "acetateChart_data": json.dumps([50]),
    "propionateChart_data": json.dumps([30]),
    "butyrateChart_data": json.dumps([10]),
    
    "PartF_SCFA_Acetate": "50",
    "PartF_SCFA_Propionate": "30",
    "PartF_SCFA_Butyrate": "10",
    "PartF_SCFA_Total": "90",
    
    # Calprotectin
    "PartF_Calprotectin_Value": "120", # Medium inflammation

    # H. pylori & Others
    "PartF_Hpylori_Ag": "Negative",
    "PartF_Hpylori_DNA": "Not Detected",
    "PartF_Cdiff_Toxin": "Negative",
    "PartF_Cdiff_DNA": "Not Detected",
    "PartF_Ecoli_Commensal": "Normal",
    "PartF_Ecoli_EAEC": "Not Detected",
    "PartF_Ecoli_ETEC": "Not Detected",
    "PartF_Ecoli_STEC": "Not Detected",

    # Blood Biomarkers
    "PartF_Blood_CRP": "2.5",
    "PartF_Blood_IL6": "5.0",
    "PartF_Blood_LPS": "15.0",
    "PartF_Blood_Glucose": "95",
    "PartF_Blood_HbA1c": "5.4",
    "PartF_Blood_Cholesterol": "180",
    "PartF_Blood_LDL": "100",
    "PartF_Blood_HDL": "50",
    "PartF_Blood_Triglycerides": "120",
    "PartF_Blood_Lymphocytes": "30",
    "PartF_Blood_IgA": "200",

    # --- Gut Axes (Network Score 0-100) ---
    "gutBrainAxisChart_data": json.dumps([45]), # Needs Improvement
    "gutLungAxisChart_data": json.dumps([75]), # Good
    "gutLiverAxisChart_data": json.dumps([60]), # Moderate
    "gutMuscleAxisChart_data": json.dumps([85]), # Optimal
    "gutJointAxisChart_data": json.dumps([30]), # Poor
    "gutAgingAxisChart_data": json.dumps([55]), # Moderate

    # --- Disease Risk (10 Diseases) ---
    # 0-50 = Low, >50 = High
    "diseaseRiskChart_data": json.dumps([80, 20, 60, 40, 90, 10, 70, 30, 50, 25]),
    
    # --- Food Intolerance (8 Groups) ---
    "foodIntoleranceChart_data": json.dumps([90, 30, 20, 80, 50, 10, 5, 25]),
    
    # --- AMR ---
    # Distribution (Donut)
    "amrDistributionChart_data": json.dumps([10, 5, 2, 1]), 
    # Burden (Donut/Bar)
    "amrGeneBurdenChart_data": json.dumps([15, 25, 40, 20]),
    
    # AMR Profile Tiles
    "PartF_Tile_Prevalence": "Moderate",
    "PartF_Tile_MDR": "Detected",
    "PartF_Tile_Critical": "None",

    # --- Nutrition Intake ---
    "nutritionIntakeChart_data": json.dumps([80, 60, 90, 40, 50]),

    # --- Beneficial & Pathogenic Table ---
    "Beneficial_Species_Name": "Bifidobacterium longum",
    "Beneficial_Species_Class": "Actinobacteria",
    "Beneficial_Species_Abundance": "Low (2%)",
    "Beneficial_Species_Impact": "Digestion, Immunity",
    
    "Pathogenic_Species_Name": "Clostridium difficile",
    "Pathogenic_Species_Class": "Firmicutes",
    "Pathogenic_Species_Abundance": "High (5%)",
    "Pathogenic_Species_Impact": "Inflammation, Diarrhea",

    # --- Personalized Diet (Part H) ---
    "PartH_Diet_Title": "Gut Restoration Plan - Phase 1",
    "PartH_Diet_Objective": "Reduce inflammation and repair gut barrier.",
    "PartH_Foods_Increase": "Bone Broth | Kefir | Sauerkraut | Wild Salmon | Blueberries",
    "PartH_Foods_Limit": "Processed Sugar | Gluten | Alcohol | Conventionally Raised Meat",
    "PartH_Supplements": "L-Glutamine (5g daily) | Probiotic (50B CFU) | Zinc Carnosine | Omega-3",
    "PartH_Lifestyle": "Intermittent Fasting (16:8) | Stress Management (Meditation) | Sleep 8 Hours",
    "PartH_Meal_Plan": "Breakfast: Smoothie with collagen|Lunch: Quinoa salad with salmon|Dinner: Chicken soup with veggies|Snack: Handful of almonds",

    # --- Food Allergies ---
    "PartF_Allergy_Dairy_IgE": "Neg", "PartF_Allergy_Dairy_IgG": "High",
    "PartF_Allergy_Eggs_IgE": "Neg",  "PartF_Allergy_Eggs_IgG": "Mod",
    "PartF_Allergy_Wheat_IgE": "Neg", "PartF_Allergy_Wheat_IgG": "High",
    "PartF_Allergy_Peanuts_IgE": "Pos", "PartF_Allergy_Peanuts_IgG": "Neg",
    "PartF_Allergy_TreeNuts_IgE": "Neg", "PartF_Allergy_TreeNuts_IgG": "Neg",
    
    # --- KEY TAKEAWAYS (Keys often dynamically generated or specific fields) ---
    # If the report uses "KEY" prefixed fields for list items, we would add them here.
    # Checking template... usually hardcoded or specific list.
}

# Convert to DataFrame
df = pd.DataFrame(list(data.items()), columns=["Field Name", "Value"])

# Save to CSV (Safer/Faster than Excel if dependencies missing)
output_file = "full_test_data.csv"
df.to_csv(output_file, index=False)

print(f"Successfully created {output_file} with {len(data)} data points.")
