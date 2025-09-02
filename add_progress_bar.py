#!/usr/bin/env python3
"""
Script to add progress bar functionality to the LCA agent for step 1b.
This will show users how much longer they need to wait during the lifecycle stage analysis.
"""

def add_progress_bar_to_lca_agent():
    """Add tqdm import and progress bar to step 1b in lca_agent.py."""
    
    # Read the current file
    with open('lca_agent.py', 'r') as f:
        content = f.read()
    
    # Add tqdm import after the existing imports
    import_section = '''import olca_ipc as ipc
import olca_schema as o
import psycopg2
from pgvector.psycopg2 import register_vector
from sentence_transformers import SentenceTransformer
import llm_interface
import human_interface
import time
import json'''
    
    new_import_section = '''import olca_ipc as ipc
import olca_schema as o
import psycopg2
from pgvector.psycopg2 import register_vector
from sentence_transformers import SentenceTransformer
import llm_interface
import human_interface
import time
import json
from tqdm import tqdm'''
    
    # Replace the import section
    content = content.replace(import_section, new_import_section)
    
    # Find and replace the step 1b section with progress bar
    old_step_1b = '''            # Step 1b: Quantify each stage to build the full recipe
            print("   - Step 1b: Analysing each lifecycle stage...")
            full_recipe = {"processes": []}
            for stage in lifecycle_stages.get("stages", []):
                stage_recipe = llm_interface.quantify_lifecycle_stage_with_llm(
                    self.llm_client, stage['stage_name'], stage['output_flow'], project_details
                )
                if stage_recipe:
                    full_recipe["processes"].append(stage_recipe)
                time.sleep(2) # Pace the calls'''
    
    new_step_1b = '''            # Step 1b: Quantify each stage to build the full recipe
            print("   - Step 1b: Analysing each lifecycle stage...")
            full_recipe = {"processes": []}
            stages = lifecycle_stages.get("stages", [])
            
            # Show progress bar for stage analysis
            print(f"   - Analysing {len(stages)} lifecycle stages...")
            for stage in tqdm(stages, desc="Analysing stages", unit="stage"):
                stage_recipe = llm_interface.quantify_lifecycle_stage_with_llm(
                    self.llm_client, stage['stage_name'], stage['output_flow'], project_details
                )
                if stage_recipe:
                    full_recipe["processes"].append(stage_recipe)
                time.sleep(2) # Pace the calls'''
    
    # Replace the step 1b section
    content = content.replace(old_step_1b, new_step_1b)
    
    # Write back to file
    with open('lca_agent.py', 'w') as f:
        f.write(content)
    
    print("✅ Successfully added progress bar to step 1b in lca_agent.py!")
    print("   - Added tqdm import")
    print("   - Added progress bar for lifecycle stage analysis")
    print("   - Users will now see progress during step 1b")

if __name__ == "__main__":
    add_progress_bar_to_lca_agent()
