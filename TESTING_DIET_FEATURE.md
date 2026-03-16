# Testing the Diet Personalization Feature

## Step-by-Step Testing Instructions

### Step 1: Open the Report
1. Open `gut_genics_report.html` in your browser (Chrome/Edge recommended)
2. Open the browser console (Press F12, then click "Console" tab)

### Step 2: Upload Test File
1. Click the "📁 Upload Excel Data" button in the report
2. Select the `TEST_DIET.csv` file I just created
3. Watch the console for debug messages

### Step 3: What to Look For in Console

You should see these messages in order:

```
📊 Parsed Excel Keys: [Array of all field names]
🍽️ PartH Diet Fields Found: [List of PartH fields]
🍽️ PartH Values: {Object with PartH data}
🍽️ updatePersonalizedDiet called
🔍 Checking for diet data: {hasTitle: true, hasFoods: true, hasCustomDiet: true}
✅ Personalized diet section updated successfully
✅ Report updated with Excel data
```

### Step 4: Visual Check

After uploading, scroll down to **Part H: Gut on Restoration**. You should see:

1. **Purple gradient header box** with:
   - Title: "TEST DIET PLAN - Custom Protocol"
   - Subtitle: "This is a test to verify diet customization is working correctly."

2. **Green card** (Foods to Increase):
   - Test Food 1
   - Test Food 2
   - Test Food 3

3. **Orange card** (Foods to Limit):
   - Avoid Food 1
   - Avoid Food 2

4. **Purple section** (Supplements):
   - Test Supplement - 100mg daily

5. **Teal section** (Meal Plan):
   - **Breakfast:** Test breakfast
   - **Lunch:** Test lunch
   - **Dinner:** Test dinner

6. **Blue section** (Lifestyle):
   - Test lifestyle tip 1
   - Test lifestyle tip 2

---

## Troubleshooting

### Issue 1: Console shows "No custom diet data found"
**Cause:** Excel file doesn't have PartH fields or field names are incorrect

**Solution:** 
- Check that field names in Excel EXACTLY match: `PartH_Diet_Title`, `PartH_Foods_Increase`, etc.
- No extra spaces in field names
- Make sure data is in Column B (values column)

### Issue 2: "PartH Diet Fields Found: []" (Empty array)
**Cause:** Field names don't start with "PartH"

**Solution:**
- Check spelling: Must be `PartH_` not `Patrh_` or `Part_H`
- Case sensitive: Use exact capitalization

### Issue 3: Personalized section not showing
**Cause:** CSS display property not changing

**Solution:**
- Check console for "updatePersonalizedDiet called"
- Look for error messages
- Verify the function completed successfully

### Issue 4: Data shows but looks wrong
**Cause:** Separator issue (should use pipe |)

**Solution:**
- For lists, use pipe separator: `Item 1|Item 2|Item 3`
- For meal plan, use format: `Breakfast: xxx|Lunch: yyy|Dinner: zzz`
- Don't use commas instead of pipes

---

## Using Your Own Data

Once testing works, edit `FULL_DATA_TEMPLATE.csv`:

1. Find the PartH fields at the bottom
2. Replace the example text with real patient recommendations
3. Upload the CSV file
4. Verify the personalized section appears

## Quick Test Command

Just tell me if:
1. You can see console messages when you upload `TEST_DIET.csv`
2. The purple header box appears in Part H
3. The test foods appear in the green/orange cards

If ANY of these fail, copy the console output and send it to me!
