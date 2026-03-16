file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Instead of complex regex, we'll just find the static substring parts since they are unique enough.
block1 = "Dr. Swapnil Kajale, PhD"
block1_old = """                <p style="margin: 0; font-weight: 500; font-style: italic; color: #4b5563;">Reviewed & Approved by</p>
                <div style="height: 50px; margin: 10px 0;"></div> <!-- Placeholder for actual signature image or draw -->
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem; color: #1e3a8a;">Dr. Swapnil Kajale, PhD</p>"""

block1_new = """                <p style="margin: 0; font-weight: 500; font-style: italic; color: #4b5563;">Reviewed & Approved by</p>
                <div style="height: 60px; margin: 10px 0; display: flex; align-items: flex-end; position: relative;">
                    <label class="hide-on-export" id="sig1-upload-btn" for="sig1-upload" style="cursor: pointer; display: inline-flex; align-items: center; justify-content: center; padding: 6px 12px; background: #e5e7eb; border-radius: 6px; font-size: 0.85rem; color: #374151; font-weight: 500; border: 1px dashed #9ca3af; transition: all 0.2s;">
                        <svg style="width: 16px; height: 16px; margin-right: 6px;" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path></svg>
                        Upload E-Signature
                    </label>
                    <input type="file" id="sig1-upload" accept="image/*" style="display: none;" onchange="handleSigUpload(event, 'sig1-img', 'sig1-upload-btn')">
                    <img id="sig1-img" style="display: none; max-height: 55px; max-width: 250px; object-fit: contain; cursor: pointer;" title="Click to remove signature" onclick="removeSig('sig1-img', 'sig1-upload-btn', 'sig1-upload')">
                </div>
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem; color: #1e3a8a;">Dr. Swapnil Kajale, PhD</p>"""


block2 = "Dr. Surakasi Venkata Prasad, PhD"
block2_old = """                <p style="margin: 0; font-weight: 500; font-style: italic; color: #4b5563;">Reviewed & Approved by</p>
                <div style="height: 50px; margin: 10px 0;"></div> <!-- Placeholder for actual signature image or draw -->
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem; color: #1e3a8a;">Dr. Surakasi Venkata Prasad, PhD</p>"""

block2_new = """                <p style="margin: 0; font-weight: 500; font-style: italic; color: #4b5563;">Reviewed & Approved by</p>
                <div style="height: 60px; margin: 10px 0; display: flex; align-items: flex-end; position: relative;">
                    <label class="hide-on-export" id="sig2-upload-btn" for="sig2-upload" style="cursor: pointer; display: inline-flex; align-items: center; justify-content: center; padding: 6px 12px; background: #e5e7eb; border-radius: 6px; font-size: 0.85rem; color: #374151; font-weight: 500; border: 1px dashed #9ca3af; transition: all 0.2s;">
                        <svg style="width: 16px; height: 16px; margin-right: 6px;" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path></svg>
                        Upload E-Signature
                    </label>
                    <input type="file" id="sig2-upload" accept="image/*" style="display: none;" onchange="handleSigUpload(event, 'sig2-img', 'sig2-upload-btn')">
                    <img id="sig2-img" style="display: none; max-height: 55px; max-width: 250px; object-fit: contain; cursor: pointer;" title="Click to remove signature" onclick="removeSig('sig2-img', 'sig2-upload-btn', 'sig2-upload')">
                </div>
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem; color: #1e3a8a;">Dr. Surakasi Venkata Prasad, PhD</p>"""


# Use normal string replace since these strings shouldn't have changed in whitespace
content = content.replace(block1_old, block1_new)
content = content.replace(block2_old, block2_new)

js_scripts = """
<!-- Signature Handle Script -->
<script>
function handleSigUpload(event, imgId, btnId) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            document.getElementById(imgId).src = e.target.result;
            document.getElementById(imgId).style.display = 'block';
            document.getElementById(btnId).style.display = 'none';
        }
        reader.readAsDataURL(file);
    }
}
function removeSig(imgId, btnId, inputId) {
    if(confirm('Do you want to remove this signature?')) {
        document.getElementById(imgId).src = '';
        document.getElementById(imgId).style.display = 'none';
        document.getElementById(inputId).value = '';
        document.getElementById(btnId).style.display = 'inline-flex';
    }
}
</script>
</body>"""

if "handleSigUpload" not in content:
    content = content.replace("</body>", js_scripts)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Signatures interactively configured!")
