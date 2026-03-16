#!/usr/bin/env python3
"""
Create a comprehensive CSV file with all graph data from gut_genics_report.html
Including chart configurations, data values, and metadata
"""

import csv
import re
import json
from bs4 import BeautifulSoup
from pathlib import Path

def extract_comprehensive_data(html_file):
    """Extract comprehensive data about all charts and information"""
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    soup = BeautifulSoup(content, 'html.parser')
    
    graph_data = []
    
    # 1. Extract all chart/graph elements
    chart_elements = []
    
    # Canvas-based charts (Chart.js)
    for canvas in soup.find_all('canvas'):
        canvas_id = canvas.get('id', '')
        if canvas_id:
            chart_elements.append({
                'Chart ID': canvas_id,
                'Chart Type': 'Chart.js (Canvas)',
                'Section': get_section_name(canvas),
                'Container': get_parent_section(canvas)
            })
    
    # Div-based charts (Plotly)
    for div in soup.find_all('div'):
        div_id = div.get('id', '')
        if div_id and ('chart' in div_id.lower() or 'plot' in div_id.lower() or div_id == 'keystoneContainer'):
            chart_elements.append({
                'Chart ID': div_id,
                'Chart Type': 'Plotly (Div)' if 'plotly' in str(div).lower() else 'Container',
                'Section': get_section_name(div),
                'Container': get_parent_section(div)
            })
    
    # 2. Extract all data fields
    data_fields = soup.find_all(attrs={'data-field': True})
    for elem in data_fields:
        field_name = elem.get('data-field', '')
        field_value = elem.get_text(strip=True)
        field_id = elem.get('id', '')
        
        graph_data.append({
            'Type': 'Data Field',
            'Identifier': field_name,
            'Value': field_value,
            'Element': elem.name,
            'Element ID': field_id,
            'Section': get_section_name(elem),
            'Description': get_field_description(field_name)
        })
    
    # 3. Add chart elements to data
    for chart in chart_elements:
        graph_data.append({
            'Type': 'Chart',
            'Identifier': chart['Chart ID'],
            'Value': chart['Chart Type'],
            'Element': chart['Chart Type'].split()[0],
            'Element ID': chart['Chart ID'],
            'Section': chart['Section'],
            'Description': get_chart_description(chart['Chart ID'])
        })
    
    return graph_data

def get_section_name(element):
    """Get the section name for an element"""
    # Look for parent sections
    parents = element.find_parents(['div', 'section'])
    for parent in parents:
        parent_class = ' '.join(parent.get('class', []))
        if 'part-section' in parent_class:
            # Try to extract section identifier
            if 'part-a' in parent_class:
                return 'Part A - Overview'
            elif 'part-b' in parent_class:
                return 'Part B - Functional Insights'
            elif 'part-c' in parent_class:
                return 'Part C - Gut-Organ Axes'
            elif 'part-d' in parent_class:
                return 'Part D - Disease Risk'
            elif 'part-e' in parent_class:
                return 'Part E - Clinical Analysis'
            elif 'part-f' in parent_class:
                return 'Part F - Biochemical Tests'
        
        # Look for subsection titles
        title_elem = parent.find('h3', class_='subsection-title')
        if title_elem:
            return title_elem.get_text(strip=True)
    
    return 'Unknown Section'

def get_parent_section(element):
    """Get parent section class"""
    parents = element.find_parents('div', class_=lambda x: x and 'part-section' in ' '.join(x if isinstance(x, list) else [x]))
    if parents:
        return ' '.join(parents[0].get('class', []))
    return ''

