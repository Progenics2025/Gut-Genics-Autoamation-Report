import re
import sys

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Define the reference block HTML
new_page_block = """
<!-- ============== REFERENCES PAGE ============== -->
<div class="page-container" style="page-break-before: always;">
    <div class="header">
        <div class="brand-container">
            <div class="logo-circle">
                <span class="logo-icon">🔗</span>
            </div>
            <div class="brand-name">
                Gut<span style="color: var(--accent-500);">Genics</span>
            </div>
        </div>
        <div class="user-meta">
            <div><strong>Jane Doe</strong> | ID: 900-502-39 | June 15, 2025</div>
        </div>
    </div>

    <div class="section-title">
        <h2 style="font-size: 1.875rem; color: var(--primary-800); margin: 0; display: flex; align-items: center; gap: var(--space-3);">
            Scientific References
        </h2>
        <p style="color: var(--primary-600); margin-top: var(--space-2); font-size: 1rem;">
            A list of research literature supporting the gut microbiome analysis and dietary recommendations in this report.
        </p>
    </div>

    <div style="background: white; border-radius: var(--radius-lg); padding: var(--space-6); box-shadow: var(--shadow-sm); border: 1px solid var(--gray-border);">
        
        <style>
            .ref-list {
                list-style-type: decimal;
                margin-left: 20px;
                padding-left: 10px;
                font-family: var(--font-body, Arial, sans-serif);
                color: #374151;
            }
            .ref-list li {
                margin-bottom: 12px;
                line-height: 1.5;
                font-size: 0.95rem;
                word-wrap: break-word;
            }
            .ref-list a {
                color: var(--accent-600);
                text-decoration: none;
                word-break: break-all;
            }
            .ref-list a:hover {
                text-decoration: underline;
            }
        </style>

        <ol class="ref-list">
            <li>Bacsur, P., Resál, T., Farkas, B., Jójárt, B., Gyuris, Z., Jaksa, G., Pintér, L., Takács, B., Pál, S., Gácser, A., Szántó, K. J., Rutka, M., Bor, R., Fábián, A., Farkas, K., Maléth, J., Szepes, Z., Molnár, T., & Bálint, A. (2024). Shotgun Analysis of Gut Microbiota with Body Composition and Lipid Characteristics in Crohn's Disease. Biomedicines, 12(9), 2100. <a href="https://doi.org/10.3390/biomedicines12092100" target="_blank">https://doi.org/10.3390/biomedicines12092100</a></li>
            <li>Bernstein, C. N., & Forbes, J. D. (2017). Gut Microbiome in Inflammatory Bowel Disease and Other Chronic Immune-Mediated Inflammatory Diseases. Inflammatory intestinal diseases, 2(2), 116–123. <a href="https://doi.org/10.1159/000481401" target="_blank">https://doi.org/10.1159/000481401</a></li>
            <li>Bouter, K. E., van Raalte, D. H., Groen, A. K., & Nieuwdorp, M. (2017). Role of the Gut Microbiome in the Pathogenesis of Obesity and Obesity-Related Metabolic Dysfunction. Gastroenterology, 152(7), 1671–1678. <a href="https://doi.org/10.1053/j.gastro.2016.12.048" target="_blank">https://doi.org/10.1053/j.gastro.2016.12.048</a></li>
            <li>Bradley, E., & Haran, J. (2024). The human gut microbiome and aging. Gut microbes, 16(1), 2359677. <a href="https://doi.org/10.1080/19490976.2024.2359677" target="_blank">https://doi.org/10.1080/19490976.2024.2359677</a></li>
            <li>Chambial, S., Dwivedi, S., Shukla, K. K., John, P. J., & Sharma, P. (2013). Vitamin C in disease prevention and cure: an overview. Indian journal of clinical biochemistry : IJCB, 28(4), 314–328. <a href="https://doi.org/10.1007/s12291-013-0375-3" target="_blank">https://doi.org/10.1007/s12291-013-0375-3</a></li>
            <li>da Anunciação, T. A., Guedes, J. D. S., Tavares, P. P. L. G., de Melo Borges, F. E., Ferreira, D. D., Costa, J. A. V., Umsza-Guez, M. A., & Magalhães-Guedes, K. T. (2024). Biological Significance of Probiotic Microorganisms from Kefir and Kombucha: A Review. Microorganisms, 12(6), 1127. <a href="https://doi.org/10.3390/microorganisms12061127" target="_blank">https://doi.org/10.3390/microorganisms12061127</a></li>
            <li>Dai, L., Mafra, D., Shiels, P. G., Hackeng, T. M., Stenvinkel, P., & Schurgers, L. J. (2023). Vitamin K and Hallmarks of Ageing: Focus on Diet and Gut Microbiome. Nutrients, 15(12), 2727. <a href="https://doi.org/10.3390/nu15122727" target="_blank">https://doi.org/10.3390/nu15122727</a></li>
            <li>Du, W., Lu, L., Liu, Y., Yan, Y., La, R., Wu, Q., Xu, J., & Zhou, X. (2024). The association between dietary vitamin B1 intake and constipation: a population-based study. BMC gastroenterology, 24(1), 171. <a href="https://doi.org/10.1186/s12876-024-03255-2" target="_blank">https://doi.org/10.1186/s12876-024-03255-2</a></li>
            <li>Ellis, J. L., Karl, J. P., Oliverio, A. M., Fu, X., Soares, J. W., Wolfe, B. E., Hernandez, C. J., Mason, J. B., & Booth, S. L. (2021). Dietary vitamin K is remodeled by gut microbiota and influences community composition. Gut microbes, 13(1), 1–16. <a href="https://doi.org/10.1080/19490976.2021.1887721" target="_blank">https://doi.org/10.1080/19490976.2021.1887721</a></li>
            <li>Engevik, M. A., & Versalovic, J. (2017). Biochemical Features of Beneficial Microbes: Foundations for Therapeutic Microbiology. Microbiology spectrum, 5(5), 10.1128/microbiolspec.BAD-0012-2016. <a href="https://doi.org/10.1128/microbiolspec.BAD-0012-2016" target="_blank">https://doi.org/10.1128/microbiolspec.BAD-0012-2016</a></li>
            <li>Facchin, S., Bertin, L., Bonazzi, E., Lorenzon, G., De Barba, C., Barberio, B., Zingone, F., Maniero, D., Scarpa, M., Ruffolo, C., Angriman, I., & Savarino, E. V. (2024). Short-Chain Fatty Acids and Human Health: From Metabolic Pathways to Current Therapeutic Implications. Life (Basel, Switzerland), 14(5), 559. <a href="https://doi.org/10.3390/life14050559" target="_blank">https://doi.org/10.3390/life14050559</a></li>
            <li>Flint, H. J., Scott, K. P., Duncan, S. H., Louis, P., & Forano, E. (2012). Microbial degradation of complex carbohydrates in the gut. Gut microbes, 3(4), 289–306. <a href="https://doi.org/10.4161/gmic.19897" target="_blank">https://doi.org/10.4161/gmic.19897</a></li>
            <li>Gomes, A. C., Hoffmann, C., & Mota, J. F. (2018). The human gut microbiota: Metabolism and perspective in obesity. Gut microbes, 9(4), 308–325. <a href="https://doi.org/10.1080/19490976.2018.1465157" target="_blank">https://doi.org/10.1080/19490976.2018.1465157</a></li>
            <li>Hindle, V. K., Veasley, N. M., & Holscher, H. D. (2024). Microbiota-Focused Dietary Approaches to Support Health: A Systematic Review. The Journal of nutrition, S0022-3166(24)01120-9. Advance online publication. <a href="https://doi.org/10.1016/j.tjnut.2024.10.043" target="_blank">https://doi.org/10.1016/j.tjnut.2024.10.043</a></li>
            <li>Holscher H. D. (2017). Dietary fiber and prebiotics and the gastrointestinal microbiota. Gut microbes, 8(2), 172–184. <a href="https://doi.org/10.1080/19490976.2017.1290756" target="_blank">https://doi.org/10.1080/19490976.2017.1290756</a></li>
            <li>Hossain, K. S., Amarasena, S., & Mayengbam, S. (2022). B Vitamins and Their Roles in Gut Health. Microorganisms, 10(6), 1168. <a href="https://doi.org/10.3390/microorganisms10061168" target="_blank">https://doi.org/10.3390/microorganisms10061168</a></li>
            <li>Houtman, T. A., Eckermann, H. A., Smidt, H., & de Weerth, C. (2022). Gut microbiota and BMI throughout childhood: the role of firmicutes, bacteroidetes, and short-chain fatty acid producers. Scientific reports, 12(1), 3140. <a href="https://doi.org/10.1038/s41598-022-07176-6" target="_blank">https://doi.org/10.1038/s41598-022-07176-6</a></li>
            <li>Koeth, R. A., Wang, Z., Levison, B. S., Buffa, J. A., Org, E., Sheehy, B. T., Britt, E. B., Fu, X., Wu, Y., Li, L., Smith, J. D., DiDonato, J. A., Chen, J., Li, H., Wu, G. D., Lewis, J. D., Warrier, M., Brown, J. M., Krauss, R. M., Tang, W. H., … Hazen, S. L. (2013). Intestinal microbiota metabolism of L-carnitine, a nutrient in red meat, promotes atherosclerosis. Nature medicine, 19(5), 576–585. <a href="https://doi.org/10.1038/nm.3145" target="_blank">https://doi.org/10.1038/nm.3145</a></li>
            <li>Lai, Y., Masatoshi, H., Ma, Y., Guo, Y., & Zhang, B. (2022). Role of Vitamin K in Intestinal Health. Frontiers in immunology, 12, 791565. <a href="https://doi.org/10.3389/fimmu.2021.791565" target="_blank">https://doi.org/10.3389/fimmu.2021.791565</a></li>
            <li>Lee, N. K., Jang, H. J., & Paik, H. D. (2024). Non-lactic acid bacteria probiotics isolated from intestine or various circumstances. Food science and biotechnology, 33(9), 1997–2007. <a href="https://doi.org/10.1007/s10068-024-01608-x" target="_blank">https://doi.org/10.1007/s10068-024-01608-x</a></li>
            <li>Li, J., Zhao, F., Wang, Y., Chen, J., Tao, J., Tian, G., Wu, S., Liu, W., Cui, Q., Geng, B., Zhang, W., Weldon, R., Auguste, K., Yang, L., Liu, X., Chen, L., Yang, X., Zhu, B., & Cai, J. (2017). Gut microbiota dysbiosis contributes to the development of hypertension. Microbiome, 5(1), 14. <a href="https://doi.org/10.1186/s40168-016-0222-x" target="_blank">https://doi.org/10.1186/s40168-016-0222-x</a></li>
            <li>Lyon, P., Strippoli, V., Fang, B., & Cimmino, L. (2020). B Vitamins and One-Carbon Metabolism: Implications in Human Health and Disease. Nutrients, 12(9), 2867. <a href="https://doi.org/10.3390/nu12092867" target="_blank">https://doi.org/10.3390/nu12092867</a></li>
            <li>Martín-Peláez, S., Mosele, J. I., Pizarro, N., Farràs, M., de la Torre, R., Subirana, I., Pérez-Cano, F. J., Castañer, O., Solà, R., Fernandez-Castillejo, S., Heredia, S., Farré, M., Motilva, M. J., & Fitó, M. (2017). Effect of virgin olive oil and thyme phenolic compounds on blood lipid profile: implications of human gut microbiota. European journal of nutrition, 56(1), 119–131. <a href="https://doi.org/10.1007/s00394-015-1063-2" target="_blank">https://doi.org/10.1007/s00394-015-1063-2</a></li>
            <li>Masenga, S. K., Hamooya, B., Hangoma, J., Hayumbu, V., Ertuglu, L. A., Ishimwe, J., Rahman, S., Saleem, M., Laffer, C. L., Elijovich, F., & Kirabo, A. (2022). Recent advances in modulation of cardiovascular diseases by the gut microbiota. Journal of human hypertension, 36(11), 952–959. <a href="https://doi.org/10.1038/s41371-022-00698-6" target="_blank">https://doi.org/10.1038/s41371-022-00698-6</a></li>
            <li>Morrison, D. J., & Preston, T. (2016). Formation of short chain fatty acids by the gut microbiota and their impact on human metabolism. Gut microbes, 7(3), 189–200. <a href="https://doi.org/10.1080/19490976.2015.1134082" target="_blank">https://doi.org/10.1080/19490976.2015.1134082</a></li>
            <li>Nishiwaki, H., Ueyama, J., Ito, M., Hamaguchi, T., Takimoto, K., Maeda, T., Kashihara, K., Tsuboi, Y., Mori, H., Kurokawa, K., Katsuno, M., Hirayama, M., & Ohno, K. (2024). Meta-analysis of shotgun sequencing of gut microbiota in Parkinson's disease. NPJ Parkinson's disease, 10(1), 106. <a href="https://doi.org/10.1038/s41531-024-00724-z" target="_blank">https://doi.org/10.1038/s41531-024-00724-z</a></li>
            <li>Nogal, A., Valdes, A. M., & Menni, C. (2021). The role of short-chain fatty acids in the interplay between gut microbiota and diet in cardio-metabolic health. Gut microbes, 13(1), 1–24. <a href="https://doi.org/10.1080/19490976.2021.1897212" target="_blank">https://doi.org/10.1080/19490976.2021.1897212</a></li>
            <li>Nysten, J., & Van Dijck, P. (2023). Can we microbe-manage our vitamin acquisition for better health?. PLoS pathogens, 19(5), e1011361. <a href="https://doi.org/10.1371/journal.ppat.1011361" target="_blank">https://doi.org/10.1371/journal.ppat.1011361</a></li>
            <li>Otten, A. T., Bourgonje, A. R., Peters, V., Alizadeh, B. Z., Dijkstra, G., & Harmsen, H. J. M. (2021). Vitamin C Supplementation in Healthy Individuals Leads to Shifts of Bacterial Populations in the Gut-A Pilot Study. Antioxidants (Basel, Switzerland), 10(8), 1278. <a href="https://doi.org/10.3390/antiox10081278" target="_blank">https://doi.org/10.3390/antiox10081278</a></li>
            <li>Panzetta, M. E., & Valdivia, R. H. (2024). Akkermansia in the gastrointestinal tract as a modifier of human health. Gut microbes, 16(1), 2406379. <a href="https://doi.org/10.1080/19490976.2024.2406379" target="_blank">https://doi.org/10.1080/19490976.2024.2406379</a></li>
            <li>Precup, G., & Vodnar, D. C. (2019). Gut Prevotella as a possible biomarker of diet and its eubiotic versus dysbiotic roles: a comprehensive literature review. The British journal of nutrition, 122(2), 131–140. <a href="https://doi.org/10.1017/S0007114519000680" target="_blank">https://doi.org/10.1017/S0007114519000680</a></li>
            <li>Rashed, R., Valcheva, R., & Dieleman, L. A. (2022). Manipulation of Gut Microbiota as a Key Target for Crohn's Disease. Frontiers in medicine, 9, 887044. <a href="https://doi.org/10.3389/fmed.2022.887044" target="_blank">https://doi.org/10.3389/fmed.2022.887044</a></li>
            <li>Rowland, I., Gibson, G., Heinken, A., Scott, K., Swann, J., Thiele, I., & Tuohy, K. (2018). Gut microbiota functions: metabolism of nutrients and other food components. European journal of nutrition, 57(1), 1–24. <a href="https://doi.org/10.1007/s00394-017-1445-8" target="_blank">https://doi.org/10.1007/s00394-017-1445-8</a></li>
            <li>Schirmer, M., Franzosa, E. A., Lloyd-Price, J., McIver, L. J., Schwager, R., Poon, T. W., Ananthakrishnan, A. N., Andrews, E., Barron, G., Lake, K., Prasad, M., Sauk, J., Stevens, B., Wilson, R. G., Braun, J., Denson, L. A., Kugathasan, S., McGovern, D. P. B., Vlamakis, H., Xavier, R. J., … Huttenhower, C. (2018). Dynamics of metatranscription in the inflammatory bowel disease gut microbiome. Nature microbiology, 3(3), 337–346. <a href="https://doi.org/10.1038/s41564-017-0089-z" target="_blank">https://doi.org/10.1038/s41564-017-0089-z</a></li>
            <li>Stojanov, S., Berlec, A., & Štrukelj, B. (2020). The Influence of Probiotics on the Firmicutes/Bacteroidetes Ratio in the Treatment of Obesity and Inflammatory Bowel disease. Microorganisms, 8(11), 1715. <a href="https://doi.org/10.3390/microorganisms8111715" target="_blank">https://doi.org/10.3390/microorganisms8111715</a></li>
            <li>Trøseid, M., Andersen, G. Ø., Broch, K., & Hov, J. R. (2020). The gut microbiome in coronary artery disease and heart failure: Current knowledge and future directions. EBioMedicine, 52, 102649. <a href="https://doi.org/10.1016/j.ebiom.2020.102649" target="_blank">https://doi.org/10.1016/j.ebiom.2020.102649</a></li>
            <li>Van Hul, M., Cani, P. D., Petitfils, C., De Vos, W. M., Tilg, H., & El-Omar, E. M. (2024). What defines a healthy gut microbiome?. Gut, 73(11), 1893–1908. <a href="https://doi.org/10.1136/gutjnl-2024-333378" target="_blank">https://doi.org/10.1136/gutjnl-2024-333378</a></li>
            <li>Zafar, H., & Saier, M. H., Jr (2021). Gut Bacteroides species in health and disease. Gut microbes, 13(1), 1–20. <a href="https://doi.org/10.1080/19490976.2020.1848158" target="_blank">https://doi.org/10.1080/19490976.2020.1848158</a></li>
        </ol>
    </div>
</div>
"""

# Insert perfectly before <!-- ============== FOOTER ============== -->
footer_marker = "<!-- ============== FOOTER ============== -->"
insertion_idx = content.find(footer_marker)

if insertion_idx == -1:
    print("Could not find footer marker to insert references")
    exit(1)

new_content = content[:insertion_idx] + new_page_block + "\n" + content[insertion_idx:]

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Added Reference Page Successfully!")
