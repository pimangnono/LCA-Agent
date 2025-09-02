# institutional_agent/llm_interface.py
"""
Handles all interactions with the external Large Language Model (LLM).
This module contains a suite of specialized functions, each with a prompt
engineered for a specific task within the simulation.
"""
import os
import json
import re
import time
import google.generativeai as genai
from dotenv import load_dotenv
from config import LLM_MODEL_NAME, LLM_MAX_RETRIES

# --- LLM CLIENT CONFIGURATION ---
def configure_llm():
    """
    Configure and return a Google Generative AI client.
    Requires GOOGLE_API_KEY environment variable to be set.
    """
    load_dotenv()  # Load environment variables from .env file
    
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable is not set. Please set it in your .env file or environment.")
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(LLM_MODEL_NAME)
    
    return model

# --- HELPER FUNCTION FOR ROBUST JSON PARSING ---
def _extract_json_from_llm_response(response_text):
    """Finds and extracts a JSON object or a list from a string."""
    match = re.search(r'[\{\[]', response_text)
    if not match: return None
    start_index = match.start()
    end_char = '}' if response_text[start_index] == '{' else ']'
    end_index = response_text.rfind(end_char)
    if end_index > start_index:
        json_text = response_text[start_index : end_index + 1]
        try:
            return json.loads(json_text)
        except json.JSONDecodeError:
            return None
    return None

def _call_llm_with_retry(llm_client, prompt, function_name="LLM Call"):
    """
    A centralized, robust function to call the LLM with retry logic.
    Handles API errors and parsing issues gracefully.
    """
    for attempt in range(LLM_MAX_RETRIES):
        try:
            response = llm_client.generate_content(prompt)
            return response.text # Return the raw text on success
        except Exception as e:
            print(f"API Error in {function_name} (Attempt {attempt + 1}/{LLM_MAX_RETRIES}): {e}")
            if attempt < LLM_MAX_RETRIES - 1:
                time.sleep(2) # Wait a bit longer before retrying
            else:
                print(f"API Failure: All retries failed for {function_name}.")
                return None # Return None after all retries fail
    return None

# ---- LCA AGENT FUNCTIONS --------

def brainstorm_lifecycle_stages_with_llm(llm_client, project_name, context):
    """
    Step 1 of the chain: Asks the LLM to identify the key lifecycle stages
    and the main product flow for each stage. Ensures cradle-to-grave coverage.
    """
    context_str = json.dumps(context, indent=2)
    prompt = f"""
    You are a senior Life Cycle Assessment (LCA) practitioner specializing in cradle-to-grave analysis. Your first task is to define a comprehensive lifecycle model for a given scenario.

    **Project:** "{project_name}"
    **Context (Goal, Scope, Assumptions):**
    {context_str}

    **CRITICAL INSTRUCTIONS - CRADLE-TO-GRAVE ANALYSIS:**
    1.  Identify ALL key lifecycle stages from cradle-to-grave, including:
        - Raw material extraction and acquisition
        - Material processing and manufacturing
        - Product manufacturing and assembly
        - Distribution and transportation
        - Use phase (if applicable)
        - End-of-life treatment (recycling, disposal, etc.)
    2.  For each stage, identify the single primary output product or service flow.
    3.  Ensure the stages form a logical sequence from raw materials to final disposal.
    4.  Respond with ONLY a single JSON object. It must have one key: "stages".
    5.  "stages" should be a list of objects, each with "stage_name" and "output_flow".

    **Example for "Manufacturing PET Bottles (Cradle-to-Grave)":**
    {{
      "stages": [
        {{ "stage_name": "Raw Material Extraction (Crude Oil)", "output_flow": "Crude oil" }},
        {{ "stage_name": "Naphtha Production", "output_flow": "Naphtha, for cracking" }},
        {{ "stage_name": "PET Granulate Production", "output_flow": "PET granulate, virgin" }},
        {{ "stage_name": "PET Bottle Manufacturing", "output_flow": "Bottle, polyethylene terephthalate" }},
        {{ "stage_name": "Distribution to Retail", "output_flow": "Bottle, polyethylene terephthalate, at retailer" }},
        {{ "stage_name": "Use Phase", "output_flow": "Bottle, polyethylene terephthalate, used" }},
        {{ "stage_name": "Waste Collection and Transport", "output_flow": "Plastic waste, post-consumer" }},
        {{ "stage_name": "End-of-Life Treatment (Landfill)", "output_flow": "Waste, plastic, to landfill" }}
      ]
    }}

    **IMPORTANT:** Ensure your analysis covers the complete lifecycle from raw material extraction to final disposal or recycling.
    """
    response_text = _call_llm_with_retry(llm_client, prompt, "brainstorm_lifecycle_stages")
    if response_text:
        concepts = _extract_json_from_llm_response(response_text)
        if isinstance(concepts, dict) and "stages" in concepts:
            return concepts
    print("LLM Failure: Could not brainstorm valid lifecycle stages.")
    return None

