# test_beverage_packaging.py
"""
A standalone test script for the "Beverage Packaging" case study.
This script defines and compares five distinct packaging lifecycle scenarios,
each with a rich, detailed context to guide the generative LCA engine.
All output is saved to a timestamped .md file in the 'outcomes/' directory.
"""
import json
import time
from institutional_agent import llm_interface
from institutional_agent.lca_agent import LCAAgent
# --- 1. IMPORT THE LOGGER UTILITY ---
from logger_setup import setup_logging, restore_logging

def run_scenario(lca_agent, scenario_name, context):
    """A helper function to run a single LCA calculation for one scenario."""
    print(f"\n\n<<<<<<<<<< RUNNING SCENARIO: {scenario_name} >>>>>>>>>>>>")
    
    print("\n--- [LCA JOB DEFINITION] ---")
    print(json.dumps(context, indent=2, ensure_ascii=False))
    print("--------------------------\n")

    lca_result = lca_agent.calculate_lca_for_project(
        project_name=scenario_name,
        project_details=context,
        enable_human_review=True,  # Enable human review
        use_editor=True  # Use text editor for editing
    )

    print(f"\n--- [FINAL RESULT FOR SCENARIO: {scenario_name}] ---")
    if lca_result and "error" not in lca_result:
        print("--- [CALCULATION COMPLETED SUCCESSFULLY] ---")
        print(json.dumps(lca_result, indent=2, ensure_ascii=False))
    else:
        print(f"--- [CALCULATION FAILED] ---")
        if lca_result and "error" in lca_result:
            print(f"LCA Agent returned an error: {lca_result['error']}")
        else:
            print("The LCA calculation returned an unexpected error.")
    print("--------------------------------------------------")
    time.sleep(10) 
    return lca_result

