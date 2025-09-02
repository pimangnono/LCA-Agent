--- [HUMAN-IN-THE-LOOP LCA TEST] ---

Initializing agents...
Initializing Semantic Search Engine for LCA Agent...
Semantic Search Engine initialized successfully (PGVector).
Agent 'openLCA_Process_Engineer_Agent' initialized and successfully connected to openLCA.

--- [TEST JOB DEFINITION] ---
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
---------------------------

🚀 Starting LCA calculation with human-in-the-loop review...

>> openLCA_Process_Engineer_Agent received calculation request for: 'Avoided Lifecycle of Disposable Plastic Cutlery'
   - Step 1a: Brainstorming key lifecycle stages...
   - Step 1b: Analysing each lifecycle stage...
   - Analysing 8 lifecycle stages...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Raw Material Extraction (Crude Oil & Natural Gas)",
      "output": {
        "flow_name": "Crude oil and natural gas, at wellhead",
        "amount": 1000,
        "unit": "kg",
        "rationale": "Represents the combined primary feedstock extracted from the earth. This mixture is the starting point for refining into naphtha or separating Natural Gas Liquids (NGLs), which are precursors for polypropylene production. The amount of 1000 kg is a reference flow for this process."
      },
      "inputs": [
        {
          "flow_name": "Electricity, grid mix",
          "amount": 214,
          "unit": "kWh",
          "rationale": "Powers electric pumps (e.g., pumpjacks), control systems, separation equipment, and on-site facilities. This represents the portion of energy demand not met by on-site fuel combustion."
        },
        {
          "flow_name": "Natural gas, for on-site energy use",
          "amount": 33,
          "unit": "kg",
          "rationale": "Represents a portion of the co-extracted natural gas that is combusted on-site in engines or turbines to generate power and heat for extraction and preliminary processing operations."
        },
        {
          "flow_name": "Water, unspecified source",
          "amount": 500,
          "unit": "kg",
          "rationale": "Net consumption of water for operations such as drilling, well stimulation (e.g., hydraulic fracturing), and enhanced oil recovery (EOR) via waterflooding."
        },
        {
          "flow_name": "Chemicals, for oil and gas extraction",
          "amount": 1.5,
          "unit": "kg",
          "rationale": "Represents a composite of various chemicals used in the extraction process, including drilling mud components (barite, bentonite), corrosion inhibitors, and demulsifiers."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 96,
          "unit": "kg",
          "rationale": "Combined direct emissions from the combustion of natural gas for on-site energy generation (approx. 86 kg) and the flaring of non-utilized associated gas (approx. 10 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 3,
          "unit": "kg",
          "rationale": "Fugitive emissions (leaks) from valves, pipelines, and storage tanks, as well as intentional venting and incomplete combustion during flaring. Methane is a potent greenhouse gas."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "Byproduct of high-temperature combustion of natural gas in on-site engines and generators. Although a small amount, it has a very high global warming potential."
        },
        {
          "flow_name": "Hydrocarbons, unspecified, to water",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Represents residual oil and dissolved hydrocarbons in treated 'produced water' (water co-extracted with oil and gas) that is discharged into the surrounding environment."
        },
        {
          "flow_name": "Land use, occupation",
          "amount": 0.5,
          "unit": "m2*a",
          "rationale": "Represents the land area occupied by the well pad, access roads, pipelines, and associated infrastructure for the duration of one year, allocated to this amount of production."
        }
      ]
    },
    {
      "name": "Naphtha Steam Cracking for Propylene Production",
      "output": {
        "flow_name": "Propylene monomer",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product of this stage, serving as the direct precursor for polypropylene (PP) polymerization. The amount is equivalent to the total mass of avoided PP cutlery."
      },
      "inputs": [
        {
          "flow_name": "Naphtha",
          "amount": 10063,
          "unit": "kg",
          "rationale": "Primary hydrocarbon feedstock for the steam cracking process. Propylene yield from naphtha is typically 15-20%; a 16% yield is assumed here (1610 / 0.16)."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 2750,
          "unit": "kg",
          "rationale": "Primary fuel for the high-temperature (800-850\u00b0C) cracking furnaces used to thermally break down naphtha into smaller molecules like propylene."
        },
        {
          "flow_name": "Electricity, grid mix",
          "amount": 3300,
          "unit": "kWh",
          "rationale": "Powers pumps, large-scale compressors for gas handling, and energy-intensive cryogenic distillation columns used for product separation and purification."
        },
        {
          "flow_name": "Process steam",
          "amount": 4025,
          "unit": "kg",
          "rationale": "Injected with naphtha to lower hydrocarbon partial pressure, which minimizes coke formation on the cracking tubes and improves process efficiency. A steam-to-hydrocarbon ratio of 0.4 is assumed."
        },
        {
          "flow_name": "Water, process",
          "amount": 32200,
          "unit": "kg",
          "rationale": "Required for cooling towers (to manage waste heat from cracking and quenching), steam generation, and general plant operations."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "to_compartment": "air",
          "amount": 7562.5,
          "unit": "kg",
          "rationale": "Direct emission from the complete combustion of natural gas fuel in cracking furnaces. Calculated based on the stoichiometric conversion of methane to CO2 (approx. 2.75 kg CO2 per kg of natural gas)."
        },
        {
          "flow_name": "Methane, fossil",
          "to_compartment": "air",
          "amount": 0.69,
          "unit": "kg",
          "rationale": "Represents methane slip from incomplete combustion and fugitive emissions from natural gas handling. Based on a standard emission factor for industrial furnaces."
        },
        {
          "flow_name": "Nitrous oxide",
          "to_compartment": "air",
          "amount": 0.014,
          "unit": "kg",
          "rationale": "A potent greenhouse gas formed as a byproduct during high-temperature combustion of natural gas in the presence of atmospheric nitrogen."
        },
        {
          "flow_name": "Nitrogen oxides",
          "to_compartment": "air",
          "amount": 6.88,
          "unit": "kg",
          "rationale": "Air pollutant (NOx) formed during the high-temperature combustion of fuel in the cracking furnaces; a key contributor to smog and acid rain."
        },
        {
          "flow_name": "Hydrocarbons, non-methane volatile organic compounds, unspecified",
          "to_compartment": "air",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Fugitive emissions of various hydrocarbons (including propylene) from equipment leaks in pipes, valves, pumps, and connectors throughout the plant."
        },
        {
          "flow_name": "Chemical oxygen demand (COD)",
          "to_compartment": "water",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Represents the organic pollutant load in the treated wastewater discharged from the facility, originating from process water contamination."
        }
      ]
    },
    {
      "name": "Polypropylene (PP) Resin Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1000,
        "unit": "kg",
        "rationale": "Main product of the polymerization process, serving as the reference flow for this lifecycle stage. This is the raw material for manufacturing plastic products."
      },
      "inputs": [
        {
          "flow_name": "Propylene",
          "amount": 1015,
          "unit": "kg",
          "rationale": "Primary chemical feedstock (monomer) for the polymerization reaction. An amount greater than the output is required to account for process losses and non-100% conversion efficiency."
        },
        {
          "flow_name": "Electricity",
          "amount": 1500,
          "unit": "kWh",
          "rationale": "Energy required for operating machinery such as compressors, pumps, reactors, and the final extrusion/pelletizing equipment. This is a significant energy input in polymer manufacturing."
        },
        {
          "flow_name": "Natural gas",
          "amount": 62.5,
          "unit": "kg",
          "rationale": "Fuel for generating process heat (steam) required to maintain reaction temperatures, for distillation, and for drying the polymer powder before pelletizing."
        },
        {
          "flow_name": "Process water",
          "amount": 2000,
          "unit": "kg",
          "rationale": "Used primarily for non-contact cooling in heat exchangers and reactor jackets. A small portion may be used for steam generation."
        },
        {
          "flow_name": "Hydrogen",
          "amount": 0.3,
          "unit": "kg",
          "rationale": "Used as a chain transfer agent to control the molecular weight and melt flow index (MFI) of the resulting polypropylene polymer."
        },
        {
          "flow_name": "Catalyst system (e.g., Ziegler-Natta)",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Specialized chemical required to initiate and control the polymerization of propylene monomers. Used in very small quantities but is essential for the process."
        },
        {
          "flow_name": "Additives (stabilizers, antioxidants)",
          "amount": 2,
          "unit": "kg",
          "rationale": "Chemicals blended with the polymer melt before pelletizing to enhance properties like thermal stability, UV resistance, and processability of the final resin."
        },
        {
          "flow_name": "Nitrogen",
          "amount": 5,
          "unit": "kg",
          "rationale": "Used as an inert gas to purge reactors and vessels, preventing explosive mixtures of propylene and air."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 172,
          "unit": "kg",
          "rationale": "Direct emission from the on-site combustion of natural gas used to generate process heat and steam."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane (NMVOC)",
          "amount": 1.5,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted propylene monomer and other light hydrocarbons from vents, seals, and process losses."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Fugitive emissions from natural gas supply lines and incomplete combustion of natural gas fuel."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Byproduct of high-temperature combustion of natural gas in boilers and heaters for process heat."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "A minor greenhouse gas emission from the high-temperature combustion of natural gas."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Emission from the combustion of trace sulfur compounds present in the natural gas fuel."
        },
        {
          "flow_name": "Chemical Oxygen Demand (COD)",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Represents organic pollutants discharged to water from process wastewater streams after treatment."
        },
        {
          "flow_name": "Waste, inert, to landfill",
          "amount": 10,
          "unit": "kg",
          "rationale": "Represents solid waste generated during production, including off-spec polymer, filter dust, and other process residues disposed of in a landfill."
        }
      ]
    },
    {
      "name": "Cutlery Set Manufacturing (Injection Molding & Packaging)",
      "output": {
        "flow_name": "Cutlery set, polypropylene, packaged",
        "amount": 1725,
        "unit": "kg",
        "rationale": "The final packaged product ready for distribution. Represents 230,000 sets. Amount is the sum of net polypropylene in the cutlery (1,610 kg) and the LDPE film wrapper (115 kg)."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene resin, virgin",
          "amount": 1660,
          "unit": "kg",
          "rationale": "Primary raw material for the cutlery. Includes a 3% material loss rate (e.g., sprues, runners, defects) during the injection molding process, calculated as 1,610 kg / (1 - 0.03)."
        },
        {
          "flow_name": "Low-density polyethylene film",
          "amount": 117,
          "unit": "kg",
          "rationale": "Material for the individual wrapper for each cutlery set. Assumes a 0.5g wrapper per set, plus a 2% loss rate during the packaging process."
        },
        {
          "flow_name": "Electricity, grid mix, medium voltage",
          "amount": 7400,
          "unit": "kWh",
          "rationale": "Energy for the injection molding machine (heating, injection, cooling), auxiliary equipment, and the packaging line. Based on an industry average of 15 MJ/kg of processed polymer (1777 kg total) and converted to kWh (1 kWh = 3.6 MJ)."
        },
        {
          "flow_name": "Water, process, industrial",
          "amount": 3.55,
          "unit": "m3",
          "rationale": "Water used for mold cooling. Assumes a modern, efficient closed-loop system with a consumption rate of 2 liters per kg of processed polymer."
        },
        {
          "flow_name": "Lubricating oil",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Ancillary input for machinery maintenance and lubrication, allocated across the production run."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2960,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of 7400 kWh of electricity. Based on the Singapore grid mix emission factor (approx. 0.4 kg CO2/kWh), which is predominantly natural gas."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0148,
          "unit": "kg",
          "rationale": "Indirect emissions from incomplete combustion and fugitive releases during electricity generation. Based on a typical emission factor for a natural gas power plant (approx. 0.002 g/kWh)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0074,
          "unit": "kg",
          "rationale": "Indirect emissions from high-temperature combustion during electricity generation. Based on a typical emission factor for a natural gas power plant (approx. 0.001 g/kWh)."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 0.332,
          "unit": "kg",
          "rationale": "Direct process emissions from the heating and melting of polypropylene resin. Based on an emission factor of 0.2 grams per kg of processed PP."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.018,
          "unit": "kg",
          "rationale": "Fine particulate matter generated from material handling and processing steps. Based on an estimated emission factor of 0.01 grams per kg of total polymer processed."
        },
        {
          "flow_name": "Waste, plastic, polypropylene",
          "amount": 50,
          "unit": "kg",
          "rationale": "Solid waste generated from the injection molding process (sprues, runners, start-up scrap, and defective parts). This is the difference between the PP input (1,660 kg) and the PP in the final product (1,610 kg)."
        },
        {
          "flow_name": "Waste, plastic, polyethylene",
          "amount": 2,
          "unit": "kg",
          "rationale": "Solid waste from the packaging process, such as film offcuts. This is the difference between the LDPE input (117 kg) and the LDPE in the final packaging (115 kg)."
        },
        {
          "flow_name": "Waste, lubricating oil",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Used lubricating oil that is disposed of after use in machinery maintenance."
        }
      ]
    },
    {
      "name": "Distribution of Polypropylene Cutlery to Food Vendor",
      "output": {
        "flow_name": "Cutlery set, polypropylene, at food vendor",
        "amount": 230000,
        "unit": "sets",
        "rationale": "The functional unit of 230,000 cutlery sets delivered and made available at the point of use (food vendor), which is the final output of this lifecycle stage."
      },
      "inputs": [
        {
          "flow_name": "Cutlery set, polypropylene, packaged for distribution",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The mass of the primary product entering this lifecycle stage from the manufacturing/packaging stage, as defined in the project scope."
        },
        {
          "flow_name": "Transport, freight, lorry 3.5-7.5 metric ton, EURO5",
          "amount": 104.4,
          "unit": "tkm",
          "rationale": "Represents the service of transporting 1.74 tonnes (1610 kg cutlery + 130 kg estimated secondary cardboard packaging) over a typical urban distribution distance of 60 km to reach various food vendors."
        },
        {
          "flow_name": "Electricity, medium voltage, market for, SG",
          "amount": 26.1,
          "unit": "kWh",
          "rationale": "Energy consumed for warehouse operations (lighting, material handling, climate control) for the total mass of goods, based on a plausible estimate of 15 kWh per tonne of throughput."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 15.66,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of diesel fuel during truck transport, calculated based on the transport distance and load (104.4 tkm)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00021,
          "unit": "kg",
          "rationale": "Direct emission from incomplete combustion of diesel fuel during truck transport (104.4 tkm)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00031,
          "unit": "kg",
          "rationale": "Direct emission from high-temperature combustion of diesel fuel in the truck engine (104.4 tkm)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.00011,
          "unit": "kg",
          "rationale": "Direct emission of fine particulate matter from diesel combustion during transport, a key air pollutant."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 10.44,
          "unit": "kg",
          "rationale": "Indirect emission from the generation of 26.1 kWh of electricity from Singapore's natural gas-dominant grid to power warehouse operations."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00026,
          "unit": "kg",
          "rationale": "Indirect emission (including upstream leakage and incomplete combustion) from generating 26.1 kWh of electricity from Singapore's natural gas-dominant grid."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00013,
          "unit": "kg",
          "rationale": "Indirect emission from the high-temperature combustion of natural gas for generating 26.1 kWh of electricity in Singapore."
        }
      ]
    },
    {
      "name": "Use Phase and End-of-Life Transport for Polypropylene Cutlery",
      "output": {
        "flow_name": "Cutlery set, polypropylene, post-consumer",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Represents the total mass of 230,000 used cutlery sets, now classified as municipal solid waste at the point of collection, before transport to a disposal facility."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, lorry 16-32 metric ton, EURO5",
          "amount": 64.4,
          "unit": "t*km",
          "rationale": "Represents the transport of the 1,610 kg (1.61 tonnes) of post-consumer cutlery waste over the assumed 40 km distance to a waste management facility. The amount is calculated as 1.61 t * 40 km."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 6.118,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of diesel fuel in the 16-ton truck used for waste collection and transport. Calculated based on a typical emission factor of 95 g CO2/tkm for a EURO5 lorry."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00032,
          "unit": "kg",
          "rationale": "Emission from incomplete combustion of diesel in the transport truck. Based on a standard emission factor of ~0.005 g CH4/tkm for EURO5 heavy-duty vehicles."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00026,
          "unit": "kg",
          "rationale": "Emission from high-temperature diesel combustion in the transport truck's engine. Based on a standard emission factor of ~0.004 g N2O/tkm for EURO5 heavy-duty vehicles."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.0966,
          "unit": "kg",
          "rationale": "Key air pollutant (NOx) from diesel combustion in the transport truck, contributing to smog and acid rain. Calculated from an emission factor of ~1.5 g NOx/tkm."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.00064,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from the diesel truck exhaust, a significant health concern. Calculated from a low emission factor of ~0.01 g/tkm, representative of a EURO5 engine with a diesel particulate filter (DPF)."
        }
      ]
    },
    {
      "name": "Waste Collection & Transport to EoL Facility",
      "output": {
        "flow_name": "Plastic waste, post-consumer, at EoL facility",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The functional output of this process: 1,610 kg of post-consumer plastic waste collected from consumers and delivered to the designated end-of-life treatment or disposal site."
      },
      "inputs": [
        {
          "flow_name": "Diesel, burned in freight truck",
          "amount": 6.8,
          "unit": "kg",
          "rationale": "Fuel consumed by a 16-ton truck to transport 1,610 kg of waste over 40 km. This is based on a scientifically plausible fuel efficiency of 20 L/100km for a moderately loaded truck and a diesel density of 0.85 kg/L."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 21.42,
          "unit": "kg",
          "rationale": "Direct emission from the complete combustion of 6.8 kg of diesel fuel. Calculated using a standard emission factor of approximately 3.15 kg CO2 per kg of diesel."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.08,
          "unit": "kg",
          "rationale": "A major air pollutant category (NOx) formed during high-temperature diesel combustion, contributing to smog and acid rain. Based on a representative emission rate of 2 g/km for a modern EURO V-compliant truck."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0017,
          "unit": "kg",
          "rationale": "Result of incomplete combustion of diesel fuel in the truck's engine. Based on a standard emission factor of 0.25 g/kg of consumed diesel fuel."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0014,
          "unit": "kg",
          "rationale": "A potent greenhouse gas and by-product of high-temperature combustion in the diesel engine. Based on an emission factor of 0.2 g/kg of consumed diesel fuel."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0004,
          "unit": "kg",
          "rationale": "Fine particulate matter (PM2.5) emitted from diesel combustion, with significant human health impacts. Calculated using an emission factor of 0.01 g/km, representative of a modern truck with a diesel particulate filter."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment: Incineration of Polypropylene",
      "output": {
        "flow_name": "Waste, plastic, incinerated",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Represents the primary service of this process: the complete thermal treatment of 1,610 kg of polypropylene waste."
      },
      "inputs": [
        {
          "flow_name": "Waste, polypropylene, post-consumer",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The physical input of plastic cutlery waste entering the Waste-to-Energy (WtE) facility."
        },
        {
          "flow_name": "Electricity, medium voltage, Singapore grid mix",
          "amount": -4231,
          "unit": "kWh",
          "rationale": "Represents the net electricity generated and fed to the grid, avoiding production from other sources. Calculated based on the Lower Heating Value of PP (43 MJ/kg) and a modern WtE plant electrical efficiency of 22%."
        },
        {
          "flow_name": "Ammonia, liquid",
          "amount": 0.6,
          "unit": "kg",
          "rationale": "Reagent for Selective Non-Catalytic Reduction (SNCR) to control Nitrogen Oxide (NOx) emissions. The amount is stoichiometrically estimated based on the generated NOx."
        },
        {
          "flow_name": "Activated carbon, powder",
          "amount": 0.81,
          "unit": "kg",
          "rationale": "Used in the flue gas treatment system to adsorb heavy metals, dioxins, and furans. The amount is based on typical dosing rates per tonne of waste incinerated (approx. 0.5 kg/tonne)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5049,
          "unit": "kg",
          "rationale": "Direct emission from the complete combustion of fossil-based polypropylene (C3H6)n. Calculated based on the carbon content (85.6%) of PP."
        },
        {
          "flow_name": "Bottom Ash, from municipal waste incineration",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Solid, inert residue from the combustion process, representing incombustible fillers and additives in the plastic. Assumed to be 2% of the input mass and typically sent to a non-hazardous landfill or used as aggregate."
        },
        {
          "flow_name": "Air Pollution Control residue, from municipal waste incineration",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Hazardous solid waste captured from the flue gas treatment system, containing fly ash and spent chemical reagents. Assumed to be 3% of the input mass and requires disposal in a specialized hazardous waste landfill."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion from nitrogen in the combustion air. Based on an emission factor of 1 kg/tonne of waste for modern WtE plants after SNCR treatment."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.13,
          "unit": "kg",
          "rationale": "Emission from the incomplete combustion of the plastic. Based on a typical emission factor for modern, efficient incinerators (approx. 0.08 g/kg of waste)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "A potent greenhouse gas formed during the combustion process. Based on a typical emission factor for municipal waste incineration (approx. 0.06 g/kg of waste)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.016,
          "unit": "kg",
          "rationale": "Fine particulate matter that is not captured by the flue gas treatment system (e.g., baghouse filters). Based on a post-abatement emission factor of 0.01 kg/tonne of waste."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment: Incineration of Polypropylene"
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
Final Product: End-of-Life Treatment: Incineration of Polypropylene
====================================================================================================

STAGE 1: RAW MATERIAL EXTRACTION (CRUDE OIL & NATURAL GAS)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil and natural gas, at wellhead
      Amount: 1000 kg
      Rationale: Represents the combined primary feedstock extracted from the earth. This mixture is the starting point for refining into naphtha or separating Natural Gas Liquids (NGLs), which are precursors for polypropylene production. The amount of 1000 kg is a reference flow for this process.

INPUT (4):
   1. └─ Electricity, grid mix
      Amount: 214 kWh
      Rationale: Powers electric pumps (e.g., pumpjacks), control systems, separation equipment, and on-site facilities. This represents the portion of energy demand not met by on-site fuel combustion.
   2. └─ Natural gas, for on-site energy use
      Amount: 33 kg
      Rationale: Represents a portion of the co-extracted natural gas that is combusted on-site in engines or turbines to generate power and heat for extraction and preliminary processing operations.
   3. └─ Water, unspecified source
      Amount: 500 kg
      Rationale: Net consumption of water for operations such as drilling, well stimulation (e.g., hydraulic fracturing), and enhanced oil recovery (EOR) via waterflooding.
   4. └─ Chemicals, for oil and gas extraction
      Amount: 1.5 kg
      Rationale: Represents a composite of various chemicals used in the extraction process, including drilling mud components (barite, bentonite), corrosion inhibitors, and demulsifiers.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 96 kg
      Rationale: Combined direct emissions from the combustion of natural gas for on-site energy generation (approx. 86 kg) and the flaring of non-utilized associated gas (approx. 10 kg).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 3 kg
      Rationale: Fugitive emissions (leaks) from valves, pipelines, and storage tanks, as well as intentional venting and incomplete combustion during flaring. Methane is a potent greenhouse gas.

OTHER EMISSION (2):
   1. └─ Nitrous oxide
      Amount: 0.0002 kg
      Rationale: Byproduct of high-temperature combustion of natural gas in on-site engines and generators. Although a small amount, it has a very high global warming potential.
   2. └─ Land use, occupation
      Amount: 0.5 m2*a
      Rationale: Represents the land area occupied by the well pad, access roads, pipelines, and associated infrastructure for the duration of one year, allocated to this amount of production.

WATER EMISSION (1):
   1. └─ Hydrocarbons, unspecified, to water
      Amount: 0.01 kg
      Rationale: Represents residual oil and dissolved hydrocarbons in treated 'produced water' (water co-extracted with oil and gas) that is discharged into the surrounding environment.

   └─ Flows to next stage

STAGE 2: NAPHTHA STEAM CRACKING FOR PROPYLENE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Propylene monomer
      Amount: 1610 kg
      Rationale: The main product of this stage, serving as the direct precursor for polypropylene (PP) polymerization. The amount is equivalent to the total mass of avoided PP cutlery.

INPUT (5):
   1. └─ Naphtha
      Amount: 10063 kg
      Rationale: Primary hydrocarbon feedstock for the steam cracking process. Propylene yield from naphtha is typically 15-20%; a 16% yield is assumed here (1610 / 0.16).
   2. └─ Natural gas, high pressure
      Amount: 2750 kg
      Rationale: Primary fuel for the high-temperature (800-850°C) cracking furnaces used to thermally break down naphtha into smaller molecules like propylene.
   3. └─ Electricity, grid mix
      Amount: 3300 kWh
      Rationale: Powers pumps, large-scale compressors for gas handling, and energy-intensive cryogenic distillation columns used for product separation and purification.
   4. └─ Process steam
      Amount: 4025 kg
      Rationale: Injected with naphtha to lower hydrocarbon partial pressure, which minimizes coke formation on the cracking tubes and improves process efficiency. A steam-to-hydrocarbon ratio of 0.4 is assumed.
   5. └─ Water, process
      Amount: 32200 kg
      Rationale: Required for cooling towers (to manage waste heat from cracking and quenching), steam generation, and general plant operations.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 7562.5 kg
      Rationale: Direct emission from the complete combustion of natural gas fuel in cracking furnaces. Calculated based on the stoichiometric conversion of methane to CO2 (approx. 2.75 kg CO2 per kg of natural gas).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.69 kg
      Rationale: Represents methane slip from incomplete combustion and fugitive emissions from natural gas handling. Based on a standard emission factor for industrial furnaces.
   2. └─ Hydrocarbons, non-methane volatile organic compounds, unspecified
      Amount: 3.22 kg
      Rationale: Fugitive emissions of various hydrocarbons (including propylene) from equipment leaks in pipes, valves, pumps, and connectors throughout the plant.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.014 kg
      Rationale: A potent greenhouse gas formed as a byproduct during high-temperature combustion of natural gas in the presence of atmospheric nitrogen.
   2. └─ Nitrogen oxides
      Amount: 6.88 kg
      Rationale: Air pollutant (NOx) formed during the high-temperature combustion of fuel in the cracking furnaces; a key contributor to smog and acid rain.
   3. └─ Chemical oxygen demand (COD)
      Amount: 1.61 kg
      Rationale: Represents the organic pollutant load in the treated wastewater discharged from the facility, originating from process water contamination.

   └─ Flows to next stage

STAGE 3: POLYPROPYLENE (PP) RESIN PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene granulate, virgin
      Amount: 1000 kg
      Rationale: Main product of the polymerization process, serving as the reference flow for this lifecycle stage. This is the raw material for manufacturing plastic products.

INPUT (8):
   1. └─ Propylene
      Amount: 1015 kg
      Rationale: Primary chemical feedstock (monomer) for the polymerization reaction. An amount greater than the output is required to account for process losses and non-100% conversion efficiency.
   2. └─ Electricity
      Amount: 1500 kWh
      Rationale: Energy required for operating machinery such as compressors, pumps, reactors, and the final extrusion/pelletizing equipment. This is a significant energy input in polymer manufacturing.
   3. └─ Natural gas
      Amount: 62.5 kg
      Rationale: Fuel for generating process heat (steam) required to maintain reaction temperatures, for distillation, and for drying the polymer powder before pelletizing.
   4. └─ Process water
      Amount: 2000 kg
      Rationale: Used primarily for non-contact cooling in heat exchangers and reactor jackets. A small portion may be used for steam generation.
   5. └─ Hydrogen
      Amount: 0.3 kg
      Rationale: Used as a chain transfer agent to control the molecular weight and melt flow index (MFI) of the resulting polypropylene polymer.
   6. └─ Catalyst system (e.g., Ziegler-Natta)
      Amount: 0.1 kg
      Rationale: Specialized chemical required to initiate and control the polymerization of propylene monomers. Used in very small quantities but is essential for the process.
   7. └─ Additives (stabilizers, antioxidants)
      Amount: 2 kg
      Rationale: Chemicals blended with the polymer melt before pelletizing to enhance properties like thermal stability, UV resistance, and processability of the final resin.
   8. └─ Nitrogen
      Amount: 5 kg
      Rationale: Used as an inert gas to purge reactors and vessels, preventing explosive mixtures of propylene and air.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 172 kg
      Rationale: Direct emission from the on-site combustion of natural gas used to generate process heat and steam.

METHANE EMISSION (2):
   1. └─ Volatile organic compounds, non-methane (NMVOC)
      Amount: 1.5 kg
      Rationale: Fugitive emissions of unreacted propylene monomer and other light hydrocarbons from vents, seals, and process losses.
   2. └─ Methane, fossil
      Amount: 0.2 kg
      Rationale: Fugitive emissions from natural gas supply lines and incomplete combustion of natural gas fuel.

OTHER EMISSION (4):
   1. └─ Nitrogen oxides
      Amount: 0.2 kg
      Rationale: Byproduct of high-temperature combustion of natural gas in boilers and heaters for process heat.
   2. └─ Nitrous oxide
      Amount: 0.01 kg
      Rationale: A minor greenhouse gas emission from the high-temperature combustion of natural gas.
   3. └─ Sulphur dioxide
      Amount: 0.05 kg
      Rationale: Emission from the combustion of trace sulfur compounds present in the natural gas fuel.
   4. └─ Chemical Oxygen Demand (COD)
      Amount: 0.1 kg
      Rationale: Represents organic pollutants discharged to water from process wastewater streams after treatment.

WASTE OUTPUT (1):
   1. └─ Waste, inert, to landfill
      Amount: 10 kg
      Rationale: Represents solid waste generated during production, including off-spec polymer, filter dust, and other process residues disposed of in a landfill.

   └─ Flows to next stage

STAGE 4: CUTLERY SET MANUFACTURING (INJECTION MOLDING & PACKAGING)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, packaged
      Amount: 1725 kg
      Rationale: The final packaged product ready for distribution. Represents 230,000 sets. Amount is the sum of net polypropylene in the cutlery (1,610 kg) and the LDPE film wrapper (115 kg).

INPUT (5):
   1. └─ Polypropylene resin, virgin
      Amount: 1660 kg
      Rationale: Primary raw material for the cutlery. Includes a 3% material loss rate (e.g., sprues, runners, defects) during the injection molding process, calculated as 1,610 kg / (1 - 0.03).
   2. └─ Low-density polyethylene film
      Amount: 117 kg
      Rationale: Material for the individual wrapper for each cutlery set. Assumes a 0.5g wrapper per set, plus a 2% loss rate during the packaging process.
   3. └─ Electricity, grid mix, medium voltage
      Amount: 7400 kWh
      Rationale: Energy for the injection molding machine (heating, injection, cooling), auxiliary equipment, and the packaging line. Based on an industry average of 15 MJ/kg of processed polymer (1777 kg total) and converted to kWh (1 kWh = 3.6 MJ).
   4. └─ Water, process, industrial
      Amount: 3.55 m3
      Rationale: Water used for mold cooling. Assumes a modern, efficient closed-loop system with a consumption rate of 2 liters per kg of processed polymer.
   5. └─ Lubricating oil
      Amount: 0.2 kg
      Rationale: Ancillary input for machinery maintenance and lubrication, allocated across the production run.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 2960 kg
      Rationale: Indirect emissions from the generation of 7400 kWh of electricity. Based on the Singapore grid mix emission factor (approx. 0.4 kg CO2/kWh), which is predominantly natural gas.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.0148 kg
      Rationale: Indirect emissions from incomplete combustion and fugitive releases during electricity generation. Based on a typical emission factor for a natural gas power plant (approx. 0.002 g/kWh).
   2. └─ Volatile organic compounds, non-methane
      Amount: 0.332 kg
      Rationale: Direct process emissions from the heating and melting of polypropylene resin. Based on an emission factor of 0.2 grams per kg of processed PP.

OTHER EMISSION (2):
   1. └─ Nitrous oxide
      Amount: 0.0074 kg
      Rationale: Indirect emissions from high-temperature combustion during electricity generation. Based on a typical emission factor for a natural gas power plant (approx. 0.001 g/kWh).
   2. └─ Particulates, < 2.5 um
      Amount: 0.018 kg
      Rationale: Fine particulate matter generated from material handling and processing steps. Based on an estimated emission factor of 0.01 grams per kg of total polymer processed.

WASTE OUTPUT (3):
   1. └─ Waste, plastic, polypropylene
      Amount: 50 kg
      Rationale: Solid waste generated from the injection molding process (sprues, runners, start-up scrap, and defective parts). This is the difference between the PP input (1,660 kg) and the PP in the final product (1,610 kg).
   2. └─ Waste, plastic, polyethylene
      Amount: 2 kg
      Rationale: Solid waste from the packaging process, such as film offcuts. This is the difference between the LDPE input (117 kg) and the LDPE in the final packaging (115 kg).
   3. └─ Waste, lubricating oil
      Amount: 0.2 kg
      Rationale: Used lubricating oil that is disposed of after use in machinery maintenance.

   └─ Flows to next stage

STAGE 5: DISTRIBUTION OF POLYPROPYLENE CUTLERY TO FOOD VENDOR
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, at food vendor
      Amount: 230000 sets
      Rationale: The functional unit of 230,000 cutlery sets delivered and made available at the point of use (food vendor), which is the final output of this lifecycle stage.

INPUT (3):
   1. └─ Cutlery set, polypropylene, packaged for distribution
      Amount: 1610 kg
      Rationale: The mass of the primary product entering this lifecycle stage from the manufacturing/packaging stage, as defined in the project scope.
   2. └─ Transport, freight, lorry 3.5-7.5 metric ton, EURO5
      Amount: 104.4 tkm
      Rationale: Represents the service of transporting 1.74 tonnes (1610 kg cutlery + 130 kg estimated secondary cardboard packaging) over a typical urban distribution distance of 60 km to reach various food vendors.
   3. └─ Electricity, medium voltage, market for, SG
      Amount: 26.1 kWh
      Rationale: Energy consumed for warehouse operations (lighting, material handling, climate control) for the total mass of goods, based on a plausible estimate of 15 kWh per tonne of throughput.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 15.66 kg
      Rationale: Direct emission from the combustion of diesel fuel during truck transport, calculated based on the transport distance and load (104.4 tkm).
   2. └─ Carbon dioxide, fossil
      Amount: 10.44 kg
      Rationale: Indirect emission from the generation of 26.1 kWh of electricity from Singapore's natural gas-dominant grid to power warehouse operations.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.00021 kg
      Rationale: Direct emission from incomplete combustion of diesel fuel during truck transport (104.4 tkm).
   2. └─ Methane, fossil
      Amount: 0.00026 kg
      Rationale: Indirect emission (including upstream leakage and incomplete combustion) from generating 26.1 kWh of electricity from Singapore's natural gas-dominant grid.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.00031 kg
      Rationale: Direct emission from high-temperature combustion of diesel fuel in the truck engine (104.4 tkm).
   2. └─ Particulates, < 2.5 um
      Amount: 0.00011 kg
      Rationale: Direct emission of fine particulate matter from diesel combustion during transport, a key air pollutant.
   3. └─ Nitrous oxide
      Amount: 0.00013 kg
      Rationale: Indirect emission from the high-temperature combustion of natural gas for generating 26.1 kWh of electricity in Singapore.

   └─ Flows to next stage

STAGE 6: USE PHASE AND END-OF-LIFE TRANSPORT FOR POLYPROPYLENE CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, post-consumer
      Amount: 1610 kg
      Rationale: Represents the total mass of 230,000 used cutlery sets, now classified as municipal solid waste at the point of collection, before transport to a disposal facility.

INPUT (1):
   1. └─ Transport, freight, lorry 16-32 metric ton, EURO5
      Amount: 64.4 t*km
      Rationale: Represents the transport of the 1,610 kg (1.61 tonnes) of post-consumer cutlery waste over the assumed 40 km distance to a waste management facility. The amount is calculated as 1.61 t * 40 km.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 6.118 kg
      Rationale: Direct emission from the combustion of diesel fuel in the 16-ton truck used for waste collection and transport. Calculated based on a typical emission factor of 95 g CO2/tkm for a EURO5 lorry.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.00032 kg
      Rationale: Emission from incomplete combustion of diesel in the transport truck. Based on a standard emission factor of ~0.005 g CH4/tkm for EURO5 heavy-duty vehicles.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.00026 kg
      Rationale: Emission from high-temperature diesel combustion in the transport truck's engine. Based on a standard emission factor of ~0.004 g N2O/tkm for EURO5 heavy-duty vehicles.
   2. └─ Nitrogen oxides
      Amount: 0.0966 kg
      Rationale: Key air pollutant (NOx) from diesel combustion in the transport truck, contributing to smog and acid rain. Calculated from an emission factor of ~1.5 g NOx/tkm.
   3. └─ Particulates, < 2.5 um
      Amount: 0.00064 kg
      Rationale: Fine particulate matter emissions from the diesel truck exhaust, a significant health concern. Calculated from a low emission factor of ~0.01 g/tkm, representative of a EURO5 engine with a diesel particulate filter (DPF).

   └─ Flows to next stage

STAGE 7: WASTE COLLECTION & TRANSPORT TO EOL FACILITY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer, at EoL facility
      Amount: 1610 kg
      Rationale: The functional output of this process: 1,610 kg of post-consumer plastic waste collected from consumers and delivered to the designated end-of-life treatment or disposal site.

INPUT (1):
   1. └─ Diesel, burned in freight truck
      Amount: 6.8 kg
      Rationale: Fuel consumed by a 16-ton truck to transport 1,610 kg of waste over 40 km. This is based on a scientifically plausible fuel efficiency of 20 L/100km for a moderately loaded truck and a diesel density of 0.85 kg/L.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 21.42 kg
      Rationale: Direct emission from the complete combustion of 6.8 kg of diesel fuel. Calculated using a standard emission factor of approximately 3.15 kg CO2 per kg of diesel.

OTHER EMISSION (3):
   1. └─ Nitrogen oxides
      Amount: 0.08 kg
      Rationale: A major air pollutant category (NOx) formed during high-temperature diesel combustion, contributing to smog and acid rain. Based on a representative emission rate of 2 g/km for a modern EURO V-compliant truck.
   2. └─ Nitrous oxide
      Amount: 0.0014 kg
      Rationale: A potent greenhouse gas and by-product of high-temperature combustion in the diesel engine. Based on an emission factor of 0.2 g/kg of consumed diesel fuel.
   3. └─ Particulates, < 2.5 um
      Amount: 0.0004 kg
      Rationale: Fine particulate matter (PM2.5) emitted from diesel combustion, with significant human health impacts. Calculated using an emission factor of 0.01 g/km, representative of a modern truck with a diesel particulate filter.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0017 kg
      Rationale: Result of incomplete combustion of diesel fuel in the truck's engine. Based on a standard emission factor of 0.25 g/kg of consumed diesel fuel.

   └─ Flows to next stage

STAGE 8: END-OF-LIFE TREATMENT: INCINERATION OF POLYPROPYLENE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Waste, plastic, incinerated
      Amount: 1610 kg
      Rationale: Represents the primary service of this process: the complete thermal treatment of 1,610 kg of polypropylene waste.

INPUT (4):
   1. └─ Waste, polypropylene, post-consumer
      Amount: 1610 kg
      Rationale: The physical input of plastic cutlery waste entering the Waste-to-Energy (WtE) facility.
   2. └─ Electricity, medium voltage, Singapore grid mix
      Amount: -4231 kWh
      Rationale: Represents the net electricity generated and fed to the grid, avoiding production from other sources. Calculated based on the Lower Heating Value of PP (43 MJ/kg) and a modern WtE plant electrical efficiency of 22%.
   3. └─ Ammonia, liquid
      Amount: 0.6 kg
      Rationale: Reagent for Selective Non-Catalytic Reduction (SNCR) to control Nitrogen Oxide (NOx) emissions. The amount is stoichiometrically estimated based on the generated NOx.
   4. └─ Activated carbon, powder
      Amount: 0.81 kg
      Rationale: Used in the flue gas treatment system to adsorb heavy metals, dioxins, and furans. The amount is based on typical dosing rates per tonne of waste incinerated (approx. 0.5 kg/tonne).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 5049 kg
      Rationale: Direct emission from the complete combustion of fossil-based polypropylene (C3H6)n. Calculated based on the carbon content (85.6%) of PP.

WASTE OUTPUT (2):
   1. └─ Bottom Ash, from municipal waste incineration
      Amount: 32.2 kg
      Rationale: Solid, inert residue from the combustion process, representing incombustible fillers and additives in the plastic. Assumed to be 2% of the input mass and typically sent to a non-hazardous landfill or used as aggregate.
   2. └─ Air Pollution Control residue, from municipal waste incineration
      Amount: 48.3 kg
      Rationale: Hazardous solid waste captured from the flue gas treatment system, containing fly ash and spent chemical reagents. Assumed to be 3% of the input mass and requires disposal in a specialized hazardous waste landfill.

OTHER EMISSION (3):
   1. └─ Nitrogen oxides
      Amount: 1.61 kg
      Rationale: Formed during high-temperature combustion from nitrogen in the combustion air. Based on an emission factor of 1 kg/tonne of waste for modern WtE plants after SNCR treatment.
   2. └─ Nitrous oxide
      Amount: 0.1 kg
      Rationale: A potent greenhouse gas formed during the combustion process. Based on a typical emission factor for municipal waste incineration (approx. 0.06 g/kg of waste).
   3. └─ Particulates, < 2.5 um
      Amount: 0.016 kg
      Rationale: Fine particulate matter that is not captured by the flue gas treatment system (e.g., baghouse filters). Based on a post-abatement emission factor of 0.01 kg/tonne of waste.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.13 kg
      Rationale: Emission from the incomplete combustion of the plastic. Based on a typical emission factor for modern, efficient incinerators (approx. 0.08 g/kg of waste).

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 8 stages
   • Final product: End-of-Life Treatment: Incineration of Polypropylene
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

File: /var/folders/n0/mdnxslfd579691sjy6zymgdh0000gp/T/tmp4jlcya34.json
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
   • Final product: End-of-Life Treatment: Incineration of Polypropylene

PROCESSES TO BE CALCULATED:
   1. Raw Material Extraction (Crude Oil & Natural Gas)
      └─ Output: Crude oil and natural gas, at wellhead (1000 kg)
   2. Naphtha Steam Cracking for Propylene Production
      └─ Output: Propylene monomer (1610 kg)
   3. Polypropylene (PP) Resin Production
      └─ Output: Polypropylene granulate, virgin (1000 kg)
   4. Cutlery Set Manufacturing (Injection Molding & Packaging)
      └─ Output: Cutlery set, polypropylene, packaged (1725 kg)
   5. Distribution of Polypropylene Cutlery to Food Vendor
      └─ Output: Cutlery set, polypropylene, at food vendor (230000 sets)
   6. Use Phase and End-of-Life Transport for Polypropylene Cutlery
      └─ Output: Cutlery set, polypropylene, post-consumer (1610 kg)
   7. Waste Collection & Transport to EoL Facility
      └─ Output: Plastic waste, post-consumer, at EoL facility (1610 kg)
   8. End-of-Life Treatment: Incineration of Polypropylene
      └─ Output: Waste, plastic, incinerated (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 57 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon, powder': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Additives (stabilizers, antioxidants)': Found 'CUTOFF apply micronutrients; applied with other applications, durum wheat; at farm' in DB
     - CONTEXT MATCH for 'Air Pollution Control residue, from municipal waste incineration': Found 'CUTOFF Disposal, solid waste, unspecified, to municipal incineration' in DB
     - CONTEXT MATCH for 'Ammonia, liquid': Found 'Ammonia aqua, at regional storehouse' in DB
     - CONTEXT MATCH for 'Bottom Ash, from municipal waste incineration': Found 'Fly ash' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Catalyst system (e.g., Ziegler-Natta)': Found 'Natural gas, processed, for olefins production, at plant' in DB
     - CONTEXT MATCH for 'Chemical Oxygen Demand (COD)': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD)': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Chemicals, for oil and gas extraction': Found 'Crude oil, extracted' in DB
     - CONTEXT MATCH for 'Crude oil and natural gas, at wellhead': Found 'Oil, crude, in ground ' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, at food vendor': Found 'Polypropylene resin, at plant' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, packaged': Found 'Corrugate packaging, from PP thermoforming, for shipping' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, packaged for distribution': Found 'Corrugate packaging, from PP thermoforming, for shipping' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, post-consumer': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Diesel, burned in freight truck': Found 'Diesel, burned in chopper' in DB
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB
     - CONTEXT MATCH for 'Electricity, grid mix': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, grid mix, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, Singapore grid mix': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, market for, SG': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Hydrocarbons, non-methane volatile organic compounds, unspecified': Found 'VOC, volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Hydrocarbons, unspecified, to water': Found 'Hydrocarbons, unspecified' in DB
     - CONTEXT MATCH for 'Hydrogen': Found 'Hydrogen' in DB
     - CONTEXT MATCH for 'Land use, occupation': Found 'Occupation, urban/industrial fallow (non-use)' in DB
     - CONTEXT MATCH for 'Low-density polyethylene film': Found 'CUTOFF Low Density Polyethylene Film' in DB
     - CONTEXT MATCH for 'Lubricating oil': Found 'Lubricating oil, at plant' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Naphtha': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Natural gas, for on-site energy use': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nitrogen': Found 'Nitrogen solution, at regional storehouse' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Plastic waste, post-consumer, at EoL facility': Found 'Mixed recyclables, at collection, commercial' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene resin, virgin': Found 'Polypropylene resin, at plant' in DB
     - CONTEXT MATCH for 'Process steam': Found 'Steam, for chemical processes, at plant' in DB
     - CONTEXT MATCH for 'Process water': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Propylene': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Propylene monomer': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry 16-32 metric ton, EURO5': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry 3.5-7.5 metric ton, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, non-methane': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, non-methane (NMVOC)': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Waste, inert, to landfill': Found 'Waste in inert landfill' in DB
     - CONTEXT MATCH for 'Waste, lubricating oil': Found 'Lubricating oil, at plant' in DB
     - CONTEXT MATCH for 'Waste, plastic, incinerated': Found 'Waste, industrial' in DB
     - CONTEXT MATCH for 'Waste, plastic, polyethylene': Found 'Polyethylene, high density, resin, at plant ' in DB
     - CONTEXT MATCH for 'Waste, plastic, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Waste, polypropylene, post-consumer': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Water, process': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Water, process, industrial': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Water, unspecified source': Found 'Water, unspecified natural origin' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Electricity, grid mix' found in DB.
       - [OK] Input flow 'Natural gas, for on-site energy use' found in DB.
       - [OK] Input flow 'Water, unspecified source' found in DB.
       - [OK] Input flow 'Chemicals, for oil and gas extraction' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Hydrocarbons, unspecified, to water' found in DB.
       - [OK] Emission flow 'Land use, occupation' found in DB.
   - Uploading temporary process '[Sim] Raw Material Extraction (Crude Oil & Natural Gas)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Naphtha' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
       - [OK] Input flow 'Electricity, grid mix' found in DB.
       - [OK] Input flow 'Process steam' found in DB.
       - [OK] Input flow 'Water, process' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Hydrocarbons, non-methane volatile organic compounds, unspecified' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD)' found in DB.
   - Uploading temporary process '[Sim] Naphtha Steam Cracking for Propylene Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Propylene' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Process water' found in DB.
       - [OK] Input flow 'Hydrogen' found in DB.
       - [OK] Input flow 'Catalyst system (e.g., Ziegler-Natta)' found in DB.
       - [OK] Input flow 'Additives (stabilizers, antioxidants)' found in DB.
       - [OK] Input flow 'Nitrogen' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, non-methane (NMVOC)' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Chemical Oxygen Demand (COD)' found in DB.
       - [OK] Emission flow 'Waste, inert, to landfill' found in DB.
   - Uploading temporary process '[Sim] Polypropylene (PP) Resin Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene resin, virgin' found in DB.
       - [OK] Input flow 'Low-density polyethylene film' found in DB.
       - [OK] Input flow 'Electricity, grid mix, medium voltage' found in DB.
       - [OK] Input flow 'Water, process, industrial' found in DB.
       - [OK] Input flow 'Lubricating oil' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, non-methane' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Waste, plastic, polypropylene' found in DB.
       - [OK] Emission flow 'Waste, plastic, polyethylene' found in DB.
       - [OK] Emission flow 'Waste, lubricating oil' found in DB.
   - Uploading temporary process '[Sim] Cutlery Set Manufacturing (Injection Molding & Packaging)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Cutlery set, polypropylene, packaged for distribution' found in DB.
       - [OK] Input flow 'Transport, freight, lorry 3.5-7.5 metric ton, EURO5' found in DB.
       - [OK] Input flow 'Electricity, medium voltage, market for, SG' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
   - Uploading temporary process '[Sim] Distribution of Polypropylene Cutlery to Food Vendor'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Transport, freight, lorry 16-32 metric ton, EURO5' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Use Phase and End-of-Life Transport for Polypropylene Cutlery'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel, burned in freight truck' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Waste Collection & Transport to EoL Facility'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Waste, polypropylene, post-consumer' found in DB.
       - [OK] Input flow 'Electricity, medium voltage, Singapore grid mix' found in DB.
       - [OK] Input flow 'Ammonia, liquid' found in DB.
       - [OK] Input flow 'Activated carbon, powder' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Bottom Ash, from municipal waste incineration' found in DB.
       - [OK] Emission flow 'Air Pollution Control residue, from municipal waste incineration' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment: Incineration of Polypropylene'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 0.0000 kg CO2-Eq
     - climate change (GTP 100a): 0.0000 kg CO2-Eq
     - climate change (GWP 100a): 0.0000 kg CO2-Eq
     - climate change (GWP 20a): 0.0000 kg CO2-Eq
   -------------------------------------

   - Cleaning up 9 temporary objects from server...

--- [FINAL RESULTS] ---
Project: Avoided Lifecycle of Disposable Plastic Cutlery
Process Used: End-of-Life Treatment: Incineration of Polypropylene
Total CO2e: 0.0 kg CO2e
Data Source: openLCA/default
------------------------
