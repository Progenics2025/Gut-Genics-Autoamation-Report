import re
file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. We need to remove the two closing divs that end `page-part-i` so that
# the Dietary Guidance Matrix and the Weekly Checklists are officially inside `page-part-i`.
# Specifically, we find the canvas element around line 7723.

canvas_block_old = """                    <!-- Hidden canvas kept for data-loading compatibility -->
                    <canvas id="nutritionIntakeChart" style="display:none;"></canvas>
                </div>
            </div>
        </div>
    </div>"""

canvas_block_new = """                    <!-- Hidden canvas kept for data-loading compatibility -->
                    <canvas id="nutritionIntakeChart" style="display:none;"></canvas>
                </div>
            </div>
        </div>
        <!-- Note: We removed the two closing divs here to let page-part-i encompass the Matrix & Checklists -->"""

content = content.replace(canvas_block_old, canvas_block_new)

# 2. Add the two closing divs back right before the References page.
# The end of Week 16 checklist looks like this:

week16_end_old = """            <input type="checkbox" style="width: 20px; height: 20px; accent-color: #10b981; cursor: pointer;"><span>Kept
                food & symptom diary</span>
        </label>
    </div>
</div>

<!-- ============== REFERENCES PAGE ============== -->"""

week16_end_new = """            <input type="checkbox" style="width: 20px; height: 20px; accent-color: #10b981; cursor: pointer;"><span>Kept
                food & symptom diary</span>
        </label>
    </div>
</div>
    </div> <!-- Close part-content -->
</div> <!-- Close page-part-i -->

<!-- ============== REFERENCES PAGE ============== -->"""

content = content.replace(week16_end_old, week16_end_new)

# 3. Next, add the References and Disclaimer pages to the `downloadPDF` logic.
pdf_pages_old = """                document.getElementById('page-diet-super-foods'),
                document.getElementById('page-part-h'),
                document.getElementById('page-part-i') // Moved Diet Charts to be last
            ].filter(p => p && !p.classList.contains('hidden'));"""

pdf_pages_new = """                document.getElementById('page-diet-super-foods'),
                document.getElementById('page-part-h'),
                document.getElementById('page-part-i'), // Moved Diet Charts to be last
                document.getElementById('page-references'),
                document.getElementById('page-disclaimer')
            ].filter(p => p && !p.classList.contains('hidden'));"""

content = content.replace(pdf_pages_old, pdf_pages_new)

# 4. Add `id="page-references"` and `id="page-disclaimer"` to those respective containers.

ref_page_old = """<!-- ============== REFERENCES PAGE ============== -->
<div class="page-container" style="page-break-before: always;">"""

ref_page_new = """<!-- ============== REFERENCES PAGE ============== -->
<div class="page-container" style="page-break-before: always;" id="page-references">"""

content = content.replace(ref_page_old, ref_page_new)

disc_page_old = """<!-- ============== DISCLAIMER PAGE ============== -->
<style>
    @media print {
        .hide-on-export { display: none !important; }
    }
</style>
<div class="page-container" style="page-break-before: always;">"""

disc_page_new = """<!-- ============== DISCLAIMER PAGE ============== -->
<style>
    @media print {
        .hide-on-export { display: none !important; }
    }
</style>
<div class="page-container" style="page-break-before: always;" id="page-disclaimer">"""

content = content.replace(disc_page_old, disc_page_new)


# 5. Add TOC items for Dietary Guidance Matrix, References, and Disclaimer
toc_block_old = """                 <div class="toc-item" onclick="goToSection('diet-cover')">
                    <div class="toc-number">I</div>
                    <div class="toc-content">
                        <div class="toc-title">Personalized Gut Wellness Nutrition Plan</div>
                        <div class="toc-description">Meal plans and dietary schedules</div>
                    </div>
                    <div class="toc-page-num">28</div>
                </div>
            </div>"""

toc_block_new = """                 <div class="toc-item" onclick="goToSection('diet-cover')">
                    <div class="toc-number">I</div>
                    <div class="toc-content">
                        <div class="toc-title">Personalized Gut Wellness Nutrition Plan</div>
                        <div class="toc-description">Meal plans and dietary schedules</div>
                    </div>
                    <div class="toc-page-num">28</div>
                </div>

                <!-- Guidance Matrix, References, Disclaimer -->
                <div class="toc-item">
                    <div class="toc-number">J</div>
                    <div class="toc-content">
                        <div class="toc-title">Dietary Guidance Matrix & Adherence</div>
                        <div class="toc-description">Recommendations matrix and 16-week checklist</div>
                    </div>
                    <div class="toc-page-num">-</div>
                </div>
                <div class="toc-item">
                    <div class="toc-number">K</div>
                    <div class="toc-content">
                        <div class="toc-title">Scientific References</div>
                        <div class="toc-description">Clinical literature supporting this report</div>
                    </div>
                    <div class="toc-page-num">-</div>
                </div>
                <div class="toc-item">
                    <div class="toc-number">L</div>
                    <div class="toc-content">
                        <div class="toc-title">Disclaimer</div>
                        <div class="toc-description">Important medical and scientific notices</div>
                    </div>
                    <div class="toc-page-num">-</div>
                </div>

            </div>"""

if "Dietary Guidance Matrix & Adherence" not in content:
    content = content.replace(toc_block_old, toc_block_new)


with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updates applied successfully!")
