import re
import sys

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

disclaimer_html = """
<!-- ============== DISCLAIMER PAGE ============== -->
<div class="page-container" style="page-break-before: always;">
    <div class="section-title" style="text-align: center; margin-bottom: 30px;">
        <h2 style="font-size: 2.2rem; color: var(--primary-800); margin: 0; display: flex; justify-content: center; align-items: center;">
            Disclaimer
        </h2>
    </div>

    <div style="background: white; border-radius: var(--radius-lg); padding: var(--space-6); box-shadow: var(--shadow-sm); border: 1px solid var(--gray-border); line-height: 1.6; font-family: var(--font-body, Arial, sans-serif); color: #374151; font-size: 0.95rem;">
        <p style="margin-bottom: 12px;">The gut microbiome is a complex and dynamic ecosystem that varies significantly between individuals and over time. Our current scientific understanding of its role in health and disease is evolving, and interpretations of microbiome data are subject to ongoing research and refinement. The gut microbiome is dynamic, and current understanding of its role in health is limited.</p>
        
        <p style="margin-bottom: 12px;">The GutGenics report is intended for informational and research purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. You should always consult your physician or a qualified healthcare provider regarding any medical concerns or before making changes to your diet, lifestyle, or medications.</p>
        
        <p style="margin-bottom: 12px;">By using GutGenics services, you acknowledge and accept the inherent limitations and potential uncertainties in the interpretation of microbiome data. You agree to take full responsibility for any personal decisions or actions taken based on the insights provided in this report.</p>
        
        <p style="margin-bottom: 12px;">The results provided in this analysis reflect your gut microbiome composition at the time of sample collection and may change due to various internal and external factors such as diet, medications, lifestyle, infections, and environmental exposures.</p>
        
        <p style="margin-bottom: 12px;">Gut microbiome analysis does not serve as a diagnostic tool and should not be used to identify, predict, or treat any medical condition. It should be interpreted in the context of other clinical evaluations and medical history.</p>
        
        <p style="margin-bottom: 12px;">This analysis may not detect all microorganisms present in your gut. Limitations in sequencing technology, database coverage, and sample variability may influence the comprehensiveness and accuracy of the results.</p>
        
        <p style="margin-bottom: 12px;">If you are currently taking antibiotics or have recently completed a course of antibiotics, your microbiome may be temporarily altered. It is advisable to wait at least 2–4 weeks after completing antibiotic treatment to allow your microbiome to stabilize before taking this test.</p>
        
        <p style="margin-bottom: 12px;">Lifestyle factors such as smoking, alcohol consumption, lack of sleep, and stress can significantly influence gut microbial composition and should be taken into account when interpreting your results.</p>
        
        <p style="margin-bottom: 12px;">Age-related changes in the microbiome are well-documented. Infants typically acquire beneficial microbes during birth and breastfeeding. As individuals age, their microbiome becomes more diverse but may decrease in resilience and diversity in later years.</p>
        
        <p style="margin-bottom: 12px;">The microbiome based analysis reflects potential disease risks based on microbial composition and established scientific associations. However, this does not consider the individual’s current body weight, BMI, lifestyle, or genetic predisposition. Therefore, the interpretation should be viewed as a microbial risk indicator, not a clinical diagnosis.</p>
        
        <p style="margin-bottom: 12px;">The dietary and lifestyle recommendations provided in the GutGenics report are based on current scientific research and general population trends. However, they may not be suitable or effective for everyone and should not replace personalized medical or nutritional advice.</p>
        
        <p style="margin-bottom: 12px;">Pregnant or breastfeeding individuals, as well as those with pre-existing medical conditions or immunocompromised states, should consult a healthcare provider before making any significant lifestyle or dietary changes based on this report.</p>
        
        <p style="margin-bottom: 12px;">Supplements and probiotics suggested should be used with caution and only after consulting with a medical or nutritional professional, especially in individuals with allergies or underlying medical conditions.</p>
        
        <p style="margin-bottom: 0;">GutGenics and its associated services do not claim to treat, cure, or prevent any disease. The insights provided are intended to support awareness and promote general wellness.</p>
    </div>
</div>
"""

footer_marker = "<!-- ============== FOOTER ============== -->"
insertion_idx = content.find(footer_marker)

if insertion_idx == -1:
    print("Could not find footer marker to insert disclaimer")
    exit(1)

new_content = content[:insertion_idx] + disclaimer_html + "\n" + content[insertion_idx:]

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Added Disclaimer Page Successfully!")
