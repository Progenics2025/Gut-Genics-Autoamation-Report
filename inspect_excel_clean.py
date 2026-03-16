import pandas as pd

file_path = 'Gutgenics_New_Jan2026.xlsx'
output_file = 'EXCEL_REPORT_SPEC.txt'

try:
    df = pd.read_excel(file_path, sheet_name='Pagewise')
    df['Page no.'] = df['Page no.'].ffill()
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"{'Page':<5} | {'Heading':<40} | {'Data Points':<30} | {'Plot Type':<30}\n")
        f.write("-" * 110 + "\n")
        
        for _, row in df.iterrows():
            page = str(row['Page no.']).replace('.0', '') if pd.notna(row['Page no.']) else ''
            heading = str(row['Headings']) if pd.notna(row['Headings']) else ''
            data = str(row['Data']) if pd.notna(row['Data']) else ''
            plot = str(row['Plot']) if pd.notna(row['Plot']) else ''
            
            if heading == '' and data == '' and plot == '':
                continue
                
            f.write(f"{page:<5} | {heading[:40]:<40} | {data[:30]:<30} | {plot[:30]:<30}\n")
            
    print("Done")

except Exception as e:
    print(f"Error: {e}")
