import re

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "<!-- Center AVOID Grid -->"
end_marker = "AVOID\n                </div>\n            </div>"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker) + len(end_marker)

if start_idx == -1 or end_idx == -1:
    print("Could not find markers!")
    exit(1)

replacement = """<!-- Center AVOID Grid -->
            <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 380px; height: 380px; background: white; border: 4px solid #4a4a4a; box-sizing: border-box; z-index: 20; padding: 15px; display: flex; flex-direction: column; justify-content: space-between; align-items: center;">
                
                <div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: flex-start; align-content: flex-start; width: 100%; flex-grow: 1; gap: 8px 12px;">
                    
                    <div style="display: flex; flex-direction: column; align-items: center; width: 75px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; padding: 4px; border-radius: 12px; border: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.9);" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_burger.svg" style="width: 100%; height: 100%; object-fit: contain;" class="food-icon" alt="Burger">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #222; margin-top: 2px; text-align: center; font-weight: 700;">Burger</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 75px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; padding: 4px; border-radius: 12px; border: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.9);" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_hot_dog.svg" style="width: 100%; height: 100%; object-fit: contain;" class="food-icon" alt="Hot Dog">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #222; margin-top: 2px; text-align: center; font-weight: 700;">Hot Dog</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 75px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; padding: 4px; border-radius: 12px; border: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.9);" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/food_sweet_potato.svg" style="width: 100%; height: 100%; object-fit: contain;" class="food-icon" alt="Fries">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #222; margin-top: 2px; text-align: center; font-weight: 700;">Fries</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 75px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; padding: 4px; border-radius: 12px; border: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.9);" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_sausage.svg" style="width: 100%; height: 100%; object-fit: contain;" class="food-icon" alt="Sausage">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #222; margin-top: 2px; text-align: center; font-weight: 700;">Sausage</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 75px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; padding: 4px; border-radius: 12px; border: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.9);" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_fried_chicken.svg" style="width: 100%; height: 100%; object-fit: contain;" class="food-icon" alt="Fried Chicken">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #222; margin-top: 2px; text-align: center; font-weight: 700;">Fried</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 75px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; padding: 4px; border-radius: 12px; border: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.9);" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/food_honey.svg" style="width: 100%; height: 100%; object-fit: contain;" class="food-icon" alt="Sugar">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #222; margin-top: 2px; text-align: center; font-weight: 700;">Sugar</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 75px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; padding: 4px; border-radius: 12px; border: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.9);" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_bacon.svg" style="width: 100%; height: 100%; object-fit: contain;" class="food-icon" alt="Bacon">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #222; margin-top: 2px; text-align: center; font-weight: 700;">Bacon</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 75px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; padding: 4px; border-radius: 12px; border: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.9);" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_pickles.svg" style="width: 100%; height: 100%; object-fit: contain;" class="food-icon" alt="Pickles">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #222; margin-top: 2px; text-align: center; font-weight: 700;">Pickles</span>
                    </div>

                </div>

                <!-- "AVOID" Overlay Text -->
                <div style="color: rgba(220, 38, 38, 0.85); font-weight: 900; font-family: var(--font-display, Arial, sans-serif); font-size: 2.2rem; letter-spacing: 2px; pointer-events: none; z-index: 30; text-align: center; margin-top: 10px;">
                    AVOID
                </div>
            </div>"""

new_content = content[:start_idx] + replacement + content[end_idx:]

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Replacement successful")
