#!/usr/bin/env python3
"""
Script to extract data from All_data_for_database_June-July2025.xlsx
and populate FULL_DATA_TEMPLATE.csv with actual values.

This script reads from multiple sheets in the Excel file and maps
the data to the corresponding fields in the CSV template.
"""

import pandas as pd
import json
from datetime import datetime

def extract_excel_data(excel_path):
    """Extract all relevant data from the Excel file."""
    xls = pd.ExcelFile(excel_path)
    data = {}
    
    # ========== 1. Diversity Index Sheet ==========
    try:
        diversity_df = pd.read_excel(xls, sheet_name='Diversity_Index', header=None)
        # Parse the structured data
        for idx, row in diversity_df.iterrows():
            label = str(row[0]).strip() if pd.notna(row[0]) else ''
            if 'Species Richness' in label:
                data['evennessIndexChart_data'] = f"[{min(float(row[1])/100, 1.0)}]"
                data['rychIndexChart_data'] = f"[{row[1]}]"  # Same as species richness
            elif 'Shannon Index' in label:
                data['shannonIndexChart_data'] = f"[{row[1]}]"
            elif 'Simpson Index' in label:
                data['simpsonIndexChart_data'] = f"[{row[1]}]"
    except Exception as e:
        print(f"Warning: Could not parse Diversity_Index sheet: {e}")
    
    # ========== 2. Test Data Sheet (Kingdom Distribution) ==========
    try:
        test_df = pd.read_excel(xls, sheet_name='test_data', header=None)
        kingdom_data = []
        for idx, row in test_df.iterrows():
            name = str(row[0]).strip() if pd.notna(row[0]) else ''
            if name == 'Bacteria':
                kingdom_data.append(float(row[2]) if pd.notna(row[2]) else 85)
            elif name == 'Eukaryota':
                kingdom_data.append(float(row[2]) if pd.notna(row[2]) else 5)
            elif name == 'Archaea':
                kingdom_data.append(float(row[2]) if pd.notna(row[2]) else 5)
            elif name == 'Viruses':
                kingdom_data.append(float(row[2]) if pd.notna(row[2]) else 3)
        
        if len(kingdom_data) >= 4:
            # Add "Others" as remainder
            others = max(0, 100 - sum(kingdom_data))
            kingdom_data.append(round(others, 2))
            data['kingdomDistributionChart_data'] = json.dumps(kingdom_data)
        
        # Extract top bacteria for beneficial/harmful chart
        top_bacteria = []
        top_bacteria_names = []
        in_bacteria_section = False
        for idx, row in test_df.iterrows():
            name = str(row[0]).strip() if pd.notna(row[0]) else ''
            if 'Top abundant species of Bacteria' in name:
                in_bacteria_section = True
                continue
            if in_bacteria_section and pd.notna(row[1]) and len(top_bacteria) < 10:
                top_bacteria.append(float(row[1]))
                top_bacteria_names.append(name)
            if in_bacteria_section and pd.isna(row[0]):
                in_bacteria_section = False
        
        if top_bacteria:
            data['keystoneChart_data'] = json.dumps(top_bacteria[:5])
            data['keystoneChart_labels'] = json.dumps(top_bacteria_names[:5])
            
    except Exception as e:
        print(f"Warning: Could not parse test_data sheet: {e}")
    
    # ========== 3. Healthy Microbiome Baseline Sheet ==========
    try:
        baseline_df = pd.read_excel(xls, sheet_name='Healthy_Microbiome_Baseline', header=0)
        # This data is used for the box plot comparisons
        # Extract Q1, Median, Q3 for healthy bacteria
        healthy_baseline = []
        for idx, row in baseline_df.iterrows():
            if idx >= 19:  # Skip after healthy bacteria section
                break
            species = row['Species'] if 'Species' in row else row.iloc[0]
            if pd.notna(species) and 'Pathogen' not in str(species):
                healthy_baseline.append({
                    'species': str(species),
                    'q1': float(row['Range (Q1)']) if pd.notna(row.get('Range (Q1)')) else 0,
                    'q3': float(row['Range(Q3)']) if pd.notna(row.get('Range(Q3)')) else 0,
                    'median': float(row['median relative abundance']) if pd.notna(row.get('median relative abundance')) else 0
                })
        

            
    except Exception as e:
        print(f"Warning: Could not parse Healthy_Microbiome_Baseline sheet: {e}")
    
    # ========== 4. SCFA Sheet ==========
    try:
        scfa_df = pd.read_excel(xls, sheet_name='SCFA', header=0)
        # Count producers for each SCFA type
        acetate_count = len(scfa_df[scfa_df.columns[0]].dropna())
        butyrate_count = len(scfa_df[scfa_df.columns[1]].dropna()) if len(scfa_df.columns) > 1 else 0
        propionate_count = len(scfa_df[scfa_df.columns[2]].dropna()) if len(scfa_df.columns) > 2 else 0
        
        # Normalize to percentages
        total = acetate_count + butyrate_count + propionate_count or 1
        data['acetateChart_data'] = f"[{round(acetate_count/total*100, 1)}]"
        data['butyrateChart_data'] = f"[{round(butyrate_count/total*100, 1)}]"
        data['propionateChart_data'] = f"[{round(propionate_count/total*100, 1)}]"
        
    except Exception as e:
        print(f"Warning: Could not parse SCFA sheet: {e}")
    
    # ========== 5. Vitamin Sheet ==========
    try:
        vitamin_df = pd.read_excel(xls, sheet_name='Vitamin', header=0)
        # Count producers for each vitamin
        vitamin_cols = vitamin_df.columns.tolist()
        vitamin_mapping = {
            'B1': 'vitaminB1Chart_data',
            'B2': 'vitaminB2Chart_data',
            'B3': 'vitaminB3Chart_data',
            'B5': 'vitaminB5Chart_data',
            'B6': 'vitaminB6Chart_data',
            'B7': 'vitaminB7Chart_data',
            'B9': 'vitaminB9Chart_data',
            'B12': 'vitaminB12Chart_data',
            'K': 'vitaminK2Chart_data'
        }
        
        for col in vitamin_cols:
            for vitamin_key, field_name in vitamin_mapping.items():
                if vitamin_key in str(col):
                    producer_count = len(vitamin_df[col].dropna())
                    # Normalize to a score (0-100)
                    score = min(100, round(producer_count / 50 * 100, 1))
                    data[field_name] = f"[{score}]"
                    break
                    
    except Exception as e:
        print(f"Warning: Could not parse Vitamin sheet: {e}")
    
    return data

