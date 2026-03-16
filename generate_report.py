#!/usr/bin/env python3
"""
Gut Genics Report Automation Script
====================================
Master script for generating report-ready CSV files from patient sample data
and reference database files.

Usage:
    python3 generate_report.py --input patient_sample.xlsx --output report_data.csv
    python3 generate_report.py --input patient_sample.xlsx  # Outputs to patient_report.csv
"""

import argparse
import os
import sys
import json
import csv
from datetime import datetime

import pandas as pd
import numpy as np


# ============================================================================
# Configuration
# ============================================================================

REFERENCE_DB = 'All_data_for_database_June-July2025.xlsx'
REFERENCE_ODS = 'All_data_for_database_June-July2025.ods'
DEFAULT_OUTPUT = 'patient_report.csv'

# Expected sheet names in patient data
PATIENT_SHEETS = {
    'report_data': ['ReportData', 'Report', 'Data', 'Sheet1'],
    'taxonomy': ['Taxonomy', 'Sankey', 'TaxonomyData', 'SankeyData'],
    'diversity': ['Diversity', 'DiversityIndex', 'Indices'],
}

# CSV Field definitions (100 fields as per FULL_DATA_TEMPLATE.csv)
REQUIRED_FIELDS = [
    'PatientName', 'PatientID', 'SampleID', 'ReportDate', 'Age', 'Gender',
    'alphaBetaDiversityChart_data', 'rychIndexChart_data', 'shannonIndexChart_data',
    'simpsonIndexChart_data', 'kingdomDistributionChart_data',
]


# ============================================================================
# Data Loading Functions
# ============================================================================

def load_reference_data(db_path=None):
    """
    Load healthy baseline reference data from the database file.
    
    Returns:
        dict: Reference data including species baselines, diversity ranges, etc.
    """
    db_file = db_path or REFERENCE_DB
    if not os.path.exists(db_file):
        # Try ODS fallback
        if os.path.exists(REFERENCE_ODS):
            db_file = REFERENCE_ODS
            print(f"📁 Using ODS file: {db_file}")
        else:
            print(f"⚠️ Reference database not found: {db_file}")
            return {}
    
    try:
        xls = pd.ExcelFile(db_file, engine='openpyxl' if db_file.endswith('.xlsx') else 'odf')
        reference = {}
        
        # Load Healthy Microbiome Baseline
        if 'Healthy_Microbiome_Baseline' in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name='Healthy_Microbiome_Baseline')
            reference['microbiome_baseline'] = {}
            for _, row in df.iterrows():
                species = row.get('Species')
                if pd.notna(species) and species != 'Pathogens':
                    reference['microbiome_baseline'][species] = {
                        'mean': _safe_float(row.get('mean relative abundance', 0)),
                        'median': _safe_float(row.get('median relative abundance', 0)),
                        'q1': _safe_float(row.get('Range (Q1)', 0)),
                        'q3': _safe_float(row.get('Range(Q3)', 0)),
                    }
            print(f"✅ Loaded {len(reference['microbiome_baseline'])} species from baseline")
        
        # Load Diversity Index ranges
        reference['diversity_ranges'] = {
            'shannon': {'bad': [0, 1], 'intermediate': [2, 3], 'good': [3, 4], 'excellent': [4, 5]},
            'simpson': {'bad': [0, 0.4], 'intermediate': [0.4, 0.6], 'good': [0.6, 0.8], 'excellent': [0.8, 1.0]},
            'species_richness': {'bad': [0, 200], 'intermediate': [200, 500], 'good': [500, 800], 'excellent': [800, 1200]}
        }
        
        return reference
    
    except Exception as e:
        print(f"❌ Error loading reference data: {e}")
        return {}