def quantify_lifecycle_stage_with_llm(llm_client, stage_name, output_flow, context):
    """
    Step 2 of the chain: Takes a single lifecycle stage and asks the LLM to create a
    quantified recipe, now with a dedicated 'emissions' list for elementary outputs.
    Ensures comprehensive cradle-to-grave analysis.
    """
    context_str = json.dumps(context, indent=2)
    prompt = f"""
    You are an expert Life Cycle Assessment (LCA) data engineer specializing in cradle-to-grave analysis. Your task is to create a scientifically plausible, quantified process recipe for a single lifecycle stage.

    **Lifecycle Stage to Model:** "{stage_name}"
    **Main Product/Service Output of this Stage:** "{output_flow}"
    **Overall Project Context (Goal, Scope, Assumptions):**
    {context_str}

    **CRITICAL INSTRUCTIONS FOR CRADLE-TO-GRAVE ANALYSIS:**
    1.  Create a comprehensive recipe for this lifecycle stage.
    2.  Identify ALL **technosphere inputs** (materials, energy, transport, services from other processes).
    3.  Identify ALL **elementary flow outputs** (emissions to air, water, soil, land use changes).
    4.  For ANY process involving combustion, chemical reactions, or energy use, include relevant emissions:
        - "Carbon dioxide, fossil" for fossil fuel combustion
        - "Methane, fossil" for incomplete combustion
        - "Nitrous oxide" for high-temperature processes
        - Other relevant emissions based on the process type
    5.  You MUST respond with a single JSON object with "name", "output", "inputs", and "emissions" keys.
    6.  "output" is the main product/service of this process.
    7.  "inputs" is a list of the technosphere inputs.
    8.  "emissions" is a list of the elementary flow outputs.
    9.  Every flow object must include a "rationale" explaining your choice of flow.
    10. Ensure amounts are realistic and scientifically plausible.

    **Example for "Raw Material Extraction (Crude Oil)":**
    {{
      "name": "Crude Oil Extraction Process",
      "output": {{
        "flow_name": "Crude oil", "amount": 1000, "unit": "kg", "rationale": "Primary raw material for petroleum-based products."
      }},
      "inputs": [
        {{ "flow_name": "Diesel", "amount": 50, "unit": "kg", "rationale": "Fuel for extraction equipment and machinery." }},
        {{ "flow_name": "Electricity", "amount": 200, "unit": "kWh", "rationale": "Energy for pumps and processing equipment." }},
        {{ "flow_name": "Water", "amount": 500, "unit": "kg", "rationale": "Water used in extraction and processing." }}
      ],
      "emissions": [
        {{ "flow_name": "Carbon dioxide, fossil", "amount": 150, "unit": "kg", "rationale": "Combustion emissions from diesel fuel." }},
        {{ "flow_name": "Methane, fossil", "amount": 2, "unit": "kg", "rationale": "Fugitive emissions from oil extraction." }},
        {{ "flow_name": "Carbon dioxide, fossil", "amount": 100, "unit": "kg", "rationale": "Indirect emissions from electricity generation." }}
      ]
    }}

    **IMPORTANT:** Consider the complete environmental impact of this stage in the cradle-to-grave context.
    """
    response_text = _call_llm_with_retry(llm_client, prompt, f"quantify_stage_{stage_name}")
    if response_text:
        recipe = _extract_json_from_llm_response(response_text)
        # Check for the new, correct structure
        if isinstance(recipe, dict) and "inputs" in recipe and "output" in recipe and "emissions" in recipe:
            return recipe
    print(f"LLM Failure: Could not generate a valid quantified recipe with emissions for stage '{stage_name}'.")
    return None


