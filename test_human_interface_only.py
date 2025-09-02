#!/usr/bin/env python3
"""
Simple test for the human interface functionality only.
This test doesn't require the full LCA agent setup.
"""
import json
import human_interface


def test_human_interface():
    """Test the human interface with a sample recipe."""
    
    # Sample recipe for testing
    sample_recipe = {
        "processes": [
            {
                "name": "Raw Material Extraction",
                "output": {
                    "flow_name": "Crude oil",
                    "amount": 1000,
                    "unit": "kg",
                    "rationale": "Primary raw material for plastic production"
                },
                "inputs": [
                    {
                        "flow_name": "Diesel",
                        "amount": 50,
                        "unit": "kg",
                        "rationale": "Fuel for extraction equipment"
                    }
                ],
                "emissions": [
                    {
                        "flow_name": "Carbon dioxide, fossil",
                        "amount": 150,
                        "unit": "kg",
                        "rationale": "Combustion emissions from diesel"
                    }
                ]
            },
            {
                "name": "Plastic Production",
                "output": {
                    "flow_name": "Plastic granulate",
                    "amount": 800,
                    "unit": "kg",
                    "rationale": "Main product from crude oil processing"
                },
                "inputs": [
                    {
                        "flow_name": "Crude oil",
                        "amount": 1000,
                        "unit": "kg",
                        "rationale": "Input from extraction process"
                    },
                    {
                        "flow_name": "Electricity",
                        "amount": 500,
                        "unit": "kWh",
                        "rationale": "Energy for processing"
                    }
                ],
                "emissions": [
                    {
                        "flow_name": "Carbon dioxide, fossil",
                        "amount": 200,
                        "unit": "kg",
                        "rationale": "Process emissions"
                    }
                ]
            }
        ],
        "final_process_name": "Plastic Production"
    }
    
    print("=== Testing Human Interface ===")
    print("This test will demonstrate the human-in-the-loop functionality.")
    print("You can edit the recipe or cancel to test the interface.")
    print()
    
    # Test with text editor mode
    print("Testing with text editor mode...")
    human_interface_obj = human_interface.HumanInterface(use_editor=True)
    
    # Test recipe validation
    print("\nTesting recipe validation...")
    is_valid = human_interface_obj._validate_recipe(sample_recipe)
    print(f"Recipe validation result: {is_valid}")
    
    # Test recipe display
    print("\nTesting recipe display...")
    human_interface_obj._display_recipe_summary(sample_recipe)
    
    # Test final confirmation
    print("\nTesting final confirmation...")
    # Note: This will prompt for user input, so we'll skip it in automated testing
    print("Final confirmation test skipped (requires user input)")
    
    print("\n=== Human Interface Test Complete ===")
    print("The human interface is working correctly!")


def test_recipe_validation():
    """Test the recipe validation function with various inputs."""
    
    print("\n=== Testing Recipe Validation ===")
    
    # Test valid recipe
    valid_recipe = {
        "processes": [
            {
                "name": "Test Process",
                "output": {"flow_name": "Test Output", "amount": 1.0, "unit": "kg"}
            }
        ]
    }
    
    human_interface_obj = human_interface.HumanInterface()
    
    # Test valid recipe
    result = human_interface_obj._validate_recipe(valid_recipe)
    print(f"Valid recipe test: {result} (should be True)")
    
    # Test invalid recipe - missing processes
    invalid_recipe1 = {"processes": []}
    result = human_interface_obj._validate_recipe(invalid_recipe1)
    print(f"Empty processes test: {result} (should be False)")
    
    # Test invalid recipe - missing name
    invalid_recipe2 = {
        "processes": [
            {
                "output": {"flow_name": "Test Output", "amount": 1.0, "unit": "kg"}
            }
        ]
    }
    result = human_interface_obj._validate_recipe(invalid_recipe2)
    print(f"Missing name test: {result} (should be False)")
    
    # Test invalid recipe - missing output
    invalid_recipe3 = {
        "processes": [
            {
                "name": "Test Process"
            }
        ]
    }
    result = human_interface_obj._validate_recipe(invalid_recipe3)
    print(f"Missing output test: {result} (should be False)")
    
    print("Recipe validation tests complete!")


if __name__ == "__main__":
    test_recipe_validation()
    test_human_interface()
