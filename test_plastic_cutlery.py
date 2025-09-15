# test_plastic_cutlery.py
"""
A standalone test script for the "Avoided Plastic Cutlery" case study.
This script now generates a detailed, visual final summary report with
text-based bar charts for contribution analysis.
"""
import json
import llm_interface
from lca_agent import LCAAgent
from logger_setup import setup_logging, restore_logging



def run_cutlery_study():
    """
    Main orchestrator for the plastic cutlery case study.
    """
    original_stdout, logger = setup_logging("Plastic_Cutlery_Study_Visual")
    try:
        print("--- [CASE STUDY: AVOIDED PLASTIC CUTLERY LCA] ---")

        # 1. Initialize agents
        print("\nInitializing agents...")
        llm_client = llm_interface.configure_llm()
        lca_agent = LCAAgent(llm_client=llm_client)
        if not lca_agent.is_ready():
            print("Aborting study: LCAAgent did not initialize successfully.")
            return

        # 2. Define the specific context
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
        
        print("\n--- [LCA JOB DEFINITION] ---")
        print(json.dumps(context, indent=2))
        print("--------------------------\n")

        # 3. Run the generative LCA calculation with human review
        print("🚀 Starting LCA calculation with human-in-the-loop review...")
        lca_result = lca_agent.calculate_lca_for_project(
            project_name=project_name,
            project_details=context,
            enable_human_review=True,  # Enable human review
            use_editor=False # Use text editor for editing
           
        
    )

        # 4. Generate the final visual report
        #generate_visual_report(lca_result, project_name)

    finally:
        restore_logging(original_stdout, logger)

if __name__ == "__main__":
    run_cutlery_study()