import os
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for, send_file, send_from_directory
from werkzeug.utils import secure_filename
import healthy_baseline

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'csv', 'xlsx'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def parse_data(filepath):
    """
    Parses the uploaded CSV/Excel file.
    Expected format: Field Name, Value columns.
    Returns a dictionary of data to be injected into the template.
    """
    try:
        data = {}
        if filepath.endswith('.csv'):
            df = pd.read_csv(filepath)
            # Basic CSV parsing - assumes legacy format
            cols = df.columns.tolist()
            key_col = next((c for c in cols if 'field' in c.lower() or 'name' in c.lower()), None)
            val_col = next((c for c in cols if 'value' in c.lower()), None)
            if key_col and val_col:
                data = dict(zip(df[key_col], df[val_col]))
        else:
            # Excel Handling - Support Multiple Sheets
            xls = pd.ExcelFile(filepath)
            
            # 1. Parse Main Data (First Sheet)
            df = pd.read_excel(xls, sheet_name=0)
            cols = df.columns.tolist()
            key_col = next((c for c in cols if 'field' in c.lower() or 'name' in c.lower()), None)
            val_col = next((c for c in cols if 'value' in c.lower()), None)
            
            if key_col and val_col:
                data = dict(zip(df[key_col], df[val_col]))
            
            # 2. Check for Sankey Data Sheet
            # Look for exact match or case-insensitive match
            sheet_names = xls.sheet_names
            sankey_sheet = next((s for s in sheet_names if 'sankey' in s.lower()), None)
            
            if sankey_sheet:
                print(f"Found Sankey data sheet: {sankey_sheet}")
                sankey_df = pd.read_excel(xls, sheet_name=sankey_sheet)
                # Convert to CSV string to be compatible with the frontend parser
                # Enforce comma separator to match frontend expectation
                data['taxonomySankeyChart_data'] = sankey_df.to_csv(index=False)

        # Fallback if dictionary parsing failed but we ended up with empty data
        # (Though we raise error below if keys aren't found in main sheet, so this is safe)
        if not data and not filepath.endswith('.csv') and 'key_col' not in locals():
             pass # let error raise

        cols = df.columns.tolist() # re-reference for safety if accessed below
        if not data: # try to populate if not done above (e.g. CSV path)
             key_col = next((c for c in cols if 'field' in c.lower() or 'name' in c.lower()), None)
             val_col = next((c for c in cols if 'value' in c.lower()), None)
             if not key_col or not val_col:
                raise ValueError("Could not find 'Field Name' and 'Value' columns in main data")
             data = dict(zip(df[key_col], df[val_col]))

        
        # Clean up data (handle NaN, convert strings if needed)
        cleaned_data = {}
        for k, v in data.items():
            if pd.isna(v):
                cleaned_data[k] = ""
            else:
                cleaned_data[k] = v
                
        return cleaned_data
    except Exception as e:
        print(f"Error parsing file: {e}")
        return {}

@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/assets/<path:path>')
def serve_assets(path):
    """Serve files from the assets/ directory (e.g. SVG icons)."""
    assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
    return send_from_directory(assets_dir, path)

@app.route('/foods/<path:path>')
def serve_foods(path):
    """Serve files from the foods/ directory (e.g. icon images)."""
    foods_dir = os.path.join(os.path.dirname(__file__), 'foods')
    return send_from_directory(foods_dir, path)

@app.route('/generate', methods=['POST'])
def generate_report():
    if 'file' not in request.files:
        return redirect(request.url)
    
    file = request.files['file']
    
    if file.filename == '':
        return redirect(request.url)
        
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Parse data
        data = parse_data(filepath)
        
        # Get healthy baselines for charts
        healthy_baselines_json = healthy_baseline.get_baselines_for_template()
        
        # Render the report with data
        return render_template('report.html', **data, full_data=data, healthy_baselines=healthy_baselines_json)
        
    return redirect(request.url)

if __name__ == '__main__':
    app.run(debug=False, port=8081, host='0.0.0.0')
