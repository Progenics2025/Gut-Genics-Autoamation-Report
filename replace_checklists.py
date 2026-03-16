import re

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "    <div class=\"info-card\">\n        <div class=\"info-card-header\">\n            <div class=\"info-card-icon\">\u2705</div>\n            <div>\n                <h3 class=\"info-card-title\">Weekly Adherence Checklist</h3>"
end_marker = "                <input type=\"checkbox\" style=\"width: 20px; height: 20px;\"><span>Kept food & symptom diary</span>\n            </label>\n        </div>\n    </div>\n</div>"

start_idx = content.find(start_marker)
# Find the end of the div holding the checklist
end_search_str = "<span>Kept food & symptom diary</span>\n            </label>\n        </div>\n    </div>"
end_idx = content.find(end_search_str)

if start_idx == -1 or end_idx == -1:
    print("Could not find markers!")
    print(start_idx, end_idx)
    exit(1)

end_idx += len(end_search_str)

base_template = """    <div class="info-card" style="margin-bottom: 30px; page-break-inside: avoid;">
        <div class="info-card-header">
            <div class="info-card-icon">✅</div>
            <div>
                <h3 class="info-card-title">Week {week_num} - Adherence Checklist</h3>
                <p class="info-card-subtitle">Track your progress towards optimal gut health</p>
            </div>
        </div>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: var(--space-3);">
            <label style="display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3); background: var(--gray-50); border-radius: var(--radius-md); cursor: pointer;">
                <input type="checkbox" style="width: 20px; height: 20px;"><span>Consumed 25-30g fiber daily</span>
            </label>
            <label style="display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3); background: var(--gray-50); border-radius: var(--radius-md); cursor: pointer;">
                <input type="checkbox" style="width: 20px; height: 20px;"><span>Ate 20+ different plant foods</span>
            </label>
            <label style="display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3); background: var(--gray-50); border-radius: var(--radius-md); cursor: pointer;">
                <input type="checkbox" style="width: 20px; height: 20px;"><span>Included fermented foods daily</span>
            </label>
            <label style="display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3); background: var(--gray-50); border-radius: var(--radius-md); cursor: pointer;">
                <input type="checkbox" style="width: 20px; height: 20px;"><span>Took probiotics & prebiotics</span>
            </label>
            <label style="display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3); background: var(--gray-50); border-radius: var(--radius-md); cursor: pointer;">
                <input type="checkbox" style="width: 20px; height: 20px;"><span>Drank 10+ glasses of water</span>
            </label>
            <label style="display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3); background: var(--gray-50); border-radius: var(--radius-md); cursor: pointer;">
                <input type="checkbox" style="width: 20px; height: 20px;"><span>Exercised 20+ min daily</span>
            </label>
            <label style="display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3); background: var(--gray-50); border-radius: var(--radius-md); cursor: pointer;">
                <input type="checkbox" style="width: 20px; height: 20px;"><span>Slept 7-9 hours nightly</span>
            </label>
            <label style="display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3); background: var(--gray-50); border-radius: var(--radius-md); cursor: pointer;">
                <input type="checkbox" style="width: 20px; height: 20px;"><span>Kept food & symptom diary</span>
            </label>
        </div>
    </div>"""

all_weeks_html = "\n\n".join([base_template.format(week_num=i) for i in range(1, 17)])

new_content = content[:start_idx] + all_weeks_html + content[end_idx:]

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Formatting applied successfully")