def get_chart_description(chart_id):
    """Get description for a chart based on its ID"""
    descriptions = {
        'evennessIndexChart': 'Evenness Index - Measures how evenly microbial species are distributed in the community',
        'evennessIndexChart_ref': 'Evenness Index Reference Data - Healthy baseline values for comparison',
        'rychIndexChart': 'RYCH Index - Microbial diversity indicator',
        'shannonIndexChart': 'Shannon Index - Species diversity and evenness',
        'simpsonIndexChart': 'Simpson Index - Probability two species are different',
        'kingdomDistributionChart': 'Kingdom-level taxonomic distribution',
        'taxonomySankeyChart': 'Sankey flow from Kingdom to Genus (Top 40 genera)',
        'phylumDistributionChart': 'Phylum-level bacterial distribution',
        'familyDistributionChart': 'Family-level bacterial distribution',
        'microbiomeBaselineBoxPlot': 'Comparison with healthy baseline',
        'beneficialHarmfulChart': 'Beneficial vs harmful bacteria ratio',
        'keystoneContainer': 'Functional keystone microbes',
        'ratioFBChart': 'Firmicutes/Bacteroidetes ratio',
        'ratioPAChart': 'Proteobacteria/Actinobacteria ratio',
        'ratioPBChart': 'Prevotella/Bacteroides ratio',
        'acetateChart': 'Acetate production levels',
        'propionateChart': 'Propionate production levels',
        'butyrateChart': 'Butyrate production levels',
        'vitaminB1Chart': 'Vitamin B1 (Thiamine) production',
        'vitaminB2Chart': 'Vitamin B2 (Riboflavin) production',
        'vitaminB3Chart': 'Vitamin B3 (Niacin) production',
        'vitaminB5Chart': 'Vitamin B5 (Pantothenic acid) production',
        'vitaminB6Chart': 'Vitamin B6 (Pyridoxine) production',
        'vitaminB7Chart': 'Vitamin B7 (Biotin) production',
        'vitaminB9Chart': 'Vitamin B9 (Folate) production',
        'vitaminB12Chart': 'Vitamin B12 (Cobalamin) production',
        'vitaminK2Chart': 'Vitamin K2 production',
        'gutBrainAxisChart': 'Gut-Brain axis health status',
        'gutLungAxisChart': 'Gut-Lung axis health status',
        'gutLiverAxisChart': 'Gut-Liver axis health status',
        'gutMuscleAxisChart': 'Gut-Muscle axis health status',
        'gutJointAxisChart': 'Gut-Joint axis health status',
        'gutAgingAxisChart': 'Gut-Aging axis health status',
        'diseaseRiskChart': 'Disease risk assessment profile',
        'foodIntoleranceChart': 'Food intolerance profile',
        'amrDistributionChart': 'Antimicrobial resistance gene distribution',
        'dysbiosisIndexChart': 'Dysbiosis index over time',
        'infectionResistanceChart': 'Infection resistance capacity',
        'amrGeneBurdenChart': 'AMR gene burden by drug class',
        'nutritionIntakeChart': 'Nutritional intake analysis'
    }
    return descriptions.get(chart_id, f'Chart: {chart_id}')

def get_field_description(field_name):
    """Get description for a data field"""
    descriptions = {
        'PatientName': 'Patient full name',
        'patient-name': 'Patient name',
        'patient-age': 'Patient age',
        'patient-gender': 'Patient gender',
        'sample-id': 'Sample/Report ID',
        'report-date': 'Report generation date',
        'Ratio_FB_Value': 'Firmicutes/Bacteroidetes ratio value',
        'Ratio_PA_Value': 'Proteobacteria/Actinobacteria ratio value',
        'Ratio_PB_Value': 'Prevotella/Bacteroides ratio value',
        'PartE_Dysbiosis_Index': 'Clinical dysbiosis index score',
        'PartE_Shannon_Index': 'Clinical Shannon diversity value',
        'PartE_Table_Richness': 'Bacterial richness (OTU count)',
        'PartE_Table_PathogenLoad': 'Pathogenic load percentage',
        'PartE_Table_SCFA': 'Short-chain fatty acid producer abundance',
        'PartE_Table_Ratio': 'Beneficial/Pathogenic bacteria ratio'
    }
    return descriptions.get(field_name, f'Data field: {field_name}')

def main():
    base_dir = Path(__file__).parent
    original_file = base_dir / 'gut_genics_report.html'
    output_csv = base_dir / 'gut_genics_all_graphs_data.csv'
    
    print("=" * 70)
    print("🧬 GUT GENICS COMPREHENSIVE GRAPH DATA EXTRACTION")
    print("=" * 70)
    
    print("\n📊 Extracting all graph data, metrics, and information...")
    data = extract_comprehensive_data(original_file)
    
    # Write to CSV
    if data:
        with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Type', 'Identifier', 'Value', 'Element', 'Element ID', 'Section', 'Description']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        
        print(f"\n✅ Comprehensive CSV created: {output_csv}")
        print(f"   📈 Total entries: {len(data)}")
        
        # Count by type
        charts = [d for d in data if d['Type'] == 'Chart']
        fields = [d for d in data if d['Type'] == 'Data Field']
        
        print(f"\n📊 Breakdown:")
        print(f"   • Charts/Graphs: {len(charts)}")
        print(f"   • Data Fields: {len(fields)}")
        
        # Show sections
        sections = set(d['Section'] for d in data)
        print(f"\n📂 Sections covered: {len(sections)}")
        for section in sorted(sections):
            count = len([d for d in data if d['Section'] == section])
            print(f"   • {section}: {count} items")
    
    print("\n" + "=" * 70)
    print("✅ EXTRACTION COMPLETE")
    print("=" * 70)

if __name__ == '__main__':
    main()
