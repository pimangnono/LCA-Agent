--- [HUMAN-IN-THE-LOOP LCA TEST] ---

Initializing agents...
Initializing Semantic Search Engine for LCA Agent...
Semantic Search Engine initialized successfully (PGVector).
Agent 'openLCA_Process_Engineer_Agent' initialized and successfully connected to openLCA.

--- [TEST JOB DEFINITION] ---
{
  "goal": "Test the human-in-the-loop functionality with a simple plastic bottle production scenario.",
  "scope": "Cradle-to-gate analysis of PET bottle production.",
  "functional_unit": "Production of 1 kg of PET bottles.",
  "assumptions": [
    "Production capacity: 1 kg of PET bottles",
    "Virgin PET material used",
    "Standard manufacturing process"
  ]
}
---------------------------

🚀 Starting LCA calculation with human-in-the-loop review...

>> openLCA_Process_Engineer_Agent received calculation request for: 'Test Human-in-the-Loop: Plastic Bottle Production'
   - Step 1a: Brainstorming key lifecycle stages...
   - Step 1b: Analysing each lifecycle stage...
   - Analysing 8 lifecycle stages...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Raw Material Extraction (Crude Oil)",
      "output": {
        "flow_name": "Crude oil",
        "amount": 1000,
        "unit": "kg",
        "rationale": "Main product of the crude oil extraction process. The quantity represents a typical unit for which process data is modeled, and will be scaled later for the 1 kg PET bottle functional unit."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 50,
          "unit": "kg",
          "rationale": "Fuel for heavy machinery, drilling rigs, pumps, generators, and logistics during drilling and extraction operations."
        },
        {
          "flow_name": "Electricity",
          "amount": 200,
          "unit": "kWh",
          "rationale": "Energy for electrical pumps (e.g., submersible, booster), control systems, lighting, and some processing equipment (e.g., de-salters, gas compression)."
        },
        {
          "flow_name": "Natural gas",
          "amount": 10,
          "unit": "kg",
          "rationale": "Used on-site for power generation, heating, or gas-lift operations, often sourced from associated gas or dedicated supply."
        },
        {
          "flow_name": "Water, fresh",
          "amount": 500,
          "unit": "kg",
          "rationale": "Water used in drilling muds, hydraulic fracturing (if applicable), cooling, well stimulation, and potentially for water flooding (enhanced oil recovery) or as process water."
        },
        {
          "flow_name": "Drilling mud chemicals",
          "amount": 2,
          "unit": "kg",
          "rationale": "Chemicals like barite, bentonite, polymers, and lubricants used to formulate drilling fluid, crucial for well construction and stability. Amortized over the lifetime production of the well."
        },
        {
          "flow_name": "Cement",
          "amount": 5,
          "unit": "kg",
          "rationale": "Used for cementing well casings to provide structural integrity and zonal isolation, amortized over the well's lifetime production."
        },
        {
          "flow_name": "Steel, low-alloyed",
          "amount": 20,
          "unit": "kg",
          "rationale": "Material for well casing, tubing, and surface infrastructure, amortized over the well's lifetime production."
        },
        {
          "flow_name": "Chemicals, oilfield",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Various chemicals such as corrosion inhibitors, demulsifiers, scale inhibitors, and biocides used in production and treatment of crude oil and produced water."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 157.5,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 50 kg of diesel fuel (approx. 3.15 kg CO2 per kg diesel) in extraction equipment."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 27.5,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 10 kg of natural gas (approx. 2.75 kg CO2 per kg natural gas) for on-site power or heating."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 100,
          "unit": "kg",
          "rationale": "Indirect emissions from the upstream generation of 200 kWh of electricity (assuming a grid average of 0.5 kg CO2/kWh)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 10,
          "unit": "kg",
          "rationale": "Fugitive or vented emissions of CO2 from the reservoir, or from the flaring of associated gas that is not captured or utilized."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Minor emissions from incomplete combustion of diesel fuel in engines and generators."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 25,
          "unit": "kg",
          "rationale": "Significant fugitive emissions from leaks in wellheads, pipelines, processing equipment, storage tanks, and from venting of associated gas during crude oil extraction. This is a major GHG contributor in the oil and gas sector."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Emissions from the high-temperature combustion of diesel fuel in engines and generators."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Emissions from the high-temperature combustion of natural gas for on-site power or heating."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Emissions from the combustion of diesel fuel, depending on the sulfur content of the fuel."
        },
        {
          "flow_name": "Non-methane volatile organic compounds (NMVOC)",
          "amount": 7,
          "unit": "kg",
          "rationale": "Fugitive emissions of various hydrocarbon compounds (excluding methane) from crude oil and associated gas during extraction, processing, and storage."
        },
        {
          "flow_name": "Hydrocarbons, aliphatic, expressed as C10-C13 (to water)",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Represents dissolved or dispersed hydrocarbons in produced water that may be discharged to the environment after treatment, or from accidental spills."
        },
        {
          "flow_name": "Dissolved salts (to water)",
          "amount": 1,
          "unit": "kg",
          "rationale": "High concentrations of salts in produced water from oil and gas reservoirs, which, even after treatment, can contribute to salinity of receiving water bodies if discharged."
        },
        {
          "flow_name": "Occupation, industrial, permanent",
          "amount": 2.61,
          "unit": "m2*year",
          "rationale": "Represents the long-term occupation of land for well pads, access roads, and processing facilities, amortized per unit of crude oil produced over the well's lifespan."
        },
        {
          "flow_name": "Transformation, industrial, permanent",
          "amount": 0.13,
          "unit": "m2",
          "rationale": "Represents the one-time land-use change for constructing well pads and associated infrastructure, amortized per unit of crude oil produced over the well's lifespan."
        }
      ]
    },
    {
      "name": "Naphtha Production Process",
      "output": {
        "flow_name": "Naphtha, for cracking",
        "amount": 1000,
        "unit": "kg",
        "rationale": "The primary product of this lifecycle stage, destined for use in petrochemical cracking to produce olefins and aromatics."
      },
      "inputs": [
        {
          "flow_name": "Crude oil",
          "amount": 5000,
          "unit": "kg",
          "rationale": "Main raw material for naphtha production, typically processed in an atmospheric distillation unit. Assumed a 20% naphtha yield from crude."
        },
        {
          "flow_name": "Natural gas",
          "amount": 45,
          "unit": "kg",
          "rationale": "Primary fuel source for heating crude oil to distillation temperatures in the refinery furnace."
        },
        {
          "flow_name": "Electricity",
          "amount": 375,
          "unit": "kWh",
          "rationale": "Energy for pumps, compressors, cooling systems, and instrumentation within the crude distillation and naphtha processing units."
        },
        {
          "flow_name": "Water, process",
          "amount": 30000,
          "unit": "kg",
          "rationale": "Industrial water used for cooling towers, steam generation, and general utility within the refinery. This flow implies an upstream water supply and treatment process."
        },
        {
          "flow_name": "Hydrogen",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Consumed in the hydrotreating process (if applied) to remove sulfur and other impurities from naphtha, improving its quality for downstream cracking."
        },
        {
          "flow_name": "Catalyst, hydrotreating",
          "amount": 1,
          "unit": "kg",
          "rationale": "Specific catalysts (e.g., cobalt-molybdenum) used in the hydrotreating unit, consumed or deactivated over time and requiring replacement."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 125,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of natural gas for process heat in the refinery furnaces."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 190,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of purchased grid electricity used in the refinery."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.07,
          "unit": "kg",
          "rationale": "Incomplete combustion and fugitive emissions from natural gas used as fuel."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.75,
          "unit": "kg",
          "rationale": "Indirect emissions associated with electricity generation, particularly from fossil fuel power plants."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1,
          "unit": "kg",
          "rationale": "Fugitive emissions from leaks in valves, flanges, pumps, and other equipment within the refinery during crude oil and product handling."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of natural gas in refinery furnaces."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.038,
          "unit": "kg",
          "rationale": "Indirect emissions associated with electricity generation from power plants."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.56,
          "unit": "kg",
          "rationale": "Indirect emissions associated with electricity generation, primarily from combustion of sulfur-containing fossil fuels (e.g., coal)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.09,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of natural gas in refinery furnaces."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.75,
          "unit": "kg",
          "rationale": "Indirect emissions associated with electricity generation from power plants."
        },
        {
          "flow_name": "Non-methane volatile organic compounds (NMVOC)",
          "amount": 3.5,
          "unit": "kg",
          "rationale": "Fugitive emissions from storage tanks, loading operations, and equipment leaks within the refinery that are not methane."
        },
        {
          "flow_name": "Chemical oxygen demand (COD), effluent",
          "amount": 5,
          "unit": "kg",
          "rationale": "Organic load in the treated wastewater discharged from refinery operations to aquatic environments."
        },
        {
          "flow_name": "Suspended solids, water",
          "amount": 1.5,
          "unit": "kg",
          "rationale": "Residual suspended particulate matter in the treated wastewater discharged from the refinery."
        },
        {
          "flow_name": "Nickel, water",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Trace heavy metal naturally present in crude oil, released in small quantities into wastewater streams from processing."
        },
        {
          "flow_name": "Land occupation, industrial",
          "amount": 0.1,
          "unit": "m2*year",
          "rationale": "Share of land occupied by the refinery infrastructure (processing units, storage, utilities) for the duration of producing 1000 kg of naphtha."
        }
      ]
    },
    {
      "name": "PET Granulate Production",
      "output": {
        "flow_name": "PET granulate, virgin",
        "amount": 1.0,
        "unit": "kg",
        "rationale": "Main product of this lifecycle stage, ready for further processing into preforms/bottles. The functional unit is 1 kg of PET granulate."
      },
      "inputs": [
        {
          "flow_name": "Terephthalic acid (PTA)",
          "amount": 0.87,
          "unit": "kg",
          "rationale": "Primary feedstock for PET production, derived from p-xylene (a petroleum derivative). This amount accounts for stoichiometric requirements, minor excess, and process losses."
        },
        {
          "flow_name": "Monoethylene glycol (MEG)",
          "amount": 0.35,
          "unit": "kg",
          "rationale": "Co-feedstock for PET production, derived from ethylene (a petroleum derivative). This amount accounts for stoichiometric requirements, slight excess for reaction kinetics, and process losses."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 1.5,
          "unit": "kWh",
          "rationale": "Electrical energy required for pumps, agitators, vacuum systems, extruders, cooling, and general factory operations. Typical consumption for virgin PET polymerization and granulation."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Thermal energy source for heating reactors during esterification and polycondensation, as well as for drying raw materials and intermediate products. Roughly equivalent to 10 MJ/kg PET."
        },
        {
          "flow_name": "Antimony trioxide",
          "amount": 0.00025,
          "unit": "kg",
          "rationale": "A common catalyst used to facilitate the polycondensation reaction. Applied at typical concentrations around 250 parts per million (ppm) of the final PET product."
        },
        {
          "flow_name": "Water, process, industrial use",
          "amount": 8.0,
          "unit": "kg",
          "rationale": "Net consumption of water for cooling systems, steam generation, and minor process washes. A significant portion of industrial water use is often recycled, this represents the makeup water."
        },
        {
          "flow_name": "Nitrogen, liquid",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Used to maintain an inert atmosphere within reactors, preventing oxidation of reactants and products during high-temperature polymerization stages."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.56,
          "unit": "kg",
          "rationale": "Direct emissions from the complete combustion of natural gas for process heating. Based on an emission factor of approximately 56.1 kg CO2 per GJ of natural gas (for 10 MJ input)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Minor fugitive emissions from natural gas handling and incomplete combustion during process heating."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Trace emissions characteristic of high-temperature combustion processes."
        },
        {
          "flow_name": "Acetaldehyde",
          "amount": 2e-05,
          "unit": "kg",
          "rationale": "Volatile organic compound (VOC) formed as a byproduct during PET polymerization, particularly at elevated temperatures. Emitted to air; typical amounts range from 5-50 mg/kg PET."
        },
        {
          "flow_name": "Ethylene glycol",
          "amount": 5e-06,
          "unit": "kg",
          "rationale": "Minor fugitive emissions to air of unreacted monoethylene glycol (MEG) or other related volatile organic compounds."
        },
        {
          "flow_name": "Water",
          "amount": 0.18,
          "unit": "kg",
          "rationale": "Water generated as a byproduct of the esterification and polycondensation reactions. A portion of this is released as steam or discharged in treated wastewater, representing a net elementary flow."
        },
        {
          "flow_name": "Chemical oxygen demand (COD)",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Represents the organic pollution load in treated wastewater discharged from the plant, primarily from dissolved unreacted monomers, oligomers, and other organic byproducts."
        },
        {
          "flow_name": "Antimony",
          "amount": 2.5e-06,
          "unit": "kg",
          "rationale": "Trace emissions of antimony compounds to wastewater due to minor catalyst loss or leaching during the process (estimated as 1% of the total antimony catalyst input)."
        }
      ]
    },
    {
      "name": "PET Bottle Manufacturing",
      "output": {
        "flow_name": "Bottle, polyethylene terephthalate",
        "amount": 1.0,
        "unit": "kg",
        "rationale": "The main product output of this lifecycle stage, as per the functional unit."
      },
      "inputs": [
        {
          "flow_name": "Polyethylene terephthalate, virgin",
          "amount": 1.053,
          "unit": "kg",
          "rationale": "Primary raw material (PET resin pellets) required for bottle manufacturing, accounting for a typical 5% material loss during preform injection molding and blow molding processes (e.g., flash, rejected preforms/bottles, not assuming full internal recycling of waste)."
        },
        {
          "flow_name": "Electricity, grid mix",
          "amount": 1.2,
          "unit": "kWh",
          "rationale": "Energy required for melting PET resin, injection molding of preforms, reheating preforms, blow molding, compressed air generation, cooling systems (molds, hydraulics), and general facility operations (lighting, HVAC)."
        },
        {
          "flow_name": "Water, tap",
          "amount": 2.0,
          "unit": "kg",
          "rationale": "Water used primarily for cooling molds, hydraulic systems, and equipment. A portion of this water is consumed or discharged, requiring replenishment."
        },
        {
          "flow_name": "Lubricating oil",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Small amount of lubricants needed for the maintenance and continuous operation of the injection molding and blow molding machinery."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.45,
          "unit": "kg",
          "rationale": "Indirect emissions resulting from the combustion of fossil fuels for grid electricity generation consumed during the manufacturing process. (Based on typical grid mix emission factors, e.g., ~0.4 kg CO2e/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Indirect emissions from grid electricity generation, including fugitive emissions from natural gas extraction and combustion in power plants."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Indirect emissions from high-temperature combustion processes in power plants generating electricity for the grid."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Indirect emissions from electricity generation, particularly from the combustion of coal and oil in the grid mix."
        },
        {
          "flow_name": "Volatile organic compounds, total",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Minor direct emissions of organic compounds released from the heating and processing of PET polymer during molding."
        },
        {
          "flow_name": "Chemical oxygen demand",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Represents potential organic pollutant load in the wastewater discharged from cooling or minor cleaning operations within the plant."
        },
        {
          "flow_name": "Suspended solids, unspecified",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "Represents potential particulate matter discharged in wastewater from cooling or cleaning processes."
        }
      ]
    },
    {
      "name": "PET Bottle Distribution to Retail",
      "output": {
        "flow_name": "Bottle, polyethylene terephthalate, at retailer",
        "amount": 1.0,
        "unit": "kg",
        "rationale": "Represents 1 kg of PET bottles that have successfully completed the distribution phase and are now available for sale at a retail location, ready for the next lifecycle stage (consumption)."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 0.00595,
          "unit": "kg",
          "rationale": "Fuel consumed by heavy-duty lorries to transport 1 kg of PET bottles over an average distribution distance of approximately 300 km from a regional hub or manufacturing plant to a retail store, calculated assuming a typical truck payload and fuel efficiency."
        },
        {
          "flow_name": "Corrugated board box",
          "amount": 0.08,
          "unit": "kg",
          "rationale": "Secondary packaging material (e.g., cardboard boxes, trays) used to protect, consolidate, and facilitate the handling of 1 kg of PET bottles during distribution to retail, estimated as ~8% of the product weight."
        },
        {
          "flow_name": "Electricity, at grid, medium voltage",
          "amount": 0.02,
          "unit": "kWh",
          "rationale": "Energy consumed for general retail operations (lighting, climate control, product display, minimal in-store handling) allocated per kg of product while it is available for sale at the retail location."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.0267,
          "unit": "kg",
          "rationale": "Total fossil carbon dioxide emissions resulting from the combustion of diesel fuel for transport (0.0187 kg) and the generation of electricity for retail operations (0.008 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 2.9e-08,
          "unit": "kg",
          "rationale": "Nitrous oxide emissions generated from the high-temperature combustion of diesel fuel during transport (0.000000009 kg) and from electricity generation (0.00000002 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 3e-09,
          "unit": "kg",
          "rationale": "Methane emissions resulting from the incomplete combustion of diesel fuel during transport."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.00012,
          "unit": "kg",
          "rationale": "Nitrogen oxide emissions, a major air pollutant, generated from the combustion of diesel fuel during transport at high temperatures."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 3e-06,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from the combustion of diesel fuel during transport, contributing to air quality issues."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Sulfur dioxide emissions primarily from electricity generation, depending on the fossil fuel mix used (e.g., coal, oil) in the grid."
        }
      ]
    },
    {
      "name": "PET Bottle Consumer Use Phase",
      "output": {
        "flow_name": "Bottle, polyethylene terephthalate, used",
        "amount": 1,
        "unit": "kg",
        "rationale": "The primary output of the consumer use phase, representing the bottle after its contents have been consumed and it is ready for disposal or recycling. This maintains mass balance with the input 'new' bottle."
      },
      "inputs": [
        {
          "flow_name": "Bottle, polyethylene terephthalate, new",
          "amount": 1,
          "unit": "kg",
          "rationale": "The PET bottle enters the consumer use phase after production. This flow represents the physical product from the previous lifecycle stage."
        },
        {
          "flow_name": "Water, tap",
          "amount": 2.5,
          "unit": "kg",
          "rationale": "Consumers often rinse plastic bottles before recycling or disposal to prevent odors and reduce contamination. Assuming 50 bottles per kg (for a 20g bottle) and 50 ml of water per rinse, this totals 2.5 kg of tap water."
        },
        {
          "flow_name": "Transport, passenger car",
          "amount": 10,
          "unit": "km",
          "rationale": "Represents the average distance travelled by consumers (e.g., from store to home) for acquiring and bringing bottles into their use environment. This is a simplified attribution; for 1 kg (approx. 50 bottles), this assumes an average of 0.2 km of car travel per bottle attributed to the bottle's acquisition."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1.2,
          "unit": "kg",
          "rationale": "Emissions from the combustion of fossil fuels during consumer passenger car transport (estimated at 120 g CO2/km for 10 km)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Trace emissions resulting from incomplete fossil fuel combustion in passenger car engines during consumer transport."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "Trace emissions resulting from high-temperature combustion processes in passenger car engines during consumer transport."
        },
        {
          "flow_name": "Water, wastewater, unspecified",
          "amount": 2.5,
          "unit": "kg",
          "rationale": "The volume of tap water used for rinsing bottles is subsequently discharged as wastewater."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport, municipal plastic",
      "output": {
        "flow_name": "Plastic waste, post-consumer",
        "amount": 1,
        "unit": "kg",
        "rationale": "This is the primary output of this lifecycle stage, representing plastic material collected after its initial use for potential further processing (e.g., recycling, disposal or incineration)."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 0.017,
          "unit": "kg",
          "rationale": "Fuel for waste collection trucks, including collection routes (stop-and-go driving), compaction, and transport to an initial transfer or processing facility. This amount is an estimate of ~17 kg diesel per tonne of collected waste, accounting for inefficiencies."
        },
        {
          "flow_name": "Tires for heavy duty vehicle",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "Material input for the wear and tear of tires on waste collection trucks, which require regular replacement due to mileage and operating conditions. Estimated based on typical tire mass and lifespan relative to waste collected."
        },
        {
          "flow_name": "Lubricating oil",
          "amount": 2e-05,
          "unit": "kg",
          "rationale": "Input for regular maintenance and oil changes in the engines of waste collection vehicles, pro-rated per kg of waste collected."
        },
        {
          "flow_name": "Electricity, market for, medium voltage",
          "amount": 0.005,
          "unit": "kWh",
          "rationale": "Minor electricity consumption for depot lighting, office operations at a waste collection facility, or minimal power for small compactors/equipment at a transfer station associated with the collection process."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.054,
          "unit": "kg",
          "rationale": "Direct greenhouse gas emissions from the complete combustion of diesel fuel in waste collection trucks (0.017 kg diesel * 3.15 kg CO2/kg diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 3.4e-05,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of diesel fuel and potential fugitive emissions during fuel handling in collection vehicles (0.017 kg diesel * 0.002 kg CH4/kg diesel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 3.4e-06,
          "unit": "kg",
          "rationale": "Greenhouse gas emissions generated during high-temperature combustion processes in diesel engines (0.017 kg diesel * 0.0002 kg N2O/kg diesel)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.00085,
          "unit": "kg",
          "rationale": "Air pollutant emissions formed at high temperatures in diesel engine combustion, contributing to smog and acid rain (0.017 kg diesel * 0.05 kg NOx/kg diesel)."
        },
        {
          "flow_name": "Particulate matter, < 2.5 \u00b5m",
          "amount": 8.5e-06,
          "unit": "kg",
          "rationale": "Fine particulate emissions from diesel combustion, impacting air quality and human health (0.017 kg diesel * 0.0005 kg PM2.5/kg diesel)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 1.7e-06,
          "unit": "kg",
          "rationale": "Air pollutant from the combustion of trace sulfur-containing compounds in diesel fuel, even ultra-low sulfur diesel (0.017 kg diesel * 0.0001 kg SO2/kg diesel)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Indirect greenhouse gas emissions resulting from the generation of electricity used in depots/transfer stations, assuming an average electricity grid mix with a fossil fuel component (0.005 kWh * 0.4 kg CO2/kWh)."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment (Landfill) of Plastic Waste",
      "output": {
        "flow_name": "Waste, plastic, to landfill",
        "amount": 1,
        "unit": "kg",
        "rationale": "Represents the ultimate disposal service for 1 kg of plastic waste in a landfill, effectively managing it out of the technosphere. This is the primary service provided by this lifecycle stage."
      },
      "inputs": [
        {
          "flow_name": "Waste, plastic, polyethylene terephthalate (PET)",
          "amount": 1,
          "unit": "kg",
          "rationale": "The specific plastic waste material (PET bottles) entering the landfill for disposal at its end-of-life."
        },
        {
          "flow_name": "Diesel, at refinery",
          "amount": 0.00017,
          "unit": "kg",
          "rationale": "Fuel required for heavy machinery such as compactors, bulldozers, and excavators used for spreading, compacting, and covering waste at the landfill site (based on approx. 0.2 L diesel per tonne of waste)."
        },
        {
          "flow_name": "Electricity, grid mix, low voltage",
          "amount": 0.002,
          "unit": "kWh",
          "rationale": "Electrical energy consumed for auxiliary operations at the landfill, including leachate pumps, site lighting, and administrative facilities (based on approx. 2 kWh per tonne of waste)."
        },
        {
          "flow_name": "Soil, excavated",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Cover material (e.g., soil or alternative daily cover) used to encapsulate waste, control odors, minimize pest attraction, and provide a stable surface, typically around 20% by weight of the landfilled waste."
        },
        {
          "flow_name": "Water, tap, in municipality",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Water used for dust suppression, equipment cleaning, and general site hygiene at the landfill (based on approx. 1 L per tonne of waste)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.00133,
          "unit": "kg",
          "rationale": "Emissions from the combustion of fossil diesel fuel in landfill machinery (0.00017 kg diesel * 3.15 kg CO2/kg diesel) and indirect emissions from the generation of electricity consumed on site (0.002 kWh * 0.4 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 2.6e-08,
          "unit": "kg",
          "rationale": "Fugitive emissions due to incomplete combustion of fossil diesel in landfill machinery (0.00017 kg diesel * 0.00015 kg CH4/kg diesel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 1.2e-08,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes in landfill machinery engines (0.00017 kg diesel * 0.00007 kg N2O/kg diesel)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 8.5e-08,
          "unit": "kg",
          "rationale": "Combustion emissions from diesel-powered landfill machinery (0.00017 kg diesel * 0.0005 kg NOx/kg diesel)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 1.7e-09,
          "unit": "kg",
          "rationale": "Emissions from the combustion of residual sulfur content in diesel fuel used by landfill machinery (0.00017 kg diesel * 0.00001 kg SO2/kg diesel)."
        },
        {
          "flow_name": "Particulates, < 2.5 \u00b5m",
          "amount": 8.5e-09,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from diesel combustion in landfill machinery (0.00017 kg diesel * 0.00005 kg PM2.5/kg diesel)."
        },
        {
          "flow_name": "Land transformation, for landfill",
          "amount": 1e-06,
          "unit": "m2",
          "rationale": "Represents the permanent change in land use (e.g., from agricultural to industrial/waste disposal) required for the disposal of 1 kg of waste in a landfill."
        },
        {
          "flow_name": "Mixture of heavy metals, to groundwater",
          "amount": 1e-09,
          "unit": "kg",
          "rationale": "Represents potential trace leaching of heavy metals (e.g., from pigments or stabilizers) from the plastic or co-disposed waste into groundwater over the long term, despite modern landfill liner systems."
        },
        {
          "flow_name": "Organic pollutants, unspecified, to groundwater",
          "amount": 5e-09,
          "unit": "kg",
          "rationale": "Represents potential trace leaching of organic compounds (e.g., plasticizers, degradation products, or other organic matter) from the plastic or co-disposed waste into groundwater."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment (Landfill) of Plastic Waste"
}
---------------------------------------


🔄 HUMAN-IN-THE-LOOP REVIEW ENABLED

============================================================
HUMAN-IN-THE-LOOP REVIEW: Test Human-in-the-Loop: Plastic Bottle Production
============================================================

====================================================================================================
LIFECYCLE MODEL OVERVIEW - CRADLE TO GRAVE
====================================================================================================
Total Processes: 8
Final Product: End-of-Life Treatment (Landfill) of Plastic Waste
====================================================================================================

STAGE 1: RAW MATERIAL EXTRACTION (CRUDE OIL)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil
      Amount: 1000 kg
      Rationale: Main product of the crude oil extraction process. The quantity represents a typical unit for which process data is modeled, and will be scaled later for the 1 kg PET bottle functional unit.

INPUT (8):
   1. └─ Diesel
      Amount: 50 kg
      Rationale: Fuel for heavy machinery, drilling rigs, pumps, generators, and logistics during drilling and extraction operations.
   2. └─ Electricity
      Amount: 200 kWh
      Rationale: Energy for electrical pumps (e.g., submersible, booster), control systems, lighting, and some processing equipment (e.g., de-salters, gas compression).
   3. └─ Natural gas
      Amount: 10 kg
      Rationale: Used on-site for power generation, heating, or gas-lift operations, often sourced from associated gas or dedicated supply.
   4. └─ Water, fresh
      Amount: 500 kg
      Rationale: Water used in drilling muds, hydraulic fracturing (if applicable), cooling, well stimulation, and potentially for water flooding (enhanced oil recovery) or as process water.
   5. └─ Drilling mud chemicals
      Amount: 2 kg
      Rationale: Chemicals like barite, bentonite, polymers, and lubricants used to formulate drilling fluid, crucial for well construction and stability. Amortized over the lifetime production of the well.
   6. └─ Cement
      Amount: 5 kg
      Rationale: Used for cementing well casings to provide structural integrity and zonal isolation, amortized over the well's lifetime production.
   7. └─ Steel, low-alloyed
      Amount: 20 kg
      Rationale: Material for well casing, tubing, and surface infrastructure, amortized over the well's lifetime production.
   8. └─ Chemicals, oilfield
      Amount: 0.5 kg
      Rationale: Various chemicals such as corrosion inhibitors, demulsifiers, scale inhibitors, and biocides used in production and treatment of crude oil and produced water.

CO2 EMISSION 🔥 (4):
   1. └─ Carbon dioxide, fossil
      Amount: 157.5 kg
      Rationale: Direct emissions from the combustion of 50 kg of diesel fuel (approx. 3.15 kg CO2 per kg diesel) in extraction equipment.
   2. └─ Carbon dioxide, fossil
      Amount: 27.5 kg
      Rationale: Direct emissions from the combustion of 10 kg of natural gas (approx. 2.75 kg CO2 per kg natural gas) for on-site power or heating.
   3. └─ Carbon dioxide, fossil
      Amount: 100 kg
      Rationale: Indirect emissions from the upstream generation of 200 kWh of electricity (assuming a grid average of 0.5 kg CO2/kWh).
   4. └─ Carbon dioxide, fossil
      Amount: 10 kg
      Rationale: Fugitive or vented emissions of CO2 from the reservoir, or from the flaring of associated gas that is not captured or utilized.

METHANE EMISSION (3):
   1. └─ Methane, fossil
      Amount: 0.1 kg
      Rationale: Minor emissions from incomplete combustion of diesel fuel in engines and generators.
   2. └─ Methane, fossil
      Amount: 25 kg
      Rationale: Significant fugitive emissions from leaks in wellheads, pipelines, processing equipment, storage tanks, and from venting of associated gas during crude oil extraction. This is a major GHG contributor in the oil and gas sector.
   3. └─ Non-methane volatile organic compounds (NMVOC)
      Amount: 7 kg
      Rationale: Fugitive emissions of various hydrocarbon compounds (excluding methane) from crude oil and associated gas during extraction, processing, and storage.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.005 kg
      Rationale: Emissions from the high-temperature combustion of diesel fuel in engines and generators.
   2. └─ Nitrous oxide
      Amount: 0.0005 kg
      Rationale: Emissions from the high-temperature combustion of natural gas for on-site power or heating.
   3. └─ Sulphur dioxide
      Amount: 0.05 kg
      Rationale: Emissions from the combustion of diesel fuel, depending on the sulfur content of the fuel.
   4. └─ Occupation, industrial, permanent
      Amount: 2.61 m2*year
      Rationale: Represents the long-term occupation of land for well pads, access roads, and processing facilities, amortized per unit of crude oil produced over the well's lifespan.
   5. └─ Transformation, industrial, permanent
      Amount: 0.13 m2
      Rationale: Represents the one-time land-use change for constructing well pads and associated infrastructure, amortized per unit of crude oil produced over the well's lifespan.

WATER EMISSION (2):
   1. └─ Hydrocarbons, aliphatic, expressed as C10-C13 (to water)
      Amount: 0.01 kg
      Rationale: Represents dissolved or dispersed hydrocarbons in produced water that may be discharged to the environment after treatment, or from accidental spills.
   2. └─ Dissolved salts (to water)
      Amount: 1 kg
      Rationale: High concentrations of salts in produced water from oil and gas reservoirs, which, even after treatment, can contribute to salinity of receiving water bodies if discharged.

   └─ Flows to next stage

STAGE 2: NAPHTHA PRODUCTION PROCESS
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Naphtha, for cracking
      Amount: 1000 kg
      Rationale: The primary product of this lifecycle stage, destined for use in petrochemical cracking to produce olefins and aromatics.

INPUT (6):
   1. └─ Crude oil
      Amount: 5000 kg
      Rationale: Main raw material for naphtha production, typically processed in an atmospheric distillation unit. Assumed a 20% naphtha yield from crude.
   2. └─ Natural gas
      Amount: 45 kg
      Rationale: Primary fuel source for heating crude oil to distillation temperatures in the refinery furnace.
   3. └─ Electricity
      Amount: 375 kWh
      Rationale: Energy for pumps, compressors, cooling systems, and instrumentation within the crude distillation and naphtha processing units.
   4. └─ Water, process
      Amount: 30000 kg
      Rationale: Industrial water used for cooling towers, steam generation, and general utility within the refinery. This flow implies an upstream water supply and treatment process.
   5. └─ Hydrogen
      Amount: 0.2 kg
      Rationale: Consumed in the hydrotreating process (if applied) to remove sulfur and other impurities from naphtha, improving its quality for downstream cracking.
   6. └─ Catalyst, hydrotreating
      Amount: 1 kg
      Rationale: Specific catalysts (e.g., cobalt-molybdenum) used in the hydrotreating unit, consumed or deactivated over time and requiring replacement.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 125 kg
      Rationale: Direct emissions from the combustion of natural gas for process heat in the refinery furnaces.
   2. └─ Carbon dioxide, fossil
      Amount: 190 kg
      Rationale: Indirect emissions associated with the generation of purchased grid electricity used in the refinery.

METHANE EMISSION (4):
   1. └─ Methane, fossil
      Amount: 0.07 kg
      Rationale: Incomplete combustion and fugitive emissions from natural gas used as fuel.
   2. └─ Methane, fossil
      Amount: 0.75 kg
      Rationale: Indirect emissions associated with electricity generation, particularly from fossil fuel power plants.
   3. └─ Methane, fossil
      Amount: 1 kg
      Rationale: Fugitive emissions from leaks in valves, flanges, pumps, and other equipment within the refinery during crude oil and product handling.
   4. └─ Non-methane volatile organic compounds (NMVOC)
      Amount: 3.5 kg
      Rationale: Fugitive emissions from storage tanks, loading operations, and equipment leaks within the refinery that are not methane.

OTHER EMISSION (7):
   1. └─ Nitrous oxide
      Amount: 0.005 kg
      Rationale: Emissions from high-temperature combustion of natural gas in refinery furnaces.
   2. └─ Nitrous oxide
      Amount: 0.038 kg
      Rationale: Indirect emissions associated with electricity generation from power plants.
   3. └─ Sulfur dioxide
      Amount: 0.56 kg
      Rationale: Indirect emissions associated with electricity generation, primarily from combustion of sulfur-containing fossil fuels (e.g., coal).
   4. └─ Nitrogen oxides
      Amount: 0.09 kg
      Rationale: Emissions from high-temperature combustion of natural gas in refinery furnaces.
   5. └─ Nitrogen oxides
      Amount: 0.75 kg
      Rationale: Indirect emissions associated with electricity generation from power plants.
   6. └─ Chemical oxygen demand (COD), effluent
      Amount: 5 kg
      Rationale: Organic load in the treated wastewater discharged from refinery operations to aquatic environments.
   7. └─ Land occupation, industrial
      Amount: 0.1 m2*year
      Rationale: Share of land occupied by the refinery infrastructure (processing units, storage, utilities) for the duration of producing 1000 kg of naphtha.

WATER EMISSION (2):
   1. └─ Suspended solids, water
      Amount: 1.5 kg
      Rationale: Residual suspended particulate matter in the treated wastewater discharged from the refinery.
   2. └─ Nickel, water
      Amount: 0.001 kg
      Rationale: Trace heavy metal naturally present in crude oil, released in small quantities into wastewater streams from processing.

   └─ Flows to next stage

STAGE 3: PET GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ PET granulate, virgin
      Amount: 1.0 kg
      Rationale: Main product of this lifecycle stage, ready for further processing into preforms/bottles. The functional unit is 1 kg of PET granulate.

INPUT (7):
   1. └─ Terephthalic acid (PTA)
      Amount: 0.87 kg
      Rationale: Primary feedstock for PET production, derived from p-xylene (a petroleum derivative). This amount accounts for stoichiometric requirements, minor excess, and process losses.
   2. └─ Monoethylene glycol (MEG)
      Amount: 0.35 kg
      Rationale: Co-feedstock for PET production, derived from ethylene (a petroleum derivative). This amount accounts for stoichiometric requirements, slight excess for reaction kinetics, and process losses.
   3. └─ Electricity, high voltage
      Amount: 1.5 kWh
      Rationale: Electrical energy required for pumps, agitators, vacuum systems, extruders, cooling, and general factory operations. Typical consumption for virgin PET polymerization and granulation.
   4. └─ Natural gas, high pressure
      Amount: 0.2 kg
      Rationale: Thermal energy source for heating reactors during esterification and polycondensation, as well as for drying raw materials and intermediate products. Roughly equivalent to 10 MJ/kg PET.
   5. └─ Antimony trioxide
      Amount: 0.00025 kg
      Rationale: A common catalyst used to facilitate the polycondensation reaction. Applied at typical concentrations around 250 parts per million (ppm) of the final PET product.
   6. └─ Water, process, industrial use
      Amount: 8.0 kg
      Rationale: Net consumption of water for cooling systems, steam generation, and minor process washes. A significant portion of industrial water use is often recycled, this represents the makeup water.
   7. └─ Nitrogen, liquid
      Amount: 0.1 kg
      Rationale: Used to maintain an inert atmosphere within reactors, preventing oxidation of reactants and products during high-temperature polymerization stages.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.56 kg
      Rationale: Direct emissions from the complete combustion of natural gas for process heating. Based on an emission factor of approximately 56.1 kg CO2 per GJ of natural gas (for 10 MJ input).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.001 kg
      Rationale: Minor fugitive emissions from natural gas handling and incomplete combustion during process heating.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.0001 kg
      Rationale: Trace emissions characteristic of high-temperature combustion processes.
   2. └─ Acetaldehyde
      Amount: 2e-05 kg
      Rationale: Volatile organic compound (VOC) formed as a byproduct during PET polymerization, particularly at elevated temperatures. Emitted to air; typical amounts range from 5-50 mg/kg PET.
   3. └─ Ethylene glycol
      Amount: 5e-06 kg
      Rationale: Minor fugitive emissions to air of unreacted monoethylene glycol (MEG) or other related volatile organic compounds.
   4. └─ Chemical oxygen demand (COD)
      Amount: 0.01 kg
      Rationale: Represents the organic pollution load in treated wastewater discharged from the plant, primarily from dissolved unreacted monomers, oligomers, and other organic byproducts.
   5. └─ Antimony
      Amount: 2.5e-06 kg
      Rationale: Trace emissions of antimony compounds to wastewater due to minor catalyst loss or leaching during the process (estimated as 1% of the total antimony catalyst input).

WATER EMISSION (1):
   1. └─ Water
      Amount: 0.18 kg
      Rationale: Water generated as a byproduct of the esterification and polycondensation reactions. A portion of this is released as steam or discharged in treated wastewater, representing a net elementary flow.

   └─ Flows to next stage

STAGE 4: PET BOTTLE MANUFACTURING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Bottle, polyethylene terephthalate
      Amount: 1.0 kg
      Rationale: The main product output of this lifecycle stage, as per the functional unit.

INPUT (4):
   1. └─ Polyethylene terephthalate, virgin
      Amount: 1.053 kg
      Rationale: Primary raw material (PET resin pellets) required for bottle manufacturing, accounting for a typical 5% material loss during preform injection molding and blow molding processes (e.g., flash, rejected preforms/bottles, not assuming full internal recycling of waste).
   2. └─ Electricity, grid mix
      Amount: 1.2 kWh
      Rationale: Energy required for melting PET resin, injection molding of preforms, reheating preforms, blow molding, compressed air generation, cooling systems (molds, hydraulics), and general facility operations (lighting, HVAC).
   3. └─ Water, tap
      Amount: 2.0 kg
      Rationale: Water used primarily for cooling molds, hydraulic systems, and equipment. A portion of this water is consumed or discharged, requiring replenishment.
   4. └─ Lubricating oil
      Amount: 0.001 kg
      Rationale: Small amount of lubricants needed for the maintenance and continuous operation of the injection molding and blow molding machinery.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.45 kg
      Rationale: Indirect emissions resulting from the combustion of fossil fuels for grid electricity generation consumed during the manufacturing process. (Based on typical grid mix emission factors, e.g., ~0.4 kg CO2e/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.002 kg
      Rationale: Indirect emissions from grid electricity generation, including fugitive emissions from natural gas extraction and combustion in power plants.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.0001 kg
      Rationale: Indirect emissions from high-temperature combustion processes in power plants generating electricity for the grid.
   2. └─ Sulphur dioxide
      Amount: 0.001 kg
      Rationale: Indirect emissions from electricity generation, particularly from the combustion of coal and oil in the grid mix.
   3. └─ Volatile organic compounds, total
      Amount: 0.0005 kg
      Rationale: Minor direct emissions of organic compounds released from the heating and processing of PET polymer during molding.
   4. └─ Chemical oxygen demand
      Amount: 0.0001 kg
      Rationale: Represents potential organic pollutant load in the wastewater discharged from cooling or minor cleaning operations within the plant.
   5. └─ Suspended solids, unspecified
      Amount: 5e-05 kg
      Rationale: Represents potential particulate matter discharged in wastewater from cooling or cleaning processes.

   └─ Flows to next stage

STAGE 5: PET BOTTLE DISTRIBUTION TO RETAIL
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Bottle, polyethylene terephthalate, at retailer
      Amount: 1.0 kg
      Rationale: Represents 1 kg of PET bottles that have successfully completed the distribution phase and are now available for sale at a retail location, ready for the next lifecycle stage (consumption).

INPUT (3):
   1. └─ Diesel
      Amount: 0.00595 kg
      Rationale: Fuel consumed by heavy-duty lorries to transport 1 kg of PET bottles over an average distribution distance of approximately 300 km from a regional hub or manufacturing plant to a retail store, calculated assuming a typical truck payload and fuel efficiency.
   2. └─ Corrugated board box
      Amount: 0.08 kg
      Rationale: Secondary packaging material (e.g., cardboard boxes, trays) used to protect, consolidate, and facilitate the handling of 1 kg of PET bottles during distribution to retail, estimated as ~8% of the product weight.
   3. └─ Electricity, at grid, medium voltage
      Amount: 0.02 kWh
      Rationale: Energy consumed for general retail operations (lighting, climate control, product display, minimal in-store handling) allocated per kg of product while it is available for sale at the retail location.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.0267 kg
      Rationale: Total fossil carbon dioxide emissions resulting from the combustion of diesel fuel for transport (0.0187 kg) and the generation of electricity for retail operations (0.008 kg).

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 2.9e-08 kg
      Rationale: Nitrous oxide emissions generated from the high-temperature combustion of diesel fuel during transport (0.000000009 kg) and from electricity generation (0.00000002 kg).
   2. └─ Nitrogen oxides
      Amount: 0.00012 kg
      Rationale: Nitrogen oxide emissions, a major air pollutant, generated from the combustion of diesel fuel during transport at high temperatures.
   3. └─ Particulates, < 2.5 um
      Amount: 3e-06 kg
      Rationale: Fine particulate matter emissions from the combustion of diesel fuel during transport, contributing to air quality issues.
   4. └─ Sulfur dioxide
      Amount: 1e-05 kg
      Rationale: Sulfur dioxide emissions primarily from electricity generation, depending on the fossil fuel mix used (e.g., coal, oil) in the grid.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 3e-09 kg
      Rationale: Methane emissions resulting from the incomplete combustion of diesel fuel during transport.

   └─ Flows to next stage

STAGE 6: PET BOTTLE CONSUMER USE PHASE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Bottle, polyethylene terephthalate, used
      Amount: 1 kg
      Rationale: The primary output of the consumer use phase, representing the bottle after its contents have been consumed and it is ready for disposal or recycling. This maintains mass balance with the input 'new' bottle.

INPUT (3):
   1. └─ Bottle, polyethylene terephthalate, new
      Amount: 1 kg
      Rationale: The PET bottle enters the consumer use phase after production. This flow represents the physical product from the previous lifecycle stage.
   2. └─ Water, tap
      Amount: 2.5 kg
      Rationale: Consumers often rinse plastic bottles before recycling or disposal to prevent odors and reduce contamination. Assuming 50 bottles per kg (for a 20g bottle) and 50 ml of water per rinse, this totals 2.5 kg of tap water.
   3. └─ Transport, passenger car
      Amount: 10 km
      Rationale: Represents the average distance travelled by consumers (e.g., from store to home) for acquiring and bringing bottles into their use environment. This is a simplified attribution; for 1 kg (approx. 50 bottles), this assumes an average of 0.2 km of car travel per bottle attributed to the bottle's acquisition.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1.2 kg
      Rationale: Emissions from the combustion of fossil fuels during consumer passenger car transport (estimated at 120 g CO2/km for 10 km).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0005 kg
      Rationale: Trace emissions resulting from incomplete fossil fuel combustion in passenger car engines during consumer transport.

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 0.0002 kg
      Rationale: Trace emissions resulting from high-temperature combustion processes in passenger car engines during consumer transport.

WASTE OUTPUT (1):
   1. └─ Water, wastewater, unspecified
      Amount: 2.5 kg
      Rationale: The volume of tap water used for rinsing bottles is subsequently discharged as wastewater.

   └─ Flows to next stage

STAGE 7: WASTE COLLECTION AND TRANSPORT, MUNICIPAL PLASTIC
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer
      Amount: 1 kg
      Rationale: This is the primary output of this lifecycle stage, representing plastic material collected after its initial use for potential further processing (e.g., recycling, disposal or incineration).

INPUT (4):
   1. └─ Diesel
      Amount: 0.017 kg
      Rationale: Fuel for waste collection trucks, including collection routes (stop-and-go driving), compaction, and transport to an initial transfer or processing facility. This amount is an estimate of ~17 kg diesel per tonne of collected waste, accounting for inefficiencies.
   2. └─ Tires for heavy duty vehicle
      Amount: 5e-05 kg
      Rationale: Material input for the wear and tear of tires on waste collection trucks, which require regular replacement due to mileage and operating conditions. Estimated based on typical tire mass and lifespan relative to waste collected.
   3. └─ Lubricating oil
      Amount: 2e-05 kg
      Rationale: Input for regular maintenance and oil changes in the engines of waste collection vehicles, pro-rated per kg of waste collected.
   4. └─ Electricity, market for, medium voltage
      Amount: 0.005 kWh
      Rationale: Minor electricity consumption for depot lighting, office operations at a waste collection facility, or minimal power for small compactors/equipment at a transfer station associated with the collection process.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 0.054 kg
      Rationale: Direct greenhouse gas emissions from the complete combustion of diesel fuel in waste collection trucks (0.017 kg diesel * 3.15 kg CO2/kg diesel).
   2. └─ Carbon dioxide, fossil
      Amount: 0.002 kg
      Rationale: Indirect greenhouse gas emissions resulting from the generation of electricity used in depots/transfer stations, assuming an average electricity grid mix with a fossil fuel component (0.005 kWh * 0.4 kg CO2/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 3.4e-05 kg
      Rationale: Emissions from incomplete combustion of diesel fuel and potential fugitive emissions during fuel handling in collection vehicles (0.017 kg diesel * 0.002 kg CH4/kg diesel).

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 3.4e-06 kg
      Rationale: Greenhouse gas emissions generated during high-temperature combustion processes in diesel engines (0.017 kg diesel * 0.0002 kg N2O/kg diesel).
   2. └─ Nitrogen oxides
      Amount: 0.00085 kg
      Rationale: Air pollutant emissions formed at high temperatures in diesel engine combustion, contributing to smog and acid rain (0.017 kg diesel * 0.05 kg NOx/kg diesel).
   3. └─ Particulate matter, < 2.5 µm
      Amount: 8.5e-06 kg
      Rationale: Fine particulate emissions from diesel combustion, impacting air quality and human health (0.017 kg diesel * 0.0005 kg PM2.5/kg diesel).
   4. └─ Sulfur dioxide
      Amount: 1.7e-06 kg
      Rationale: Air pollutant from the combustion of trace sulfur-containing compounds in diesel fuel, even ultra-low sulfur diesel (0.017 kg diesel * 0.0001 kg SO2/kg diesel).

   └─ Flows to next stage

STAGE 8: END-OF-LIFE TREATMENT (LANDFILL) OF PLASTIC WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Waste, plastic, to landfill
      Amount: 1 kg
      Rationale: Represents the ultimate disposal service for 1 kg of plastic waste in a landfill, effectively managing it out of the technosphere. This is the primary service provided by this lifecycle stage.

INPUT (5):
   1. └─ Waste, plastic, polyethylene terephthalate (PET)
      Amount: 1 kg
      Rationale: The specific plastic waste material (PET bottles) entering the landfill for disposal at its end-of-life.
   2. └─ Diesel, at refinery
      Amount: 0.00017 kg
      Rationale: Fuel required for heavy machinery such as compactors, bulldozers, and excavators used for spreading, compacting, and covering waste at the landfill site (based on approx. 0.2 L diesel per tonne of waste).
   3. └─ Electricity, grid mix, low voltage
      Amount: 0.002 kWh
      Rationale: Electrical energy consumed for auxiliary operations at the landfill, including leachate pumps, site lighting, and administrative facilities (based on approx. 2 kWh per tonne of waste).
   4. └─ Soil, excavated
      Amount: 0.2 kg
      Rationale: Cover material (e.g., soil or alternative daily cover) used to encapsulate waste, control odors, minimize pest attraction, and provide a stable surface, typically around 20% by weight of the landfilled waste.
   5. └─ Water, tap, in municipality
      Amount: 0.001 kg
      Rationale: Water used for dust suppression, equipment cleaning, and general site hygiene at the landfill (based on approx. 1 L per tonne of waste).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.00133 kg
      Rationale: Emissions from the combustion of fossil diesel fuel in landfill machinery (0.00017 kg diesel * 3.15 kg CO2/kg diesel) and indirect emissions from the generation of electricity consumed on site (0.002 kWh * 0.4 kg CO2/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 2.6e-08 kg
      Rationale: Fugitive emissions due to incomplete combustion of fossil diesel in landfill machinery (0.00017 kg diesel * 0.00015 kg CH4/kg diesel).

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 1.2e-08 kg
      Rationale: Emissions from high-temperature combustion processes in landfill machinery engines (0.00017 kg diesel * 0.00007 kg N2O/kg diesel).
   2. └─ Nitrogen oxides
      Amount: 8.5e-08 kg
      Rationale: Combustion emissions from diesel-powered landfill machinery (0.00017 kg diesel * 0.0005 kg NOx/kg diesel).
   3. └─ Sulfur dioxide
      Amount: 1.7e-09 kg
      Rationale: Emissions from the combustion of residual sulfur content in diesel fuel used by landfill machinery (0.00017 kg diesel * 0.00001 kg SO2/kg diesel).
   4. └─ Particulates, < 2.5 µm
      Amount: 8.5e-09 kg
      Rationale: Fine particulate matter emissions from diesel combustion in landfill machinery (0.00017 kg diesel * 0.00005 kg PM2.5/kg diesel).
   5. └─ Land transformation, for landfill
      Amount: 1e-06 m2
      Rationale: Represents the permanent change in land use (e.g., from agricultural to industrial/waste disposal) required for the disposal of 1 kg of waste in a landfill.

WATER EMISSION (2):
   1. └─ Mixture of heavy metals, to groundwater
      Amount: 1e-09 kg
      Rationale: Represents potential trace leaching of heavy metals (e.g., from pigments or stabilizers) from the plastic or co-disposed waste into groundwater over the long term, despite modern landfill liner systems.
   2. └─ Organic pollutants, unspecified, to groundwater
      Amount: 5e-09 kg
      Rationale: Represents potential trace leaching of organic compounds (e.g., plasticizers, degradation products, or other organic matter) from the plastic or co-disposed waste into groundwater.

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 8 stages
   • Final product: End-of-Life Treatment (Landfill) of Plastic Waste
   • All flows categorized: Products, Inputs, Emissions, Waste
====================================================================================================

====================================================================================================
EDITING INSTRUCTIONS
====================================================================================================
You can now edit the lifecycle model above. Here's how:

TEXT EDITOR MODE:
   • A text editor will open with the recipe in JSON format
   • Edit any values you want to change
   • Save the file and close the editor when done
   • The system will validate your changes automatically

TIP: You can edit:
   • Process names and descriptions
   • Flow amounts and units
   • Add or remove flows
   • Change flow names and rationales

Press Enter to open the editor...

Opening recipe editor (nano)...
EDITING GUIDE:
   • Process names: Change the 'name' field for each process
   • Flow amounts: Modify the 'amount' values
   • Flow units: Change 'unit' values (kg, kWh, MJ, etc.)
   • Flow names: Edit 'flow_name' for better descriptions
   • Rationales: Update 'rationale' explanations
   • Add flows: Copy existing flow structures and modify
   • Remove flows: Delete unwanted flow entries

File: /var/folders/n0/mdnxslfd579691sjy6zymgdh0000gp/T/tmph0ib750d.json
TIP: Save the file (Ctrl+S) and close the editor when finished
WARNING: Don't change the JSON structure - only edit the values!

🔍 Validating your changes...
✅ Recipe validation successful!
📊 Your changes have been accepted.

================================================================================
FINAL CONFIRMATION - READY FOR LCA CALCULATION
================================================================================
LIFECYCLE MODEL SUMMARY:
   • Total processes: 8
   • Analysis type: Cradle-to-grave
   • Final product: End-of-Life Treatment (Landfill) of Plastic Waste

PROCESSES TO BE CALCULATED:
   1. Raw Material Extraction (Crude Oil)
      └─ Output: Crude oil (1000 kg)
   2. Naphtha Production Process
      └─ Output: Naphtha, for cracking (1000 kg)
   3. PET Granulate Production
      └─ Output: PET granulate, virgin (1.0 kg)
   4. PET Bottle Manufacturing
      └─ Output: Bottle, polyethylene terephthalate (1.0 kg)
   5. PET Bottle Distribution to Retail
      └─ Output: Bottle, polyethylene terephthalate, at retailer (1.0 kg)
   6. PET Bottle Consumer Use Phase
      └─ Output: Bottle, polyethylene terephthalate, used (1 kg)
   7. Waste Collection and Transport, municipal plastic
      └─ Output: Plastic waste, post-consumer (1 kg)
   8. End-of-Life Treatment (Landfill) of Plastic Waste
      └─ Output: Waste, plastic, to landfill (1 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 71 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Acetaldehyde': Found 'Acetaldehyde' in DB
     - CONTEXT MATCH for 'Antimony': Found 'Antimony compounds' in DB
     - CONTEXT MATCH for 'Antimony trioxide': Found 'Antimony compounds' in DB
     - CONTEXT MATCH for 'Bottle, polyethylene terephthalate': Found 'Polyethylene terephthalate, resin, at plant' in DB
     - CONTEXT MATCH for 'Bottle, polyethylene terephthalate, at retailer': Found 'Polyethylene terephthalate, resin, at plant' in DB
     - CONTEXT MATCH for 'Bottle, polyethylene terephthalate, new': Found 'Polyethylene terephthalate, resin, at plant' in DB
     - CONTEXT MATCH for 'Bottle, polyethylene terephthalate, used': Found 'Polyethylene terephthalate, resin, at plant' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Catalyst, hydrotreating': Found 'Liquefied petroleum gas, at refinery' in DB
     - CONTEXT MATCH for 'Cement': Found 'Portland cement, at plant' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD)': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD), effluent': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Chemicals, oilfield': Found 'Lubricating oil, at plant' in DB
     - CONTEXT MATCH for 'Corrugated board box': Found 'CUTOFF Corrugated cardboard' in DB
     - CONTEXT MATCH for 'Crude oil': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Diesel': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Diesel, at refinery': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Dissolved salts (to water)': Found 'Inorganic salts and acids, unspecified' in DB
     - CONTEXT MATCH for 'Drilling mud chemicals': Found 'Blasthole drill; Manufacture; For surface coal mine, at plant' in DB
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB
     - CONTEXT MATCH for 'Electricity, at grid, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, grid mix': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, grid mix, low voltage': Found 'Electricity, low voltage, certified electricity, at grid' in DB
     - CONTEXT MATCH for 'Electricity, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, market for, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Ethylene glycol': Found 'Ethylene glycol, at plant ' in DB
     - CONTEXT MATCH for 'Hydrocarbons, aliphatic, expressed as C10-C13 (to water)': Found 'Hydrocarbons, aliphatic, unsaturated' in DB
     - CONTEXT MATCH for 'Hydrogen': Found 'Hydrogen' in DB
     - CONTEXT MATCH for 'Land occupation, industrial': Found 'Occupation, industrial area' in DB
     - CONTEXT MATCH for 'Land transformation, for landfill': Found 'Transformation, from dump site, residual material landfill' in DB
     - CONTEXT MATCH for 'Lubricating oil': Found 'Lubricating oil, at plant' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Mixture of heavy metals, to groundwater': Found 'Heavy metals, unspecified' in DB
     - CONTEXT MATCH for 'Monoethylene glycol (MEG)': Found 'CUTOFF Propylene Glycol, liquid, at plant' in DB
     - CONTEXT MATCH for 'Naphtha, for cracking': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nickel, water': Found 'Nickel' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrogen, liquid': Found 'Nitrogen' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds (NMVOC)': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Occupation, industrial, permanent': Found 'Occupation, industrial area' in DB
     - CONTEXT MATCH for 'Organic pollutants, unspecified, to groundwater': Found 'Organic substances, unspecified' in DB
     - CONTEXT MATCH for 'PET granulate, virgin': Found 'piglets; deep pit manure mgmt; at farm' in DB
     - CONTEXT MATCH for 'Particulate matter, < 2.5 µm': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 µm': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Plastic waste, post-consumer': Found 'Mixed recyclables, at collection, commercial' in DB
     - CONTEXT MATCH for 'Polyethylene terephthalate, virgin': Found 'Polyethylene terephthalate, resin, at plant' in DB
     - CONTEXT MATCH for 'Soil, excavated': Found 'Soil, unspecified' in DB
     - CONTEXT MATCH for 'Steel, low-alloyed': Found 'Steel, low-alloyed, at plant' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Suspended solids, unspecified': Found 'Suspended solids, unspecified' in DB
     - CONTEXT MATCH for 'Suspended solids, water': Found 'Suspended solids, unspecified' in DB
     - CONTEXT MATCH for 'Terephthalic acid (PTA)': Found 'CUTOFF Purified terephthalic acid, at plant' in DB
     - CONTEXT MATCH for 'Tires for heavy duty vehicle': Found 'CUTOFF Tire derived fuel' in DB
     - CONTEXT MATCH for 'Transformation, industrial, permanent': Found 'Transformation, from industrial area' in DB
     - CONTEXT MATCH for 'Transport, passenger car': Found 'Transport, passenger car, gasoline powered' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, total': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Waste, plastic, polyethylene terephthalate (PET)': Found 'Polyethylene terephthalate, resin, at plant' in DB
     - CONTEXT MATCH for 'Waste, plastic, to landfill': Found 'Waste in inert landfill' in DB
     - CONTEXT MATCH for 'Water': Found 'Water (fresh water)' in DB
     - CONTEXT MATCH for 'Water, fresh': Found 'Water, fresh' in DB
     - CONTEXT MATCH for 'Water, process': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Water, process, industrial use': Found 'Water use and quality; Production mix, from surface coal mine' in DB
     - CONTEXT MATCH for 'Water, tap': Found 'Tap water, at user' in DB
     - CONTEXT MATCH for 'Water, tap, in municipality': Found 'Tap water, at user' in DB
     - CONTEXT MATCH for 'Water, wastewater, unspecified': Found 'Water, waste' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Water, fresh' found in DB.
       - [OK] Input flow 'Drilling mud chemicals' found in DB.
       - [OK] Input flow 'Cement' found in DB.
       - [OK] Input flow 'Steel, low-alloyed' found in DB.
       - [OK] Input flow 'Chemicals, oilfield' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds (NMVOC)' found in DB.
       - [OK] Emission flow 'Hydrocarbons, aliphatic, expressed as C10-C13 (to water)' found in DB.
       - [OK] Emission flow 'Dissolved salts (to water)' found in DB.
       - [OK] Emission flow 'Occupation, industrial, permanent' found in DB.
       - [OK] Emission flow 'Transformation, industrial, permanent' found in DB.
   - Uploading temporary process '[Sim] Raw Material Extraction (Crude Oil)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Crude oil' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Water, process' found in DB.
       - [OK] Input flow 'Hydrogen' found in DB.
       - [OK] Input flow 'Catalyst, hydrotreating' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds (NMVOC)' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD), effluent' found in DB.
       - [OK] Emission flow 'Suspended solids, water' found in DB.
       - [OK] Emission flow 'Nickel, water' found in DB.
       - [OK] Emission flow 'Land occupation, industrial' found in DB.
   - Uploading temporary process '[Sim] Naphtha Production Process'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Terephthalic acid (PTA)' found in DB.
       - [OK] Input flow 'Monoethylene glycol (MEG)' found in DB.
       - [OK] Input flow 'Electricity, high voltage' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
       - [OK] Input flow 'Antimony trioxide' found in DB.
       - [OK] Input flow 'Water, process, industrial use' found in DB.
       - [OK] Input flow 'Nitrogen, liquid' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Acetaldehyde' found in DB.
       - [OK] Emission flow 'Ethylene glycol' found in DB.
       - [OK] Emission flow 'Water' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD)' found in DB.
       - [OK] Emission flow 'Antimony' found in DB.
   - Uploading temporary process '[Sim] PET Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polyethylene terephthalate, virgin' found in DB.
       - [OK] Input flow 'Electricity, grid mix' found in DB.
       - [OK] Input flow 'Water, tap' found in DB.
       - [OK] Input flow 'Lubricating oil' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, total' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand' found in DB.
       - [OK] Emission flow 'Suspended solids, unspecified' found in DB.
   - Uploading temporary process '[Sim] PET Bottle Manufacturing'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel' found in DB.
       - [OK] Input flow 'Corrugated board box' found in DB.
       - [OK] Input flow 'Electricity, at grid, medium voltage' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
   - Uploading temporary process '[Sim] PET Bottle Distribution to Retail'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Bottle, polyethylene terephthalate, new' found in DB.
       - [OK] Input flow 'Water, tap' found in DB.
       - [OK] Input flow 'Transport, passenger car' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Water, wastewater, unspecified' found in DB.
   - Uploading temporary process '[Sim] PET Bottle Consumer Use Phase'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel' found in DB.
       - [OK] Input flow 'Tires for heavy duty vehicle' found in DB.
       - [OK] Input flow 'Lubricating oil' found in DB.
       - [OK] Input flow 'Electricity, market for, medium voltage' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulate matter, < 2.5 µm' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
   - Uploading temporary process '[Sim] Waste Collection and Transport, municipal plastic'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Waste, plastic, polyethylene terephthalate (PET)' found in DB.
       - [OK] Input flow 'Diesel, at refinery' found in DB.
       - [OK] Input flow 'Electricity, grid mix, low voltage' found in DB.
       - [OK] Input flow 'Soil, excavated' found in DB.
       - [OK] Input flow 'Water, tap, in municipality' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 µm' found in DB.
       - [OK] Emission flow 'Land transformation, for landfill' found in DB.
       - [OK] Emission flow 'Mixture of heavy metals, to groundwater' found in DB.
       - [OK] Emission flow 'Organic pollutants, unspecified, to groundwater' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment (Landfill) of Plastic Waste'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): -17569.3528 kg CO2-Eq
     - climate change (GTP 100a): -14007.6075 kg CO2-Eq
     - climate change (GWP 100a): -15441.4189 kg CO2-Eq
     - climate change (GWP 20a): -18860.3906 kg CO2-Eq
   -------------------------------------

   - Cleaning up 9 temporary objects from server...

--- [FINAL RESULTS] ---
Project: Test Human-in-the-Loop: Plastic Bottle Production
Process Used: End-of-Life Treatment (Landfill) of Plastic Waste
Total CO2e: -15441.42 kg CO2e
Data Source: openLCA/default
------------------------
