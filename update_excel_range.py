import openpyxl

file_path = 'All_data_for_database_June-July2025.xlsx'

try:
    wb = openpyxl.load_workbook(file_path)
    
    if 'Functional_Keystone' not in wb.sheetnames or 'All_Reference' not in wb.sheetnames:
        print("Error: Required sheets not found.")
        exit()

    ws_target = wb['Functional_Keystone']
    ws_source = wb['All_Reference']

    # Create a dictionary from the source sheet
    reference_data = {}
    
    # Identify header columns for Source
    source_headers = {}
    for cell in ws_source[1]:
        if cell.value:
            source_headers[cell.value.strip()] = cell.column
    
    if 'Species' not in source_headers or 'mean relative abundance' not in source_headers:
        print(f"Error: Columns 'Species' or 'mean relative abundance' not found in All_Reference. Headers: {list(source_headers.keys())}")
        # Fallback to column indices if names usually match but might have extra spaces/case diff
        # Assuming A=Species, B=mean relative abundance based on previous check
        expected_source_species_col = 1
        expected_source_mean_col = 2
    else:
        expected_source_species_col = source_headers['Species']
        expected_source_mean_col = source_headers['mean relative abundance']
        
    print(f"Source - Species Col: {expected_source_species_col}, Mean Col: {expected_source_mean_col}")

    for row in ws_source.iter_rows(min_row=2, values_only=True):
        species = row[expected_source_species_col - 1] # 0-indexed for list from values_only
        mean_val = row[expected_source_mean_col - 1]
        if species:
            reference_data[str(species).strip()] = mean_val

    # Update target sheet
    # Identify header columns for Target
    target_headers = {}
    for cell in ws_target[1]:
        if cell.value:
            target_headers[cell.value.strip()] = cell.column
            
    if 'Species' not in target_headers or 'Range' not in target_headers:
        print(f"Error: Columns 'Species' or 'Range' not found in Functional_Keystone. Headers: {list(target_headers.keys())}")
        # Fallback
        expected_target_species_col = 1
        expected_target_range_col = 2
    else:
        expected_target_species_col = target_headers['Species']
        expected_target_range_col = target_headers['Range']
        
    print(f"Target - Species Col: {expected_target_species_col}, Range Col: {expected_target_range_col}")

    updated_count = 0
    for row in ws_target.iter_rows(min_row=2):
        species_cell = row[expected_target_species_col - 1]
        range_cell = row[expected_target_range_col - 1]
        
        species_name = str(species_cell.value).strip() if species_cell.value else None
        
        if species_name and species_name in reference_data:
            range_cell.value = reference_data[species_name]
            updated_count += 1
        elif species_name:
             print(f"Warning: Species '{species_name}' not found in reference data.")

    wb.save(file_path)
    print(f"Successfully updated {updated_count} rows in 'Functional_Keystone'.")

except Exception as e:
    print(f"An error occurred: {e}")
