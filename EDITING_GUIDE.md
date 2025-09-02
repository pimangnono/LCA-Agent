# How to Edit Your LCA Lifecycle Model

## 🎯 What You See

When you run the human-in-the-loop LCA agent, you'll see a clean, formatted display like this:

```
====================================================================================================
LIFECYCLE MODEL OVERVIEW - CRADLE TO GRAVE
====================================================================================================
Total Processes: 3
Final Product: PET Bottle Manufacturing
====================================================================================================

STAGE 1: CRUDE OIL EXTRACTION PROCESS
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil
      Amount: 1000 kg
      Rationale: Primary raw material for petroleum-based products

INPUT (3):
   1. └─ Diesel
      Amount: 50 kg
      Rationale: Fuel for extraction equipment and machinery
   2. └─ Electricity
      Amount: 200 kWh
      Rationale: Energy for pumps and processing equipment
   3. └─ Water
      Amount: 500 kg
      Rationale: Water used in extraction and processing

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 150 kg
      Rationale: Combustion emissions from diesel fuel

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 2 kg
      Rationale: Fugitive emissions from oil extraction

WASTE OUTPUT (1):
   1. └─ Waste water
      Amount: 450 kg
      Rationale: Contaminated water from extraction process
```

## ✏️ How to Edit

### Option 1: Text Editor Mode (Default)

1. **Press Enter** when you see "Press Enter to open the editor..."
2. **A text editor will open** with the recipe in JSON format
3. **Edit any values** you want to change:
   - Process names
   - Flow amounts (numbers)
   - Flow units (kg, kWh, MJ, m3, etc.)
   - Flow names
   - Rationales (explanations)
4. **Save the file** (Ctrl+S or Cmd+S)
5. **Close the editor** - the system will validate your changes

### Option 2: Interactive Mode

1. **Choose from numbered options**:
   - `1` - View complete recipe
   - `2` - Edit existing process
   - `3` - Add new process
   - `4` - Remove process
   - `5` - Continue with current recipe
   - `6` - Cancel

2. **Follow the prompts** to make specific changes

## 🎯 What You Can Edit

### Process Names
```json
"name": "Crude Oil Extraction Process"
```
Change to: `"name": "Enhanced Oil Recovery Process"`

### Flow Amounts
```json
"amount": 1000
```
Change to: `"amount": 1200`

### Flow Units
```json
"unit": "kg"
```
Change to: `"unit": "tonnes"` or `"unit": "kWh"` or `"unit": "MJ"`

### Flow Names
```json
"flow_name": "Crude oil"
```
Change to: `"flow_name": "Crude oil, sweet"`

### Rationales
```json
"rationale": "Primary raw material for petroleum-based products"
```
Change to: `"rationale": "Sweet crude oil from enhanced recovery methods"`

## 📋 Flow Categories

The system automatically categorizes flows:

- **PRODUCT OUTPUT** - Main products from each stage
- **INPUT** - Materials and energy going into each stage
- **CO2 EMISSION 🔥** - Carbon dioxide emissions (only emoji kept)
- **METHANE EMISSION** - Methane emissions
- **WATER EMISSION** - Water-related emissions
- **WASTE OUTPUT** - Waste materials and heat
- **OTHER EMISSION** - Other environmental emissions

## ⚠️ Important Rules

1. **Don't change the JSON structure** - only edit the values
2. **Keep amounts as positive numbers**
3. **Use realistic units** (kg, kWh, MJ, m3, tonnes, etc.)
4. **Provide clear rationales** for your changes
5. **Save and close** the editor when done

## 🚀 Example: Making Changes

### Before:
```json
{
  "name": "Crude Oil Extraction Process",
  "output": {
    "flow_name": "Crude oil",
    "amount": 1000,
    "unit": "kg",
    "rationale": "Primary raw material for petroleum-based products"
  }
}
```

### After (edited):
```json
{
  "name": "Enhanced Oil Recovery Process",
  "output": {
    "flow_name": "Crude oil, sweet",
    "amount": 1200,
    "unit": "kg",
    "rationale": "Sweet crude oil from enhanced recovery methods"
  }
}
```

## ✅ After Editing

1. **The system validates** your changes automatically
2. **You'll see confirmation** if everything is correct
3. **You can proceed** with the LCA calculation
4. **Or make more changes** if needed

## 🎯 Quick Start

1. Run your LCA agent with human review enabled
2. Review the lifecycle model display
3. Press Enter to open the editor
4. Make your changes
5. Save and close the editor
6. Confirm to proceed with calculation

That's it! The enhanced interface makes editing easy and intuitive.
