# test_human_in_loop.py
"""
Test script demonstrating the human-in-the-loop functionality of the LCA agent.
This allows users to review and edit the generated processes before calculation.
"""
import json
import llm_interface
from lca_agent import LCAAgent
from logger_setup import setup_logging, restore_logging


def run_human_in_loop_test():
    """
    Main test function for human-in-the-loop LCA calculation.
    """
    original_stdout, logger = setup_logging("Human_In_Loop_Test")
    try:
        print("--- [HUMAN-IN-THE-LOOP LCA TEST] ---")

        # 1. Initialize agents
        print("\nInitializing agents...")
        llm_client = llm_interface.configure_llm()
        lca_agent = LCAAgent(llm_client=llm_client)
        if not lca_agent.is_ready():
            print("Aborting test: LCAAgent did not initialize successfully.")
            return

        # 2. Define the test context
        project_name = "Avoided Lifecycle of Disposable Plastic Cutlery"
        context = {
            "goal": "Calculate the environmental savings (avoided carbon footprint) of opting out of plastic cutlery in Singapore delivery services for one month.",
            "scope": "Cradle-to-grave analysis of the avoided lifecycle.",
            "functional_unit": "The provision of cutlery for 230,000 food delivery orders.",
            "assumptions": [
                "Total avoided sets: 230,000",
                "Average weight of a PP cutlery set: 7 grams",
                "Total weight of avoided PP waste: 1,610 kg",
                "End-of-life transport: 40 km via 16-ton truck"
            ]
        }
        
        print("\n--- [TEST JOB DEFINITION] ---")
        print(json.dumps(context, indent=2))
        print("---------------------------\n")

        # 3. Run the LCA calculation with human review enabled
        print("🚀 Starting LCA calculation with human-in-the-loop review...")
        lca_result = lca_agent.calculate_lca_for_project(
            project_name=project_name,
            project_details=context,
            enable_human_review=True,  # Enable human review
            use_editor=True  # Use text editor for editing (set to False for command-line prompts)
        )

        # 4. Display results
        if lca_result and "error" not in lca_result:
            print("\n--- [FINAL RESULTS] ---")
            print(f"Project: {lca_result.get('activity_requested')}")
            print(f"Process Used: {lca_result.get('process_used')}")
            print(f"Total CO2e: {lca_result.get('total_kg_co2e')} kg CO2e")
            print(f"Data Source: {lca_result.get('data_source')}")
            print("------------------------")
        else:
            print(f"\n❌ Calculation failed or was cancelled: {lca_result}")

    finally:
        restore_logging(original_stdout, logger)


def run_automated_test():
    """
    Test function that skips human review for automated testing.
    """
    original_stdout, logger = setup_logging("Automated_Test")
    try:
        print("--- [AUTOMATED LCA TEST (No Human Review)] ---")

        # 1. Initialize agents
        print("\nInitializing agents...")
        llm_client = llm_interface.configure_llm()
        lca_agent = LCAAgent(llm_client=llm_client)
        if not lca_agent.is_ready():
            print("Aborting test: LCAAgent did not initialize successfully.")
            return

        # 2. Define the test context
        project_name = "Avoided Lifecycle of Disposable Plastic Cutlery"
        context = {
            "goal": "Calculate the environmental savings (avoided carbon footprint) of opting out of plastic cutlery in Singapore delivery services for one month.",
            "scope": "Cradle-to-grave analysis of the avoided lifecycle.",
            "functional_unit": "The provision of cutlery for 230,000 food delivery orders.",
            "assumptions": [
                "Total avoided sets: 230,000",
                "Average weight of a PP cutlery set: 7 grams",
                "Total weight of avoided PP waste: 1,610 kg",
                "End-of-life transport: 40 km via 16-ton truck"
            ]
        }
        
        print("\n--- [AUTOMATED TEST JOB DEFINITION] ---")
        print(json.dumps(context, indent=2))
        print("----------------------------------------\n")

        # 3. Run the LCA calculation with human review disabled
        print("🤖 Starting automated LCA calculation (no human review)...")
        lca_result = lca_agent.calculate_lca_for_project(
            project_name=project_name,
            project_details=context,
            enable_human_review=False,  # Disable human review
            use_editor=False
        )

        # 4. Display results
        if lca_result and "error" not in lca_result:
            print("\n--- [AUTOMATED TEST RESULTS] ---")
            print(f"Project: {lca_result.get('activity_requested')}")
            print(f"Process Used: {lca_result.get('process_used')}")
            print(f"Total CO2e: {lca_result.get('total_kg_co2e')} kg CO2e")
            print(f"Data Source: {lca_result.get('data_source')}")
            print("--------------------------------")
        else:
            print(f"\n❌ Automated calculation failed: {lca_result}")

    finally:
        restore_logging(original_stdout, logger)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "automated":
        run_automated_test()
    else:
        print("Running human-in-the-loop test...")
        print("To run automated test, use: python test_human_in_loop.py automated")
        run_human_in_loop_test()
