#!/usr/bin/env python3
"""
Download food, fruit & vegetable SVG icons from OpenMoji
for the GutGenics Report - Gut on Restoration: Nutrition and Food Suggestions section.
OpenMoji: https://github.com/hfg-gmuend/openmoji (CC BY-SA 4.0)
"""

import os
import time
import urllib.request

# Output directory
OUT_DIR = os.path.join(os.path.dirname(__file__), "assets", "icons", "food")
os.makedirs(OUT_DIR, exist_ok=True)

# OpenMoji SVG base URL (color version)
BASE_URL = "https://raw.githubusercontent.com/hfg-gmuend/openmoji/master/color/svg/"

# All food/fruit/vegetable icons used in the report nutrition section
# Format: (filename_slug, unicode_hex, emoji, display_name)
FOOD_ICONS = [
    # ── VEGETABLES ─────────────────────────────────────────────
    ("garlic",          "1F9C5", "🧅", "Garlic"),
    ("onion",           "1F9C4", "🧄", "Onion"),
    ("asparagus",       "1F952", "🥒", "Asparagus/Cucumber"),
    ("broccoli",        "1F966", "🥦", "Broccoli"),
    ("leafy_greens",    "1F96C", "🥬", "Leafy Greens"),
    ("carrot",          "1F955", "🥕", "Carrot"),
    ("corn",            "1F33D", "🌽", "Corn"),
    ("eggplant",        "1F346", "🍆", "Eggplant"),
    ("potato",          "1F954", "🥔", "Potato"),
    ("sweet_potato",    "1F360", "🍠", "Sweet Potato"),
    ("tomato",          "1F345", "🍅", "Tomato"),
    ("mushroom",        "1F344", "🍄", "Mushroom"),
    ("herb",            "1F33F", "🌿", "Herb"),
    ("green_salad",     "1F957", "🥗", "Green Salad"),
    ("cabbage",         "1F96C", "🥬", "Cabbage"),
    ("bell_pepper",     "1FAD1", "🫑", "Bell Pepper"),

    # ── FRUITS ─────────────────────────────────────────────────
    ("banana",          "1F34C", "🍌", "Banana"),
    ("apple",           "1F34E", "🍎", "Apple"),
    ("blueberries",     "1FAD0", "🫐", "Blueberries"),
    ("pear",            "1F350", "🍐", "Pear"),
    ("orange",          "1F34A", "🍊", "Orange"),
    ("grapes",          "1F347", "🍇", "Grapes"),
    ("strawberry",      "1F353", "🍓", "Strawberry"),
    ("watermelon",      "1F349", "🍉", "Watermelon"),
    ("mango",           "1F96D", "🥭", "Mango"),
    ("pineapple",       "1F34D", "🍍", "Pineapple"),
    ("lemon",           "1F34B", "🍋", "Lemon"),
    ("peach",           "1F351", "🍑", "Peach"),
    ("kiwi",            "1F95D", "🥝", "Kiwi"),
    ("avocado",         "1F951", "🥑", "Avocado"),
    ("coconut",         "1F965", "🥥", "Coconut"),
    ("melon",           "1F348", "🍈", "Melon"),
    ("cherries",        "1F352", "🍒", "Cherries"),

    # ── GRAINS, LEGUMES & SEEDS ─────────────────────────────────
    ("wheat",           "1F33E", "🌾", "Wheat/Oats"),
    ("beans",           "1FAD8", "🫘", "Beans/Lentils"),
    ("chestnut",        "1F330", "🌰", "Nuts & Seeds"),
    ("peanuts",         "1F95C", "🥜", "Peanuts/Nuts"),
    ("seedling",        "1F331", "🌱", "Seedling/Plant"),

    # ── PROTEINS & DAIRY ─────────────────────────────────────────
    ("egg",             "1F95A", "🥚", "Egg"),
    ("milk",            "1F95B", "🥛", "Milk/Yogurt"),
    ("chicken",         "1F414", "🐔", "Chicken"),
    ("fish",            "1F41F", "🐟", "Fish"),
    ("meat",            "1F356", "🍖", "Meat"),
    ("oyster",          "1F9AA", "🦪", "Oyster/Sardines"),
    ("cheese",          "1F9C0", "🧀", "Cheese"),

    # ── FERMENTED & SPECIALTY ────────────────────────────────────
    ("olive",           "1FAD2", "🫒", "Olive Oil"),
    ("jar",             "1FAD9", "🫙", "Fermented Foods"),
    ("honey",           "1F36F", "🍯", "Honey"),
    ("salt",            "1F9C2", "🧂", "Salt/Minerals"),

    # ── HERBS & SPICES ───────────────────────────────────────────
    ("hot_pepper",      "1F336", "🌶️", "Chili/Turmeric"),
    ("ginger",          "1FADA", "🫚", "Ginger/Herbs"),

    # ── BEVERAGES ─────────────────────────────────────────────────
    ("tea",             "1F375", "🍵", "Tea/Herbal"),
    ("water",           "1F4A7", "💧", "Water"),

    # ── MEALS ─────────────────────────────────────────────────────
    ("bowl",            "1F963", "🥣", "Bowl/Meal"),
    ("plate",           "1F37D", "🍽️", "Meal Plate"),
]


def unicode_to_svg_filename(hex_code: str) -> str:
    """Convert unicode hex code to OpenMoji filename (uppercase)."""
    return f"{hex_code.upper()}.svg"


def download_icon(slug: str, hex_code: str, display_name: str) -> bool:
    filename = unicode_to_svg_filename(hex_code)
    url = BASE_URL + filename
    out_path = os.path.join(OUT_DIR, f"food_{slug}.svg")

    if os.path.exists(out_path):
        print(f"  ✓ Already exists: food_{slug}.svg")
        return True

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "GutGenicsReport/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            content = resp.read()
        with open(out_path, "wb") as f:
            f.write(content)
        print(f"  ✅ Downloaded: food_{slug}.svg  ({display_name})")
        return True
    except Exception as e:
        print(f"  ❌ FAILED: food_{slug}.svg  ({display_name}) → {e}")
        return False


def main():
    print(f"\n🥦 GutGenics Food Icon Downloader")
    print(f"   Source: OpenMoji (CC BY-SA 4.0)")
    print(f"   Output: {OUT_DIR}")
    print(f"   Total icons: {len(FOOD_ICONS)}\n")

    ok, fail = 0, 0
    for slug, hex_code, emoji, name in FOOD_ICONS:
        success = download_icon(slug, hex_code, name)
        if success:
            ok += 1
        else:
            fail += 1
        time.sleep(0.05)  # be polite to GitHub CDN

    print(f"\n{'='*50}")
    print(f"  ✅ Downloaded: {ok}")
    print(f"  ❌ Failed:     {fail}")
    print(f"  📁 Saved to:  {OUT_DIR}")
    print(f"\nUsage in HTML:")
    print(f'  <img src="/assets/icons/food/food_apple.svg" width="40" alt="Apple">')
    print()


if __name__ == "__main__":
    main()
