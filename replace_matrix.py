import re

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "<!-- 2x2 Grid for Recommended (Using Absolute Positioning for perfect PDF support) -->"
end_marker = "Based on &lt;IMAGE 20"

# Find the start and end of the block to replace
start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print("Could not find markers!")
    exit(1)

# We want to keep Based on <IMAGE 20, so end_idx is right before it, actually let's use the div before it
end_block = content.rfind("</div>\n        </div>", 0, end_idx) + 14

replacement = """<!-- 2x2 Grid for Recommended (Using Absolute Positioning for perfect PDF support) -->
            <div style="position: relative; width: 100%; height: 600px; box-sizing: border-box; background: white;">

                <!-- Top Left: Meat -->
                <div
                    style="position: absolute; top: 0; left: 0; width: 50%; height: 50%; display: flex; flex-direction: column; border-right: 2px solid #4a4a4a; border-bottom: 2px solid #4a4a4a; background-color: white; box-sizing: border-box;">
                    <div
                        style="padding: 15px; font-family: var(--font-body, Arial, sans-serif); font-size: 1.6rem; font-weight: 800; color: #1e3a8a; text-align: center; line-height: 1.2;">
                        Meat &amp; Meat Products
                    </div>
                    <div
                        style="flex-grow: 1; position: relative; background-color: #e2d7c9; display: flex; align-items: center; justify-content: space-evenly; overflow: hidden; padding: 20px;">
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_chicken.svg" class="food-icon" alt="Chicken">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_beef.svg" class="food-icon" alt="Beef">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_fish.svg" class="food-icon" alt="Fish">
                        </button>
                    </div>
                </div>

                <!-- Top Right: Vegetables -->
                <div
                    style="position: absolute; top: 0; right: 0; width: 50%; height: 50%; display: flex; flex-direction: column; border-bottom: 2px solid #4a4a4a; border-left: 2px solid #4a4a4a; background-color: white; box-sizing: border-box;">
                    <div
                        style="padding: 15px; font-family: var(--font-body, Arial, sans-serif); font-size: 1.6rem; font-weight: 800; color: #1e3a8a; text-align: center; line-height: 1.2;">
                        Vegetables &amp; Fruits
                    </div>
                    <div
                        style="flex-grow: 1; position: relative; background-color: #eaf0da; display: flex; align-items: center; justify-content: space-evenly; overflow: hidden; padding: 20px;">
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_broccoli.svg" class="food-icon" alt="Broccoli">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_tomato.svg" class="food-icon" alt="Tomato">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_carrot.svg" class="food-icon" alt="Carrot">
                        </button>
                    </div>
                </div>

                <!-- Bottom Left: Milk -->
                <div
                    style="position: absolute; bottom: 0; left: 0; width: 50%; height: 50%; display: flex; flex-direction: column-reverse; border-right: 2px solid #4a4a4a; border-top: 2px solid #4a4a4a; background-color: white; box-sizing: border-box;">
                    <div
                        style="padding: 15px; font-family: var(--font-body, Arial, sans-serif); font-size: 1.6rem; font-weight: 800; color: #1e3a8a; text-align: center; line-height: 1.2;">
                        Milk &amp; Milk Products
                    </div>
                    <div
                        style="flex-grow: 1; position: relative; background-color: #f6ecd3; display: flex; align-items: center; justify-content: space-evenly; overflow: hidden; padding: 20px;">
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_milk.svg" class="food-icon" alt="Milk">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_cheese.svg" class="food-icon" alt="Cheese">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_yogurt.svg" class="food-icon" alt="Yogurt">
                        </button>
                    </div>
                </div>

                <!-- Bottom Right: Cereals -->
                <div
                    style="position: absolute; bottom: 0; right: 0; width: 50%; height: 50%; display: flex; flex-direction: column-reverse; border-left: 2px solid #4a4a4a; border-top: 2px solid #4a4a4a; background-color: white; box-sizing: border-box;">
                    <div
                        style="padding: 15px; font-family: var(--font-body, Arial, sans-serif); font-size: 1.6rem; font-weight: 800; color: #1e3a8a; text-align: center; line-height: 1.2;">
                        Cereals &amp; Pulses
                    </div>
                    <div
                        style="flex-grow: 1; position: relative; background-color: #faebd6; display: flex; align-items: center; justify-content: space-evenly; overflow: hidden; padding: 20px;">
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_wheat.svg" class="food-icon" alt="Wheat">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_rice.svg" class="food-icon" alt="Rice">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_oats.svg" class="food-icon" alt="Oats">
                        </button>
                    </div>
                </div>
            </div>

            <!-- Center AVOID Grid -->
            <div
                style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 320px; height: 320px; background: white; border: 4px solid #4a4a4a; box-sizing: border-box; z-index: 20; padding: 15px; display: flex; flex-direction: column; justify-content: space-between; align-items: center;">
                
                <div style="display: flex; justify-content: space-evenly; align-items: center; width: 100%; flex-grow: 1;">
                    <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/nonveg_burger.svg" class="food-icon" alt="Burger">
                    </button>
                    <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/food_sweet_potato.svg" class="food-icon" alt="Sweet Potato">
                    </button>
                    <button class="vitamin-food-icon-btn" style="width: 80px; height: 80px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/nonveg_bacon.svg" class="food-icon" alt="Bacon">
                    </button>
                </div>

                <!-- "AVOID" Overlay Text -->
                <div
                    style="color: rgba(220, 38, 38, 0.85); font-weight: 900; font-family: var(--font-display, Arial, sans-serif); font-size: 3.5rem; letter-spacing: 4px; pointer-events: none; z-index: 30; text-align: center; margin-bottom: 25px;">
                    AVOID
                </div>
            </div>
        </div>"""

new_content = content[:start_idx] + replacement + content[end_block-14:]

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Replacement successful")
