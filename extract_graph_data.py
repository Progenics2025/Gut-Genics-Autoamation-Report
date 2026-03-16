#!/usr/bin/env python3
"""
Extract all graph data from gut_genics_report.html and create a comprehensive CSV file.
Also identify missing sections in modern_fixed.html
"""

import re
import csv
import json
from bs4 import BeautifulSoup
from pathlib import Path

def extract_chart_ids(html_file):
    """Extract all chart/graph IDs from HTML file"""
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all elements with ID containing 'chart', 'Chart', or 'container'
    soup = BeautifulSoup(content, 'html.parser')
    
    chart_elements = []
    
    # Find canvas elements
    for canvas in soup.find_all('canvas'):
        if canvas.get('id'):
            chart_elements.append({
                'id': canvas.get('id'),
                'type': 'canvas',
                'element': str(canvas)
            })
    
    # Find div elements with chart-related IDs
    for div in soup.find_all('div'):
        div_id = div.get('id', '')
        if any(keyword in div_id.lower() for keyword in ['chart', 'container', 'plot']):
            chart_elements.append({
                'id': div_id,
                'type': 'div',
                'element': str(div)[:200]  # First 200 chars
            })
    
    return chart_elements

def extract_javascript_data(html_file):
    """Extract data from JavaScript sections"""
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find script tags
    soup = BeautifulSoup(content, 'html.parser')
    scripts = soup.find_all('script')
    
    data_objects = []
    
    for script in scripts:
        script_content = script.string
        if script_content:
            # Look for data patterns
            # Pattern 1: Chart.js data objects
            chart_data_pattern = r'data:\s*{[^}]+labels:\s*\[[^\]]+\][^}]*datasets:\s*\[[^\]]+\]'
            matches = re.finditer(chart_data_pattern, script_content, re.DOTALL)
            for match in matches:
                data_objects.append({
                    'type': 'chart.js',
                    'data': match.group(0)[:500]  # First 500 chars
                })
            
            # Pattern 2: Plotly data
            plotly_pattern = r'Plotly\.(newPlot|react)\([^)]+\)'
            matches = re.finditer(plotly_pattern, script_content, re.DOTALL)
            for match in matches:
                data_objects.append({
                    'type': 'plotly',
                    'data': match.group(0)[:500]
                })
    
    return data_objects

def compare_files(original_file, modern_file):
    """Compare chart IDs between files"""
    original_charts = extract_chart_ids(original_file)
    modern_charts = extract_chart_ids(modern_file)
    
    original_ids = {chart['id'] for chart in original_charts if chart['id']}
    modern_ids = {chart['id'] for chart in modern_charts if chart['id']}
    
    missing_in_modern = original_ids - modern_ids
    extra_in_modern = modern_ids - original_ids
    common = original_ids & modern_ids
    
    return {
        'original_count': len(original_ids),
        'modern_count': len(modern_ids),
        'common': sorted(common),
        'missing_in_modern': sorted(missing_in_modern),
        'extra_in_modern': sorted(extra_in_modern)
    }

def create_comprehensive_csv(original_file, output_csv):
    """Create a CSV with all chart data"""
    chart_data = []
    
    with open(original_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    soup = BeautifulSoup(content, 'html.parser')
    
    # Extract all data-field attributes (these contain data bindings)
    data_fields = soup.find_all(attrs={'data-field': True})
    for elem in data_fields:
        field_name = elem.get('data-field')
        field_value = elem.get_text(strip=True)
        chart_data.append({
            'Category': 'Data Field',
            'Field Name': field_name,
            'Value': field_value,
            'Element Type': elem.name,
            'Element ID': elem.get('id', ''),
            'Element Class': ' '.join(elem.get('class', []))
        })
    
    # Extract chart IDs
    charts = extract_chart_ids(original_file)
    for chart in charts:
        chart_data.append({
            'Category': 'Chart Element',
            'Field Name': chart['id'],
            'Value': '',
            'Element Type': chart['type'],
            'Element ID': chart['id'],
            'Element Class': ''
        })
    
    # Write to CSV
    if chart_data:
        with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Category', 'Field Name', 'Value', 'Element Type', 'Element ID', 'Element Class']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(chart_data)
        
        print(f"✅ CSV file created: {output_csv}")
        print(f"   Total entries: {len(chart_data)}")
    else:
        print("❌ No chart data found")

def main():
    base_dir = Path(__file__).parent
    original_file = base_dir / 'gut_genics_report.html'
    modern_file = base_dir / 'gut_genics_report_modern_fixed (1).html'
    output_csv = base_dir / 'gut_genics_comprehensive_report_data.csv'
    output_json = base_dir / 'chart_comparison.json'
    
    print("=" * 60)
    print("GUT GENICS REPORT DATA EXTRACTION")
    print("=" * 60)
    
    # 1. Compare files
    print("\n📊 Comparing HTML files...")
    comparison = compare_files(original_file, modern_file)
    
    print(f"\n📈 COMPARISON RESULTS:")
    print(f"   Original file charts: {comparison['original_count']}")
    print(f"   Modern file charts: {comparison['modern_count']}")
    print(f"   Common charts: {len(comparison['common'])}")
    print(f"   Missing in modern: {len(comparison['missing_in_modern'])}")
    print(f"   Extra in modern: {len(comparison['extra_in_modern'])}")
    
    if comparison['missing_in_modern']:
        print(f"\n⚠️  MISSING CHARTS IN MODERN FILE:")
        for chart_id in comparison['missing_in_modern']:
            print(f"      - {chart_id}")
    
    # Save comparison to JSON
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(comparison, f, indent=2)
    print(f"\n✅ Comparison saved to: {output_json}")
    
    # 2. Create comprehensive CSV
    print("\n📝 Creating comprehensive CSV...")
    create_comprehensive_csv(original_file, output_csv)
    
    print("\n" + "=" * 60)
    print("EXTRACTION COMPLETE")
    print("=" * 60)

if __name__ == '__main__':
    main()
