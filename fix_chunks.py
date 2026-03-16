import re
from bs4 import BeautifulSoup

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Add id="page-disclaimer"
html = html.replace('<!-- ============== DISCLAIMER PAGE ============== -->\n    <style>\n        @media print {\n            .hide-on-export {\n                display: none !important;\n            }\n        }\n    </style>\n    <div class="page-container" style="page-break-before: always;">',
'<!-- ============== DISCLAIMER PAGE ============== -->\n    <style>\n        @media print {\n            .hide-on-export {\n                display: none !important;\n            }\n        }\n    </style>\n    <div class="page-container" style="page-break-before: always;" id="page-disclaimer">')

# 2. Fix the fullPages JS logic - remove them from fullPages, let them be paginated
html = html.replace("const fullPages = ['page-cover', 'page-toc', 'page-intro-letter', 'page-key-takeaway', 'page-diet-cover', 'page-diet-super-foods', 'page-references', 'page-disclaimer'];",
                    "const fullPages = ['page-cover', 'page-toc', 'page-intro-letter', 'page-key-takeaway', 'page-diet-cover', 'page-diet-super-foods'];")


soup = BeautifulSoup(html, 'html.parser')

# 3. Restructure References
page_ref = soup.find(id='page-references')
if page_ref:
    title = page_ref.find('div', class_='section-title')
    wrapper = title.find_next_sibling('div')
    if wrapper and wrapper.name == 'div':
        # we will break this wrapper's ol into two
        ol = wrapper.find('ol', class_='ref-list')
        if ol:
            items = ol.find_all('li')
            wrapper.extract() # Remove old wrapper
            
            # create part-content to hold blocks
            part_content = soup.new_tag('div', attrs={'class': 'part-content'})
            page_ref.append(part_content)
            
            # Chunk the items into groups of 12
            chunk_size = 12
            for i in range(0, len(items), chunk_size):
                chunk = items[i:i+chunk_size]
                
                new_wrapper = soup.new_tag('div', style="background: white; border-radius: var(--radius-lg); padding: var(--space-6); box-shadow: var(--shadow-sm); border: 1px solid var(--gray-border); margin-bottom: 20px; break-inside: avoid;")
                new_ol = soup.new_tag('ol', attrs={'class': 'ref-list', 'start': str(i+1)})
                for li in chunk:
                    new_ol.append(li)
                new_wrapper.append(new_ol)
                part_content.append(new_wrapper)

# 4. Restructure Disclaimer
page_disc = soup.find(id='page-disclaimer')
if page_disc:
    title = page_disc.find('div', class_='section-title')
    wrapper = title.find_next_sibling('div')
    if wrapper and wrapper.name == 'div':
        paragraphs = wrapper.find_all('p', recursive=False)
        sig_block = wrapper.find('div', recursive=False)
        
        wrapper.extract()
        part_content = soup.new_tag('div', attrs={'class': 'part-content'})
        page_disc.append(part_content)
        
        chunk_size = 5
        for i in range(0, len(paragraphs), chunk_size):
            chunk = paragraphs[i:i+chunk_size]
            new_wrapper = soup.new_tag('div', style="background: white; border-radius: var(--radius-lg); padding: var(--space-6); box-shadow: var(--shadow-sm); border: 1px solid var(--gray-border); line-height: 1.6; font-family: var(--font-body, Arial, sans-serif); color: #374151; font-size: 0.95rem; margin-bottom: 20px; page-break-inside: avoid;")
            for p in chunk:
                new_wrapper.append(p)
            part_content.append(new_wrapper)
            
        if sig_block:
            sig_wrapper = soup.new_tag('div', style="background: white; border-radius: var(--radius-lg); padding: var(--space-6); box-shadow: var(--shadow-sm); border: 1px solid var(--gray-border); margin-bottom: 20px; page-break-inside: avoid;")
            sig_wrapper.append(sig_block)
            part_content.append(sig_wrapper)


with open(file_path, "w", encoding="utf-8") as f:
    f.write(str(soup))
