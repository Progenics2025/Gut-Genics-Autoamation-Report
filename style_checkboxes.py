import re

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace standard checkboxes with green accent-color checkboxes
new_content = content.replace(
    '<input type="checkbox" style="width: 20px; height: 20px;">',
    '<input type="checkbox" style="width: 20px; height: 20px; accent-color: #10b981; cursor: pointer;">'
)

# Optional: also color the big checkboard icon if needed, but ✅ is standard green text symbol.
# Since the prompt said "for the weeek design the tick mark should be n green colour....", ensuring the inputs are natively styled to Green when checked.

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Checkboxes styled green successfully")