def run_beverage_packaging_study():
    """
    Main orchestrator for the beverage packaging case study.
    It defines all five scenarios and calls the LCAAgent to run them.
    """
    # --- 2. WRAP THE ENTIRE FUNCTION IN A TRY...FINALLY BLOCK ---
    original_stdout, logger = setup_logging("Beverage_Packaging_Study")
    try:
        print("--- [CASE STUDY: BEVERAGE PACKAGING LCA COMPARISON] ---")

        # 1. Initialize agents
        print("\nStep 1: Initializing agents...")
        llm_client = llm_interface.configure_llm()
        lca_agent = LCAAgent(llm_client=llm_client)
        if not lca_agent.is_ready():
            print("Aborting study: LCAAgent did not initialize successfully.")
            return

        # 2. Define the base context and all five scenarios
        functional_unit = "The amount of packaging required to deliver 1,000 L of beverage."

        scenarios = {
            "Scenario 1: Virgin Glass Bottle -> Landfill": {
                "goal": "Calculate cradle-to-grave GHG emissions for delivering 1,000L of beverage in single-use glass bottles made from 100% virgin material, with disposal to landfill.",
                "scope": "System boundary includes: virgin raw material extraction, glass bottle manufacturing (body, cap, label), transportation (200km to retailer), and end-of-life transport (50km) and landfilling of the bottle body.",
                "functional_unit": functional_unit,
                "assumptions": [ "Bottle capacity: 0.5 L -> 2,000 bottles needed for 1,000 L.", "Bottle weight: 400 g -> Total glass for landfill: 800 kg.", "Input material: 100% virgin raw materials for all parts.", "End-of-life: 100% of the 800kg glass bottle body is landfilled." ]
            },
            "Scenario 2: Recycled Glass Bottle -> Recycling": {
                "goal": "Calculate cradle-to-grave GHG emissions for 1,000L of beverage in single-use, 100% recycled glass bottles, which are then recycled.",
                "scope": "System boundary includes: recycled glass cullet acquisition, glass bottle manufacturing (body, cap, label), transportation (200km to retailer), and end-of-life transport (300km) and recycling of the bottle body.",
                "functional_unit": functional_unit,
                "assumptions": [ "Bottle capacity: 0.5 L -> 2,000 bottles needed.", "Bottle weight: 400 g -> Total glass for recycling: 800 kg.", "Input material: 100% recycled glass for the bottle body.", "End-of-life: 100% of the 800kg glass bottle body is recycled." ]
            },
            "Scenario 3: Reused Glass Bottle (Recycled Input)": {
                "goal": "Calculate cradle-to-grave GHG emissions for 1,000L of beverage in REUSABLE glass bottles, made from 100% recycled glass, reused 20 times.",
                "scope": "System boundary includes: initial bottle manufacturing from recycled glass, filling, distribution, and a reuse loop that includes return logistics (100km) and industrial bottle washing (hot water & detergent) for each of the 20 uses. Ends with final recycling of the bottle body.",
                "functional_unit": functional_unit,
                "assumptions": [ "Bottle reuses: 20 times.", "Bottle capacity: 0.5 L -> Only 100 new bottles are needed for the entire lifecycle (2000 total uses / 20 uses per bottle).", "Bottle weight: 500 g (sturdier design) -> Total glass produced: 50 kg.", "CRITICAL: The model must include the impacts of washing and return transport for ALL 2,000 uses, not just the initial 100 bottles.", "End-of-life: After 20 uses, the 50kg of glass is transported 300km and recycled." ]
            },
            "Scenario 4: Virgin Aluminum Can -> Landfill": {
                "goal": "Calculate cradle-to-grave GHG emissions for 1,000L of beverage in single-use, 100% virgin aluminum cans, disposed to landfill.",
                "scope": "System boundary includes: bauxite mining, alumina/aluminum production, can manufacturing, filling, distribution (200km to retailer), and end-of-life transport (50km) and landfilling of the can body.",
                "functional_unit": functional_unit,
                "assumptions": [ "Can capacity: 0.33 L -> 3,030 cans needed.", "Can weight: 13 g -> Total aluminum for landfill: 39.4 kg.", "Input material: 100% virgin aluminum from bauxite.", "End-of-life: 100% of the 39.4kg of aluminum cans are landfilled." ]
            },
            "Scenario 5: Recycled Aluminum Can -> Recycling": {
                "goal": "Calculate cradle-to-grave GHG emissions for 1,000L of beverage in single-use, 100% recycled aluminum cans, which are then recycled.",
                "scope": "System boundary includes: recycled aluminum scrap collection, ingot production, can manufacturing, filling, distribution (200km to retailer), and end-of-life transport (300km) and recycling of the can body.",
                "functional_unit": functional_unit,
                "assumptions": [ "Can capacity: 0.33 L -> 3,030 cans needed.", "Can weight: 13 g -> Total aluminum for recycling: 39.4 kg.", "Input material: 100% recycled aluminum for the can body.", "End-of-life: 100% of the 39.4kg of aluminum cans are recycled." ]
            }
        }

        # 3. Run each scenario and store results
        results = {}
        for name, context in scenarios.items():
            result = run_scenario(lca_agent, name, context)
            results[name] = result

        # 4. Print a final, detailed summary
        print("\n\n--- [CASE STUDY COMPLETE: FINAL SUMMARY] ---")
        print(f"\nFunctional Unit: {functional_unit}\n")
        
        sorted_results = sorted(results.items(), key=lambda item: item[1].get('total_kg_co2e', float('inf')) if item[1] else float('inf'))
        
        for name, result in sorted_results:
            print("=" * 100)
            print(f"SCENARIO: {name}")
            print("-" * 100)
            
            if result and "error" not in result:
                footprint = result.get('total_kg_co2e', 'N/A')
                hotspot = result.get('primary_contributor', 'Not identified')
                
                print(f"  - Primary Carbon Footprint (GWP 100a): {footprint} kg CO2-Eq")
                print(f"  - Primary Contributor (Hotspot): {hotspot}")
                
                full_profile = result.get('full_impact_profile', {})
                if full_profile:
                    print("  - Detailed Environmental Profile:")
                    for category, value in full_profile.items():
                        print(f"    - {category:<40}: {value}")
            else:
                error_msg = result.get('error', 'Calculation Failed') if result else 'Failed'
                print(f"  - CALCULATION FAILED: {error_msg}")

        print("=" * 100)
        print("--- END OF STUDY ---")
        
    finally:
        restore_logging(original_stdout, logger)

if __name__ == "__main__":
    run_beverage_packaging_study()