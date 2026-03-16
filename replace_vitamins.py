import re

file_path = '/home/progenics-bioinfo/GUT Genics Report Automation/gut_genics_report_New Design_V2.html'
with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

replacements = {
    'Vitamin B1': 'Vitamin B1 (Thiamine) supports gut microbiome health by promoting beneficial bacteria like Faecalibacterium prausnitzii and aiding carbohydrate metabolism. It helps improve gut motility, maintain energy balance, and prevent constipation. Adequate intake is important for maintaining a healthy digestive system.',
    'Vitamin B2': 'Vitamin B2 (Riboflavin) supports energy production and acts as an antioxidant, helping protect the gut lining from oxidative damage. It promotes a balanced gut microbiome and helps reduce inflammation. Riboflavin also supports skin health and overall well-being.',
    'Vitamin B3': 'Vitamin B3 (Niacin) helps maintain gut microbiota balance and supports overall intestinal health. It can be produced from tryptophan by gut microbes and contributes to a healthy gut environment. Niacin supports microbial diversity, reduces inflammation, and enhances short-chain fatty acid (SCFA) production for gut and systemic health.',
    'Vitamin B5': 'Vitamin B5 (Pantothenic acid) is essential for energy metabolism as it forms part of coenzyme A, helping break down fats and carbohydrates. It is produced by gut bacteria and absorbed in the intestine, supporting a healthy gut environment. Vitamin B5 also aids adrenal hormone production, reduces fatigue, and helps maintain intestinal balance.',
    'Vitamin B6': 'Vitamin B6 (Pyridoxine) supports amino acid metabolism, neurotransmitter production, and immune function, playing an important role in gut and overall health. It helps reduce inflammation and maintain a balanced gut microbiota, which may support mental well-being. Deficiency can lead to anemia, immune dysfunction, and neurological problems.',
    'Vitamin B7': 'Vitamin B7 (Biotin) supports fatty acid and amino acid metabolism and plays a key role in energy production. It is synthesized by gut bacteria and helps regulate microbial balance, inflammation, and immune function. Biotin, especially with probiotics, may support gut–brain axis health and improve overall well-being.',
    'Vitamin B9': 'Vitamin B9 (Folate) is essential for DNA synthesis, cell division, and proper methylation processes. It supports gut microbiota health, as some bacteria produce folate, helping improve microbial diversity and short-chain fatty acid (SCFA) production. Folate deficiency can lead to anemia, neural tube defects, and increased health risks due to impaired cell function.',
    'Vitamin B12': 'Vitamin B12 (Cobalamin) is essential for metabolic functions, including the methionine cycle, and supports overall gut and neurological health. Some gut bacteria interact with B12, influencing microbiome balance and gut–brain communication. Deficiency can lead to neurological disorders and impaired metabolic function.',
    'Vitamin K2': 'Vitamin K, in the forms K1 (phylloquinone) and K2 (menaquinone), plays an important role in blood clotting, bone health, and cardiovascular function. Vitamin K2, found in fermented and animal foods, helps regulate calcium by activating specific proteins. The gut microbiome supports the conversion and absorption of bioactive Vitamin K2, enhancing its effectiveness.'
}

for vit, new_text in replacements.items():
    section_regex = rf'(<!--\s*{vit}\b\s*-->.*?<p\s+class="vitamin-description"\s+contenteditable="true"\s+style="[^"]*">)(.*?)(</p>)'
    
    def repl(m):
        return m.group(1) + new_text + m.group(3)
        
    text = re.sub(section_regex, repl, text, flags=re.DOTALL)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)
print("Updated vitamins!")