def load_patient_data(filepath):
    """
    Load patient sample data from Excel or CSV file.
    
    Args:
        filepath: Path to the patient data file (xlsx, xls, csv)
        
    Returns:
        dict: Parsed patient data ready for report generation
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Patient data file not found: {filepath}")
    
    patient_data = {}
    
    if filepath.endswith('.csv'):
        # Parse CSV with Field Name, Value format
        df = pd.read_csv(filepath)
        cols = df.columns.tolist()
        key_col = next((c for c in cols if 'field' in c.lower() or 'name' in c.lower()), cols[0])
        val_col = next((c for c in cols if 'value' in c.lower()), cols[1] if len(cols) > 1 else None)
        
        if val_col:
            for _, row in df.iterrows():
                key = str(row[key_col]).strip() if pd.notna(row[key_col]) else None
                val = row[val_col]
                if key:
                    patient_data[key] = '' if pd.isna(val) else val
            print(f"✅ Loaded {len(patient_data)} fields from CSV")
    else:
        # Parse Excel file
        xls = pd.ExcelFile(filepath, engine='openpyxl')
        
        # Try to find ReportData sheet or similar
        sheet_name = None
        for candidate in PATIENT_SHEETS['report_data']:
            if candidate in xls.sheet_names:
                sheet_name = candidate
                break
        
        if not sheet_name:
            sheet_name = xls.sheet_names[0]
            print(f"ℹ️ Using first sheet: {sheet_name}")
        
        df = pd.read_excel(xls, sheet_name=sheet_name)
        cols = df.columns.tolist()
        
        # Try to detect Field Name / Value columns
        key_col = next((c for c in cols if 'field' in c.lower() or 'name' in c.lower()), cols[0])
        val_col = next((c for c in cols if 'value' in c.lower()), cols[1] if len(cols) > 1 else None)
        
        if val_col:
            for _, row in df.iterrows():
                key = str(row[key_col]).strip() if pd.notna(row[key_col]) else None
                val = row[val_col]
                if key:
                    # Clean key (remove BOM if present)
                    key = key.replace('\ufeff', '')
                    patient_data[key] = '' if pd.isna(val) else val
        
        # Check for Taxonomy/Sankey sheet
        for candidate in PATIENT_SHEETS['taxonomy']:
            if candidate in xls.sheet_names:
                sankey_df = pd.read_excel(xls, sheet_name=candidate)
                patient_data['taxonomySankeyChart_data'] = sankey_df.to_csv(index=False)
                print(f"✅ Found taxonomy data in sheet: {candidate}")
                break
        
        print(f"✅ Loaded {len(patient_data)} fields from Excel")
    
    return patient_data


def _safe_float(val):
    """Safely convert value to float."""
    if pd.isna(val):
        return 0.0
    try:
        if isinstance(val, str):
            val = val.strip()
            if val == '.' or val == '':
                return 0.0
        return float(val)
    except (ValueError, TypeError):
        return 0.0


# ============================================================================
# Data Processing Functions
# ============================================================================

def calculate_derived_metrics(patient_data, reference_data):
    """
    Calculate derived metrics from patient data using reference ranges.
    
    Args:
        patient_data: Raw patient data dict
        reference_data: Reference baselines
        
    Returns:
        dict: Patient data with additional calculated fields
    """
    data = patient_data.copy()
    
    # Ensure default date if not present
    if 'ReportDate' not in data or not data['ReportDate']:
        data['ReportDate'] = datetime.now().strftime('%Y-%m-%d')
    
    # Calculate F/B ratio status based on reference
    if 'Ratio_FB_Value' in data:
        fb_val = _safe_float(data['Ratio_FB_Value'])
        # Healthy F/B ratio is typically 0.5-2.0
        if fb_val < 0.5:
            data['Ratio_FB_Status'] = 'Low'
        elif fb_val > 2.0:
            data['Ratio_FB_Status'] = 'High'
        else:
            data['Ratio_FB_Status'] = 'Normal'
    
    # Set default chart values if missing
    chart_defaults = {
        'kingdomDistributionChart_data': '[95, 3, 1, 0.5, 0.5]',
        'familyDistributionChart_data': '[20, 25, 30, 25]',
        'phylumDistributionChart_data': '[40, 30, 20, 10]',
    }
    
    for key, default_val in chart_defaults.items():
        if key not in data or not data[key]:
            data[key] = default_val
    
    return data


def generate_output_csv(data, output_path):
    """
    Generate the output CSV file in the expected format.
    
    Args:
        data: Complete data dict with all report fields
        output_path: Path for output CSV file
    """
    # Read the template to get field order
    template_path = 'FULL_DATA_TEMPLATE.csv'
    if os.path.exists(template_path):
        with open(template_path, 'r') as f:
            reader = csv.reader(f)
            template_rows = list(reader)
            template_fields = [row[0] for row in template_rows[1:] if row]  # Skip header
    else:
        # Use all keys from data if no template
        template_fields = list(data.keys())
    
    # Write output CSV
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Field Name', 'Value', 'Description/Format'])
        
        for field in template_fields:
            value = data.get(field, '')
            # Convert non-string values
            if isinstance(value, (list, dict)):
                value = json.dumps(value)
            elif pd.isna(value):
                value = ''
            writer.writerow([field, value, ''])
        
        # Add any extra fields not in template
        extra_fields = set(data.keys()) - set(template_fields)
        for field in sorted(extra_fields):
            value = data.get(field, '')
            if isinstance(value, (list, dict)):
                value = json.dumps(value)
            elif pd.isna(value):
                value = ''
            writer.writerow([field, value, ''])
    
    print(f"✅ Generated output CSV: {output_path}")
    print(f"   Total fields: {len(template_fields) + len(extra_fields)}")


# ============================================================================
# Main Automation Function
# ============================================================================

def generate_report(input_file, output_file=None, reference_db=None):
    """
    Main automation function to generate report CSV from patient data.
    
    Args:
        input_file: Path to patient sample Excel/CSV file
        output_file: Path for output CSV (optional, defaults to patient_report.csv)
        reference_db: Path to reference database (optional)
        
    Returns:
        str: Path to generated output file
    """
    print("=" * 60)
    print("🧬 Gut Genics Report Generator")
    print("=" * 60)
    
    # Determine output path
    if not output_file:
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = f"{base_name}_report.csv"
    
    # Step 1: Load reference data
    print("\n📊 Step 1: Loading reference data...")
    reference_data = load_reference_data(reference_db)
    
    # Step 2: Load patient data
    print(f"\n📄 Step 2: Loading patient data from: {input_file}")
    patient_data = load_patient_data(input_file)
    
    # Step 3: Calculate derived metrics
    print("\n🔢 Step 3: Calculating derived metrics...")
    complete_data = calculate_derived_metrics(patient_data, reference_data)
    
    # Step 4: Generate output CSV
    print(f"\n💾 Step 4: Generating output CSV: {output_file}")
    generate_output_csv(complete_data, output_file)
    
    print("\n" + "=" * 60)
    print("✅ Report generation complete!")
    print(f"📁 Output file: {output_file}")
    print("=" * 60)
    
    return output_file


# ============================================================================
# CLI Entry Point
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description='Gut Genics Report Generator - Generate report CSV from patient data',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 generate_report.py --input patient_sample.xlsx
  python3 generate_report.py --input data.csv --output my_report.csv
  python3 generate_report.py --input sample.xlsx --reference custom_baseline.xlsx
        """
    )
    
    parser.add_argument(
        '-i', '--input',
        required=True,
        help='Path to patient sample data file (Excel or CSV)'
    )
    
    parser.add_argument(
        '-o', '--output',
        default=None,
        help='Path for output CSV file (default: <input_name>_report.csv)'
    )
    
    parser.add_argument(
        '-r', '--reference',
        default=None,
        help='Path to reference database file (default: All_data_for_database_June-July2025.xlsx)'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    args = parser.parse_args()
    
    try:
        output_file = generate_report(
            input_file=args.input,
            output_file=args.output,
            reference_db=args.reference
        )
        return 0
    except Exception as e:
        print(f"\n❌ Error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
