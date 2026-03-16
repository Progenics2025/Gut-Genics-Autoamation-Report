from weasyprint import HTML, CSS
import os

# Use the correct filename
filename = 'gut_genics_report_modern_fixed (1).html'

if os.path.exists(filename):
    print(f"Generating PDF from {filename}...")
    html = HTML(filename)
    html.write_pdf('Gut_Genics_Report.pdf')
    print("PDF generated successfully: Gut_Genics_Report.pdf")
else:
    print(f"Error: File {filename} not found.")
