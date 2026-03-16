# 🔧 Diet Feature Debugging Guide

## QUICK TEST (5 Minutes)

### Option 1: Isolated Test (Recommended)
1. Open `test_diet_feature.html` in your browser
2. Click "Upload Test File"
3. Select `TEST_DIET.csv`
4. Watch the console messages appear
5. You should see the personalized diet cards appear below

✅ **If this works** → The feature is implemented correctly!
❌ **If this doesn't work** → Send me the console output

---

### Option 2: Full Report Test
1. Open `gut_genics_report.html` in browser
2. Press F12 to open Developer Console
3. Click "Upload Excel Data" button
4. Select `TEST_DIET.csv`
5. Look in console for these messages:
   ```
   🍽️ PartH Diet Fields Found: [...]
   🍽️ updatePersonalizedDiet called
   ✅ Personalized diet section updated successfully
   ```
6. Scroll to Part H section
7. Look for purple header box with "TEST DIET PLAN - Custom Protocol"

---

## What Should You See?

### In the Console:
```
📊 Parsed Excel Keys: (array of field names)
🍽️ PartH Diet Fields Found: (7 fields)
🍽️ PartH Values: {PartH_Diet_Title: "...", ...}
🍽️ updatePersonalizedDiet called
🔍 Checking for diet data: {hasTitle: true, hasFoods: true}
✅ Personalized diet section updated successfully
```

### On the Page (Part H):
1. **Purple Header Box** saying "TEST DIET PLAN - Custom Protocol"
2. **Green Card** with 3 test foods
3. **Orange Card** with 2 foods to avoid
4. **Purple Section** with 1 supplement
5. **Teal Section** with 3 meals
6. **Blue Section** with 2 lifestyle tips

---

## Common Issues & Solutions

### Issue 1: Console says "PartH Diet Fields Found: []"
**Problem:** Field names don't match exactly

**Solution:**
- Field names MUST be exactly:
  - `PartH_Diet_Title`
  - `PartH_Diet_Objective`
  - `PartH_Foods_Increase`
  - `PartH_Foods_Limit`
  - `PartH_Supplements`
  - `PartH_Meal_Plan`
  - `PartH_Lifestyle`
- Case sensitive! `parth_diet_title` won't work
- No extra spaces before/after field name

### Issue 2: "No custom diet data found"
**Problem:** Excel file format incorrect

**Check:**
- Column A = Field Name
- Column B = Value
- Row 1 = Headers (will be skipped)
- Data starts from Row 2

### Issue 3: Section doesn't appear
**Problem:** Element ID mismatch

**Check:**
- Open gut_genics_report.html
- Search for: `id="personalizedDietSection"`
- Should be found in Part H section

### Issue 4: Function not being called
**Problem:** JavaScript error earlier in code

**Check:**
- Open browser console
- Look for RED error messages
- Send me the error message

---

## Files Created for Testing

1. **TEST_DIET.csv** - Minimal test file with sample diet data
2. **test_diet_feature.html** - Standalone test page (isolated testing)
3. **TESTING_DIET_FEATURE.md** - Detailed testing instructions
4. **PERSONALIZED_DIET_GUIDE.md** - Usage guide for the feature

---

## Next Steps Based on Results

### ✅ If Isolated Test Works
→ The feature is correctly implemented!
→ Use FULL_DATA_TEMPLATE.csv as your starting point
→ Customize the PartH fields for each patient

### ❌ If Isolated Test Fails
→ Send me:
  1. Console output (copy entire console)
  2. Screenshot of what you see
  3. The CSV file you used

### ⚡ If Only Main Report Fails
→ There might be a conflict with other code
→ Send me the browser console errors (RED text)

---

## How to Use After Testing

1. Open `FULL_DATA_TEMPLATE.csv`
2. Scroll to bottom to find PartH fields
3. Edit the values for each patient:

```csv
PartH_Diet_Title,"Butyrate-Boosting Protocol"
PartH_Foods_Increase,"Resistant starch|Fermented foods|Legumes|Oats"
PartH_Foods_Limit,"Refined sugars|Processed foods|Excess red meat"
```

4. Save and upload to report
5. Personalized diet plan appears automatically!

---

## Debug Checklist

- [ ] Can open test_diet_feature.html in browser
- [ ] Can upload TEST_DIET.csv file
- [ ] Console shows "PartH Diet Fields Found: 7"
- [ ] Purple header appears with custom title
- [ ] All 5 colored cards display with data
- [ ] No RED errors in console

If ALL checked → Feature works! 🎉
If ANY unchecked → Share which step failed

---

**Need Help?** Share:
1. Which test you tried (isolated or full report)
2. Console output (copy-paste the text)
3. What you see on screen (or don't see)
