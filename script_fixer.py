import sys
import re

file_path = "/home/progenics-bioinfo/GUT Genics Report Automation/gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all variations of the block inline styles
style_patterns = [
    r'style="background: white;\s*border-radius: var\(--radius-lg\);\s*padding: var\(--space-6\);\s*box-shadow: var\(--shadow-sm\);\s*border: 1px solid var\(--gray-border\);\s*margin-bottom: 20px;\s*break-inside: avoid;"',
    r'style="background: white;\s*border-radius: var\(--radius-lg\);\s*padding: var\(--space-6\);\s*box-shadow: var\(--shadow-sm\);\s*border: 1px solid var\(--gray-border\);\s*line-height: 1.6;\s*font-family: var\(--font-body, Arial, sans-serif\);\s*color: #374151;\s*font-size: 0.95rem;\s*margin-bottom: 20px;\s*page-break-inside: avoid;"',
    r'style="background: white;\s*border-radius: var\(--radius-lg\);\s*padding: var\(--space-6\);\s*box-shadow: var\(--shadow-sm\);\s*border: 1px solid var\(--gray-border\);\s*margin-bottom: 20px;\s*page-break-inside: avoid;"'
]

for pattern in style_patterns:
    content = re.sub(pattern, 'class="ref-disc-block"', content)

# Inject CSS
css_to_add = """
        .ref-disc-block {
            background: white;
            padding: var(--space-6);
            line-height: 1.6;
            font-family: var(--font-body, Arial, sans-serif);
            color: #374151;
            font-size: 0.95rem;
            page-break-inside: avoid;
        }

        /* Screen styling: merge the blocks seamlessly */
        @media screen {
            body:not(.pdf-exporting) .ref-disc-block {
                border-left: 1px solid var(--gray-border);
                border-right: 1px solid var(--gray-border);
                border-bottom: 1px solid var(--gray-100);
                margin-bottom: 0 !important;
                border-radius: 0;
                box-shadow: none;
            }
            body:not(.pdf-exporting) .ref-disc-block:first-of-type {
                border-top: 1px solid var(--gray-border);
                border-top-left-radius: var(--radius-lg);
                border-top-right-radius: var(--radius-lg);
            }
            body:not(.pdf-exporting) .ref-disc-block:last-of-type {
                border-bottom: 1px solid var(--gray-border) !important;
                border-bottom-left-radius: var(--radius-lg);
                border-bottom-right-radius: var(--radius-lg);
                box-shadow: var(--shadow-sm);
                margin-bottom: 20px !important;
            }
        }

        /* Print styling: add gaps so it handles pagination elegantly */
        @media print {
            .ref-disc-block {
                border-radius: var(--radius-lg) !important;
                box-shadow: var(--shadow-sm) !important;
                border: 1px solid var(--gray-border) !important;
                margin-bottom: 20px !important;
            }
        }

        /* html2canvas export styling */
        body.pdf-exporting .ref-disc-block {
            border-radius: var(--radius-lg) !important;
            box-shadow: var(--shadow-sm) !important;
            border: 1px solid var(--gray-border) !important;
            margin-bottom: 20px !important;
        }
"""

if '.ref-disc-block {' not in content:
    content = content.replace('        <style>\n            @media print {\n                .hide-on-export {\n                    display: none !important;\n                }\n            }\n        </style>',
                              '        <style>\n            @media print {\n                .hide-on-export {\n                    display: none !important;\n                }\n            }\n' + css_to_add + '        </style>')

# Modifying downloadPDF to toggle body class
anchor_start = "            if (typeof html2canvas === 'undefined') {\n                await loadScript('https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js');\n            }"
if "document.body.classList.add('pdf-exporting');" not in content and anchor_start in content:
    content = content.replace(anchor_start, anchor_start + "\n            document.body.classList.add('pdf-exporting');\n")

anchor_end = "        } catch (error) {"
if "document.body.classList.remove('pdf-exporting');" not in content and anchor_end in content:
    content = content.replace(anchor_end, "            document.body.classList.remove('pdf-exporting');\n        } catch (error) {")
    content = content.replace("        } finally {", "            document.body.classList.remove('pdf-exporting');\n        } finally {")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Done")
