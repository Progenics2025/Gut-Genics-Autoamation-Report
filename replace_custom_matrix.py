import re

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "<!-- 2x2 Grid for Recommended (Using Absolute Positioning for perfect PDF support) -->"
end_marker = "Based on &lt;IMAGE 20"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print("Could not find markers!")
    exit(1)

# Backtrack from end_idx to the closing </div> of the matrix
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
                    <div style="flex-grow: 1; position: relative; background-color: #e2d7c9; overflow: hidden;">
                        
                        <div style="position: absolute; top: 15px; left: 20px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/nonveg_chicken.svg" class="food-icon" alt="Chicken">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Chicken</span>
                        </div>
                        
                        <div style="position: absolute; top: 15px; left: 120px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/nonveg_fish.svg" class="food-icon" alt="Fish">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Fish</span>
                        </div>

                        <div style="position: absolute; top: 15px; left: 220px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/nonveg_beef.svg" class="food-icon" alt="Beef">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Beef</span>
                        </div>

                        <div style="position: absolute; top: 115px; left: 20px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/nonveg_shrimp.svg" class="food-icon" alt="Shrimp">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Shrimp</span>
                        </div>
                    </div>
                </div>

                <!-- Top Right: Vegetables -->
                <div
                    style="position: absolute; top: 0; right: 0; width: 50%; height: 50%; display: flex; flex-direction: column; border-bottom: 2px solid #4a4a4a; border-left: 2px solid #4a4a4a; background-color: white; box-sizing: border-box;">
                    <div
                        style="padding: 15px; font-family: var(--font-body, Arial, sans-serif); font-size: 1.6rem; font-weight: 800; color: #1e3a8a; text-align: center; line-height: 1.2;">
                        Vegetables &amp; Fruits
                    </div>
                    <div style="flex-grow: 1; position: relative; background-color: #eaf0da; overflow: hidden;">
                        
                        <div style="position: absolute; top: 15px; right: 20px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_broccoli.svg" class="food-icon" alt="Broccoli">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Broccoli</span>
                        </div>

                        <div style="position: absolute; top: 15px; right: 120px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/food_apple.svg" class="food-icon" alt="Apple">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Apple</span>
                        </div>

                        <div style="position: absolute; top: 15px; right: 220px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_carrot.svg" class="food-icon" alt="Carrot">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Carrot</span>
                        </div>

                        <div style="position: absolute; top: 115px; right: 20px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_spinach.svg" class="food-icon" alt="Spinach">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Spinach</span>
                        </div>
                    </div>
                </div>

                <!-- Bottom Left: Milk -->
                <div
                    style="position: absolute; bottom: 0; left: 0; width: 50%; height: 50%; display: flex; flex-direction: column-reverse; border-right: 2px solid #4a4a4a; border-top: 2px solid #4a4a4a; background-color: white; box-sizing: border-box;">
                    <div
                        style="padding: 15px; font-family: var(--font-body, Arial, sans-serif); font-size: 1.6rem; font-weight: 800; color: #1e3a8a; text-align: center; line-height: 1.2;">
                        Milk &amp; Milk Products
                    </div>
                    <div style="flex-grow: 1; position: relative; background-color: #f6ecd3; overflow: hidden;">
                        
                        <div style="position: absolute; bottom: 20px; left: 20px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/food_milk.svg" class="food-icon" alt="Milk">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Milk</span>
                        </div>

                        <div style="position: absolute; bottom: 20px; left: 120px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/food_cheese.svg" class="food-icon" alt="Cheese">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Cheese</span>
                        </div>

                        <div style="position: absolute; bottom: 20px; left: 220px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_yogurt.svg" class="food-icon" alt="Yogurt">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Yogurt</span>
                        </div>

                        <div style="position: absolute; bottom: 110px; left: 20px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_butter.svg" class="food-icon" alt="Butter">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Butter</span>
                        </div>
                    </div>
                </div>

                <!-- Bottom Right: Cereals -->
                <div
                    style="position: absolute; bottom: 0; right: 0; width: 50%; height: 50%; display: flex; flex-direction: column-reverse; border-left: 2px solid #4a4a4a; border-top: 2px solid #4a4a4a; background-color: white; box-sizing: border-box;">
                    <div
                        style="padding: 15px; font-family: var(--font-body, Arial, sans-serif); font-size: 1.6rem; font-weight: 800; color: #1e3a8a; text-align: center; line-height: 1.2;">
                        Cereals &amp; Pulses
                    </div>
                    <div style="flex-grow: 1; position: relative; background-color: #faebd6; overflow: hidden;">
                        
                        <div style="position: absolute; bottom: 20px; right: 20px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_oats.svg" class="food-icon" alt="Oats">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Oats</span>
                        </div>

                        <div style="position: absolute; bottom: 20px; right: 120px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_rice.svg" class="food-icon" alt="Rice">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Rice</span>
                        </div>

                        <div style="position: absolute; bottom: 20px; right: 220px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_wheat.svg" class="food-icon" alt="Wheat">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Wheat</span>
                        </div>

                        <div style="position: absolute; bottom: 110px; right: 20px; display: flex; flex-direction: column; align-items: center; width: 80px;">
                            <button class="vitamin-food-icon-btn" style="width: 60px; height: 60px;" onclick="openIconPicker(this)">
                                <img src="assets/icons/food/veg_corn.svg" class="food-icon" alt="Corn">
                            </button>
                            <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Corn</span>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Center AVOID Grid -->
            <div
                style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 320px; height: 320px; background: white; border: 4px solid #4a4a4a; box-sizing: border-box; z-index: 20; padding: 25px 15px 15px 15px; display: flex; flex-direction: column; justify-content: space-between; align-items: center;">
                
                <div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: flex-start; width: 100%; flex-grow: 1; gap: 15px;">
                    
                    <div style="display: flex; flex-direction: column; align-items: center; width: 80px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; z-index: 40;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_burger.svg" class="food-icon" alt="Burger">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Burger</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 80px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; z-index: 40;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_hot_dog.svg" class="food-icon" alt="Hot Dog">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Hot Dog</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 80px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; z-index: 40;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/food_sweet_potato.svg" class="food-icon" alt="Fries">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Fries</span>
                    </div>

                    <div style="display: flex; flex-direction: column; align-items: center; width: 80px;">
                        <button class="vitamin-food-icon-btn" style="width: 55px; height: 55px; z-index: 40;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_sausage.svg" class="food-icon" alt="Sausage">
                        </button>
                        <span contenteditable="true" style="font-size: 0.85rem; font-family: var(--font-body); color: #333; margin-top: 5px; text-align: center; font-weight: 600;">Sausage</span>
                    </div>

                </div>

                <!-- "AVOID" Overlay Text -->
                <div
                    style="color: rgba(220, 38, 38, 0.85); font-weight: 900; font-family: var(--font-display, Arial, sans-serif); font-size: 3.5rem; letter-spacing: 4px; pointer-events: none; z-index: 30; text-align: center; margin-bottom: 10px;">
                    AVOID
                </div>
            </div>
        </div>"""

new_content = content[:start_idx] + replacement + content[end_block-14:]

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Replacement successful")
