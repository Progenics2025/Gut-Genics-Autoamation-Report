import re

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Specifically targeting the .toc blocks
replacements = [
    # Reduce TOC header bottom margin
    (r"\.toc-header \{\s*text-align: center;\s*margin-bottom: var\(--space-12\);\s*\}",
     ".toc-header {\\n            text-align: center;\\n            margin-bottom: var(--space-6);\\n        }"),
     
    # Reduce TOC header H2 margin
    (r"\.toc-header h2 \{\s*font-size: 2\.5rem;\s*margin-bottom: var\(--space-4\);\s*\}",
     ".toc-header h2 {\\n            font-size: 2.2rem;\\n            margin-bottom: var(--space-2);\\n        }"),

    # Reduce Gap between sections
    (r"\.toc-section \{\s*margin-bottom: var\(--space-6\);\s*\}",
     ".toc-section {\\n            margin-bottom: var(--space-3);\\n        }"),

    # Reduce item padding
    (r"\.toc-item \{\s*display: flex;\s*align-items: center;\s*padding: var\(--space-4\) var\(--space-6\);",
     ".toc-item {\\n            display: flex;\\n            align-items: center;\\n            padding: var(--space-3) var(--space-4);"),

    # Reduce number box size a bit
    (r"\.toc-number \{\s*width: 48px;\s*height: 48px;",
     ".toc-number {\\n            width: 40px;\\n            height: 40px;"),

    # Reduce title size a bit
    (r"\.toc-title \{\s*font-weight: 700;\s*font-size: 1\.125rem;",
     ".toc-title {\\n            font-weight: 700;\\n            font-size: 1.05rem;"),

    # Reduce TOC description size a bit
    (r"\.toc-description \{\s*font-size: 0\.875rem;\s*color: var\(--gray-500\);\s*margin-top: 4px;",
     ".toc-description {\\n            font-size: 0.8rem;\\n            color: var(--gray-500);\\n            margin-top: 2px;")
]

for old_pattern, new_text in replacements:
    content = re.sub(old_pattern, new_text, content)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("TOC Spacing Fixed!")
