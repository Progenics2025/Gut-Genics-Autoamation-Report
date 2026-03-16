
with open('gut_genics_report_New Design_V5.html', 'r') as f:
    lines = f.readlines()

new_lines = []
skip = False
charts_replaced = False
excel_replaced = False

for line in lines:
    # Detect start of Chart Logic
    if "Chart.js default settings" in line and not charts_replaced:
        new_lines.append("""
    <script src="{{ url_for('static', filename='js/charts.js') }}"></script>
    <script>
        // Chart initialization handled by static/js/charts.js
        document.addEventListener('DOMContentLoaded', function() {
            const REPORT_DATA = {{ full_data | tojson }};
            
            console.log("Report Data Loaded:", REPORT_DATA);

            // Update text fields first
            updateReportWithData(REPORT_DATA);

            // Initialize updated charts
            initializeAllCharts(REPORT_DATA);
        });
        
        // Keep PDF function globally accessible
""")
        skip = True # Skip the old chart logic
        charts_replaced = True
    
    # Detect end of Chart Logic (start of PDF function)
    if "async function downloadPDF()" in line and skip and not excel_replaced:
        skip = False # Resume for PDF function
        new_lines.append(line)
        continue
        
    # Detect start of Excel Logic (after PDF function)
    if "// ============== EXCEL DATA AUTOMATION FUNCTIONS ==============" in line:
        skip = True
        excel_replaced = True
        new_lines.append("// Excel automation handled server-side\n")
        
    if not skip:
        new_lines.append(line)

with open('templates/report.html', 'w') as f:
    f.writelines(new_lines)

print("Report patched successfully.")