def create_full_template(excel_path, output_path):
    """Create a populated FULL_DATA_TEMPLATE.csv from Excel data."""
    
    # Extract data from Excel
    extracted_data = extract_excel_data(excel_path)
    
    # Default template values
    template = {
        'PatientName': 'Sample Patient',
        'PatientID': 'P-2024-001',
        'SampleID': 'S-123456',
        'ReportDate': datetime.now().strftime('%Y-%m-%d'),
        'Age': '35',
        'Gender': 'Male',
        
        # Diversity metrics (will be overwritten if found in Excel)
        'evennessIndexChart_data': '[0.79]',
        'evennessIndexChart_ref_data': '[0.4, 0.5, 0.6, 0.7, 0.8, 0.9]',
        'rychIndexChart_data': '[145]',
        'shannonIndexChart_data': '[3.1]',
        'simpsonIndexChart_data': '[0.82]',
        
        # Kingdom distribution
        'kingdomDistributionChart_data': '[85, 8, 4, 2, 1]',
        
        # Family distribution
        'familyDistributionChart_data': '[15, 25, 35, 25]',
        
        
        # Pathogens
        'beneficialHarmfulChart_data': '[1.2, 0.5, 0.1, 0.0, 0.8]',
        'beneficialHarmfulChart_labels': "['E. coli', 'C. difficile', 'Salmonella', 'Campylobacter', 'S. aureus']",
        
        # Keystone
        'keystoneChart_data': '[3.5, 12.0, 4.2, 1.8, 5.5]',
        
        # Ratios
        'Ratio_FB_Value': '0.233',
        'Ratio_FB_IQR': '0.351 - 2.989',
        'ratioFBChart_data': '[61.89, 10.43]',
        'Ratio_PA_Value': '0.988',
        'Ratio_PA_IQR': '0.374 - 8.936',
        'ratioPAChart_data': '[1.91, 0.45]',
        'Ratio_PB_Value': '0.457',
        'Ratio_PB_IQR': '0.341 - 4.218',
        'ratioPBChart_data': '[13.73, 10.50]',
        
        # Phylum
        'phylumDistributionChart_data': '[40, 30, 20, 10]',
        
        # SCFAs
        'acetateChart_data': '[40, 42, 45, 48]',
        'propionateChart_data': '[20, 22, 21, 23]',
        'butyrateChart_data': '[15, 17, 18, 20]',
        
        # Vitamins
        'vitaminB1Chart_data': '[70, 75, 78, 80]',
        'vitaminB2Chart_data': '[60, 65, 68, 70]',
        'vitaminB3Chart_data': '[80, 82, 85, 88]',
        'vitaminB5Chart_data': '[50, 52, 55, 58]',
        'vitaminB6Chart_data': '[65, 68, 70, 72]',
        'vitaminB7Chart_data': '[75, 78, 80, 82]',
        'vitaminB9Chart_data': '[85, 88, 90, 92]',
        'vitaminB12Chart_data': '[45, 48, 50, 52]',
        'vitaminCChart_data': '[90, 92, 95, 98]',
        'vitaminK2Chart_data': '[55, 58, 60, 62]',
        
        # Gut Axis scores
        'gutBrainAxisChart_data': '[70]',
        'gutLungAxisChart_data': '[65]',
        'gutLiverAxisChart_data': '[80]',
        'gutMuscleAxisChart_data': '[55]',
        'gutJointAxisChart_data': '[90]',
        'gutAgingAxisChart_data': '[75]',
        
        # Disease risk
        'diseaseRiskChart_data': '[20, 30, 40, 50, 60, 70, 80, 90, 10, 20]',
        
        # Food intolerance
        'foodIntoleranceChart_data': '[10, 20, 30, 40, 50]',
        
        # AMR
        'amrDistributionChart_data': '[5, 10, 15]',
        'dysbiosisIndexChart_data': '[60, 55, 50, 45, 40, 35]',
        'infectionResistanceChart_data': '[70, 75, 80, 85, 90, 95]',
        'amrGeneBurdenChart_data': '[2, 4, 6, 8, 10, 12, 14, 16]',
        
        # Nutrition
        'nutritionIntakeChart_data': '[50, 25, 25]',
        
        # Part E Table
        'PartE_Table_Richness': '485',
        'PartE_Table_PathogenLoad': '12.5',
        'PartE_Table_SCFA': '25.4',
        'PartE_Table_Ratio': '3.2',
        
        # Part F Allergy
        'PartF_Allergy_Dairy_IgE': '0.15 kU/L',
        'PartF_Allergy_Dairy_IgG': '45 U/mL',
        'PartF_Allergy_Eggs_IgE': '0.01 kU/L',
        'PartF_Allergy_Eggs_IgG': '12 U/mL',
        'PartF_Allergy_Wheat_IgE': '0.05 kU/L',
        'PartF_Allergy_Wheat_IgG': '35 U/mL',
        'PartF_Allergy_Peanuts_IgE': '0.02 kU/L',
        'PartF_Allergy_Peanuts_IgG': '8 U/mL',
        'PartF_Allergy_TreeNuts_IgE': '0.03 kU/L',
        'PartF_Allergy_TreeNuts_IgG': '15 U/mL',
        
        # Part F SCFA
        'PartF_SCFA_Acetate': '55',
        'PartF_SCFA_Propionate': '12',
        'PartF_SCFA_Butyrate': '6',
        'PartF_SCFA_Total': '120',
        
        # Part F Markers
        'PartF_Calprotectin_Value': '35',
        'PartF_Hpylori_Ag': 'Negative',
        'PartF_Hpylori_DNA': 'Negative',
        'PartF_Cdiff_Toxin': 'Negative',
        'PartF_Cdiff_DNA': 'Negative',
        'PartF_Ecoli_Commensal': 'Normal',
        'PartF_Ecoli_EAEC': 'Negative',
        'PartF_Ecoli_ETEC': 'Negative',
        'PartF_Ecoli_STEC': 'Negative',
        
        # Part F Blood
        'PartF_Blood_CRP': '1.2',
        'PartF_Blood_IL6': '4.5',
        'PartF_Blood_LPS': '5.0',
        'PartF_Blood_Glucose': '85',
        'PartF_Blood_HbA1c': '5.2',
        'PartF_Blood_Cholesterol': '180',
        'PartF_Blood_LDL': '110',
        'PartF_Blood_HDL': '60',
        'PartF_Blood_Triglycerides': '120',
        'PartF_Blood_Lymphocytes': '2.5',
        'PartF_Blood_IgA': '150',
        
        # Part H Diet Plan
        'PartH_Diet_Title': 'Personalized Gut Restoration Plan for Low Butyrate & Dysbiosis',
        'PartH_Diet_Objective': 'Based on your microbiome analysis showing reduced butyrate production and mild dysbiosis, this protocol focuses on increasing fiber intake from diverse sources.',
        'PartH_Foods_Increase': 'High-fiber vegetables (Broccoli, Brussels sprouts)|Fermented foods (Kimchi, Sauerkraut, Kefir)|Resistant starch (Cooked potatoes, Green bananas)|Whole grains (Oats, Barley, Quinoa)',
        'PartH_Foods_Limit': 'Refined sugars and processed carbohydrates|Red meat (limit to once per week)|Artificial sweeteners|Ultra-processed foods',
        'PartH_Supplements': 'Prebiotic fiber blend (Inulin + FOS) - 5g daily|Probiotic multi-strain (10 billion CFU)|Butyrate supplement - 300mg twice daily',
        'PartH_Meal_Plan': 'Breakfast: Overnight oats with berries|Lunch: Mixed green salad with salmon|Dinner: Stir-fried vegetables with tempeh',
        'PartH_Lifestyle': 'Eat meals at consistent times|Stay hydrated (2-3 liters water daily)|Practice stress management|Ensure 7-8 hours quality sleep'
    }
    
    # Update template with extracted data
    template.update(extracted_data)
    
    # Descriptions for each field
    descriptions = {
        'PatientName': 'Patient Full Name',
        'PatientID': 'Unique Patient ID',
        'SampleID': 'Sample Barcode/ID',
        'ReportDate': 'YYYY-MM-DD',
        'Age': 'Patient Age (Years)',
        'Gender': 'Patient Gender (Male/Female)',
        'alphaBetaDiversityChart_data': 'Alpha Diversity Score (Observed Species)',
        'rychIndexChart_data': 'RYCH Index Score (Richness)',
        'shannonIndexChart_data': 'Shannon Index Score (Diversity)',
        'simpsonIndexChart_data': 'Simpson Index Score (Dominance)',
        'kingdomDistributionChart_data': 'Bubble Chart Data (Bacteria, Eukaryota, Archaea, Virus, Others)',
    }
    
    # Write to CSV
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('Field Name,Value,Description/Format\n')
        for key, value in template.items():
            # Escape quotes in values
            value_str = str(value).replace('"', '""')
            desc = descriptions.get(key, '')
            f.write(f'{key},"{value_str}","{desc}"\n')
    
    print(f"✅ Created {output_path}")
    print(f"   Total fields: {len(template)}")
    return template

if __name__ == '__main__':
    excel_path = 'All_data_for_database_June-July2025.xlsx'
    output_path = 'FULL_DATA_TEMPLATE_GENERATED.csv'
    
    result = create_full_template(excel_path, output_path)
    
    # Print extracted values that differ from defaults
    print("\n📊 Extracted values from Excel:")
    for key in ['alphaBetaDiversityChart_data', 'shannonIndexChart_data', 'simpsonIndexChart_data', 
                'kingdomDistributionChart_data', 'rychIndexChart_data']:
        if key in result:
            print(f"   {key}: {result[key]}")
