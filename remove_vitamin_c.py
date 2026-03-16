import pandas as pd
from datetime import datetime
import time
import random
import os
import glob

def find_latest_template():
    """Find the most recent GUT Report template file."""
    import glob
    pattern = '/home/progenics-bioinfo/GUT Genics Report Automation/GUT_Report_Full_Data_Template*.xlsx'
    files = glob.glob(pattern)
    if files:
        # Return the most recently created file
        return max(files, key=lambda x: os.path.getctime(x))
    else:
        # Fallback to original name if no timestamped files exist
        return '/home/progenics-bioinfo/GUT Genics Report Automation/GUT_Report_Full_Data_Template.xlsx'

def safe_save_excel(df, original_path, sheet_name=None):
    """Save Excel file with unique name to avoid EBUSY errors."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    random_suffix = str(random.randint(100, 999))
    
    base_name = original_path.replace('.xlsx', '').replace('GUT_Report_Full_Data_Template', 'GUT_Report_No_VitaminC')
    new_path = f"{base_name}_{timestamp}_{random_suffix}.xlsx"
    
    try:
        if sheet_name:
            df.to_excel(new_path, sheet_name=sheet_name, index=False)
        else:
            df.to_excel(new_path, index=False)
        print(f"✅ File saved successfully: {new_path}")
        return new_path
    except Exception as e:
        print(f"❌ Error saving file: {e}")
        return None

excel_path = find_latest_template()

try:
    # Read the excel file
    xl = pd.ExcelFile(excel_path)
    sheets_dict = {}
    
    for sheet_name in xl.sheet_names:
        df = pd.read_excel(excel_path, sheet_name=sheet_name)
        
        # Check if 'Field' column exists (or assume it's the first column)
        col_name = 'Field' if 'Field' in df.columns else df.columns[0]
        
        # Filter out rows containing 'vitaminCChart'
        original_len = len(df)
        df_filtered = df[~df[col_name].str.contains('vitaminCChart', na=False, case=False)]
        new_len = len(df_filtered)
        
        print(f"Sheet '{sheet_name}': Removed {original_len - new_len} rows.")
        sheets_dict[sheet_name] = df_filtered

    # Save back to Excel with unique filename to avoid EBUSY error
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    random_suffix = str(random.randint(100, 999))
    new_excel_path = excel_path.replace('.xlsx', f'_no_vitaminc_{timestamp}_{random_suffix}.xlsx')
    
    try:
        with pd.ExcelWriter(new_excel_path, engine='openpyxl') as writer:
            for sheet_name, df in sheets_dict.items():
                df.to_excel(writer, sheet_name=sheet_name, index=False)
        
        print(f"✅ Updated Excel file saved: {new_excel_path}")
        print("💡 This file won't have EBUSY locking issues!")
    except Exception as save_error:
        print(f"❌ Save error: {save_error}")
        print("💡 Make sure Excel is closed and try again.")

except Exception as e:
    print(f"Error: {e}")
