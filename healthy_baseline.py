"""
Healthy Microbiome Baseline Data Module

Loads healthy reference values from All_data_for_database_June-July2025.ods
for use in report chart calculations.
"""

import os
import pandas as pd
import json

# Path to the database file
ODS_FILE = os.path.join(os.path.dirname(__file__), 'All_data_for_database_June-July2025.ods')

# Cache for loaded data
_cache = {}


def _load_ods():
    """Load ODS file with caching"""
    if 'xls' not in _cache:
        try:
            _cache['xls'] = pd.ExcelFile(ODS_FILE, engine='odf')
        except Exception as e:
            print(f"Error loading ODS file: {e}")
            return None
    return _cache['xls']


def _safe_float(val):
    """Safely convert value to float, handling '.' and other non-numeric strings"""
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

def get_healthy_microbiome_baseline():
    """
    Load the Healthy_Microbiome_Baseline sheet
    Returns dict with species as keys and their reference values
    """
    if 'microbiome_baseline' in _cache:
        return _cache['microbiome_baseline']
    
    xls = _load_ods()
    if xls is None:
        return {}
    
    try:
        df = pd.read_excel(xls, sheet_name='Healthy_Microbiome_Baseline')
        
        baseline = {}
        for _, row in df.iterrows():
            species = row['Species']
            if pd.notna(species):
                baseline[species] = {
                    'mean': _safe_float(row.get('mean relative abundance', 0)),
                    'median': _safe_float(row.get('median relative abundance', 0)),
                    'q1': _safe_float(row.get('Range (Q1)', 0)),
                    'q3': _safe_float(row.get('Range(Q3)', 0)),
                }
        
        _cache['microbiome_baseline'] = baseline
        return baseline
    except Exception as e:
        print(f"Error loading Healthy_Microbiome_Baseline: {e}")
        return {}


def get_diversity_index_ranges():
    """
    Load diversity index healthy ranges from database
    Returns dict with index names and their healthy ranges
    """
    if 'diversity_index' in _cache:
        return _cache['diversity_index']
    
    # Based on Diversity_Index sheet analysis:
    # Shannon Index: 0-1 bad, 2-3 intermediate, 4-5 excellent
    ranges = {
        'shannon': {
            'bad': [0, 1],
            'intermediate': [2, 3],
            'good': [3, 4],
            'excellent': [4, 5]
        },
        'simpson': {
            'bad': [0, 0.4],
            'intermediate': [0.4, 0.6],
            'good': [0.6, 0.8],
            'excellent': [0.8, 1.0]
        },
        'species_richness': {
            'bad': [0, 200],
            'intermediate': [200, 500],
            'good': [500, 800],
            'excellent': [800, 1200]
        }
    }
    
    _cache['diversity_index'] = ranges
    return ranges


def get_keystone_species_baselines():
    """
    Get baseline values for keystone species from Healthy_Microbiome_Baseline
    """
    baseline = get_healthy_microbiome_baseline()
    
    # Map of keystone species to their baseline values
    keystone_map = {
        'Akkermansia': None,  # Need to find in baseline
        'Faecalibacterium prausnitzii': baseline.get('Faecalibacterium prausnitzii'),
        'Bifidobacterium longum': baseline.get('Bifidobacterium longum'),
        'Roseburia intestinalis': baseline.get('Roseburia intestinalis'),
        'Roseburia hominis': baseline.get('Roseburia hominis'),
    }
    
    return {k: v for k, v in keystone_map.items() if v is not None}


def get_all_baselines_json():
    """
    Get all baseline data as a JSON-serializable dict for frontend
    """
    baselines = {
        'microbiome_species': get_healthy_microbiome_baseline(),
        'diversity_ranges': get_diversity_index_ranges(),
        'keystone_species': get_keystone_species_baselines(),
    }
    
    return baselines


def get_baselines_for_template():
    """
    Get healthy baselines formatted for template injection
    Returns a JSON string that can be embedded in JavaScript
    """
    return json.dumps(get_all_baselines_json())


# Preload data on import
if os.path.exists(ODS_FILE):
    get_healthy_microbiome_baseline()
