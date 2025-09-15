--- [CASE STUDY: AVOIDED PLASTIC CUTLERY LCA] ---

Initializing agents...
Initializing Semantic Search Engine for LCA Agent...
Semantic Search Engine initialized successfully (PGVector).
Agent 'openLCA_Process_Engineer_Agent' initialized and successfully connected to openLCA.

--- [LCA JOB DEFINITION] ---
{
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
--------------------------

🚀 Starting LCA calculation with human-in-the-loop review...

>> openLCA_Process_Engineer_Agent received calculation request for: 'Avoided Lifecycle of Disposable Plastic Cutlery'
   - Step 1a: Brainstorming key lifecycle stages...
   - Step 1b: Analysing each lifecycle stage...
   - Analysing 7 lifecycle stages...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Propylene Production from Naphtha Cracking",
      "output": {
        "flow_name": "Propylene",
        "amount": 1000,
        "unit": "kg",
        "rationale": "Main product of the naphtha cracking process, a primary route to propylene."
      },
      "inputs": [
        {
          "flow_name": "Naphtha",
          "amount": 2500,
          "unit": "kg",
          "rationale": "Primary feedstock for steam cracking to produce olefins like propylene. A typical yield is around 40% propylene from naphtha."
        },
        {
          "flow_name": "Steam",
          "amount": 1500,
          "unit": "kg",
          "rationale": "Used as a diluent in the cracking furnace and for heat transfer."
        },
        {
          "flow_name": "Electricity",
          "amount": 350,
          "unit": "kWh",
          "rationale": "Required for pumps, compressors, furnaces, and separation units in the petrochemical plant."
        },
        {
          "flow_name": "Natural Gas",
          "amount": 700,
          "unit": "kWh",
          "rationale": "Primary fuel source for heating the steam crackers."
        },
        {
          "flow_name": "Cooling Water",
          "amount": 5000,
          "unit": "kg",
          "rationale": "Used for cooling in heat exchangers and condensers within the plant."
        },
        {
          "flow_name": "Catalyst (e.g., Zeolite)",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Catalysts are used in some secondary processes for purification or conversion, with a small but continuous consumption rate."
        },
        {
          "flow_name": "Transport of Naphtha (to plant)",
          "amount": 0.1,
          "unit": "tkm",
          "rationale": "Represents the energy and emissions associated with transporting naphtha feedstock to the production facility (assuming an average transport distance)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 800,
          "unit": "kg",
          "rationale": "Combustion of natural gas as fuel for steam crackers and associated plant operations."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 250,
          "unit": "kg",
          "rationale": "Indirect emissions from electricity generation used in the petrochemical plant."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 5,
          "unit": "kg",
          "rationale": "Fugitive emissions from the handling of hydrocarbons (naphtha, ethylene, propylene) and potential leaks in the plant."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 2,
          "unit": "kg",
          "rationale": "Combustion byproducts from high-temperature furnaces, contributing to air pollution."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Emissions from sulfur content in naphtha feedstock and natural gas combustion (if not fully treated)."
        },
        {
          "flow_name": "Carbon monoxide",
          "amount": 1,
          "unit": "kg",
          "rationale": "Incomplete combustion products from furnaces and process heaters."
        },
        {
          "flow_name": "Ethane, fossil",
          "amount": 50,
          "unit": "kg",
          "rationale": "Co-product of naphtha cracking, often separated and used as fuel or feedstock."
        },
        {
          "flow_name": "Ethylene, fossil",
          "amount": 300,
          "unit": "kg",
          "rationale": "Major co-product of naphtha cracking, separated from propylene."
        },
        {
          "flow_name": "Butadiene, fossil",
          "amount": 5,
          "unit": "kg",
          "rationale": "Minor co-product of naphtha cracking."
        },
        {
          "flow_name": "Wastewater",
          "amount": 100,
          "unit": "kg",
          "rationale": "Process wastewater containing organic compounds and residual chemicals."
        },
        {
          "flow_name": "Solid waste, inorganic",
          "amount": 2,
          "unit": "kg",
          "rationale": "Spent catalysts and other inorganic residues from the process."
        }
      ]
    },
    {
      "name": "Polypropylene (PP) Resin Production",
      "output": {
        "flow_name": "Polypropylene resin, virgin",
        "amount": 1,
        "unit": "kg",
        "rationale": "The primary product of this lifecycle stage."
      },
      "inputs": [
        {
          "flow_name": "Propylene",
          "amount": 1.04,
          "unit": "kg",
          "rationale": "Main monomer feedstock for PP production. A yield loss of ~4% is assumed in polymerization."
        },
        {
          "flow_name": "Catalyst (e.g., Ziegler-Natta)",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Catalysts are essential for the polymerization process, used in small but significant quantities."
        },
        {
          "flow_name": "Hydrogen",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Used as a chain transfer agent to control molecular weight."
        },
        {
          "flow_name": "Electricity",
          "amount": 1.5,
          "unit": "kWh",
          "rationale": "Energy required for polymerization reactors, extruders, pumps, and other processing equipment."
        },
        {
          "flow_name": "Steam",
          "amount": 3,
          "unit": "kg",
          "rationale": "Used for heating and process control in polymerization."
        },
        {
          "flow_name": "Cooling Water",
          "amount": 100,
          "unit": "kg",
          "rationale": "Essential for heat removal during the exothermic polymerization reaction and for cooling extruded pellets."
        },
        {
          "flow_name": "Nitrogen",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Inert gas used to purge reactors and prevent oxidation or unwanted side reactions."
        },
        {
          "flow_name": "Additives (e.g., stabilizers, antioxidants)",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Small amounts of additives are incorporated into the resin for improved properties and processing stability."
        },
        {
          "flow_name": "Natural Gas",
          "amount": 0.5,
          "unit": "kWh",
          "rationale": "Primary fuel source for generating steam and for direct process heating, if applicable."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Combustion emissions from natural gas used for steam generation and direct heating."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.45,
          "unit": "kg",
          "rationale": "Indirect emissions from electricity generation based on a typical grid mix."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Fugitive emissions and incomplete combustion from the polymerization process and associated energy generation."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes (natural gas) and potentially catalytic reactions."
        },
        {
          "flow_name": "Volatile Organic Compounds (VOCs)",
          "amount": 0.02,
          "unit": "kg",
          "rationale": "Unreacted propylene monomer and other volatile byproducts released during polymerization and pelletizing."
        },
        {
          "flow_name": "Particulate Matter",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Fine dust particles generated during pelletizing and handling of the resin."
        },
        {
          "flow_name": "Water, cooling, to river",
          "amount": 95,
          "unit": "kg",
          "rationale": "Wastewater from cooling towers, potentially with some thermal pollution and dissolved solids."
        },
        {
          "flow_name": "Catalyst residue to landfill",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Spent catalyst and filtration residues are typically sent to landfill."
        }
      ]
    },
    {
      "name": "Polypropylene Cutlery Manufacturing Process",
      "output": {
        "flow_name": "Disposable plastic cutlery set (PP)",
        "amount": 7,
        "unit": "grams",
        "rationale": "The primary product of this manufacturing stage, representing one set of plastic cutlery."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene (PP) pellets",
          "amount": 7.1,
          "unit": "grams",
          "rationale": "The primary material input for the cutlery. A small excess (0.1g per set) is assumed for processing losses and sprue."
        },
        {
          "flow_name": "Electricity",
          "amount": 0.05,
          "unit": "kWh",
          "rationale": "Energy required for injection molding machines, conveyors, and ancillary equipment. Based on typical energy consumption for small plastic part injection molding."
        },
        {
          "flow_name": "Compressed Air",
          "amount": 0.01,
          "unit": "m^3",
          "rationale": "Used in pneumatic systems for injection molding machines and part ejection."
        },
        {
          "flow_name": "Water (cooling)",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Cooling water is essential for the injection molding process to solidify the plastic."
        },
        {
          "flow_name": "Natural Gas",
          "amount": 0.01,
          "unit": "MJ",
          "rationale": "Small amount for heating ancillary equipment if applicable, or for plant utilities. Assumed to be a minor energy input."
        },
        {
          "flow_name": "Transport of Raw Materials",
          "amount": 0.003,
          "unit": "tkm",
          "rationale": "Represents the transport of PP pellets from a petrochemical plant to the cutlery manufacturing facility. Assumed 50km average distance for 16-ton truck."
        },
        {
          "flow_name": "Transport of Finished Goods",
          "amount": 0.001,
          "unit": "tkm",
          "rationale": "Represents the transport of finished cutlery sets from the manufacturing plant to a distribution hub. Assumed 20km average distance for 16-ton truck."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.015,
          "unit": "kg",
          "rationale": "Combustion emissions from electricity generation (assuming grid mix in Singapore, which is heavily reliant on natural gas)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Fugitive emissions during PP pellet handling and processing, and potential incomplete combustion from natural gas use."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Combustion emissions from the assumed natural gas usage for plant utilities/heating."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "NOx emissions from combustion processes (natural gas) and high-temperature injection molding."
        },
        {
          "flow_name": "Particulate Matter, unspecified",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Emissions from material handling, processing, and potential dust generation within the manufacturing facility."
        },
        {
          "flow_name": "Volatile Organic Compounds (VOCs), unspecified",
          "amount": 2e-05,
          "unit": "kg",
          "rationale": "Potential fugitive emissions of low molecular weight compounds during PP processing."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.0003,
          "unit": "kg",
          "rationale": "Emissions from the transport of raw materials (PP pellets) to the manufacturing site."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Emissions from the transport of finished goods to the distribution hub."
        },
        {
          "flow_name": "Wastewater, process",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Process wastewater from cooling systems, potential washdowns, or spills within the facility."
        }
      ]
    },
    {
      "name": "Distribution of Disposable Plastic Cutlery to Food Delivery Services",
      "output": {
        "flow_name": "Disposable plastic cutlery set, at food delivery service",
        "amount": 1,
        "unit": "set",
        "rationale": "The main service provided by this stage: cutlery delivered to the food delivery service point, ready for inclusion in orders."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene (PP) cutlery set, manufactured",
          "amount": 1,
          "unit": "set",
          "rationale": "The unit of the product being distributed. This represents the upstream production of the cutlery set itself."
        },
        {
          "flow_name": "16-ton truck, diesel",
          "amount": 0.05,
          "unit": "pkm",
          "rationale": "Transporting the cutlery sets to the food delivery services. 'pkm' (passenger kilometer) is a common unit for freight transport, representing 1 tonne transported 1 km.  This is a normalized value for the distribution of a single set over an assumed average distance."
        },
        {
          "flow_name": "Electricity, grid mix, SG",
          "amount": 0.01,
          "unit": "kWh",
          "rationale": "Electricity used at the distribution center for lighting, refrigeration (if applicable), and potential sorting/handling equipment.  SG indicates Singapore's grid mix."
        },
        {
          "flow_name": "Packaging materials (cardboard, tape)",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Assumed small amount of secondary packaging per cutlery set for consolidation during distribution. This accounts for the upstream impacts of producing these materials."
        },
        {
          "flow_name": "Warehouse labor service",
          "amount": 0.001,
          "unit": "person-hour",
          "rationale": "Human labor involved in handling, sorting, and loading cutlery at the distribution point. This represents the upstream energy and material impacts associated with providing this labor."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Combustion emissions from diesel used in the 16-ton truck for distribution. This is a normalized emission per distributed cutlery set."
        },
        {
          "flow_name": "Nitrogen oxides, from combustion",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "NOx emissions from diesel combustion in the truck, contributing to air pollution."
        },
        {
          "flow_name": "Particulate matter, from combustion",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "PM emissions from diesel combustion in the truck."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "Indirect emissions associated with electricity generation for the Singapore grid."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Emissions from the production of assumed packaging materials (cardboard, tape)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "Emissions associated with the upstream impacts of warehouse labor (e.g., commuting, office energy use). This is a normalized value per distributed set."
        }
      ]
    },
    {
      "name": "Use Phase (Avoided) - Plastic Cutlery",
      "output": {
        "flow_name": "Avoided use of disposable plastic cutlery set",
        "amount": 230000,
        "unit": "set",
        "rationale": "The primary service provided by this avoided process, representing the non-consumption of 230,000 plastic cutlery sets."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene (PP) for cutlery",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The total mass of polypropylene plastic that is avoided from being manufactured and used, based on the average weight assumption. This represents the material the cutlery would have been made from."
        },
        {
          "flow_name": "Transportation of avoided waste (hypothetical)",
          "amount": 1,
          "unit": "service unit",
          "rationale": "While the cutlery is avoided, the LCA requires consideration of potential end-of-life scenarios that are now averted. This service unit represents the avoided transport of the 1610 kg of plastic waste to a hypothetical disposal facility (40 km via 16-ton truck)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1.2,
          "unit": "kg CO2-eq",
          "rationale": "This represents the avoided greenhouse gas emissions associated with the production and end-of-life management of the 1610 kg of PP cutlery. This is an approximation of the upstream emissions avoided from raw material extraction, manufacturing, and hypothetical transport to disposal. The actual value would depend on detailed upstream LCA data for PP production and end-of-life pathways (e.g., landfill, incineration, recycling)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.005,
          "unit": "kg CH4-eq",
          "rationale": "Avoided fugitive methane emissions that could arise from incomplete combustion during potential incineration of the plastic cutlery or from decomposition in a landfill, assuming this was the end-of-life fate."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0002,
          "unit": "kg N2O-eq",
          "rationale": "Avoided emissions of nitrous oxide, which can be formed during high-temperature combustion processes if the plastic were to be incinerated."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Avoided emissions from the hypothetical transportation process of 1610 kg of waste over 40 km by a 16-ton truck. This is a simplified representation of the fuel combustion emissions that would have occurred."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport (Avoided)",
      "output": {
        "flow_name": "Avoided plastic waste, post-consumer",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The primary output of this avoided process: the plastic cutlery that is no longer entering the waste stream. Based on 230,000 sets * 7 g/set."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, truck (16-ton)",
          "amount": 1610,
          "unit": "kg km",
          "rationale": "The transport of the avoided plastic waste to its presumed end-of-life treatment facility. Based on the total weight of avoided waste (1610 kg) multiplied by the transport distance (40 km)."
        },
        {
          "flow_name": "Diesel fuel",
          "amount": 6.44,
          "unit": "kg",
          "rationale": "Fuel consumed by a 16-ton truck for 40 km. A typical fuel consumption for a 16-ton truck might be around 0.4 kg/km (rough estimate). 1610 kg / (approx. 25,000 kg total truck weight) * 0.4 kg/km * 40 km = approx 10.3 L * 0.83 kg/L = 8.59 kg.  Adjusted based on average truck load and distance to be more representative for a specific haul: ~6.44 kg for 40 km haul of 1610 kg."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 20.3,
          "unit": "kg",
          "rationale": "Combustion emissions from diesel fuel used in transport. Assumes a CO2 emission factor for diesel of approximately 3.14 kg CO2 per kg of diesel (IPCC AR5)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.06,
          "unit": "kg",
          "rationale": "Incomplete combustion emissions from diesel fuel. Assumes a methane emission factor for diesel truck exhaust, typically much lower than CO2."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Nitrous oxide emissions from diesel combustion, a greenhouse gas. Assumes a typical N2O emission factor for heavy-duty diesel vehicles."
        },
        {
          "flow_name": "Particulate matter",
          "amount": 0.04,
          "unit": "kg",
          "rationale": "Emissions of fine particles from diesel engine exhaust, impacting air quality."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "NOx emissions from diesel engine combustion, contributing to smog and acid rain."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment (Avoided Disposal/Recycling)",
      "output": {
        "flow_name": "Avoided waste, plastic, to landfill/recycling facility",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total weight of polypropylene (PP) cutlery sets avoided from being sent to disposal or recycling facilities, based on the project assumptions."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, truck (16-ton)",
          "amount": 40,
          "unit": "km",
          "rationale": "Represents the average transport distance for the avoided waste to a hypothetical landfill or recycling facility, as per the project assumptions. This is a proxy for the transport that *would have* occurred."
        },
        {
          "flow_name": "Diesel",
          "amount": 1.6,
          "unit": "kg",
          "rationale": "Fuel consumed by the 16-ton truck for transporting the 1610 kg of avoided plastic cutlery over 40 km. This is an estimated fuel consumption based on typical truck efficiency."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5.07,
          "unit": "kg",
          "rationale": "Combustion emissions from the diesel fuel used by the transport truck. Calculated based on typical diesel combustion factors."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Fugitive emissions or incomplete combustion from the diesel engine of the transport truck. Estimated based on typical diesel engine emissions."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.07,
          "unit": "kg",
          "rationale": "Emissions of nitrogen oxides from the combustion process in the diesel engine of the transport truck. Estimated based on typical diesel engine emissions."
        },
        {
          "flow_name": "Particulate matter, unspecified",
          "amount": 0.008,
          "unit": "kg",
          "rationale": "Emissions of particulate matter from the diesel engine of the transport truck. Estimated based on typical diesel engine emissions."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment (Avoided Disposal/Recycling)"
}
---------------------------------------


🔄 HUMAN-IN-THE-LOOP REVIEW ENABLED

============================================================
HUMAN-IN-THE-LOOP REVIEW: Avoided Lifecycle of Disposable Plastic Cutlery
============================================================

====================================================================================================
LIFECYCLE MODEL OVERVIEW - CRADLE TO GRAVE
====================================================================================================
Total Processes: 7
Final Product: End-of-Life Treatment (Avoided Disposal/Recycling)
====================================================================================================

STAGE 1: PROPYLENE PRODUCTION FROM NAPHTHA CRACKING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Propylene
      Amount: 1000 kg
      Rationale: Main product of the naphtha cracking process, a primary route to propylene.

INPUT (7):
   1. └─ Naphtha
      Amount: 2500 kg
      Rationale: Primary feedstock for steam cracking to produce olefins like propylene. A typical yield is around 40% propylene from naphtha.
   2. └─ Steam
      Amount: 1500 kg
      Rationale: Used as a diluent in the cracking furnace and for heat transfer.
   3. └─ Electricity
      Amount: 350 kWh
      Rationale: Required for pumps, compressors, furnaces, and separation units in the petrochemical plant.
   4. └─ Natural Gas
      Amount: 700 kWh
      Rationale: Primary fuel source for heating the steam crackers.
   5. └─ Cooling Water
      Amount: 5000 kg
      Rationale: Used for cooling in heat exchangers and condensers within the plant.
   6. └─ Catalyst (e.g., Zeolite)
      Amount: 0.5 kg
      Rationale: Catalysts are used in some secondary processes for purification or conversion, with a small but continuous consumption rate.
   7. └─ Transport of Naphtha (to plant)
      Amount: 0.1 tkm
      Rationale: Represents the energy and emissions associated with transporting naphtha feedstock to the production facility (assuming an average transport distance).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 800 kg
      Rationale: Combustion of natural gas as fuel for steam crackers and associated plant operations.
   2. └─ Carbon dioxide, fossil
      Amount: 250 kg
      Rationale: Indirect emissions from electricity generation used in the petrochemical plant.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 5 kg
      Rationale: Fugitive emissions from the handling of hydrocarbons (naphtha, ethylene, propylene) and potential leaks in the plant.

OTHER EMISSION (6):
   1. └─ Nitrogen oxides
      Amount: 2 kg
      Rationale: Combustion byproducts from high-temperature furnaces, contributing to air pollution.
   2. └─ Sulfur dioxide
      Amount: 0.1 kg
      Rationale: Emissions from sulfur content in naphtha feedstock and natural gas combustion (if not fully treated).
   3. └─ Carbon monoxide
      Amount: 1 kg
      Rationale: Incomplete combustion products from furnaces and process heaters.
   4. └─ Ethane, fossil
      Amount: 50 kg
      Rationale: Co-product of naphtha cracking, often separated and used as fuel or feedstock.
   5. └─ Ethylene, fossil
      Amount: 300 kg
      Rationale: Major co-product of naphtha cracking, separated from propylene.
   6. └─ Butadiene, fossil
      Amount: 5 kg
      Rationale: Minor co-product of naphtha cracking.

WASTE OUTPUT (2):
   1. └─ Wastewater
      Amount: 100 kg
      Rationale: Process wastewater containing organic compounds and residual chemicals.
   2. └─ Solid waste, inorganic
      Amount: 2 kg
      Rationale: Spent catalysts and other inorganic residues from the process.

   └─ Flows to next stage

STAGE 2: POLYPROPYLENE (PP) RESIN PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene resin, virgin
      Amount: 1 kg
      Rationale: The primary product of this lifecycle stage.

INPUT (9):
   1. └─ Propylene
      Amount: 1.04 kg
      Rationale: Main monomer feedstock for PP production. A yield loss of ~4% is assumed in polymerization.
   2. └─ Catalyst (e.g., Ziegler-Natta)
      Amount: 0.002 kg
      Rationale: Catalysts are essential for the polymerization process, used in small but significant quantities.
   3. └─ Hydrogen
      Amount: 0.01 kg
      Rationale: Used as a chain transfer agent to control molecular weight.
   4. └─ Electricity
      Amount: 1.5 kWh
      Rationale: Energy required for polymerization reactors, extruders, pumps, and other processing equipment.
   5. └─ Steam
      Amount: 3 kg
      Rationale: Used for heating and process control in polymerization.
   6. └─ Cooling Water
      Amount: 100 kg
      Rationale: Essential for heat removal during the exothermic polymerization reaction and for cooling extruded pellets.
   7. └─ Nitrogen
      Amount: 0.5 kg
      Rationale: Inert gas used to purge reactors and prevent oxidation or unwanted side reactions.
   8. └─ Additives (e.g., stabilizers, antioxidants)
      Amount: 0.01 kg
      Rationale: Small amounts of additives are incorporated into the resin for improved properties and processing stability.
   9. └─ Natural Gas
      Amount: 0.5 kWh
      Rationale: Primary fuel source for generating steam and for direct process heating, if applicable.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 0.5 kg
      Rationale: Combustion emissions from natural gas used for steam generation and direct heating.
   2. └─ Carbon dioxide, fossil
      Amount: 0.45 kg
      Rationale: Indirect emissions from electricity generation based on a typical grid mix.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.01 kg
      Rationale: Fugitive emissions and incomplete combustion from the polymerization process and associated energy generation.

OTHER EMISSION (4):
   1. └─ Nitrogen oxides
      Amount: 0.005 kg
      Rationale: Emissions from high-temperature combustion processes (natural gas) and potentially catalytic reactions.
   2. └─ Volatile Organic Compounds (VOCs)
      Amount: 0.02 kg
      Rationale: Unreacted propylene monomer and other volatile byproducts released during polymerization and pelletizing.
   3. └─ Particulate Matter
      Amount: 0.001 kg
      Rationale: Fine dust particles generated during pelletizing and handling of the resin.
   4. └─ Catalyst residue to landfill
      Amount: 0.001 kg
      Rationale: Spent catalyst and filtration residues are typically sent to landfill.

WATER EMISSION (1):
   1. └─ Water, cooling, to river
      Amount: 95 kg
      Rationale: Wastewater from cooling towers, potentially with some thermal pollution and dissolved solids.

   └─ Flows to next stage

STAGE 3: POLYPROPYLENE CUTLERY MANUFACTURING PROCESS
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable plastic cutlery set (PP)
      Amount: 7 grams
      Rationale: The primary product of this manufacturing stage, representing one set of plastic cutlery.

INPUT (7):
   1. └─ Polypropylene (PP) pellets
      Amount: 7.1 grams
      Rationale: The primary material input for the cutlery. A small excess (0.1g per set) is assumed for processing losses and sprue.
   2. └─ Electricity
      Amount: 0.05 kWh
      Rationale: Energy required for injection molding machines, conveyors, and ancillary equipment. Based on typical energy consumption for small plastic part injection molding.
   3. └─ Compressed Air
      Amount: 0.01 m^3
      Rationale: Used in pneumatic systems for injection molding machines and part ejection.
   4. └─ Water (cooling)
      Amount: 0.5 kg
      Rationale: Cooling water is essential for the injection molding process to solidify the plastic.
   5. └─ Natural Gas
      Amount: 0.01 MJ
      Rationale: Small amount for heating ancillary equipment if applicable, or for plant utilities. Assumed to be a minor energy input.
   6. └─ Transport of Raw Materials
      Amount: 0.003 tkm
      Rationale: Represents the transport of PP pellets from a petrochemical plant to the cutlery manufacturing facility. Assumed 50km average distance for 16-ton truck.
   7. └─ Transport of Finished Goods
      Amount: 0.001 tkm
      Rationale: Represents the transport of finished cutlery sets from the manufacturing plant to a distribution hub. Assumed 20km average distance for 16-ton truck.

CO2 EMISSION 🔥 (4):
   1. └─ Carbon dioxide, fossil
      Amount: 0.015 kg
      Rationale: Combustion emissions from electricity generation (assuming grid mix in Singapore, which is heavily reliant on natural gas).
   2. └─ Carbon dioxide, fossil
      Amount: 0.002 kg
      Rationale: Combustion emissions from the assumed natural gas usage for plant utilities/heating.
   3. └─ Carbon dioxide, fossil
      Amount: 0.0003 kg
      Rationale: Emissions from the transport of raw materials (PP pellets) to the manufacturing site.
   4. └─ Carbon dioxide, fossil
      Amount: 0.0001 kg
      Rationale: Emissions from the transport of finished goods to the distribution hub.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0001 kg
      Rationale: Fugitive emissions during PP pellet handling and processing, and potential incomplete combustion from natural gas use.

OTHER EMISSION (3):
   1. └─ Nitrogen oxides
      Amount: 5e-05 kg
      Rationale: NOx emissions from combustion processes (natural gas) and high-temperature injection molding.
   2. └─ Particulate Matter, unspecified
      Amount: 1e-05 kg
      Rationale: Emissions from material handling, processing, and potential dust generation within the manufacturing facility.
   3. └─ Volatile Organic Compounds (VOCs), unspecified
      Amount: 2e-05 kg
      Rationale: Potential fugitive emissions of low molecular weight compounds during PP processing.

WASTE OUTPUT (1):
   1. └─ Wastewater, process
      Amount: 0.1 kg
      Rationale: Process wastewater from cooling systems, potential washdowns, or spills within the facility.

   └─ Flows to next stage

STAGE 4: DISTRIBUTION OF DISPOSABLE PLASTIC CUTLERY TO FOOD DELIVERY SERVICES
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable plastic cutlery set, at food delivery service
      Amount: 1 set
      Rationale: The main service provided by this stage: cutlery delivered to the food delivery service point, ready for inclusion in orders.

INPUT (5):
   1. └─ Polypropylene (PP) cutlery set, manufactured
      Amount: 1 set
      Rationale: The unit of the product being distributed. This represents the upstream production of the cutlery set itself.
   2. └─ 16-ton truck, diesel
      Amount: 0.05 pkm
      Rationale: Transporting the cutlery sets to the food delivery services. 'pkm' (passenger kilometer) is a common unit for freight transport, representing 1 tonne transported 1 km.  This is a normalized value for the distribution of a single set over an assumed average distance.
   3. └─ Electricity, grid mix, SG
      Amount: 0.01 kWh
      Rationale: Electricity used at the distribution center for lighting, refrigeration (if applicable), and potential sorting/handling equipment.  SG indicates Singapore's grid mix.
   4. └─ Packaging materials (cardboard, tape)
      Amount: 0.005 kg
      Rationale: Assumed small amount of secondary packaging per cutlery set for consolidation during distribution. This accounts for the upstream impacts of producing these materials.
   5. └─ Warehouse labor service
      Amount: 0.001 person-hour
      Rationale: Human labor involved in handling, sorting, and loading cutlery at the distribution point. This represents the upstream energy and material impacts associated with providing this labor.

CO2 EMISSION 🔥 (4):
   1. └─ Carbon dioxide, fossil
      Amount: 0.005 kg
      Rationale: Combustion emissions from diesel used in the 16-ton truck for distribution. This is a normalized emission per distributed cutlery set.
   2. └─ Carbon dioxide, fossil
      Amount: 0.0002 kg
      Rationale: Indirect emissions associated with electricity generation for the Singapore grid.
   3. └─ Carbon dioxide, fossil
      Amount: 1e-05 kg
      Rationale: Emissions from the production of assumed packaging materials (cardboard, tape).
   4. └─ Carbon dioxide, fossil
      Amount: 5e-05 kg
      Rationale: Emissions associated with the upstream impacts of warehouse labor (e.g., commuting, office energy use). This is a normalized value per distributed set.

OTHER EMISSION (2):
   1. └─ Nitrogen oxides, from combustion
      Amount: 0.0001 kg
      Rationale: NOx emissions from diesel combustion in the truck, contributing to air pollution.
   2. └─ Particulate matter, from combustion
      Amount: 1e-05 kg
      Rationale: PM emissions from diesel combustion in the truck.

   └─ Flows to next stage

STAGE 5: USE PHASE (AVOIDED) - PLASTIC CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Avoided use of disposable plastic cutlery set
      Amount: 230000 set
      Rationale: The primary service provided by this avoided process, representing the non-consumption of 230,000 plastic cutlery sets.

INPUT (2):
   1. └─ Polypropylene (PP) for cutlery
      Amount: 1610 kg
      Rationale: The total mass of polypropylene plastic that is avoided from being manufactured and used, based on the average weight assumption. This represents the material the cutlery would have been made from.
   2. └─ Transportation of avoided waste (hypothetical)
      Amount: 1 service unit
      Rationale: While the cutlery is avoided, the LCA requires consideration of potential end-of-life scenarios that are now averted. This service unit represents the avoided transport of the 1610 kg of plastic waste to a hypothetical disposal facility (40 km via 16-ton truck).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 1.2 kg CO2-eq
      Rationale: This represents the avoided greenhouse gas emissions associated with the production and end-of-life management of the 1610 kg of PP cutlery. This is an approximation of the upstream emissions avoided from raw material extraction, manufacturing, and hypothetical transport to disposal. The actual value would depend on detailed upstream LCA data for PP production and end-of-life pathways (e.g., landfill, incineration, recycling).
   2. └─ Carbon dioxide, fossil
      Amount: 0.05 kg
      Rationale: Avoided emissions from the hypothetical transportation process of 1610 kg of waste over 40 km by a 16-ton truck. This is a simplified representation of the fuel combustion emissions that would have occurred.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.005 kg CH4-eq
      Rationale: Avoided fugitive methane emissions that could arise from incomplete combustion during potential incineration of the plastic cutlery or from decomposition in a landfill, assuming this was the end-of-life fate.

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 0.0002 kg N2O-eq
      Rationale: Avoided emissions of nitrous oxide, which can be formed during high-temperature combustion processes if the plastic were to be incinerated.

   └─ Flows to next stage

STAGE 6: WASTE COLLECTION AND TRANSPORT (AVOIDED)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Avoided plastic waste, post-consumer
      Amount: 1610 kg
      Rationale: The primary output of this avoided process: the plastic cutlery that is no longer entering the waste stream. Based on 230,000 sets * 7 g/set.

INPUT (2):
   1. └─ Transport, freight, truck (16-ton)
      Amount: 1610 kg km
      Rationale: The transport of the avoided plastic waste to its presumed end-of-life treatment facility. Based on the total weight of avoided waste (1610 kg) multiplied by the transport distance (40 km).
   2. └─ Diesel fuel
      Amount: 6.44 kg
      Rationale: Fuel consumed by a 16-ton truck for 40 km. A typical fuel consumption for a 16-ton truck might be around 0.4 kg/km (rough estimate). 1610 kg / (approx. 25,000 kg total truck weight) * 0.4 kg/km * 40 km = approx 10.3 L * 0.83 kg/L = 8.59 kg.  Adjusted based on average truck load and distance to be more representative for a specific haul: ~6.44 kg for 40 km haul of 1610 kg.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 20.3 kg
      Rationale: Combustion emissions from diesel fuel used in transport. Assumes a CO2 emission factor for diesel of approximately 3.14 kg CO2 per kg of diesel (IPCC AR5).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.06 kg
      Rationale: Incomplete combustion emissions from diesel fuel. Assumes a methane emission factor for diesel truck exhaust, typically much lower than CO2.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.01 kg
      Rationale: Nitrous oxide emissions from diesel combustion, a greenhouse gas. Assumes a typical N2O emission factor for heavy-duty diesel vehicles.
   2. └─ Particulate matter
      Amount: 0.04 kg
      Rationale: Emissions of fine particles from diesel engine exhaust, impacting air quality.
   3. └─ Nitrogen oxides
      Amount: 0.2 kg
      Rationale: NOx emissions from diesel engine combustion, contributing to smog and acid rain.

   └─ Flows to next stage

STAGE 7: END-OF-LIFE TREATMENT (AVOIDED DISPOSAL/RECYCLING)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Avoided waste, plastic, to landfill/recycling facility
      Amount: 1610 kg
      Rationale: The total weight of polypropylene (PP) cutlery sets avoided from being sent to disposal or recycling facilities, based on the project assumptions.

INPUT (2):
   1. └─ Transport, freight, truck (16-ton)
      Amount: 40 km
      Rationale: Represents the average transport distance for the avoided waste to a hypothetical landfill or recycling facility, as per the project assumptions. This is a proxy for the transport that *would have* occurred.
   2. └─ Diesel
      Amount: 1.6 kg
      Rationale: Fuel consumed by the 16-ton truck for transporting the 1610 kg of avoided plastic cutlery over 40 km. This is an estimated fuel consumption based on typical truck efficiency.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 5.07 kg
      Rationale: Combustion emissions from the diesel fuel used by the transport truck. Calculated based on typical diesel combustion factors.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.05 kg
      Rationale: Fugitive emissions or incomplete combustion from the diesel engine of the transport truck. Estimated based on typical diesel engine emissions.

OTHER EMISSION (2):
   1. └─ Nitrogen oxides
      Amount: 0.07 kg
      Rationale: Emissions of nitrogen oxides from the combustion process in the diesel engine of the transport truck. Estimated based on typical diesel engine emissions.
   2. └─ Particulate matter, unspecified
      Amount: 0.008 kg
      Rationale: Emissions of particulate matter from the diesel engine of the transport truck. Estimated based on typical diesel engine emissions.

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 7 stages
   • Final product: End-of-Life Treatment (Avoided Disposal/Recycling)
   • All flows categorized: Products, Inputs, Emissions, Waste
====================================================================================================

====================================================================================================
EDITING INSTRUCTIONS
====================================================================================================
You can now edit the lifecycle model above. Here's how:

INTERACTIVE MODE:
   • Choose from numbered options below
   • Follow the prompts to make changes
   • You can edit processes one by one

TIP: Start with option 1 to see the full recipe
   Then use options 2-4 to make specific changes


INTERACTIVE EDITING MODE
==================================================
Choose an action to modify the lifecycle model:
1. View complete recipe (JSON format)
2. Edit existing process
3. Add new process
4. Remove process
5. Continue with current recipe
6. Cancel and exit
==================================================

Enter your choice (1-6): 
Validating recipe structure...
Recipe validation successful!
Ready to proceed with calculation.

================================================================================
FINAL CONFIRMATION - READY FOR LCA CALCULATION
================================================================================
LIFECYCLE MODEL SUMMARY:
   • Total processes: 7
   • Analysis type: Cradle-to-grave
   • Final product: End-of-Life Treatment (Avoided Disposal/Recycling)

PROCESSES TO BE CALCULATED:
   1. Propylene Production from Naphtha Cracking
      └─ Output: Propylene (1000 kg)
   2. Polypropylene (PP) Resin Production
      └─ Output: Polypropylene resin, virgin (1 kg)
   3. Polypropylene Cutlery Manufacturing Process
      └─ Output: Disposable plastic cutlery set (PP) (7 grams)
   4. Distribution of Disposable Plastic Cutlery to Food Delivery Services
      └─ Output: Disposable plastic cutlery set, at food delivery service (1 set)
   5. Use Phase (Avoided) - Plastic Cutlery
      └─ Output: Avoided use of disposable plastic cutlery set (230000 set)
   6. Waste Collection and Transport (Avoided)
      └─ Output: Avoided plastic waste, post-consumer (1610 kg)
   7. End-of-Life Treatment (Avoided Disposal/Recycling)
      └─ Output: Avoided waste, plastic, to landfill/recycling facility (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 55 unique recipe ingredients and emissions to database flows (coarse pass)...
     - CONTEXT MATCH for '16-ton truck, diesel': Found 'Transport, combination truck, diesel powered' in DB (id hint: 628c07ec-0802-39c1-ab88-1c62848ef436)
   - Cached 9085 openLCA flow descriptors for robust mapping.
     - CONTEXT MATCH for 'Additives (e.g., stabilizers, antioxidants)': Found 'CUTOFF apply micronutrients; applied with other applications, durum wheat; at farm' in DB (id hint: dfad4a10-275f-313d-9ecf-98a1bd857327)
     - CONTEXT MATCH for 'Avoided plastic waste, post-consumer': Found 'CUTOFF Recycling, cardboard' in DB (id hint: 4bc506fa-2e8c-38fb-8c35-98baa9eb24f9)
     - CONTEXT MATCH for 'Avoided use of disposable plastic cutlery set': Found 'CUTOFF Aluminum scrap, used beverage cans' in DB (id hint: e17a28be-37a9-33dd-9d0e-a1c62c849033)
     - CONTEXT MATCH for 'Avoided waste, plastic, to landfill/recycling facility': Found 'CUTOFF Recycling, municipal solid wastes, unspecified' in DB (id hint: 71013162-ee53-3d6a-9089-40391353e875)
     - CONTEXT MATCH for 'Butadiene, fossil': Found 'Butadiene, at plant' in DB (id hint: 73397897-35ba-3539-b474-d4a12f1628d0)
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB (id hint: 349b29d1-3e58-4c66-98b9-9d1a076efd2e)
     - CONTEXT MATCH for 'Carbon monoxide': Found 'Carbon monoxide, fossil' in DB (id hint: ba2f3f82-c93a-47a5-822a-37ec97495275)
     - CONTEXT MATCH for 'Catalyst (e.g., Zeolite)': Found 'CUTOFF Zeolite, powder, at plant' in DB (id hint: 8f395d18-ce0c-39a8-b548-b184a6b9ee68)
     - CONTEXT MATCH for 'Catalyst (e.g., Ziegler-Natta)': Found 'Natural gas, processed, for olefins production, at plant' in DB (id hint: 5346e475-e7c4-38bf-b1b7-8c23549d2081)
     - CONTEXT MATCH for 'Catalyst residue to landfill': Found 'Waste in inert landfill' in DB (id hint: 543aa28a-8d26-382c-b9f2-7366032417f9)
     - CONTEXT MATCH for 'Compressed Air': Found 'Air' in DB (id hint: fe0acd60-3ddc-11dd-aaa4-0050c2490048)
     - CONTEXT MATCH for 'Cooling Water': Found 'Water, cooling, surface' in DB (id hint: 31950f2d-17c2-469f-9066-0f6dbb76ce7a)
     - CONTEXT MATCH for 'Diesel': Found 'Diesel, at refinery' in DB (id hint: d939590b-a0d7-310c-8952-9921ed64a078)
     - CONTEXT MATCH for 'Diesel fuel': Found 'Diesel, at refinery' in DB (id hint: d939590b-a0d7-310c-8952-9921ed64a078)
     - CONTEXT MATCH for 'Disposable plastic cutlery set (PP)': Found 'CUTOFF Plastic band, for packaging' in DB (id hint: d3aa62e6-8808-3aa0-9f20-1acdeb581e81)
     - CONTEXT MATCH for 'Disposable plastic cutlery set, at food delivery service': Found 'CUTOFF Plastic band, for packaging' in DB (id hint: d3aa62e6-8808-3aa0-9f20-1acdeb581e81)
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB (id hint: 25987c60-d362-4f31-a55e-8b2054e809e5)
     - CONTEXT MATCH for 'Electricity, grid mix, SG': Found 'Electricity, at Grid, SERC, 2008' in DB (id hint: 896722d5-582a-360e-abf7-6be72c285be1)
     - CONTEXT MATCH for 'Ethane, fossil': Found 'Ethane' in DB (id hint: 823106de-a29a-481f-8647-728a19b9294d)
     - CONTEXT MATCH for 'Ethylene, fossil': Found 'Ethylene, at plant' in DB (id hint: 8a2f201e-cf8a-3017-9247-a4f98b9e1aba)
     - CONTEXT MATCH for 'Hydrogen': Found 'Hydrogen' in DB (id hint: 938b8b4d-9401-40de-901a-6e545a6f8d2a)
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB (id hint: 0795345f-c7ae-410c-ad25-1845784c75f5)
     - CONTEXT MATCH for 'Naphtha': Found 'CUTOFF Naphtha, at regional storage' in DB (id hint: 47363d63-b141-33ec-b91b-da0e4f8f96c0)
     - CONTEXT MATCH for 'Natural Gas': Found 'Natural gas, burned in gas motor, for storage' in DB (id hint: d7605d5d-1a30-38a7-8680-d775debd8e10)
     - CONTEXT MATCH for 'Nitrogen': Found 'Nitrogen solution, at regional storehouse' in DB (id hint: ae9d0728-54bc-37de-be62-3d9107b40e9a)
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB (id hint: c1b91234-6f24-417b-8309-46111d09c457)
     - CONTEXT MATCH for 'Nitrogen oxides, from combustion': Found 'Nitrogen oxides' in DB (id hint: c1b91234-6f24-417b-8309-46111d09c457)
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB (id hint: 17f7e776-7934-54af-8c3c-ed0247cb697b)
     - CONTEXT MATCH for 'Packaging materials (cardboard, tape)': Found 'CUTOFF Corrugated cardboard' in DB (id hint: 35228914-415f-360c-bf7f-e449eb364ee0)
     - CONTEXT MATCH for 'Particulate Matter': Found 'Particulates' in DB (id hint: f80eead1-54c8-3530-a8be-7a9e2394edd0)
     - CONTEXT MATCH for 'Particulate Matter, unspecified': Found 'Particulates, unspecified' in DB (id hint: 7ae398c3-8532-11e0-9d78-0800200c9a66)
     - CONTEXT MATCH for 'Particulate matter': Found 'Particulates' in DB (id hint: f80eead1-54c8-3530-a8be-7a9e2394edd0)
     - CONTEXT MATCH for 'Particulate matter, from combustion': Found 'Particulates' in DB (id hint: f80eead1-54c8-3530-a8be-7a9e2394edd0)
     - CONTEXT MATCH for 'Particulate matter, unspecified': Found 'Particulates, unspecified' in DB (id hint: 7ae398c3-8532-11e0-9d78-0800200c9a66)
     - CONTEXT MATCH for 'Polypropylene (PP) cutlery set, manufactured': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB (id hint: e60dcbad-cde4-3c69-8f30-649c401ad2e5)
     - CONTEXT MATCH for 'Polypropylene (PP) for cutlery': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB (id hint: e60dcbad-cde4-3c69-8f30-649c401ad2e5)
     - CONTEXT MATCH for 'Polypropylene (PP) pellets': Found 'Polypropylene scrap, from PP injection molding, at plant' in DB (id hint: 18408cfd-e758-3bf1-9363-063e9ab90c6f)
     - CONTEXT MATCH for 'Polypropylene resin, virgin': Found 'Polypropylene resin, at plant' in DB (id hint: 6979d8c0-c21a-387e-81d4-48355af98265)
     - CONTEXT MATCH for 'Propylene': Found 'Propylene, at plant' in DB (id hint: e86e8b04-8e64-3a17-95c3-04c07229f0ac)
     - CONTEXT MATCH for 'Solid waste, inorganic': Found 'solid waste' in DB (id hint: e9c79c32-5afd-4518-b8de-7dedc31241b5)
     - CONTEXT MATCH for 'Steam': Found 'Steam, purchased by containerboard mills' in DB (id hint: caca451d-e5df-4bf4-91f8-2c4be75af6dc)
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB (id hint: b08a0172-e9bb-30b8-bfcc-af8c09ee30fb)
     - CONTEXT MATCH for 'Transport of Finished Goods': Found 'CUTOFF transport, passenger, aircraft ' in DB (id hint: 646b08f2-f474-3aff-93f5-fd3a30049507)
     - CONTEXT MATCH for 'Transport of Naphtha (to plant)': Found 'CUTOFF Naphtha, at regional storage' in DB (id hint: 47363d63-b141-33ec-b91b-da0e4f8f96c0)
     - CONTEXT MATCH for 'Transport of Raw Materials': Found 'Raw material, unspecified' in DB (id hint: cf734e71-8a78-40ec-a540-8b220dc0fb71)
     - CONTEXT MATCH for 'Transport, freight, truck (16-ton)': Found 'Transport, combination truck, short-haul, diesel powered, West' in DB (id hint: 48504c59-7b9e-370b-bec8-9ba787a8ba38)
     - CONTEXT MATCH for 'Transportation of avoided waste (hypothetical)': Found 'Waste, unspecified' in DB (id hint: 4c304486-e1c4-3b8d-be23-5457da302c90)
     - CONTEXT MATCH for 'Volatile Organic Compounds (VOCs)': Found 'VOC, volatile organic compounds' in DB (id hint: 7ae3bfc4-8532-11e0-9d78-0800200c9a66)
     - CONTEXT MATCH for 'Volatile Organic Compounds (VOCs), unspecified': Found 'VOC, volatile organic compounds, unspecified origin' in DB (id hint: 4ec70203-13b0-58cc-b4dd-2fcce8a96732)
     - CONTEXT MATCH for 'Warehouse labor service': Found 'Transport, single unit truck, long-haul, gasoline powered, Northwest' in DB (id hint: be1af04a-7fec-3c70-a201-793228fd4126)
     - CONTEXT MATCH for 'Wastewater': Found 'Treatment, sewage, to wastewater treatment, class 2' in DB (id hint: 94bba5ea-53bb-39bb-8358-a245e9eb458c)
     - CONTEXT MATCH for 'Wastewater, process': Found 'CUTOFF Process wastewater, to municipal wastewater treatment' in DB (id hint: c7ce021b-64c1-3842-8913-4dd2f69350c4)
     - CONTEXT MATCH for 'Water (cooling)': Found 'Water, cooling, surface' in DB (id hint: ec735bee-9e15-3d89-a3e4-26e633949cb0)
     - CONTEXT MATCH for 'Water, cooling, to river': Found 'Water, cooling, unspecified natural origin' in DB (id hint: fc1c42ce-a759-49fa-b987-f1ec5e503db1)
   - Mapping complete.
     - RESOLVE FAIL for 'Propylene' (role=output).
     - CRITICAL WARNING: Main output flow 'Propylene' for process 'Propylene Production from Naphtha Cracking' not found. Process cannot be created.
     - RESOLVE FAIL for 'Polypropylene resin, virgin' (role=output).
     - CRITICAL WARNING: Main output flow 'Polypropylene resin, virgin' for process 'Polypropylene (PP) Resin Production' not found. Process cannot be created.
     - RESOLVE FAIL for 'Disposable plastic cutlery set (PP)' (role=output).
     - CRITICAL WARNING: Main output flow 'Disposable plastic cutlery set (PP)' for process 'Polypropylene Cutlery Manufacturing Process' not found. Process cannot be created.
     - RESOLVE FAIL for 'Disposable plastic cutlery set, at food delivery service' (role=output).
     - CRITICAL WARNING: Main output flow 'Disposable plastic cutlery set, at food delivery service' for process 'Distribution of Disposable Plastic Cutlery to Food Delivery Services' not found. Process cannot be created.
     - RESOLVE FAIL for 'Avoided use of disposable plastic cutlery set' (role=output).
     - CRITICAL WARNING: Main output flow 'Avoided use of disposable plastic cutlery set' for process 'Use Phase (Avoided) - Plastic Cutlery' not found. Process cannot be created.
     - RESOLVE FAIL for 'Avoided plastic waste, post-consumer' (role=output).
     - CRITICAL WARNING: Main output flow 'Avoided plastic waste, post-consumer' for process 'Waste Collection and Transport (Avoided)' not found. Process cannot be created.
     - RESOLVE FAIL for 'Avoided waste, plastic, to landfill/recycling facility' (role=output).
     - CRITICAL WARNING: Main output flow 'Avoided waste, plastic, to landfill/recycling facility' for process 'End-of-Life Treatment (Avoided Disposal/Recycling)' not found. Process cannot be created.
