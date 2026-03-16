import re

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

sig1_old = """                <p style="margin: 0; font-weight: 500; font-style: italic; color: #4b5563;">Reviewed & Approved by</p>
                <div style="height: 50px; margin: 10px 0;"></div>
                <!-- Placeholder for actual signature image or draw -->
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem; color: #1e3a8a;">Dr. Swapnil Kajale, PhD</p>"""

sig1_new = """                <p style="margin: 0; font-weight: 500; font-style: italic; color: #4b5563;">Reviewed & Approved by</p>
                <div style="height: 60px; margin: 10px 0; display: flex; align-items: flex-end; position: relative;">
                    <label class="hide-on-export" id="sig1-upload-btn" for="sig1-upload" style="cursor: pointer; display: inline-flex; align-items: center; justify-content: center; padding: 6px 12px; background: #e5e7eb; border-radius: 6px; font-size: 0.85rem; color: #374151; font-weight: 500; border: 1px dashed #9ca3af; transition: all 0.2s;">
                        <svg style="width: 16px; height: 16px; margin-right: 6px;" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path></svg>
                        Upload E-Signature
                    </label>
                    <input type="file" id="sig1-upload" accept="image/*" style="display: none;" onchange="handleSigUpload(event, 'sig1-img', 'sig1-upload-btn')">
                    <img id="sig1-img" style="display: none; max-height: 55px; max-width: 250px; object-fit: contain; cursor: pointer;" title="Click to remove signature" onclick="removeSig('sig1-img', 'sig1-upload-btn', 'sig1-upload')">
                </div>
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem; color: #1e3a8a;">Dr. Swapnil Kajale, PhD</p>"""

sig2_old = """                <p style="margin: 0; font-weight: 500; font-style: italic; color: #4b5563;">Reviewed & Approved by</p>
                <div style="height: 50px; margin: 10px 0;"></div>
                <!-- Placeholder for actual signature image or draw -->
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem; color: #1e3a8a;">Dr. Surakasi Venkata Prasad,"""

sig2_new = """                <p style="margin: 0; font-weight: 500; font-style: italic; color: #4b5563;">Reviewed & Approved by</p>
                <div style="height: 60px; margin: 10px 0; display: flex; align-items: flex-end; position: relative;">
                    <label class="hide-on-export" id="sig2-upload-btn" for="sig2-upload" style="cursor: pointer; display: inline-flex; align-items: center; justify-content: center; padding: 6px 12px; background: #e5e7eb; border-radius: 6px; font-size: 0.85rem; color: #374151; font-weight: 500; border: 1px dashed #9ca3af; transition: all 0.2s;">
                        <svg style="width: 16px; height: 16px; margin-right: 6px;" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path></svg>
                        Upload E-Signature
                    </label>
                    <input type="file" id="sig2-upload" accept="image/*" style="display: none;" onchange="handleSigUpload(event, 'sig2-img', 'sig2-upload-btn')">
                    <img id="sig2-img" style="display: none; max-height: 55px; max-width: 250px; object-fit: contain; cursor: pointer;" title="Click to remove signature" onclick="removeSig('sig2-img', 'sig2-upload-btn', 'sig2-upload')">
                </div>
                <p style="margin: 0; font-weight: 700; font-size: 1.1rem; color: #1e3a8a;">Dr. Surakasi Venkata Prasad,"""

# Add handle signature scripts
js_scripts = """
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

# Perform replacements using string replace, allowing for whitespace variations with regex if exact match fails
import re

def flexible_replace(content, old_text, new_text):
    old_pattern = "\\s*".join(re.escape(line.strip()) for line in old_text.strip().split("\\n") if line.strip())
    # Try finding the pattern
    match = re.search(old_pattern, content)
    if match:
       return content[:match.start()] + new_text + content[match.end():]
    return content.replace(old_text, new_text) # Attempt literal

content = flexible_replace(content, sig1_old, sig1_new)
content = flexible_replace(content, sig2_old, sig2_new)
content = content.replace("</body>", js_scripts)

# Print a nice snippet to check if it worked
with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Signatures interactively configured!")
