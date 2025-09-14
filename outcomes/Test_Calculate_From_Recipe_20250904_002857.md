--- [TEST: CALCULATE FROM RECIPE WITH AMOUNT] ---

Initializing agents...
Initializing Semantic Search Engine for LCA Agent...
Semantic Search Engine initialized successfully (PGVector).
Agent 'openLCA_Process_Engineer_Agent' initialized and successfully connected to openLCA.

--- [TEST RECIPE] ---
{
  "processes": [
    {
      "name": "Test Process",
      "output": {
        "flow_name": "Electricity, at incineration plant",
        "amount": 1.0,
        "unit": "kWh"
      },
      "inputs": [
        {
          "flow_name": "Waste plastic, polypropylene",
          "amount": 1.0,
          "unit": "kg"
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 3.14,
          "unit": "kg"
        }
      ]
    }
  ],
  "final_process_name": "Test Process"
}
--------------------------

🚀 Testing calculate_from_recipe_with_amount with amount=1...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Test Process",
      "output": {
        "flow_name": "Electricity, at incineration plant",
        "amount": 1.0,
        "unit": "kWh"
      },
      "inputs": [
        {
          "flow_name": "Waste plastic, polypropylene",
          "amount": 1.0,
          "unit": "kg"
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 3.14,
          "unit": "kg"
        }
      ]
    }
  ],
  "final_process_name": "Test Process"
}
---------------------------------------


   - Mapping 3 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Electricity, at incineration plant': Found 'Electricity, at wind power plant' in DB
     - CONTEXT MATCH for 'Waste plastic, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Waste plastic, polypropylene' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
   - Uploading temporary process '[Sim] Test Process'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 3.1400 kg CO2-Eq
     - climate change (GTP 100a): 3.1400 kg CO2-Eq
     - climate change (GWP 100a): 3.1400 kg CO2-Eq
     - climate change (GWP 20a): 3.1400 kg CO2-Eq
   -------------------------------------


   --- [Per-Process CO2 (Direct GWP 100a)] ---
     - [Sim] Test Process: 3.1400 kg CO2-Eq
   ---------------------------------------

   - Cleaning up 2 temporary objects from server...

--- [RESULT WITH AMOUNT=1] ---
{
  "activity_requested": "Test Project",
  "process_used": "Test Process",
  "total_kg_co2e": 3.14,
  "data_source": "openLCA/default",
  "per_process": [
    {
      "process_name": "[Sim] Test Process",
      "process_id": "9aabad9b-cbe1-4253-be6b-3db4f463e2e0",
      "gwp_kg_co2e": 3.14,
      "unit": "kg CO2-Eq"
    }
  ]
}
--------------------------

🚀 Testing calculate_from_recipe_with_amount with amount=1610...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Test Process",
      "output": {
        "flow_name": "Electricity, at incineration plant",
        "amount": 1.0,
        "unit": "kWh"
      },
      "inputs": [
        {
          "flow_name": "Waste plastic, polypropylene",
          "amount": 1.0,
          "unit": "kg"
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 3.14,
          "unit": "kg"
        }
      ]
    }
  ],
  "final_process_name": "Test Process"
}
---------------------------------------


   - Mapping 3 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Electricity, at incineration plant': Found 'Electricity, at wind power plant' in DB
     - CONTEXT MATCH for 'Waste plastic, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Waste plastic, polypropylene' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
   - Uploading temporary process '[Sim] Test Process'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5055.4000 kg CO2-Eq
     - climate change (GTP 100a): 5055.4000 kg CO2-Eq
     - climate change (GWP 100a): 5055.4000 kg CO2-Eq
     - climate change (GWP 20a): 5055.4000 kg CO2-Eq
   -------------------------------------


   --- [Per-Process CO2 (Direct GWP 100a)] ---
     - [Sim] Test Process: 5055.4000 kg CO2-Eq
   ---------------------------------------

   - Cleaning up 2 temporary objects from server...

--- [RESULT WITH AMOUNT=1610] ---
{
  "activity_requested": "Test Project",
  "process_used": "Test Process",
  "total_kg_co2e": 5055.4,
  "data_source": "openLCA/default",
  "per_process": [
    {
      "process_name": "[Sim] Test Process",
      "process_id": "18454019-ffd8-4d8e-9411-56f86ad62ba5",
      "gwp_kg_co2e": 5055.4,
      "unit": "kg CO2-Eq"
    }
  ]
}
--------------------------

✅ Test PASSED: Amount ratio is 1610.00 (expected ~1610.0)
   - Amount=1: 3.14 kg CO2e
   - Amount=1610: 5055.4 kg CO2e
