import re

file_path = "gut_genics_report_New Design_V2.html"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "<!-- 2x2 Grid for Recommended (Using Absolute Positioning for perfect PDF support) -->"
end_marker = "<!-- \"AVOID\" Overlay Text -->"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print("Could not find markers!")
    exit(1)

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
                        style="flex-grow: 1; position: relative; background-color: #e2d7c9; display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 15px; align-content: center; overflow: hidden; padding: 20px;">
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_chicken.svg" class="food-icon" alt="Chicken">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_beef.svg" class="food-icon" alt="Beef">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_fish.svg" class="food-icon" alt="Fish">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_shrimp.svg" class="food-icon" alt="Shrimp">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_turkey.svg" class="food-icon" alt="Turkey">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/nonveg_lamb.svg" class="food-icon" alt="Lamb">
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
                        style="flex-grow: 1; position: relative; background-color: #eaf0da; display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 15px; align-content: center; overflow: hidden; padding: 20px;">
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_broccoli.svg" class="food-icon" alt="Broccoli">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_tomato.svg" class="food-icon" alt="Tomato">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_carrot.svg" class="food-icon" alt="Carrot">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_spinach.svg" class="food-icon" alt="Spinach">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_bell_pepper.svg" class="food-icon" alt="Bell Pepper">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_onion.svg" class="food-icon" alt="Onion">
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
                        style="flex-grow: 1; position: relative; background-color: #f6ecd3; display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 15px; align-content: center; overflow: hidden; padding: 20px;">
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_milk.svg" class="food-icon" alt="Milk">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_cheese.svg" class="food-icon" alt="Cheese">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_yogurt.svg" class="food-icon" alt="Yogurt">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_butter.svg" class="food-icon" alt="Butter">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_almonds.svg" class="food-icon" alt="Almond Milk alternative">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_coconut_oil.svg" class="food-icon" alt="Coconut base">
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
                        style="flex-grow: 1; position: relative; background-color: #faebd6; display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 15px; align-content: center; overflow: hidden; padding: 20px;">
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_wheat.svg" class="food-icon" alt="Wheat">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_rice.svg" class="food-icon" alt="Rice">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_oats.svg" class="food-icon" alt="Oats">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_barley.svg" class="food-icon" alt="Barley">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_corn.svg" class="food-icon" alt="Corn">
                        </button>
                        <button class="vitamin-food-icon-btn" style="width: 70px; height: 70px;" onclick="openIconPicker(this)">
                            <img src="assets/icons/food/veg_quinoa.svg" class="food-icon" alt="Quinoa">
                        </button>
                    </div>
                </div>
            </div>

            <!-- Center AVOID Grid -->
            <div
                style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 320px; height: 320px; background: white; border: 4px solid #4a4a4a; box-sizing: border-box; z-index: 20; padding: 15px; display: flex; flex-direction: column; justify-content: space-between; align-items: center;">
                
                <div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: center; width: 100%; flex-grow: 1; gap: 10px; align-content: center;">
                    <button class="vitamin-food-icon-btn" style="width: 65px; height: 65px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/nonveg_burger.svg" class="food-icon" alt="Burger">
                    </button>
                    <button class="vitamin-food-icon-btn" style="width: 65px; height: 65px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/nonveg_hot_dog.svg" class="food-icon" alt="Hot Dog">
                    </button>
                    <button class="vitamin-food-icon-btn" style="width: 65px; height: 65px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/nonveg_bacon.svg" class="food-icon" alt="Bacon">
                    </button>
                    <button class="vitamin-food-icon-btn" style="width: 65px; height: 65px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/nonveg_sausage.svg" class="food-icon" alt="Sausage">
                    </button>
                    <button class="vitamin-food-icon-btn" style="width: 65px; height: 65px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/food_sweet_potato.svg" class="food-icon" alt="Fries">
                    </button>
                    <button class="vitamin-food-icon-btn" style="width: 65px; height: 65px; z-index: 40;" onclick="openIconPicker(this)">
                        <img src="assets/icons/food/food_sweet_potato.svg" class="food-icon" alt="Processed">
                    </button>
                </div>

                """

new_content = content[:start_idx] + replacement + content[end_idx:]

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("SVGs expanded successfully")
