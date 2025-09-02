# Human-in-the-Loop LCA Agent

This document describes the human-in-the-loop functionality that has been added to the LCA Agent, allowing users to review and edit the generated processes and flows before they are used for calculation.

## Overview

The LCA Agent now supports a human-in-the-loop workflow where:

1. **LLM Generation**: The agent generates processes and flows using the LLM
2. **Human Review**: Users can review and edit the generated recipe
3. **Final Confirmation**: Users confirm they want to proceed with calculation
4. **Calculation**: The agent proceeds with the human-reviewed recipe

## Features

### Two Editing Modes

1. **Text Editor Mode** (Default)
   - Opens the recipe in your system's default text editor
   - Full JSON editing capabilities
   - Automatic validation after editing
   - Set `use_editor=True` to enable

2. **Command-Line Prompt Mode**
   - Interactive prompts for editing
   - Step-by-step guidance
   - Limited editing capabilities but more user-friendly
   - Set `use_editor=False` to enable

### Recipe Validation

The system automatically validates the edited recipe to ensure:
- Proper JSON structure
- Required fields are present
- At least one process exists
- Each process has required components

## Usage

### Basic Usage

```python
from lca_agent import LCAAgent
import llm_interface

# Initialize the agent
llm_client = llm_interface.configure_llm()
lca_agent = LCAAgent(llm_client=llm_client)

# Run with human review enabled
result = lca_agent.calculate_lca_for_project(
    project_name="My LCA Project",
    project_details=context,
    enable_human_review=True,  # Enable human review
    use_editor=True  # Use text editor (False for command-line prompts)
)
```

### Disable Human Review

For automated workflows, you can disable human review:

```python
result = lca_agent.calculate_lca_for_project(
    project_name="Automated LCA",
    project_details=context,
    enable_human_review=False  # Skip human review
)
```

## Test Files

### `test_human_in_loop.py`

A dedicated test file for the human-in-the-loop functionality:

```bash
# Run with human review (opens editor)
python test_human_in_loop.py

# Run automated test (no human review)
python test_human_in_loop.py automated
```

### Updated Existing Tests

The existing test files have been updated to include human review:

- `test_plastic_cutlery.py` - Now includes human review
- `test_beverage_packaging.py` - Now includes human review

## Workflow

### 1. LLM Generation Phase

The agent generates:
- Lifecycle stages
- Process definitions with inputs, outputs, and emissions
- Flow mappings to the database

### 2. Human Review Phase

Users can:
- **View** the generated recipe summary
- **Edit** process names, flows, amounts, and units
- **Add** new processes
- **Remove** existing processes
- **Validate** the recipe structure

### 3. Final Confirmation

Users confirm they want to proceed with the calculation using the edited recipe.

### 4. Calculation Phase

The agent proceeds with the human-reviewed recipe to:
- Map flows to database references
- Create LCA processes
- Build the product system
- Run the calculation

## Recipe Structure

The recipe follows this JSON structure:

```json
{
  "processes": [
    {
      "name": "Process Name",
      "output": {
        "flow_name": "Output Flow Name",
        "amount": 1.0,
        "unit": "kg",
        "rationale": "Explanation"
      },
      "inputs": [
        {
          "flow_name": "Input Flow Name",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Explanation"
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2.0,
          "unit": "kg",
          "rationale": "Explanation"
        }
      ]
    }
  ],
  "final_process_name": "Final Process Name"
}
```

## Error Handling

The system handles various error scenarios:

- **Invalid JSON**: Shows error message and allows re-editing
- **Missing required fields**: Validates structure and reports issues
- **User cancellation**: Gracefully exits without calculation
- **Editor errors**: Falls back to command-line mode if needed

## Configuration

### Environment Variables

- `EDITOR`: Set your preferred text editor (default: `nano`)
- Example: `export EDITOR=vim` or `export EDITOR=code`

### Default Settings

- Human review is **enabled by default**
- Text editor mode is **enabled by default**
- Recipe validation is **always performed**

## Benefits

1. **Quality Control**: Human experts can review and improve LLM-generated models
2. **Transparency**: Users can see exactly what processes and flows are being used
3. **Flexibility**: Easy to modify assumptions and parameters
4. **Validation**: Ensures the model structure is correct before calculation
5. **Audit Trail**: Clear record of what was generated vs. what was calculated

## Troubleshooting

### Editor Issues

If the text editor doesn't open:
1. Check your `EDITOR` environment variable
2. Try setting `use_editor=False` for command-line mode
3. Ensure the editor is installed and accessible

### Validation Errors

If recipe validation fails:
1. Check the JSON structure
2. Ensure all required fields are present
3. Verify process names and flow references

### Cancellation

To cancel the process:
- In editor mode: Close without saving
- In command-line mode: Choose "Cancel" option
- At any prompt: Use Ctrl+C

## Future Enhancements

Potential improvements for the human-in-the-loop interface:

1. **Visual Editor**: Web-based interface for editing
2. **Template Library**: Pre-defined process templates
3. **Validation Rules**: Custom validation rules for specific project types
4. **Version Control**: Track changes and allow rollback
5. **Collaboration**: Multi-user editing capabilities
