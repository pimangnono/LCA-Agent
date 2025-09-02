#!/usr/bin/env python3
"""
Simple example demonstrating the human-in-the-loop functionality of the LCA Agent.

This script shows how to:
1. Enable human review of generated processes
2. Use different editing modes
3. Handle user cancellation
4. Run automated calculations when needed
"""

import json
import llm_interface
from lca_agent import LCAAgent
from logger_setup import setup_logging, restore_logging


def example_with_human_review():
    """Example using human review with text editor."""
    print("=== Example 1: Human Review with Text Editor ===")
    
    # Initialize the agent
    llm_client = llm_interface.configure_llm()
    lca_agent = LCAAgent(llm_client=llm_client)
    
    if not lca_agent.is_ready():
        print("❌ Agent initialization failed")
        return
    
    # Define a simple project
    project_name = "Example: Paper Production"
    context = {
        "goal": "Calculate the carbon footprint of producing 1 kg of paper",
        "scope": "Cradle-to-gate analysis of paper production",
        "functional_unit": "1 kg of paper",
        "assumptions": [
            "Virgin wood pulp as input",
            "Standard paper manufacturing process",
            "Electricity from grid mix"
        ]
    }
    
    # Run with human review enabled
    result = lca_agent.calculate_lca_for_project(
        project_name=project_name,
        project_details=context,
        enable_human_review=True,  # Enable human review
        use_editor=True  # Use text editor
    )
    
    if result and "error" not in result:
        print(f"✅ Success! CO2e: {result.get('total_kg_co2e')} kg")
    else:
        print(f"❌ Failed: {result}")


def example_with_prompts():
    """Example using human review with command-line prompts."""
    print("\n=== Example 2: Human Review with Prompts ===")
    
    # Initialize the agent
    llm_client = llm_interface.configure_llm()
    lca_agent = LCAAgent(llm_client=llm_client)
    
    if not lca_agent.is_ready():
        print("❌ Agent initialization failed")
        return
    
    # Define a simple project
    project_name = "Example: Plastic Bag Production"
    context = {
        "goal": "Calculate the carbon footprint of producing 1 kg of plastic bags",
        "scope": "Cradle-to-gate analysis of plastic bag production",
        "functional_unit": "1 kg of plastic bags",
        "assumptions": [
            "Virgin polyethylene as input",
            "Standard bag manufacturing process",
            "Natural gas for heat"
        ]
    }
    
    # Run with human review using prompts
    result = lca_agent.calculate_lca_for_project(
        project_name=project_name,
        project_details=context,
        enable_human_review=True,  # Enable human review
        use_editor=False  # Use command-line prompts
    )
    
    if result and "error" not in result:
        print(f"✅ Success! CO2e: {result.get('total_kg_co2e')} kg")
    else:
        print(f"❌ Failed: {result}")


def example_automated():
    """Example without human review for automated workflows."""
    print("\n=== Example 3: Automated Calculation (No Human Review) ===")
    
    # Initialize the agent
    llm_client = llm_interface.configure_llm()
    lca_agent = LCAAgent(llm_client=llm_client)
    
    if not lca_agent.is_ready():
        print("❌ Agent initialization failed")
        return
    
    # Define a simple project
    project_name = "Example: Automated Steel Production"
    context = {
        "goal": "Calculate the carbon footprint of producing 1 kg of steel",
        "scope": "Cradle-to-gate analysis of steel production",
        "functional_unit": "1 kg of steel",
        "assumptions": [
            "Iron ore as primary input",
            "Blast furnace process",
            "Coal for reduction"
        ]
    }
    
    # Run without human review
    result = lca_agent.calculate_lca_for_project(
        project_name=project_name,
        project_details=context,
        enable_human_review=False  # Disable human review
    )
    
    if result and "error" not in result:
        print(f"✅ Success! CO2e: {result.get('total_kg_co2e')} kg")
    else:
        print(f"❌ Failed: {result}")


def main():
    """Main function to run all examples."""
    original_stdout, logger = setup_logging("Human_In_Loop_Example")
    
    try:
        print("🚀 LCA Agent Human-in-the-Loop Examples")
        print("=" * 50)
        
        # Run examples
        example_with_human_review()
        example_with_prompts()
        example_automated()
        
        print("\n" + "=" * 50)
        print("✅ All examples completed!")
        
    except KeyboardInterrupt:
        print("\n❌ Examples interrupted by user")
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
    finally:
        restore_logging(original_stdout, logger)


if __name__ == "__main__":
    main()
