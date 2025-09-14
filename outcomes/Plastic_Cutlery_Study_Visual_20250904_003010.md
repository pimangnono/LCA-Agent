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
   - Analysing 8 lifecycle stages...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Raw Material Extraction (Crude Oil) for Polypropylene Production",
      "output": {
        "flow_name": "Crude oil",
        "amount": 3220,
        "unit": "kg",
        "rationale": "This amount of crude oil is estimated to be required as feedstock and process energy to ultimately produce 1,610 kg of virgin polypropylene (PP) granulate, considering a typical conversion factor of approximately 2 kg of crude oil per 1 kg of PP."
      },
      "inputs": [
        {
          "flow_name": "Diesel, without bio-content",
          "amount": 322,
          "unit": "kg",
          "rationale": "Fuel for on-site drilling rigs, pumps, generators, and other heavy machinery used in the extraction process. Estimated at 0.1 kg diesel per kg of crude oil extracted."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 644,
          "unit": "kWh",
          "rationale": "Electrical power for various operations including submersible pumps, processing equipment, lighting, and control systems. Estimated at 0.2 kWh per kg of crude oil extracted."
        },
        {
          "flow_name": "Water, from deep well",
          "amount": 3220,
          "unit": "kg",
          "rationale": "Water used for drilling mud formulation, enhanced oil recovery (e.g., water flooding), and initial crude oil processing. Estimated at 1.0 kg of water input per kg of crude oil extracted, reflecting typical water management practices in the industry."
        },
        {
          "flow_name": "Drilling mud components, unspecified",
          "amount": 64.4,
          "unit": "kg",
          "rationale": "Various chemicals and materials (e.g., barite, bentonite, polymers) that constitute drilling fluids, essential for wellbore stability, cuttings removal, and pressure control during drilling operations. Estimated at 0.02 kg per kg of crude oil extracted."
        },
        {
          "flow_name": "Steel, low-alloyed",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Input for maintenance, repairs, and minor replacements of infrastructure, well casings, and equipment components over the lifetime of the extraction facility. Estimated at 0.005 kg of steel per kg of crude oil produced."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1014.3,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 322 kg of diesel fuel in extraction machinery (approx. 3.15 kg CO2 per kg diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0322,
          "unit": "kg",
          "rationale": "Minor emissions from the incomplete combustion of diesel fuel in machinery (approx. 0.0001 kg CH4 per kg diesel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00322,
          "unit": "kg",
          "rationale": "Minor emissions from high-temperature combustion of diesel fuel in machinery (approx. 0.00001 kg N2O per kg diesel)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 193.2,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of 644 kWh of electricity, assuming an average grid mix with a factor of approximately 0.3 kg CO2 per kWh."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.644,
          "unit": "kg",
          "rationale": "Indirect emissions from electricity generation, primarily from natural gas combustion or incomplete combustion in fossil fuel power plants (approx. 0.001 kg CH4 per kWh)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0322,
          "unit": "kg",
          "rationale": "Indirect emissions from electricity generation, primarily from high-temperature combustion in fossil fuel power plants (approx. 0.00005 kg N2O per kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Fugitive emissions (leaks and venting) of natural gas (predominantly methane) associated with crude oil extraction, processing, and storage. Estimated at 0.015 kg CH4 per kg of crude oil produced, reflecting a common industry range."
        },
        {
          "flow_name": "Non-methane volatile organic compounds (NMVOC), unspecified",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Fugitive emissions of various non-methane hydrocarbons from crude oil during extraction, handling, and storage. Estimated at 0.005 kg NMVOC per kg of crude oil produced."
        },
        {
          "flow_name": "Hydrocarbons, unspecified, in water",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "Emissions to water from the discharge of treated produced water, which may contain residual hydrocarbons and other pollutants. Estimated at 0.0001 kg hydrocarbons per kg of crude oil produced."
        },
        {
          "flow_name": "Land use, transformation, industrial, permanent",
          "amount": 1.6e-05,
          "unit": "m2a",
          "rationale": "Permanent land use change for well pads, access roads, and processing facilities directly associated with the extraction of crude oil. Expressed in square meter-years (m2a) per kg of crude oil, here scaled for the total amount."
        }
      ]
    },
    {
      "name": "Naphtha & Propylene Production",
      "output": {
        "flow_name": "Propylene monomer",
        "amount": 1,
        "unit": "kg",
        "rationale": "Main product of this lifecycle stage, which is subsequently polymerized into polypropylene for cutlery manufacturing. The recipe is scaled for 1 kg of propylene monomer."
      },
      "inputs": [
        {
          "flow_name": "Naphtha (refinery product)",
          "amount": 2.5,
          "unit": "kg",
          "rationale": "Primary hydrocarbon feedstock for steam cracking to produce olefins, including propylene. This amount represents the naphtha input allocated to 1 kg of propylene, considering the co-production of other valuable chemicals (e.g., ethylene, butadiene)."
        },
        {
          "flow_name": "Natural gas",
          "amount": 0.4,
          "unit": "kg",
          "rationale": "Primary fuel source for the high-temperature cracking furnaces and steam generation essential for the steam cracking process. This amount provides approximately 15 MJ of thermal energy."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 1.0,
          "unit": "kWh",
          "rationale": "Energy required for various mechanical operations such as driving pumps, compressors, cooling systems, and powering the numerous distillation columns used in the separation and purification of propylene from the cracker effluent."
        },
        {
          "flow_name": "Water, process (make-up)",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Make-up water for steam production (which is crucial for the cracking process), cooling systems, and other general process requirements that are not fully recirculated."
        },
        {
          "flow_name": "Process chemicals",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Minor chemicals used for feedstock pre-treatment (e.g., desulfurization to protect equipment), product purification (e.g., drying agents, absorbents), or water treatment within the facility."
        },
        {
          "flow_name": "Catalysts",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Small quantities of catalysts or adsorbent materials specifically used in certain purification or auxiliary processes (e.g., selective hydrogenation, drying) within the overall propylene production train, allocated to the propylene output."
        },
        {
          "flow_name": "Diesel",
          "amount": 0.0375,
          "unit": "kg",
          "rationale": "Fuel for road transport of naphtha feedstock from the crude oil refinery to the naphtha cracking plant. This is estimated for a typical transport distance (e.g., 250 tonne-km for a 16-ton truck, consuming 0.15 kg diesel per tonne-km)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1.668,
          "unit": "kg",
          "rationale": "Total CO2 emissions attributed to this stage: 1) 1.1 kg from the combustion of 0.4 kg natural gas for process heat; 2) 0.45 kg from the upstream electricity generation for 1 kWh electricity (based on a grid mix, e.g., Singapore's gas-heavy grid); and 3) 0.118 kg from the combustion of 0.0375 kg diesel for feedstock transport."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00501,
          "unit": "kg",
          "rationale": "Methane emissions resulting from incomplete combustion of natural gas (0.005 kg) and diesel (0.00001 kg), along with minor fugitive emissions from equipment leaks during natural gas handling and processing."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.000101,
          "unit": "kg",
          "rationale": "Emissions of nitrous oxide, a potent greenhouse gas, from the high-temperature combustion of natural gas (0.0001 kg) in furnaces and diesel (0.000001 kg) in transport engines."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.00201,
          "unit": "kg",
          "rationale": "Emissions from trace sulfur compounds present in natural gas (0.002 kg) and the combustion of low-sulfur diesel (0.00001 kg) fuel."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.0055,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion of natural gas (0.005 kg) and diesel (0.0005 kg) by the reaction of atmospheric nitrogen and oxygen."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 0.003,
          "unit": "kg",
          "rationale": "Fugitive emissions from process equipment leaks (e.g., valves, flanges), storage tanks, and minor uncombusted hydrocarbons from the cracking process itself."
        },
        {
          "flow_name": "Particulate matter (<2.5 um)",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Fine particulate emissions originating from various combustion processes (e.g., furnaces, diesel engines) and general industrial operations within the facility."
        },
        {
          "flow_name": "Wastewater, chemical oxygen demand (COD)",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Represents the residual organic load in the treated wastewater discharged from the facility, even after undergoing typical industrial wastewater treatment processes."
        }
      ]
    },
    {
      "name": "Polypropylene (PP) Granulate Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1,
        "unit": "kg",
        "rationale": "The main product of this lifecycle stage, ready for subsequent processing into final products. Modeled for a 1 kg output to allow for scaling to the total project context."
      },
      "inputs": [
        {
          "flow_name": "Propylene",
          "amount": 1.02,
          "unit": "kg",
          "rationale": "Primary monomer feedstock for polypropylene polymerization. This amount accounts for typical conversion efficiency and minor process losses, requiring slightly more than 1 kg of monomer to produce 1 kg of polymer."
        },
        {
          "flow_name": "Catalyst, polymerization (mix)",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Essential catalyst system (e.g., Ziegler-Natta or metallocene-based) required to initiate and control the polymerization reaction. Used in very small quantities."
        },
        {
          "flow_name": "Hydrogen",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Used as a chain transfer agent to regulate the molecular weight distribution of the polymer during polymerization, controlling the final product properties."
        },
        {
          "flow_name": "Additives, polymer processing (mix)",
          "amount": 0.003,
          "unit": "kg",
          "rationale": "A mixture of stabilizers (e.g., antioxidants, UV stabilizers) and processing aids added to enhance the polypropylene's properties (e.g., thermal stability, durability) and facilitate downstream processing like pelletizing."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 1.5,
          "unit": "kWh",
          "rationale": "Energy required for various mechanical operations, including pumps, compressors, reactor agitation, extrusion, pelletizing, cooling systems, and general plant electrical demands."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 0.28,
          "unit": "kg",
          "rationale": "Primary fuel for generating process heat and steam, which is crucial for reactor heating, monomer separation from the polymer, drying stages, and other thermal requirements. This amount is equivalent to approximately 10 MJ per kg of PP produced."
        },
        {
          "flow_name": "Water, process",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Water consumed for various process needs, including cooling loops, steam generation feed, and potentially for scrubbing or washing during the polymerization and post-treatment stages."
        },
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton gross weight",
          "amount": 0.102,
          "unit": "t*km",
          "rationale": "Transport of 1.02 kg of propylene monomer feedstock from a typical petrochemical cracking facility to the polypropylene production plant, assuming an average transport distance of 100 km (1.02 kg * 100 km = 0.102 t*km)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1.45,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emissions originating from the combustion of natural gas for process heat and steam, combined with indirect emissions from the consumption of grid electricity (assuming average grid mix emissions of ~0.45 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0015,
          "unit": "kg",
          "rationale": "Includes fugitive emissions of methane from natural gas supply chains and incomplete combustion of natural gas for energy, as well as minor process-related fugitive emissions from the polymerization unit."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Trace greenhouse gas emissions typically generated from high-temperature combustion of natural gas used for process heat and steam generation."
        },
        {
          "flow_name": "Propylene",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted propylene monomer to the air during reactor off-gassing, monomer separation, and general handling processes (estimated at approximately 0.5% of the monomer input)."
        },
        {
          "flow_name": "Carbon monoxide, fossil",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "Minor emissions resulting from incomplete combustion of natural gas used for generating process heat and steam."
        },
        {
          "flow_name": "Waste, inert, inorganic",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Solid waste stream comprising spent catalyst residues and other minor inorganic process wastes that are not recycled and require disposal."
        }
      ]
    },
    {
      "name": "Plastic Cutlery Manufacturing",
      "output": {
        "flow_name": "Disposable plastic cutlery set",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Main product output of this stage, representing 230,000 sets as per project assumptions (7g/set * 230,000 sets)."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene (PP), granulate",
          "amount": 1695,
          "unit": "kg",
          "rationale": "Primary raw material for plastic cutlery, accounting for approximately 5% material loss (scrap) during processing, which is either recycled internally or becomes waste."
        },
        {
          "flow_name": "Polyethylene (PE) film",
          "amount": 115,
          "unit": "kg",
          "rationale": "Packaging material for individual cutlery sets (estimated 0.5g per set for 230,000 sets)."
        },
        {
          "flow_name": "Paper, bleached",
          "amount": 230,
          "unit": "kg",
          "rationale": "Material for paper napkins often included with cutlery sets (estimated 1g per set for 230,000 sets)."
        },
        {
          "flow_name": "Electricity, at grid, Singapore",
          "amount": 2900,
          "unit": "kWh",
          "rationale": "Energy for injection molding machines, cooling systems, auxiliary equipment, and plant lighting (estimated 1.8 kWh per kg of finished plastic product)."
        },
        {
          "flow_name": "Water, industrial, cooling",
          "amount": 240,
          "unit": "kg",
          "rationale": "Water used for cooling molds and machinery in the injection molding process (estimated 0.15 kg per kg of plastic processed)."
        },
        {
          "flow_name": "Transport, freight, sea, ocean vessel",
          "amount": 8475,
          "unit": "tkm",
          "rationale": "Transport of polypropylene pellets from production facilities to the manufacturing plant (assuming 1.695 tonnes over 5000 km by ocean freighter)."
        },
        {
          "flow_name": "Transport, freight, lorry, >16 tonne",
          "amount": 511.5,
          "unit": "tkm",
          "rationale": "Road transport of raw materials: 339 tkm for PP pellets (1.695 t * 200 km) and 172.5 tkm for packaging materials (0.345 t * 500 km) to the manufacturing plant."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1296,
          "unit": "kg",
          "rationale": "Emissions from electricity generation (based on Singapore grid mix, ~0.4 kg CO2/kWh for 2900 kWh) and fossil fuel combustion for transport (from total tkm)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 15.86,
          "unit": "kg",
          "rationale": "Fugitive emissions and incomplete combustion from electricity generation (estimated 0.005 kg CH4/kWh for 2900 kWh) and transport fuels (estimated 1% of transport CO2 emissions)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.426,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion in electricity generation (estimated 0.0001 kg N2O/kWh for 2900 kWh) and transport (estimated 0.1% of transport CO2 emissions)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 5.9,
          "unit": "kg",
          "rationale": "Emissions from fuel combustion in electricity generation (estimated 0.0005 kg SO2/kWh) and transport (estimated 0.0005 kg SO2/tkm for road and ocean freight)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 47.7,
          "unit": "kg",
          "rationale": "Emissions from fuel combustion in electricity generation (estimated 0.001 kg NOx/kWh) and transport (estimated 0.005 kg NOx/tkm for road and ocean freight)."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um (PM2.5)",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from combustion processes during electricity generation and transport (estimated based on typical emission factors relative to other pollutants)."
        },
        {
          "flow_name": "Non-methane volatile organic compounds, fossil",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Minor emissions from the thermal processing of plastics during injection molding (estimated 0.001 kg VOCs per kg of plastic produced)."
        },
        {
          "flow_name": "Wastewater, industrial",
          "amount": 120,
          "unit": "kg",
          "rationale": "Discharge of industrial wastewater from cooling systems and general plant operations (estimated 50% of the input industrial water)."
        },
        {
          "flow_name": "Waste plastic, unrecoverable, to landfill",
          "amount": 16.95,
          "unit": "kg",
          "rationale": "Plastic scrap and rejects that cannot be re-granulated and reused within the process (estimated 1% of input PP)."
        },
        {
          "flow_name": "Waste, mixed industrial, to landfill",
          "amount": 67.25,
          "unit": "kg",
          "rationale": "General industrial waste including discarded raw material packaging and other non-plastic waste (estimated 5% of input packaging materials plus 50 kg general plant waste)."
        }
      ]
    },
    {
      "name": "Packaging and Distribution to Service Providers (Disposable Plastic Cutlery)",
      "output": {
        "flow_name": "Disposable plastic cutlery set, at service provider",
        "amount": 230000,
        "unit": "set",
        "rationale": "The main product output of this stage, representing the provision of cutlery sets to service providers for 230,000 food delivery orders, as per the functional unit. Total weight of cutlery is 1,610 kg."
      },
      "inputs": [
        {
          "flow_name": "Cardboard, corrugated, unbleached",
          "amount": 115,
          "unit": "kg",
          "rationale": "Used for packaging individual plastic cutlery sets into larger boxes for efficient handling and distribution. Assumed 250g per box, with 460 boxes required for 230,000 sets (500 sets/box)."
        },
        {
          "flow_name": "Polyethylene, LDPE, granulate",
          "amount": 6,
          "unit": "kg",
          "rationale": "Used as stretch wrap film to secure pallets of packaged cutlery. Assumed 0.5 kg of film per pallet, with 12 pallets needed (approx. 40 boxes/pallet)."
        },
        {
          "flow_name": "Wood, hard, planed, dry",
          "amount": 12,
          "unit": "kg",
          "rationale": "Represents the allocated share of wooden pallets used for transporting the packaged cutlery. Assuming 12 pallets, and a 20 kg pallet with 20 reuses, this accounts for 0.6 kg wood/pallet-use (12 pallets * (20 kg / 20 uses))."
        },
        {
          "flow_name": "Marine bunker fuel",
          "amount": 39.2,
          "unit": "kg",
          "rationale": "Fuel consumed for international sea freight of the packaged cutlery (total ~1,743 kg gross weight) from a manufacturing hub (e.g., China) to Singapore. Based on an average distance of 4,500 km and a consumption rate of 0.005 kg fuel/tkm (1.743 tonnes * 4,500 km * 0.005 kg/tkm)."
        },
        {
          "flow_name": "Diesel, burned in diesel engine",
          "amount": 382.5,
          "unit": "kg",
          "rationale": "Fuel consumed for local road distribution within Singapore, from the port/warehouse to various service providers. Assuming a total cumulative travel distance of 1,500 km for trucks to distribute all 1,743 kg of goods (accounting for partial loads and multiple drops) and a consumption rate of 0.255 kg diesel/km for a 16-ton truck."
        },
        {
          "flow_name": "Electricity, medium voltage, at grid, Singapore",
          "amount": 174.3,
          "unit": "kWh",
          "rationale": "Electricity used for warehouse operations in Singapore, including lighting, ventilation, and power for material handling equipment (e.g., electric forklifts). Estimated at 0.1 kWh per kg of distributed goods (1,743 kg * 0.1 kWh/kg)."
        },
        {
          "flow_name": "Waste management, cardboard, for recycling",
          "amount": 80.5,
          "unit": "kg",
          "rationale": "Represents the portion of cardboard packaging (70% of 115 kg) assumed to be collected and sent for recycling from the distribution center in Singapore."
        },
        {
          "flow_name": "Waste management, non-hazardous waste, municipal incineration",
          "amount": 34.5,
          "unit": "kg",
          "rationale": "Represents the portion of cardboard packaging (30% of 115 kg) assumed to be incinerated in Singapore, typically for energy recovery, if not recycled."
        },
        {
          "flow_name": "Waste management, plastic, mixed, for recycling",
          "amount": 0.6,
          "unit": "kg",
          "rationale": "Represents the portion of plastic film packaging (10% of 6 kg) assumed to be collected and sent for recycling from the distribution center."
        },
        {
          "flow_name": "Waste management, non-hazardous waste, municipal incineration",
          "amount": 5.4,
          "unit": "kg",
          "rationale": "Represents the portion of plastic film packaging (90% of 6 kg) assumed to be incinerated in Singapore, typically for energy recovery, due to lower recycling rates for mixed plastic films."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 121.52,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 39.2 kg of marine bunker fuel for international sea freight (3.1 kg CO2/kg fuel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.012,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 39.2 kg of marine bunker fuel for international sea freight (0.0003 kg CH4/kg fuel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.004,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 39.2 kg of marine bunker fuel for international sea freight (0.0001 kg N2O/kg fuel)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.588,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 39.2 kg of marine bunker fuel for international sea freight, reflecting sulfur content (0.015 kg SO2/kg fuel)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.039,
          "unit": "kg",
          "rationale": "Direct particulate matter emissions from the combustion of 39.2 kg of marine bunker fuel (0.001 kg PM2.5/kg fuel)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1204.88,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 382.5 kg of diesel for local road transport (3.15 kg CO2/kg fuel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.038,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 382.5 kg of diesel for local road transport (0.0001 kg CH4/kg fuel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.019,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 382.5 kg of diesel for local road transport (0.00005 kg N2O/kg fuel)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 7.65,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 382.5 kg of diesel for local road transport (0.02 kg NOx/kg fuel)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.191,
          "unit": "kg",
          "rationale": "Direct particulate matter emissions from the combustion of 382.5 kg of diesel for local road transport (0.0005 kg PM2.5/kg fuel)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 69.72,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of 174.3 kWh of electricity from Singapore's largely natural gas-based grid mix (0.4 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00087,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of 174.3 kWh of electricity from Singapore's grid mix (0.000005 kg CH4/kWh)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 8.7e-05,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of 174.3 kWh of electricity from Singapore's grid mix (0.0000005 kg N2O/kWh)."
        }
      ]
    },
    {
      "name": "Use Phase (Food Consumption) - Disposable Plastic Cutlery",
      "output": {
        "flow_name": "Disposable plastic cutlery set, post-use",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product output of this lifecycle stage. It represents the plastic cutlery set (fork, spoon, knife, or combination) that has been used by the consumer and is now ready for disposal or end-of-life processing. The amount is derived from the project assumption of 230,000 avoided sets, each weighing an average of 7 grams (230,000 sets * 0.007 kg/set = 1,610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Disposable plastic cutlery set (unused)",
          "amount": 1610,
          "unit": "kg",
          "rationale": "This technosphere input represents the cutlery entering this stage from a previous stage (e.g., distribution or food packaging). It is the cutlery in its 'new' state before consumer use, consistent with the total avoided weight."
        },
        {
          "flow_name": "Gasoline, unleaded",
          "amount": 25875,
          "unit": "kg",
          "rationale": "Fuel consumed for the last-mile delivery of the food order, which includes the cutlery, to the consumer in Singapore. Food delivery in Singapore predominantly uses motor scooters. Calculation: Assuming an average delivery distance of 5 km per order (plausible for a compact city-state) and a fuel efficiency of 3 L/100km for a typical motor scooter: Total distance = 230,000 orders * 5 km/order = 1,150,000 km. Total fuel volume = 1,150,000 km * (3 L / 100 km) = 34,500 L. Converting to mass using a gasoline density of 0.75 kg/L = 34,500 L * 0.75 kg/L = 25,875 kg."
        },
        {
          "flow_name": "Plastic film, PP",
          "amount": 230,
          "unit": "kg",
          "rationale": "Many disposable cutlery sets are individually wrapped in thin plastic film (e.g., polypropylene, PP) for hygiene. This wrapper is typically discarded at the point of use along with the cutlery. Assuming an average weight of 1 gram per wrapper: 230,000 sets * 0.001 kg/set = 230 kg. This represents an additional plastic input that becomes waste at the end of this stage."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 80212.5,
          "unit": "kg",
          "rationale": "Emissions resulting from the complete combustion of gasoline during the motor scooter delivery. Calculation: Using a standard emission factor of approximately 3.1 kg CO2 per kg of gasoline completely combusted (25,875 kg gasoline * 3.1 kg CO2/kg gasoline)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 51.75,
          "unit": "kg",
          "rationale": "Emissions of methane due to incomplete combustion of gasoline in motor scooter engines. Calculation: Assuming an emission factor of 0.002 kg CH4 per kg of gasoline (25,875 kg gasoline * 0.002 kg CH4/kg gasoline)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 2.5875,
          "unit": "kg",
          "rationale": "Emissions of nitrous oxide, a potent greenhouse gas, formed during high-temperature combustion of gasoline in motor scooter engines. Calculation: Assuming an emission factor of 0.0001 kg N2O per kg of gasoline (25,875 kg gasoline * 0.0001 kg N2O/kg gasoline)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 181.125,
          "unit": "kg",
          "rationale": "Emissions of nitrogen oxides (NOx), key air pollutants, from gasoline combustion in motor scooters, contributing to smog and respiratory issues. Calculation: Assuming an emission factor of 0.007 kg NOx per kg of gasoline (25,875 kg gasoline * 0.007 kg NOx/kg gasoline)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 12.9375,
          "unit": "kg",
          "rationale": "Emissions of fine particulate matter (PM2.5), a significant air pollutant with health impacts, from incomplete gasoline combustion in motor scooters. Calculation: Assuming an emission factor of 0.0005 kg PM2.5 per kg of gasoline (25,875 kg gasoline * 0.0005 kg PM2.5/kg gasoline)."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport to Treatment Facility",
      "output": {
        "flow_name": "Plastic waste, post-consumer (transported)",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main output of this stage is the plastic waste that has been successfully collected and transported to a treatment facility. This quantity directly corresponds to the total weight of avoided PP waste from the project context."
      },
      "inputs": [
        {
          "flow_name": "Diesel, ultra-low sulfur",
          "amount": 10.1,
          "unit": "kg",
          "rationale": "Fuel required for a 16-ton truck to transport 1,610 kg of waste over 40 km. Based on a fuel efficiency of ~30 L/100 km for a 16-ton truck, 40 km requires 12 L of diesel. With a density of ~0.84 kg/L, this amounts to 10.1 kg."
        },
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton gross weight / EUR4-6, diesel / RER",
          "amount": 40,
          "unit": "vkm",
          "rationale": "This input represents the burden of using a 16-ton lorry for 40 vehicle-kilometers. While the diesel fuel is quantified separately for its direct emissions, this flow often encapsulates the upstream impacts of vehicle manufacturing, maintenance, and infrastructure, as would be standard in a comprehensive LCA database like Ecoinvent. 'vkm' (vehicle-kilometer) is the standard unit."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 31.8,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission from the combustion of 10.1 kg of diesel fuel. (Approx. 3.15 kg CO2 per kg diesel)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.35,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion of diesel fuel, contributing to air pollution and smog. (Approx. 0.035 kg NOx per kg diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.004,
          "unit": "kg",
          "rationale": "Minor greenhouse gas emission resulting from incomplete combustion of diesel fuel. (Approx. 0.0004 kg CH4 per kg diesel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0015,
          "unit": "kg",
          "rationale": "Potent greenhouse gas produced during high-temperature combustion, especially in diesel engines with catalytic converters. (Approx. 0.00015 kg N2O per kg diesel)."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.015,
          "unit": "kg",
          "rationale": "Fine particulate matter emitted from diesel combustion, contributing to air quality issues and respiratory health impacts. (Approx. 0.0015 kg PM2.5 per kg diesel, for modern engines)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "Emitted from the combustion of sulfur impurities in diesel fuel. Even with ultra-low sulfur diesel, a trace amount is still released. (Based on 10 ppm sulfur content in diesel)."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment (Incineration) of Plastic Waste",
      "output": {
        "flow_name": "Treatment of plastic waste by incineration",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The service provided by this lifecycle stage is the end-of-life treatment of 1,610 kg of plastic waste (Polypropylene cutlery, as specified in the project context) via incineration. This represents the functional output of this process, indicating the amount of waste successfully treated."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Fuel consumption for the transport of 1,610 kg of plastic waste from collection points to the incineration plant. This is based on the given 40 km transport distance via a 16-ton truck and a typical emission factor of 0.025 kg diesel per tonne-kilometer (1.61 tonnes * 40 km * 0.025 kg/tonne-km)."
        },
        {
          "flow_name": "Diesel",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Auxiliary fuel (diesel) required for incinerator startup, flame stabilization, and ensuring optimal combustion conditions. Assumed 0.005 kg diesel consumed per kg of plastic waste processed (1610 kg * 0.005 kg/kg)."
        },
        {
          "flow_name": "Electricity",
          "amount": 80.5,
          "unit": "kWh",
          "rationale": "Electricity consumed for the operation of the incineration plant's various systems, including fans, pumps, pollution control equipment, and administrative functions. Assumed 50 kWh per tonne of plastic waste processed (1.61 tonnes * 50 kWh/tonne)."
        },
        {
          "flow_name": "Water",
          "amount": 161,
          "unit": "kg",
          "rationale": "Water used in the incineration process for cooling, flue gas scrubbing to remove pollutants, and other general plant operations. Assumed 100 kg (equivalent to 100 liters) per tonne of plastic waste processed (1.61 tonnes * 100 kg/tonne)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5055.4,
          "unit": "kg",
          "rationale": "Direct CO2 emissions from the complete combustion of the fossil-based Polypropylene (PP) plastic waste. PP (C3H6 repeating unit) has a carbon content of approximately 85.7%. The calculation is 1610 kg PP * (3*12)/(3*12+6*1) (C content) * (44/12) (stoichiometry to CO2) = 1610 kg * 0.857 * 3.667 = 5055.4 kg."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 29.95,
          "unit": "kg",
          "rationale": "CO2 emissions from the combustion of diesel fuel used for waste transport (1.61 kg diesel * 3.1 kg CO2/kg diesel = 4.99 kg) and auxiliary incinerator fuel (8.05 kg diesel * 3.1 kg CO2/kg diesel = 24.96 kg)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 32.86,
          "unit": "kg",
          "rationale": "Indirect CO2 emissions from the generation of electricity consumed by the incineration plant. This is based on Singapore's electricity grid mix emission factor (~0.408 kg CO2/kWh as of 2022) and 80.5 kWh consumed (80.5 kWh * 0.408 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0085,
          "unit": "kg",
          "rationale": "Emissions of methane (CH4), a potent greenhouse gas, from incomplete combustion of plastic waste (approx. 0.005 kg CH4 per tonne waste * 1.61 tonnes = 0.00805 kg) and trace emissions from diesel combustion (approx. 0.00045 kg from 9.66 kg diesel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0166,
          "unit": "kg",
          "rationale": "Emissions of nitrous oxide (N2O), another potent greenhouse gas, formed during high-temperature combustion of plastic waste (approx. 0.01 kg N2O per tonne waste * 1.61 tonnes = 0.0161 kg) and trace emissions from diesel combustion (approx. 0.00048 kg from 9.66 kg diesel)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 3.32,
          "unit": "kg",
          "rationale": "Emissions of various nitrogen oxides (NOx) resulting from high-temperature combustion of plastic waste (approx. 2 kg NOx per tonne waste * 1.61 tonnes = 3.22 kg) and from diesel combustion (approx. 0.01 kg NOx per kg diesel * 9.66 kg diesel = 0.097 kg)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.0097,
          "unit": "kg",
          "rationale": "Emissions of sulfur dioxide (SO2), primarily from the combustion of diesel fuel due to trace sulfur content in the fuel. Calculated from 9.66 kg total diesel * 0.001 kg SO2/kg diesel."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.0815,
          "unit": "kg",
          "rationale": "Fine particulate matter (PM2.5) emissions from the combustion process of plastic waste (approx. 0.05 kg PM2.5 per tonne waste * 1.61 tonnes = 0.0805 kg) and trace amounts from diesel combustion (approx. 0.0001 kg PM2.5 per kg diesel * 9.66 kg diesel = 0.001 kg)."
        },
        {
          "flow_name": "Dioxins, TEQ",
          "amount": 1.61e-09,
          "unit": "kg",
          "rationale": "Trace emissions of highly toxic polychlorinated dibenzo-p-dioxins and dibenzofurans (measured as Toxicity Equivalency, TEQ) from the incineration process. Modern incinerators have very low emissions, estimated at 1 nanogram TEQ per tonne of waste processed (1.61 tonnes * 1e-9 kg/tonne)."
        },
        {
          "flow_name": "Hydrogen chloride",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Emissions of hydrogen chloride (HCl) which can be formed from trace chlorine content in plastics or other waste components often co-incinerated. Assumed 0.01 kg HCl per tonne of plastic waste processed (1.61 tonnes * 0.01 kg/tonne)."
        },
        {
          "flow_name": "Lead",
          "amount": 0.000161,
          "unit": "kg",
          "rationale": "Trace emissions of heavy metals like lead to air, originating from contaminants, pigments, or trace elements in the plastic waste. Assumed 0.0001 kg Lead per tonne of waste processed (1.61 tonnes * 0.0001 kg/tonne)."
        },
        {
          "flow_name": "Cadmium",
          "amount": 1.61e-06,
          "unit": "kg",
          "rationale": "Trace emissions of heavy metals like cadmium to air, originating from contaminants or pigments in the plastic waste. Assumed 0.000001 kg Cadmium per tonne of waste processed (1.61 tonnes * 0.000001 kg/tonne)."
        },
        {
          "flow_name": "Mercury",
          "amount": 8.1e-07,
          "unit": "kg",
          "rationale": "Trace emissions of heavy metals like mercury to air, originating from contaminants or trace elements in the plastic waste. Assumed 0.0000005 kg Mercury per tonne of waste processed (1.61 tonnes * 0.0000005 kg/tonne)."
        },
        {
          "flow_name": "Ash, bottom, to landfill",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Solid residues (bottom ash) remaining after the incineration of the organic fraction of the waste. Estimated at 2% of the initial plastic waste mass, considering that Polypropylene is highly combustible but may contain inert impurities or traces from other co-incinerated materials (1610 kg * 0.02)."
        },
        {
          "flow_name": "Residues, hazardous, to hazardous waste landfill",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Hazardous solid residues, primarily fly ash and Air Pollution Control (APC) residues, which are captured during flue gas treatment to prevent air pollution. These are typically classified as hazardous waste and sent to specialized landfills. Estimated at 2% of the initial plastic waste mass (1610 kg * 0.02)."
        },
        {
          "flow_name": "Wastewater, industrial, treated, to surface water",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Treated wastewater discharged from the incineration plant, typically originating from flue gas scrubbing systems, cooling processes, or floor washing. Assumed 10% of the input water is discharged as treated wastewater after appropriate treatment."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment (Incineration) of Plastic Waste"
}
---------------------------------------


🔄 HUMAN-IN-THE-LOOP REVIEW ENABLED

============================================================
HUMAN-IN-THE-LOOP REVIEW: Avoided Lifecycle of Disposable Plastic Cutlery
============================================================

====================================================================================================
LIFECYCLE MODEL OVERVIEW - CRADLE TO GRAVE
====================================================================================================
Total Processes: 8
Final Product: End-of-Life Treatment (Incineration) of Plastic Waste
====================================================================================================

STAGE 1: RAW MATERIAL EXTRACTION (CRUDE OIL) FOR POLYPROPYLENE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil
      Amount: 3220 kg
      Rationale: This amount of crude oil is estimated to be required as feedstock and process energy to ultimately produce 1,610 kg of virgin polypropylene (PP) granulate, considering a typical conversion factor of approximately 2 kg of crude oil per 1 kg of PP.

INPUT (5):
   1. └─ Diesel, without bio-content
      Amount: 322 kg
      Rationale: Fuel for on-site drilling rigs, pumps, generators, and other heavy machinery used in the extraction process. Estimated at 0.1 kg diesel per kg of crude oil extracted.
   2. └─ Electricity, high voltage
      Amount: 644 kWh
      Rationale: Electrical power for various operations including submersible pumps, processing equipment, lighting, and control systems. Estimated at 0.2 kWh per kg of crude oil extracted.
   3. └─ Water, from deep well
      Amount: 3220 kg
      Rationale: Water used for drilling mud formulation, enhanced oil recovery (e.g., water flooding), and initial crude oil processing. Estimated at 1.0 kg of water input per kg of crude oil extracted, reflecting typical water management practices in the industry.
   4. └─ Drilling mud components, unspecified
      Amount: 64.4 kg
      Rationale: Various chemicals and materials (e.g., barite, bentonite, polymers) that constitute drilling fluids, essential for wellbore stability, cuttings removal, and pressure control during drilling operations. Estimated at 0.02 kg per kg of crude oil extracted.
   5. └─ Steel, low-alloyed
      Amount: 16.1 kg
      Rationale: Input for maintenance, repairs, and minor replacements of infrastructure, well casings, and equipment components over the lifetime of the extraction facility. Estimated at 0.005 kg of steel per kg of crude oil produced.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 1014.3 kg
      Rationale: Direct emissions from the combustion of 322 kg of diesel fuel in extraction machinery (approx. 3.15 kg CO2 per kg diesel).
   2. └─ Carbon dioxide, fossil
      Amount: 193.2 kg
      Rationale: Indirect emissions from the generation of 644 kWh of electricity, assuming an average grid mix with a factor of approximately 0.3 kg CO2 per kWh.

METHANE EMISSION (4):
   1. └─ Methane, fossil
      Amount: 0.0322 kg
      Rationale: Minor emissions from the incomplete combustion of diesel fuel in machinery (approx. 0.0001 kg CH4 per kg diesel).
   2. └─ Methane, fossil
      Amount: 0.644 kg
      Rationale: Indirect emissions from electricity generation, primarily from natural gas combustion or incomplete combustion in fossil fuel power plants (approx. 0.001 kg CH4 per kWh).
   3. └─ Methane, fossil
      Amount: 48.3 kg
      Rationale: Fugitive emissions (leaks and venting) of natural gas (predominantly methane) associated with crude oil extraction, processing, and storage. Estimated at 0.015 kg CH4 per kg of crude oil produced, reflecting a common industry range.
   4. └─ Non-methane volatile organic compounds (NMVOC), unspecified
      Amount: 16.1 kg
      Rationale: Fugitive emissions of various non-methane hydrocarbons from crude oil during extraction, handling, and storage. Estimated at 0.005 kg NMVOC per kg of crude oil produced.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.00322 kg
      Rationale: Minor emissions from high-temperature combustion of diesel fuel in machinery (approx. 0.00001 kg N2O per kg diesel).
   2. └─ Nitrous oxide
      Amount: 0.0322 kg
      Rationale: Indirect emissions from electricity generation, primarily from high-temperature combustion in fossil fuel power plants (approx. 0.00005 kg N2O per kWh).
   3. └─ Land use, transformation, industrial, permanent
      Amount: 1.6e-05 m2a
      Rationale: Permanent land use change for well pads, access roads, and processing facilities directly associated with the extraction of crude oil. Expressed in square meter-years (m2a) per kg of crude oil, here scaled for the total amount.

WATER EMISSION (1):
   1. └─ Hydrocarbons, unspecified, in water
      Amount: 0.322 kg
      Rationale: Emissions to water from the discharge of treated produced water, which may contain residual hydrocarbons and other pollutants. Estimated at 0.0001 kg hydrocarbons per kg of crude oil produced.

   └─ Flows to next stage

STAGE 2: NAPHTHA & PROPYLENE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Propylene monomer
      Amount: 1 kg
      Rationale: Main product of this lifecycle stage, which is subsequently polymerized into polypropylene for cutlery manufacturing. The recipe is scaled for 1 kg of propylene monomer.

INPUT (7):
   1. └─ Naphtha (refinery product)
      Amount: 2.5 kg
      Rationale: Primary hydrocarbon feedstock for steam cracking to produce olefins, including propylene. This amount represents the naphtha input allocated to 1 kg of propylene, considering the co-production of other valuable chemicals (e.g., ethylene, butadiene).
   2. └─ Natural gas
      Amount: 0.4 kg
      Rationale: Primary fuel source for the high-temperature cracking furnaces and steam generation essential for the steam cracking process. This amount provides approximately 15 MJ of thermal energy.
   3. └─ Electricity, high voltage
      Amount: 1.0 kWh
      Rationale: Energy required for various mechanical operations such as driving pumps, compressors, cooling systems, and powering the numerous distillation columns used in the separation and purification of propylene from the cracker effluent.
   4. └─ Water, process (make-up)
      Amount: 0.1 kg
      Rationale: Make-up water for steam production (which is crucial for the cracking process), cooling systems, and other general process requirements that are not fully recirculated.
   5. └─ Process chemicals
      Amount: 0.01 kg
      Rationale: Minor chemicals used for feedstock pre-treatment (e.g., desulfurization to protect equipment), product purification (e.g., drying agents, absorbents), or water treatment within the facility.
   6. └─ Catalysts
      Amount: 0.001 kg
      Rationale: Small quantities of catalysts or adsorbent materials specifically used in certain purification or auxiliary processes (e.g., selective hydrogenation, drying) within the overall propylene production train, allocated to the propylene output.
   7. └─ Diesel
      Amount: 0.0375 kg
      Rationale: Fuel for road transport of naphtha feedstock from the crude oil refinery to the naphtha cracking plant. This is estimated for a typical transport distance (e.g., 250 tonne-km for a 16-ton truck, consuming 0.15 kg diesel per tonne-km).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1.668 kg
      Rationale: Total CO2 emissions attributed to this stage: 1) 1.1 kg from the combustion of 0.4 kg natural gas for process heat; 2) 0.45 kg from the upstream electricity generation for 1 kWh electricity (based on a grid mix, e.g., Singapore's gas-heavy grid); and 3) 0.118 kg from the combustion of 0.0375 kg diesel for feedstock transport.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.00501 kg
      Rationale: Methane emissions resulting from incomplete combustion of natural gas (0.005 kg) and diesel (0.00001 kg), along with minor fugitive emissions from equipment leaks during natural gas handling and processing.
   2. └─ Volatile organic compounds, non-methane
      Amount: 0.003 kg
      Rationale: Fugitive emissions from process equipment leaks (e.g., valves, flanges), storage tanks, and minor uncombusted hydrocarbons from the cracking process itself.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.000101 kg
      Rationale: Emissions of nitrous oxide, a potent greenhouse gas, from the high-temperature combustion of natural gas (0.0001 kg) in furnaces and diesel (0.000001 kg) in transport engines.
   2. └─ Sulfur dioxide
      Amount: 0.00201 kg
      Rationale: Emissions from trace sulfur compounds present in natural gas (0.002 kg) and the combustion of low-sulfur diesel (0.00001 kg) fuel.
   3. └─ Nitrogen oxides
      Amount: 0.0055 kg
      Rationale: Formed during high-temperature combustion of natural gas (0.005 kg) and diesel (0.0005 kg) by the reaction of atmospheric nitrogen and oxygen.
   4. └─ Particulate matter (<2.5 um)
      Amount: 0.0001 kg
      Rationale: Fine particulate emissions originating from various combustion processes (e.g., furnaces, diesel engines) and general industrial operations within the facility.

WASTE OUTPUT (1):
   1. └─ Wastewater, chemical oxygen demand (COD)
      Amount: 0.01 kg
      Rationale: Represents the residual organic load in the treated wastewater discharged from the facility, even after undergoing typical industrial wastewater treatment processes.

   └─ Flows to next stage

STAGE 3: POLYPROPYLENE (PP) GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene granulate, virgin
      Amount: 1 kg
      Rationale: The main product of this lifecycle stage, ready for subsequent processing into final products. Modeled for a 1 kg output to allow for scaling to the total project context.

INPUT (8):
   1. └─ Propylene
      Amount: 1.02 kg
      Rationale: Primary monomer feedstock for polypropylene polymerization. This amount accounts for typical conversion efficiency and minor process losses, requiring slightly more than 1 kg of monomer to produce 1 kg of polymer.
   2. └─ Catalyst, polymerization (mix)
      Amount: 0.0005 kg
      Rationale: Essential catalyst system (e.g., Ziegler-Natta or metallocene-based) required to initiate and control the polymerization reaction. Used in very small quantities.
   3. └─ Hydrogen
      Amount: 1e-05 kg
      Rationale: Used as a chain transfer agent to regulate the molecular weight distribution of the polymer during polymerization, controlling the final product properties.
   4. └─ Additives, polymer processing (mix)
      Amount: 0.003 kg
      Rationale: A mixture of stabilizers (e.g., antioxidants, UV stabilizers) and processing aids added to enhance the polypropylene's properties (e.g., thermal stability, durability) and facilitate downstream processing like pelletizing.
   5. └─ Electricity, high voltage
      Amount: 1.5 kWh
      Rationale: Energy required for various mechanical operations, including pumps, compressors, reactor agitation, extrusion, pelletizing, cooling systems, and general plant electrical demands.
   6. └─ Natural gas, high pressure
      Amount: 0.28 kg
      Rationale: Primary fuel for generating process heat and steam, which is crucial for reactor heating, monomer separation from the polymer, drying stages, and other thermal requirements. This amount is equivalent to approximately 10 MJ per kg of PP produced.
   7. └─ Water, process
      Amount: 0.5 kg
      Rationale: Water consumed for various process needs, including cooling loops, steam generation feed, and potentially for scrubbing or washing during the polymerization and post-treatment stages.
   8. └─ Transport, freight, lorry, 16-32 metric ton gross weight
      Amount: 0.102 t*km
      Rationale: Transport of 1.02 kg of propylene monomer feedstock from a typical petrochemical cracking facility to the polypropylene production plant, assuming an average transport distance of 100 km (1.02 kg * 100 km = 0.102 t*km).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1.45 kg
      Rationale: Primary greenhouse gas emissions originating from the combustion of natural gas for process heat and steam, combined with indirect emissions from the consumption of grid electricity (assuming average grid mix emissions of ~0.45 kg CO2/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0015 kg
      Rationale: Includes fugitive emissions of methane from natural gas supply chains and incomplete combustion of natural gas for energy, as well as minor process-related fugitive emissions from the polymerization unit.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.0001 kg
      Rationale: Trace greenhouse gas emissions typically generated from high-temperature combustion of natural gas used for process heat and steam generation.
   2. └─ Propylene
      Amount: 0.005 kg
      Rationale: Fugitive emissions of unreacted propylene monomer to the air during reactor off-gassing, monomer separation, and general handling processes (estimated at approximately 0.5% of the monomer input).
   3. └─ Carbon monoxide, fossil
      Amount: 0.0002 kg
      Rationale: Minor emissions resulting from incomplete combustion of natural gas used for generating process heat and steam.

WASTE OUTPUT (1):
   1. └─ Waste, inert, inorganic
      Amount: 0.0005 kg
      Rationale: Solid waste stream comprising spent catalyst residues and other minor inorganic process wastes that are not recycled and require disposal.

   └─ Flows to next stage

STAGE 4: PLASTIC CUTLERY MANUFACTURING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable plastic cutlery set
      Amount: 1610 kg
      Rationale: Main product output of this stage, representing 230,000 sets as per project assumptions (7g/set * 230,000 sets).

INPUT (7):
   1. └─ Polypropylene (PP), granulate
      Amount: 1695 kg
      Rationale: Primary raw material for plastic cutlery, accounting for approximately 5% material loss (scrap) during processing, which is either recycled internally or becomes waste.
   2. └─ Polyethylene (PE) film
      Amount: 115 kg
      Rationale: Packaging material for individual cutlery sets (estimated 0.5g per set for 230,000 sets).
   3. └─ Paper, bleached
      Amount: 230 kg
      Rationale: Material for paper napkins often included with cutlery sets (estimated 1g per set for 230,000 sets).
   4. └─ Electricity, at grid, Singapore
      Amount: 2900 kWh
      Rationale: Energy for injection molding machines, cooling systems, auxiliary equipment, and plant lighting (estimated 1.8 kWh per kg of finished plastic product).
   5. └─ Water, industrial, cooling
      Amount: 240 kg
      Rationale: Water used for cooling molds and machinery in the injection molding process (estimated 0.15 kg per kg of plastic processed).
   6. └─ Transport, freight, sea, ocean vessel
      Amount: 8475 tkm
      Rationale: Transport of polypropylene pellets from production facilities to the manufacturing plant (assuming 1.695 tonnes over 5000 km by ocean freighter).
   7. └─ Transport, freight, lorry, >16 tonne
      Amount: 511.5 tkm
      Rationale: Road transport of raw materials: 339 tkm for PP pellets (1.695 t * 200 km) and 172.5 tkm for packaging materials (0.345 t * 500 km) to the manufacturing plant.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1296 kg
      Rationale: Emissions from electricity generation (based on Singapore grid mix, ~0.4 kg CO2/kWh for 2900 kWh) and fossil fuel combustion for transport (from total tkm).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 15.86 kg
      Rationale: Fugitive emissions and incomplete combustion from electricity generation (estimated 0.005 kg CH4/kWh for 2900 kWh) and transport fuels (estimated 1% of transport CO2 emissions).
   2. └─ Non-methane volatile organic compounds, fossil
      Amount: 1.61 kg
      Rationale: Minor emissions from the thermal processing of plastics during injection molding (estimated 0.001 kg VOCs per kg of plastic produced).

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.426 kg
      Rationale: Emissions from high-temperature combustion in electricity generation (estimated 0.0001 kg N2O/kWh for 2900 kWh) and transport (estimated 0.1% of transport CO2 emissions).
   2. └─ Sulphur dioxide
      Amount: 5.9 kg
      Rationale: Emissions from fuel combustion in electricity generation (estimated 0.0005 kg SO2/kWh) and transport (estimated 0.0005 kg SO2/tkm for road and ocean freight).
   3. └─ Nitrogen oxides
      Amount: 47.7 kg
      Rationale: Emissions from fuel combustion in electricity generation (estimated 0.001 kg NOx/kWh) and transport (estimated 0.005 kg NOx/tkm for road and ocean freight).
   4. └─ Particulate matter, < 2.5 um (PM2.5)
      Amount: 0.5 kg
      Rationale: Fine particulate matter emissions from combustion processes during electricity generation and transport (estimated based on typical emission factors relative to other pollutants).

WASTE OUTPUT (3):
   1. └─ Wastewater, industrial
      Amount: 120 kg
      Rationale: Discharge of industrial wastewater from cooling systems and general plant operations (estimated 50% of the input industrial water).
   2. └─ Waste plastic, unrecoverable, to landfill
      Amount: 16.95 kg
      Rationale: Plastic scrap and rejects that cannot be re-granulated and reused within the process (estimated 1% of input PP).
   3. └─ Waste, mixed industrial, to landfill
      Amount: 67.25 kg
      Rationale: General industrial waste including discarded raw material packaging and other non-plastic waste (estimated 5% of input packaging materials plus 50 kg general plant waste).

   └─ Flows to next stage

STAGE 5: PACKAGING AND DISTRIBUTION TO SERVICE PROVIDERS (DISPOSABLE PLASTIC CUTLERY)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable plastic cutlery set, at service provider
      Amount: 230000 set
      Rationale: The main product output of this stage, representing the provision of cutlery sets to service providers for 230,000 food delivery orders, as per the functional unit. Total weight of cutlery is 1,610 kg.

INPUT (10):
   1. └─ Cardboard, corrugated, unbleached
      Amount: 115 kg
      Rationale: Used for packaging individual plastic cutlery sets into larger boxes for efficient handling and distribution. Assumed 250g per box, with 460 boxes required for 230,000 sets (500 sets/box).
   2. └─ Polyethylene, LDPE, granulate
      Amount: 6 kg
      Rationale: Used as stretch wrap film to secure pallets of packaged cutlery. Assumed 0.5 kg of film per pallet, with 12 pallets needed (approx. 40 boxes/pallet).
   3. └─ Wood, hard, planed, dry
      Amount: 12 kg
      Rationale: Represents the allocated share of wooden pallets used for transporting the packaged cutlery. Assuming 12 pallets, and a 20 kg pallet with 20 reuses, this accounts for 0.6 kg wood/pallet-use (12 pallets * (20 kg / 20 uses)).
   4. └─ Marine bunker fuel
      Amount: 39.2 kg
      Rationale: Fuel consumed for international sea freight of the packaged cutlery (total ~1,743 kg gross weight) from a manufacturing hub (e.g., China) to Singapore. Based on an average distance of 4,500 km and a consumption rate of 0.005 kg fuel/tkm (1.743 tonnes * 4,500 km * 0.005 kg/tkm).
   5. └─ Diesel, burned in diesel engine
      Amount: 382.5 kg
      Rationale: Fuel consumed for local road distribution within Singapore, from the port/warehouse to various service providers. Assuming a total cumulative travel distance of 1,500 km for trucks to distribute all 1,743 kg of goods (accounting for partial loads and multiple drops) and a consumption rate of 0.255 kg diesel/km for a 16-ton truck.
   6. └─ Electricity, medium voltage, at grid, Singapore
      Amount: 174.3 kWh
      Rationale: Electricity used for warehouse operations in Singapore, including lighting, ventilation, and power for material handling equipment (e.g., electric forklifts). Estimated at 0.1 kWh per kg of distributed goods (1,743 kg * 0.1 kWh/kg).
   7. └─ Waste management, cardboard, for recycling
      Amount: 80.5 kg
      Rationale: Represents the portion of cardboard packaging (70% of 115 kg) assumed to be collected and sent for recycling from the distribution center in Singapore.
   8. └─ Waste management, non-hazardous waste, municipal incineration
      Amount: 34.5 kg
      Rationale: Represents the portion of cardboard packaging (30% of 115 kg) assumed to be incinerated in Singapore, typically for energy recovery, if not recycled.
   9. └─ Waste management, plastic, mixed, for recycling
      Amount: 0.6 kg
      Rationale: Represents the portion of plastic film packaging (10% of 6 kg) assumed to be collected and sent for recycling from the distribution center.
   10. └─ Waste management, non-hazardous waste, municipal incineration
      Amount: 5.4 kg
      Rationale: Represents the portion of plastic film packaging (90% of 6 kg) assumed to be incinerated in Singapore, typically for energy recovery, due to lower recycling rates for mixed plastic films.

CO2 EMISSION 🔥 (3):
   1. └─ Carbon dioxide, fossil
      Amount: 121.52 kg
      Rationale: Direct emissions from the combustion of 39.2 kg of marine bunker fuel for international sea freight (3.1 kg CO2/kg fuel).
   2. └─ Carbon dioxide, fossil
      Amount: 1204.88 kg
      Rationale: Direct emissions from the combustion of 382.5 kg of diesel for local road transport (3.15 kg CO2/kg fuel).
   3. └─ Carbon dioxide, fossil
      Amount: 69.72 kg
      Rationale: Indirect emissions associated with the generation of 174.3 kWh of electricity from Singapore's largely natural gas-based grid mix (0.4 kg CO2/kWh).

METHANE EMISSION (3):
   1. └─ Methane, fossil
      Amount: 0.012 kg
      Rationale: Direct emissions from the combustion of 39.2 kg of marine bunker fuel for international sea freight (0.0003 kg CH4/kg fuel).
   2. └─ Methane, fossil
      Amount: 0.038 kg
      Rationale: Direct emissions from the combustion of 382.5 kg of diesel for local road transport (0.0001 kg CH4/kg fuel).
   3. └─ Methane, fossil
      Amount: 0.00087 kg
      Rationale: Indirect emissions associated with the generation of 174.3 kWh of electricity from Singapore's grid mix (0.000005 kg CH4/kWh).

OTHER EMISSION (7):
   1. └─ Nitrous oxide
      Amount: 0.004 kg
      Rationale: Direct emissions from the combustion of 39.2 kg of marine bunker fuel for international sea freight (0.0001 kg N2O/kg fuel).
   2. └─ Sulphur dioxide
      Amount: 0.588 kg
      Rationale: Direct emissions from the combustion of 39.2 kg of marine bunker fuel for international sea freight, reflecting sulfur content (0.015 kg SO2/kg fuel).
   3. └─ Particulates, < 2.5 um
      Amount: 0.039 kg
      Rationale: Direct particulate matter emissions from the combustion of 39.2 kg of marine bunker fuel (0.001 kg PM2.5/kg fuel).
   4. └─ Nitrous oxide
      Amount: 0.019 kg
      Rationale: Direct emissions from the combustion of 382.5 kg of diesel for local road transport (0.00005 kg N2O/kg fuel).
   5. └─ Nitrogen oxides
      Amount: 7.65 kg
      Rationale: Direct emissions from the combustion of 382.5 kg of diesel for local road transport (0.02 kg NOx/kg fuel).
   6. └─ Particulates, < 2.5 um
      Amount: 0.191 kg
      Rationale: Direct particulate matter emissions from the combustion of 382.5 kg of diesel for local road transport (0.0005 kg PM2.5/kg fuel).
   7. └─ Nitrous oxide
      Amount: 8.7e-05 kg
      Rationale: Indirect emissions associated with the generation of 174.3 kWh of electricity from Singapore's grid mix (0.0000005 kg N2O/kWh).

   └─ Flows to next stage

STAGE 6: USE PHASE (FOOD CONSUMPTION) - DISPOSABLE PLASTIC CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable plastic cutlery set, post-use
      Amount: 1610 kg
      Rationale: The main product output of this lifecycle stage. It represents the plastic cutlery set (fork, spoon, knife, or combination) that has been used by the consumer and is now ready for disposal or end-of-life processing. The amount is derived from the project assumption of 230,000 avoided sets, each weighing an average of 7 grams (230,000 sets * 0.007 kg/set = 1,610 kg).

INPUT (3):
   1. └─ Disposable plastic cutlery set (unused)
      Amount: 1610 kg
      Rationale: This technosphere input represents the cutlery entering this stage from a previous stage (e.g., distribution or food packaging). It is the cutlery in its 'new' state before consumer use, consistent with the total avoided weight.
   2. └─ Gasoline, unleaded
      Amount: 25875 kg
      Rationale: Fuel consumed for the last-mile delivery of the food order, which includes the cutlery, to the consumer in Singapore. Food delivery in Singapore predominantly uses motor scooters. Calculation: Assuming an average delivery distance of 5 km per order (plausible for a compact city-state) and a fuel efficiency of 3 L/100km for a typical motor scooter: Total distance = 230,000 orders * 5 km/order = 1,150,000 km. Total fuel volume = 1,150,000 km * (3 L / 100 km) = 34,500 L. Converting to mass using a gasoline density of 0.75 kg/L = 34,500 L * 0.75 kg/L = 25,875 kg.
   3. └─ Plastic film, PP
      Amount: 230 kg
      Rationale: Many disposable cutlery sets are individually wrapped in thin plastic film (e.g., polypropylene, PP) for hygiene. This wrapper is typically discarded at the point of use along with the cutlery. Assuming an average weight of 1 gram per wrapper: 230,000 sets * 0.001 kg/set = 230 kg. This represents an additional plastic input that becomes waste at the end of this stage.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 80212.5 kg
      Rationale: Emissions resulting from the complete combustion of gasoline during the motor scooter delivery. Calculation: Using a standard emission factor of approximately 3.1 kg CO2 per kg of gasoline completely combusted (25,875 kg gasoline * 3.1 kg CO2/kg gasoline).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 51.75 kg
      Rationale: Emissions of methane due to incomplete combustion of gasoline in motor scooter engines. Calculation: Assuming an emission factor of 0.002 kg CH4 per kg of gasoline (25,875 kg gasoline * 0.002 kg CH4/kg gasoline).

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 2.5875 kg
      Rationale: Emissions of nitrous oxide, a potent greenhouse gas, formed during high-temperature combustion of gasoline in motor scooter engines. Calculation: Assuming an emission factor of 0.0001 kg N2O per kg of gasoline (25,875 kg gasoline * 0.0001 kg N2O/kg gasoline).
   2. └─ Nitrogen oxides
      Amount: 181.125 kg
      Rationale: Emissions of nitrogen oxides (NOx), key air pollutants, from gasoline combustion in motor scooters, contributing to smog and respiratory issues. Calculation: Assuming an emission factor of 0.007 kg NOx per kg of gasoline (25,875 kg gasoline * 0.007 kg NOx/kg gasoline).
   3. └─ Particulates, < 2.5 um
      Amount: 12.9375 kg
      Rationale: Emissions of fine particulate matter (PM2.5), a significant air pollutant with health impacts, from incomplete gasoline combustion in motor scooters. Calculation: Assuming an emission factor of 0.0005 kg PM2.5 per kg of gasoline (25,875 kg gasoline * 0.0005 kg PM2.5/kg gasoline).

   └─ Flows to next stage

STAGE 7: WASTE COLLECTION AND TRANSPORT TO TREATMENT FACILITY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer (transported)
      Amount: 1610 kg
      Rationale: The main output of this stage is the plastic waste that has been successfully collected and transported to a treatment facility. This quantity directly corresponds to the total weight of avoided PP waste from the project context.

INPUT (2):
   1. └─ Diesel, ultra-low sulfur
      Amount: 10.1 kg
      Rationale: Fuel required for a 16-ton truck to transport 1,610 kg of waste over 40 km. Based on a fuel efficiency of ~30 L/100 km for a 16-ton truck, 40 km requires 12 L of diesel. With a density of ~0.84 kg/L, this amounts to 10.1 kg.
   2. └─ Transport, freight, lorry, 16-32 metric ton gross weight / EUR4-6, diesel / RER
      Amount: 40 vkm
      Rationale: This input represents the burden of using a 16-ton lorry for 40 vehicle-kilometers. While the diesel fuel is quantified separately for its direct emissions, this flow often encapsulates the upstream impacts of vehicle manufacturing, maintenance, and infrastructure, as would be standard in a comprehensive LCA database like Ecoinvent. 'vkm' (vehicle-kilometer) is the standard unit.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 31.8 kg
      Rationale: Primary greenhouse gas emission from the combustion of 10.1 kg of diesel fuel. (Approx. 3.15 kg CO2 per kg diesel).

OTHER EMISSION (4):
   1. └─ Nitrogen oxides
      Amount: 0.35 kg
      Rationale: Formed during high-temperature combustion of diesel fuel, contributing to air pollution and smog. (Approx. 0.035 kg NOx per kg diesel).
   2. └─ Nitrous oxide
      Amount: 0.0015 kg
      Rationale: Potent greenhouse gas produced during high-temperature combustion, especially in diesel engines with catalytic converters. (Approx. 0.00015 kg N2O per kg diesel).
   3. └─ Particulate matter, < 2.5 um
      Amount: 0.015 kg
      Rationale: Fine particulate matter emitted from diesel combustion, contributing to air quality issues and respiratory health impacts. (Approx. 0.0015 kg PM2.5 per kg diesel, for modern engines).
   4. └─ Sulfur dioxide
      Amount: 0.0002 kg
      Rationale: Emitted from the combustion of sulfur impurities in diesel fuel. Even with ultra-low sulfur diesel, a trace amount is still released. (Based on 10 ppm sulfur content in diesel).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.004 kg
      Rationale: Minor greenhouse gas emission resulting from incomplete combustion of diesel fuel. (Approx. 0.0004 kg CH4 per kg diesel).

   └─ Flows to next stage

STAGE 8: END-OF-LIFE TREATMENT (INCINERATION) OF PLASTIC WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Treatment of plastic waste by incineration
      Amount: 1610 kg
      Rationale: The service provided by this lifecycle stage is the end-of-life treatment of 1,610 kg of plastic waste (Polypropylene cutlery, as specified in the project context) via incineration. This represents the functional output of this process, indicating the amount of waste successfully treated.

INPUT (4):
   1. └─ Diesel
      Amount: 1.61 kg
      Rationale: Fuel consumption for the transport of 1,610 kg of plastic waste from collection points to the incineration plant. This is based on the given 40 km transport distance via a 16-ton truck and a typical emission factor of 0.025 kg diesel per tonne-kilometer (1.61 tonnes * 40 km * 0.025 kg/tonne-km).
   2. └─ Diesel
      Amount: 8.05 kg
      Rationale: Auxiliary fuel (diesel) required for incinerator startup, flame stabilization, and ensuring optimal combustion conditions. Assumed 0.005 kg diesel consumed per kg of plastic waste processed (1610 kg * 0.005 kg/kg).
   3. └─ Electricity
      Amount: 80.5 kWh
      Rationale: Electricity consumed for the operation of the incineration plant's various systems, including fans, pumps, pollution control equipment, and administrative functions. Assumed 50 kWh per tonne of plastic waste processed (1.61 tonnes * 50 kWh/tonne).
   4. └─ Water
      Amount: 161 kg
      Rationale: Water used in the incineration process for cooling, flue gas scrubbing to remove pollutants, and other general plant operations. Assumed 100 kg (equivalent to 100 liters) per tonne of plastic waste processed (1.61 tonnes * 100 kg/tonne).

CO2 EMISSION 🔥 (3):
   1. └─ Carbon dioxide, fossil
      Amount: 5055.4 kg
      Rationale: Direct CO2 emissions from the complete combustion of the fossil-based Polypropylene (PP) plastic waste. PP (C3H6 repeating unit) has a carbon content of approximately 85.7%. The calculation is 1610 kg PP * (3*12)/(3*12+6*1) (C content) * (44/12) (stoichiometry to CO2) = 1610 kg * 0.857 * 3.667 = 5055.4 kg.
   2. └─ Carbon dioxide, fossil
      Amount: 29.95 kg
      Rationale: CO2 emissions from the combustion of diesel fuel used for waste transport (1.61 kg diesel * 3.1 kg CO2/kg diesel = 4.99 kg) and auxiliary incinerator fuel (8.05 kg diesel * 3.1 kg CO2/kg diesel = 24.96 kg).
   3. └─ Carbon dioxide, fossil
      Amount: 32.86 kg
      Rationale: Indirect CO2 emissions from the generation of electricity consumed by the incineration plant. This is based on Singapore's electricity grid mix emission factor (~0.408 kg CO2/kWh as of 2022) and 80.5 kWh consumed (80.5 kWh * 0.408 kg CO2/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0085 kg
      Rationale: Emissions of methane (CH4), a potent greenhouse gas, from incomplete combustion of plastic waste (approx. 0.005 kg CH4 per tonne waste * 1.61 tonnes = 0.00805 kg) and trace emissions from diesel combustion (approx. 0.00045 kg from 9.66 kg diesel).

OTHER EMISSION (10):
   1. └─ Nitrous oxide
      Amount: 0.0166 kg
      Rationale: Emissions of nitrous oxide (N2O), another potent greenhouse gas, formed during high-temperature combustion of plastic waste (approx. 0.01 kg N2O per tonne waste * 1.61 tonnes = 0.0161 kg) and trace emissions from diesel combustion (approx. 0.00048 kg from 9.66 kg diesel).
   2. └─ Nitrogen oxides
      Amount: 3.32 kg
      Rationale: Emissions of various nitrogen oxides (NOx) resulting from high-temperature combustion of plastic waste (approx. 2 kg NOx per tonne waste * 1.61 tonnes = 3.22 kg) and from diesel combustion (approx. 0.01 kg NOx per kg diesel * 9.66 kg diesel = 0.097 kg).
   3. └─ Sulfur dioxide
      Amount: 0.0097 kg
      Rationale: Emissions of sulfur dioxide (SO2), primarily from the combustion of diesel fuel due to trace sulfur content in the fuel. Calculated from 9.66 kg total diesel * 0.001 kg SO2/kg diesel.
   4. └─ Particulate matter, < 2.5 um
      Amount: 0.0815 kg
      Rationale: Fine particulate matter (PM2.5) emissions from the combustion process of plastic waste (approx. 0.05 kg PM2.5 per tonne waste * 1.61 tonnes = 0.0805 kg) and trace amounts from diesel combustion (approx. 0.0001 kg PM2.5 per kg diesel * 9.66 kg diesel = 0.001 kg).
   5. └─ Dioxins, TEQ
      Amount: 1.61e-09 kg
      Rationale: Trace emissions of highly toxic polychlorinated dibenzo-p-dioxins and dibenzofurans (measured as Toxicity Equivalency, TEQ) from the incineration process. Modern incinerators have very low emissions, estimated at 1 nanogram TEQ per tonne of waste processed (1.61 tonnes * 1e-9 kg/tonne).
   6. └─ Hydrogen chloride
      Amount: 0.0161 kg
      Rationale: Emissions of hydrogen chloride (HCl) which can be formed from trace chlorine content in plastics or other waste components often co-incinerated. Assumed 0.01 kg HCl per tonne of plastic waste processed (1.61 tonnes * 0.01 kg/tonne).
   7. └─ Lead
      Amount: 0.000161 kg
      Rationale: Trace emissions of heavy metals like lead to air, originating from contaminants, pigments, or trace elements in the plastic waste. Assumed 0.0001 kg Lead per tonne of waste processed (1.61 tonnes * 0.0001 kg/tonne).
   8. └─ Cadmium
      Amount: 1.61e-06 kg
      Rationale: Trace emissions of heavy metals like cadmium to air, originating from contaminants or pigments in the plastic waste. Assumed 0.000001 kg Cadmium per tonne of waste processed (1.61 tonnes * 0.000001 kg/tonne).
   9. └─ Mercury
      Amount: 8.1e-07 kg
      Rationale: Trace emissions of heavy metals like mercury to air, originating from contaminants or trace elements in the plastic waste. Assumed 0.0000005 kg Mercury per tonne of waste processed (1.61 tonnes * 0.0000005 kg/tonne).
   10. └─ Ash, bottom, to landfill
      Amount: 32.2 kg
      Rationale: Solid residues (bottom ash) remaining after the incineration of the organic fraction of the waste. Estimated at 2% of the initial plastic waste mass, considering that Polypropylene is highly combustible but may contain inert impurities or traces from other co-incinerated materials (1610 kg * 0.02).

WASTE OUTPUT (2):
   1. └─ Residues, hazardous, to hazardous waste landfill
      Amount: 32.2 kg
      Rationale: Hazardous solid residues, primarily fly ash and Air Pollution Control (APC) residues, which are captured during flue gas treatment to prevent air pollution. These are typically classified as hazardous waste and sent to specialized landfills. Estimated at 2% of the initial plastic waste mass (1610 kg * 0.02).
   2. └─ Wastewater, industrial, treated, to surface water
      Amount: 16.1 kg
      Rationale: Treated wastewater discharged from the incineration plant, typically originating from flue gas scrubbing systems, cooling processes, or floor washing. Assumed 10% of the input water is discharged as treated wastewater after appropriate treatment.

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 8 stages
   • Final product: End-of-Life Treatment (Incineration) of Plastic Waste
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
Available processes (1-8):
1. Raw Material Extraction (Crude Oil) for Polypropylene Production
2. Naphtha & Propylene Production
3. Polypropylene (PP) Granulate Production
4. Plastic Cutlery Manufacturing
5. Packaging and Distribution to Service Providers (Disposable Plastic Cutlery)
6. Use Phase (Food Consumption) - Disposable Plastic Cutlery
7. Waste Collection and Transport to Treatment Facility
8. End-of-Life Treatment (Incineration) of Plastic Waste
Select process to remove (1-8): ✅ Removed process: Raw Material Extraction (Crude Oil) for Polypropylene Production

Enter your choice (1-6): 
Available processes (1-7):
1. Naphtha & Propylene Production
2. Polypropylene (PP) Granulate Production
3. Plastic Cutlery Manufacturing
4. Packaging and Distribution to Service Providers (Disposable Plastic Cutlery)
5. Use Phase (Food Consumption) - Disposable Plastic Cutlery
6. Waste Collection and Transport to Treatment Facility
7. End-of-Life Treatment (Incineration) of Plastic Waste
Select process to remove (1-7): ✅ Removed process: Packaging and Distribution to Service Providers (Disposable Plastic Cutlery)

Enter your choice (1-6): 
Available processes (1-6):
1. Naphtha & Propylene Production
2. Polypropylene (PP) Granulate Production
3. Plastic Cutlery Manufacturing
4. Use Phase (Food Consumption) - Disposable Plastic Cutlery
5. Waste Collection and Transport to Treatment Facility
6. End-of-Life Treatment (Incineration) of Plastic Waste
Select process to remove (1-6): ✅ Removed process: Use Phase (Food Consumption) - Disposable Plastic Cutlery

Enter your choice (1-6): 
Validating recipe structure...
Recipe validation successful!
Ready to proceed with calculation.

================================================================================
FINAL CONFIRMATION - READY FOR LCA CALCULATION
================================================================================
LIFECYCLE MODEL SUMMARY:
   • Total processes: 5
   • Analysis type: Cradle-to-grave
   • Final product: End-of-Life Treatment (Incineration) of Plastic Waste

PROCESSES TO BE CALCULATED:
   1. Naphtha & Propylene Production
      └─ Output: Propylene monomer (1 kg)
   2. Polypropylene (PP) Granulate Production
      └─ Output: Polypropylene granulate, virgin (1 kg)
   3. Plastic Cutlery Manufacturing
      └─ Output: Disposable plastic cutlery set (1610 kg)
   4. Waste Collection and Transport to Treatment Facility
      └─ Output: Plastic waste, post-consumer (transported) (1610 kg)
   5. End-of-Life Treatment (Incineration) of Plastic Waste
      └─ Output: Treatment of plastic waste by incineration (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 55 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Additives, polymer processing (mix)': Found 'Polystyrene, general purpose, at plant' in DB
     - CONTEXT MATCH for 'Ash, bottom, to landfill': Found 'CUTOFF Disposal, fly ash, to unspecified landfill' in DB
     - CONTEXT MATCH for 'Cadmium': Found 'Cadmium, 0.30% in sulfide, Cd 0.18%, Pb, Zn, Ag, In, in ground' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon monoxide, fossil': Found 'Carbon monoxide, fossil' in DB
     - CONTEXT MATCH for 'Catalyst, polymerization (mix)': Found 'Polystyrene, general purpose, at plant' in DB
     - CONTEXT MATCH for 'Catalysts': Found 'Kerosene, at refinery' in DB
     - CONTEXT MATCH for 'Diesel': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Diesel, ultra-low sulfur': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Dioxins, TEQ': Found 'Dioxins, measured as 2,3,7,8-tetrachlorodibenzo-p-dioxin' in DB
     - CONTEXT MATCH for 'Disposable plastic cutlery set': Found 'CUTOFF Plastic band, for packaging' in DB
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB
     - CONTEXT MATCH for 'Electricity, at grid, Singapore': Found 'Electricity, at Grid, SERC, 2008' in DB
     - CONTEXT MATCH for 'Electricity, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Hydrogen': Found 'Hydrogen' in DB
     - CONTEXT MATCH for 'Hydrogen chloride': Found 'Hydrogen chloride' in DB
     - CONTEXT MATCH for 'Lead': Found 'Lead' in DB
     - CONTEXT MATCH for 'Mercury': Found 'Mercury compounds, unspecified' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Naphtha (refinery product)': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds, fossil': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Paper, bleached': Found 'CUTOFF Converted corrugated box, with average bleaching, at plant' in DB
     - CONTEXT MATCH for 'Particulate matter (<2.5 um)': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulate matter, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulate matter, < 2.5 um (PM2.5)': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Plastic waste, post-consumer (transported)': Found 'CUTOFF Recycling, cardboard' in DB
     - CONTEXT MATCH for 'Polyethylene (PE) film': Found 'CUTOFF Polyethylene-film (PE)' in DB
     - CONTEXT MATCH for 'Polypropylene (PP), granulate': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Process chemicals': Found 'Chemicals organic, at plant' in DB
     - CONTEXT MATCH for 'Propylene': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Propylene monomer': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Residues, hazardous, to hazardous waste landfill': Found 'Waste in inert landfill' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 16-32 metric ton gross weight': Found 'Transport, lorry 3.5-16t, fleet average' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 16-32 metric ton gross weight / EUR4-6, diesel / RER': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, >16 tonne': Found 'Transport, lorry 3.5-16t, fleet average' in DB
     - CONTEXT MATCH for 'Transport, freight, sea, ocean vessel': Found 'Transport, ocean freighter, average fuel mix' in DB
     - CONTEXT MATCH for 'Treatment of plastic waste by incineration': Found 'CUTOFF Disposal, solid waste to incineration with energy recovery' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, non-methane': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Waste plastic, unrecoverable, to landfill': Found 'CUTOFF Disposal, chemical waste, unspecified, to residual materials landfill' in DB
     - CONTEXT MATCH for 'Waste, inert, inorganic': Found 'solid waste' in DB
     - CONTEXT MATCH for 'Waste, mixed industrial, to landfill': Found 'Waste, industrial' in DB
     - CONTEXT MATCH for 'Wastewater, chemical oxygen demand (COD)': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Wastewater, industrial': Found 'Treatment, sewage, to wastewater treatment, class 4' in DB
     - CONTEXT MATCH for 'Wastewater, industrial, treated, to surface water': Found 'Wastewater treatment plant; Construction; For underground coal mine' in DB
     - CONTEXT MATCH for 'Water': Found 'Water (fresh water)' in DB
     - CONTEXT MATCH for 'Water, industrial, cooling': Found 'Water, cooling, surface' in DB
     - CONTEXT MATCH for 'Water, process': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Water, process (make-up)': Found 'Water, process, surface' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Naphtha (refinery product)' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Electricity, high voltage' found in DB.
       - [OK] Input flow 'Water, process (make-up)' found in DB.
       - [OK] Input flow 'Process chemicals' found in DB.
       - [OK] Input flow 'Catalysts' found in DB.
       - [OK] Input flow 'Diesel' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, non-methane' found in DB.
       - [OK] Emission flow 'Particulate matter (<2.5 um)' found in DB.
       - [OK] Emission flow 'Wastewater, chemical oxygen demand (COD)' found in DB.
   - Uploading temporary process '[Sim] Naphtha & Propylene Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Propylene' found in DB.
       - [OK] Input flow 'Catalyst, polymerization (mix)' found in DB.
       - [OK] Input flow 'Hydrogen' found in DB.
       - [OK] Input flow 'Additives, polymer processing (mix)' found in DB.
       - [OK] Input flow 'Electricity, high voltage' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
       - [OK] Input flow 'Water, process' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, 16-32 metric ton gross weight' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Propylene' found in DB.
       - [OK] Emission flow 'Carbon monoxide, fossil' found in DB.
       - [OK] Emission flow 'Waste, inert, inorganic' found in DB.
   - Uploading temporary process '[Sim] Polypropylene (PP) Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene (PP), granulate' found in DB.
       - [OK] Input flow 'Polyethylene (PE) film' found in DB.
       - [OK] Input flow 'Paper, bleached' found in DB.
       - [OK] Input flow 'Electricity, at grid, Singapore' found in DB.
       - [OK] Input flow 'Water, industrial, cooling' found in DB.
       - [OK] Input flow 'Transport, freight, sea, ocean vessel' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, >16 tonne' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulate matter, < 2.5 um (PM2.5)' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds, fossil' found in DB.
       - [OK] Emission flow 'Wastewater, industrial' found in DB.
       - [OK] Emission flow 'Waste plastic, unrecoverable, to landfill' found in DB.
       - [OK] Emission flow 'Waste, mixed industrial, to landfill' found in DB.
   - Uploading temporary process '[Sim] Plastic Cutlery Manufacturing'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel, ultra-low sulfur' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, 16-32 metric ton gross weight / EUR4-6, diesel / RER' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Particulate matter, < 2.5 um' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
   - Uploading temporary process '[Sim] Waste Collection and Transport to Treatment Facility'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel' found in DB.
       - [OK] Input flow 'Diesel' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Water' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Particulate matter, < 2.5 um' found in DB.
       - [OK] Emission flow 'Dioxins, TEQ' found in DB.
       - [OK] Emission flow 'Hydrogen chloride' found in DB.
       - [OK] Emission flow 'Lead' found in DB.
       - [OK] Emission flow 'Cadmium' found in DB.
       - [OK] Emission flow 'Mercury' found in DB.
       - [OK] Emission flow 'Ash, bottom, to landfill' found in DB.
       - [OK] Emission flow 'Residues, hazardous, to hazardous waste landfill' found in DB.
       - [OK] Emission flow 'Wastewater, industrial, treated, to surface water' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment (Incineration) of Plastic Waste'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5117.3597 kg CO2-Eq
     - climate change (GTP 100a): 5118.2120 kg CO2-Eq
     - climate change (GWP 100a): 5118.2832 kg CO2-Eq
     - climate change (GWP 20a): 5119.2063 kg CO2-Eq
   -------------------------------------


   --- [Per-Process CO2 (Direct GWP 100a)] ---
     - [Sim] End-of-Life Treatment (Incineration) of Plastic Waste: 5118.2832 kg CO2-Eq
     - electricity production: 0.0000 kg CO2-Eq
     - aluminium production: 0.0000 kg CO2-Eq
   ---------------------------------------

   - Cleaning up 6 temporary objects from server...
