--- [CASE STUDY: AVOIDED PLASTIC CUTLERY LCA] ---

Step 1: Initializing agents...
Initializing Semantic Search Engine for LCA Agent...
Semantic Search Engine initialized successfully (PGVector).
Attempting to connect to openLCA server...
Agent 'Generative_LCA_Engine' initialized and successfully connected to openLCA.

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


>> Generative_LCA_Engine received calculation request for: 'Avoided Lifecycle of Disposable Plastic Cutlery'
   - Step 1a: Brainstorming key lifecycle stages...
   - Step 1b: Quantifying each lifecycle stage...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Naphtha Production from Crude Oil",
      "output": {
        "flow_name": "Naphtha, at refinery gate",
        "amount": 3059,
        "unit": "kg",
        "rationale": "The main useful product of this stage, serving as a key feedstock for polypropylene production. Calculated based on an average requirement of 1.9 kg of naphtha per kg of polypropylene, multiplied by the total avoided PP weight of 1610 kg."
      },
      "inputs": [
        {
          "flow_name": "Crude oil, at refinery gate",
          "amount": 20393.33,
          "unit": "kg",
          "rationale": "The primary raw material for naphtha production, representing the crude oil extracted and transported to the refinery. Calculated assuming an average naphtha yield of 15% (by weight) from crude oil refining (3059 kg naphtha / 0.15)."
        },
        {
          "flow_name": "Electricity, medium voltage",
          "amount": 10196.67,
          "unit": "kWh",
          "rationale": "Energy input for crude oil extraction (pumping, processing) and subsequent refining processes (distillation, separation) to obtain naphtha. Estimated at 500 kWh per tonne of crude oil processed (500 kWh/tonne * 20.393 tonnes)."
        },
        {
          "flow_name": "Heat, from natural gas",
          "amount": 30.59,
          "unit": "GJ",
          "rationale": "Thermal energy input required for the crude oil distillation process within the refinery. Estimated at 1.5 GJ per tonne of crude oil processed (1.5 GJ/tonne * 20.393 tonnes)."
        },
        {
          "flow_name": "Water, tap, industrial",
          "amount": 101.97,
          "unit": "m3",
          "rationale": "Industrial water used for cooling, steam generation, and various utility purposes throughout crude oil extraction and refining operations. Estimated at 5 m3 per tonne of crude oil processed (5 m3/tonne * 20.393 tonnes)."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Drilling muds, for treatment",
          "amount": 203.93,
          "unit": "kg",
          "rationale": "Solid waste generated during the drilling phase of crude oil extraction, requiring specialized disposal or treatment. Estimated as 1% of the extracted crude oil weight (0.01 * 20393.33 kg)."
        },
        {
          "flow_name": "Refinery sludge, for hazardous waste treatment",
          "amount": 101.97,
          "unit": "kg",
          "rationale": "Residual waste generated during crude oil refining processes, containing hydrocarbons and other impurities, which requires specialized hazardous waste treatment. Estimated as 0.5% of the crude oil processed (0.005 * 20393.33 kg)."
        },
        {
          "flow_name": "Wastewater, industrial, for treatment",
          "amount": 81.57,
          "unit": "m3",
          "rationale": "Contaminated water discharged from the refining process, requiring treatment before environmental release. Assumed to be 80% of the industrial water input (0.8 * 101.97 m3)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Methane, fossil, to air",
          "amount": 20.39,
          "unit": "kg",
          "rationale": "Fugitive emissions of methane from leaks in pipelines, storage tanks, and processing units during crude oil extraction and refining. Estimated as 0.1% of the crude oil processed (0.001 * 20393.33 kg)."
        },
        {
          "flow_name": "Carbon dioxide, fossil, to air",
          "amount": 101.97,
          "unit": "kg",
          "rationale": "Direct carbon dioxide emissions from flaring of associated gas and venting during crude oil extraction and initial processing. Estimated as 0.5% of the crude oil processed (0.005 * 20393.33 kg)."
        },
        {
          "flow_name": "Non-methane volatile organic compounds, to air",
          "amount": 10.2,
          "unit": "kg",
          "rationale": "Emissions of various organic compounds from evaporation, leaks, and incomplete combustion during oil extraction and refining processes. Estimated as 0.05% of the crude oil processed (0.0005 * 20393.33 kg)."
        },
        {
          "flow_name": "Sulfur dioxide, to air",
          "amount": 2.04,
          "unit": "kg",
          "rationale": "Emissions from the combustion of sulfur-containing fuels or the processing of sour crude oil in refineries. Estimated as 0.01% of the crude oil processed (0.0001 * 20393.33 kg)."
        }
      ]
    },
    {
      "name": "Polypropylene (PP) Granulate Production, virgin",
      "output": {
        "flow_name": "Polypropylene (PP) granulate, virgin",
        "amount": 1700,
        "unit": "kg",
        "rationale": "The total avoided PP waste for cutlery is 1,610 kg. Assuming a ~5% material loss during the subsequent cutlery injection molding process, approximately 1,695 kg of virgin PP granulate would be required as input for that stage. We round up to 1,700 kg to represent the output of this material processing stage."
      },
      "inputs": [
        {
          "flow_name": "Propylene (monomer)",
          "amount": 1751,
          "unit": "kg",
          "rationale": "Propylene monomer is the primary feedstock for polypropylene production. Assuming a polymerization efficiency requiring 1.03 kg of monomer per kg of polymer produced (1700 kg * 1.03)."
        },
        {
          "flow_name": "Electricity, at grid, production mix",
          "amount": 1700,
          "unit": "kWh",
          "rationale": "Electricity is required for polymerization reactors, extrusion, pelletizing, pumps, cooling, and general plant operations. A typical consumption rate for PP production is around 1 kWh per kg of PP (1700 kg * 1 kWh/kg)."
        },
        {
          "flow_name": "Heat, industrial, production mix",
          "amount": 3060,
          "unit": "MJ",
          "rationale": "Industrial heat (often supplied as steam) is used for various process heating and cooling cycles within the polymerization plant. An estimated consumption of 1.8 MJ (or 0.5 kWh_thermal) per kg of PP is applied (1700 kg * 1.8 MJ/kg)."
        },
        {
          "flow_name": "Catalyst, polymerization",
          "amount": 0.17,
          "unit": "kg",
          "rationale": "Ziegler-Natta or metallocene catalysts are essential for the polymerization of propylene. They are used in very small quantities, estimated at 0.1 kg per 1000 kg of PP (1700 kg * 0.0001 kg/kg)."
        },
        {
          "flow_name": "Additives, plastic production",
          "amount": 17,
          "unit": "kg",
          "rationale": "Various additives (e.g., stabilizers, antioxidants, process aids) are incorporated into PP granulates to enhance properties and processability. This is estimated at 1% of the final PP granulate weight (1700 kg * 0.01)."
        },
        {
          "flow_name": "Water, municipal supply",
          "amount": 3400,
          "unit": "kg",
          "rationale": "Water is used for cooling systems, steam generation, and general utilities within the production facility. An estimated consumption of 2 kg of water per kg of PP is applied (1700 kg * 2 kg/kg)."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Polypropylene scrap, off-spec, for recycling",
          "amount": 17,
          "unit": "kg",
          "rationale": "A small percentage (estimated 1%) of the produced PP granulate may not meet quality specifications and is typically collected as off-spec scrap for internal or external recycling (1700 kg * 0.01)."
        },
        {
          "flow_name": "Spent catalyst, industrial waste, for disposal",
          "amount": 0.17,
          "unit": "kg",
          "rationale": "Deactivated or spent catalysts from the polymerization process require proper handling and disposal, corresponding to the initial catalyst input (1700 kg * 0.0001 kg/kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 170,
          "unit": "kg",
          "rationale": "Direct emissions of CO2 from minor on-site combustion processes (e.g., for direct heating if not covered by 'Heat, industrial') or from the combustion of small amounts of unreacted monomer (estimated at 0.1 kg CO2 per kg PP produced; 1700 kg * 0.1 kg/kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1.7,
          "unit": "kg",
          "rationale": "Minor fugitive emissions or incomplete combustion associated with the process. Estimated at 0.001 kg CH4 per kg PP (1700 kg * 0.001 kg/kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.85,
          "unit": "kg",
          "rationale": "Emissions from combustion sources (e.g., boilers for on-site steam generation or minor flaring). Estimated at 0.0005 kg NOx per kg PP (1700 kg * 0.0005 kg/kg)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.17,
          "unit": "kg",
          "rationale": "Emissions from combustion of fuels containing sulfur impurities, or minor process vents. Estimated at 0.0001 kg SO2 per kg PP (1700 kg * 0.0001 kg/kg)."
        },
        {
          "flow_name": "Non-methane volatile organic compounds",
          "amount": 8.5,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted propylene monomer or other volatile process chemicals. Estimated at 0.005 kg NMVOC per kg PP (1700 kg * 0.005 kg/kg)."
        },
        {
          "flow_name": "COD, to water",
          "amount": 17,
          "unit": "kg",
          "rationale": "Chemical Oxygen Demand (COD) in treated wastewater discharged from the facility, representing organic load. Estimated at 0.01 kg COD per kg PP (1700 kg * 0.01 kg/kg)."
        },
        {
          "flow_name": "BOD5, to water",
          "amount": 8.5,
          "unit": "kg",
          "rationale": "Biological Oxygen Demand (BOD5) in treated wastewater, indicating biodegradable organic content. Estimated at 0.005 kg BOD5 per kg PP (1700 kg * 0.005 kg/kg)."
        }
      ]
    },
    {
      "name": "Manufacturing of Disposable Plastic Cutlery Sets (PP)",
      "output": {
        "flow_name": "Disposable plastic cutlery set, PP",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main useful product of this manufacturing stage, representing the total weight of 230,000 cutlery sets as per the project context (230,000 sets * 0.007 kg/set)."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene granulate, virgin",
          "amount": 1658.3,
          "unit": "kg",
          "rationale": "Primary raw material for injection molding of polypropylene cutlery. This quantity accounts for a typical 3% process loss (sprues, rejects) to produce 1610 kg of finished product (1610 kg * 1.03)."
        },
        {
          "flow_name": "Electricity, medium voltage",
          "amount": 1932,
          "unit": "kWh",
          "rationale": "Energy required for the injection molding process, including machine operation, heating, and cooling. Estimated at 1.2 kWh per kg of finished plastic product (1610 kg * 1.2 kWh/kg), a plausible value for plastic molding."
        },
        {
          "flow_name": "Mould release agent",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Ancillary material used to facilitate the removal of plastic parts from injection molds, typically applied in small quantities. Estimated at 0.01 kg per 1000 kg of plastic processed (1610 kg * 0.01 kg / 1000 kg)."
        },
        {
          "flow_name": "Packaging, primary, corrugated board",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Material for bulk packaging of the finished cutlery sets, typically corrugated cardboard boxes, for transport from the manufacturing plant. Estimated at 10 kg of cardboard per 1000 kg of cutlery (1610 kg * 10 kg / 1000 kg)."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Polypropylene, unsorted, for recycling",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Material losses during the injection molding process, such as sprues, runners, and rejected parts, which are collected for external recycling. Represents 3% of the input polypropylene granulate (1610 kg * 0.03)."
        },
        {
          "flow_name": "Industrial waste, mixed, non-hazardous, for incineration",
          "amount": 1,
          "unit": "kg",
          "rationale": "Minor general waste generated during manufacturing operations (e.g., contaminated wipes, non-recyclable packaging waste). This stream is assumed to be incinerated due to mixed composition."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 80.5,
          "unit": "kg",
          "rationale": "Direct emissions from on-site combustion of fossil fuels for auxiliary process heat (e.g., mold temperature control, facility heating) or from small-scale on-site generators, distinct from purchased grid electricity. Estimated at 0.05 kg CO2 per kg of finished plastic product (1610 kg * 0.05 kg/kg)."
        },
        {
          "flow_name": "Volatile organic compounds, unspecified",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Trace fugitive emissions of VOCs from the thermal processing of polypropylene at elevated temperatures. These can include residual monomers or additives. A small, estimated amount representing minor releases."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Trace particulate matter emissions (PM2.5) from general industrial operations, including minor combustion sources or material handling activities within the manufacturing facility, estimated as a small contribution."
        }
      ]
    },
    {
      "name": "Distribution of Disposable PP Cutlery to Food Services",
      "output": {
        "flow_name": "Disposable plastic cutlery set (PP), delivered to food services",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Represents the total mass of disposable plastic cutlery sets successfully delivered to various food service establishments in Singapore. This is calculated based on the project's functional unit and assumptions: 230,000 sets * 0.007 kg/set = 1,610 kg."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, lorry 16-32 metric ton, EURO5/RER",
          "amount": 120.75,
          "unit": "tonne-kilometer",
          "rationale": "This is the primary technosphere input for the distribution stage. It accounts for the environmental burden of transporting the cutlery. The amount is calculated based on the total mass of the cutlery (1.61 tonnes) and an estimated average distribution distance of 75 km from a central warehouse or importer to various food service providers in Singapore. A 16-32 metric ton lorry is a plausible vehicle for such consolidated local freight deliveries (1.61 tonnes * 75 km = 120.75 tonne-km)."
        },
        {
          "flow_name": "Electricity, medium voltage, at grid, Singapore",
          "amount": 10,
          "unit": "kWh",
          "rationale": "Represents the energy required for ancillary activities within the distribution chain, such as lighting, minor forklift operations for loading/unloading, and administrative tasks at a distribution center or logistics hub. This is an estimated allocation for the entire batch of cutlery."
        }
      ],
      "waste_outputs": [],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 25.0,
          "unit": "kg",
          "rationale": "These are direct emissions from the combustion of fossil fuels for the lorry transport and electricity generation for warehousing, estimated based on typical emission factors for the specified inputs. For 120.75 tonne-km via a Euro5/RER truck, a rough estimate is around 0.2 kg CO2 per tonne-km (0.2 kg/tkm * 120.75 tkm = 24.15 kg CO2). For 10 kWh of Singapore electricity (which has a high fossil fuel component), a rough estimate is 0.45 kg CO2/kWh (10 kWh * 0.45 kg/kWh = 4.5 kg CO2). Summing these and rounding gives an approximate value. (Note: In a full LCA, these would typically be derived from the LCI of the 'Transport' and 'Electricity' inputs, but are included here as explicit direct emissions per the example format)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.07,
          "unit": "kg",
          "rationale": "Represents direct elementary emissions of nitrogen oxides from the combustion of diesel fuel in the lorry engine during the distribution process, and a minor contribution from electricity generation. This is an estimation based on typical emission factors for heavy-duty vehicle transport."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Represents direct elementary emissions of fine particulate matter from the combustion of diesel fuel in the lorry engine, and a minor contribution from electricity generation. This is an estimation based on typical emission factors for heavy-duty vehicle transport."
        }
      ]
    },
    {
      "name": "End-of-Life: Incineration of PP Cutlery",
      "output": {
        "flow_name": "Waste plastic cutlery (PP) to incineration",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product/service output of this stage, representing the incineration treatment service provided for the total avoided quantity of waste PP cutlery, as specified in the project context."
      },
      "inputs": [
        {
          "flow_name": "Waste plastic, polypropylene, post-consumer",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The primary material input to the incineration process, representing the total weight of PP cutlery that would have been incinerated."
        },
        {
          "flow_name": "Transport, freight, lorry >16 metric ton, EURO5",
          "amount": 64.4,
          "unit": "t*km",
          "rationale": "Based on the assumption of 40 km transport for 1,610 kg (1.61 tons) of waste: 1.61 t * 40 km = 64.4 t*km. This covers the transportation of the waste to the incineration plant."
        },
        {
          "flow_name": "Electricity, medium voltage, at grid, Singapore",
          "amount": 120.75,
          "unit": "kWh",
          "rationale": "Auxiliary electricity required for the operation of an incineration plant (e.g., for fans, pumps, control systems). A typical estimate is 75 kWh per ton of waste, so 75 kWh/t * 1.61 t = 120.75 kWh. Even efficient waste-to-energy plants may have some grid electricity input for auxiliary operations."
        },
        {
          "flow_name": "Calcium hydroxide",
          "amount": 24.15,
          "unit": "kg",
          "rationale": "Lime (calcium hydroxide) is commonly used in flue gas treatment systems of incinerators to neutralize acidic gases (e.g., HCl, SOx). An estimate of 15 kg per ton of waste is used: 15 kg/t * 1.61 t = 24.15 kg."
        },
        {
          "flow_name": "Carbon, activated",
          "amount": 1.2075,
          "unit": "kg",
          "rationale": "Activated carbon is used in flue gas treatment for the adsorption of heavy metals and organic pollutants like dioxins/furans. An estimate of 0.75 kg per ton of waste is used: 0.75 kg/t * 1.61 t = 1.2075 kg."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Ash, from plastic incineration, for landfill",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Incineration of plastic waste produces ash, primarily from inorganic additives (e.g., colorants, stabilizers) within the plastic. Assuming an ash content of 0.5% for PP: 0.005 * 1610 kg = 8.05 kg. This ash typically requires landfilling."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil, to air",
          "amount": 5055.4,
          "unit": "kg",
          "rationale": "The primary greenhouse gas emission from the combustion of fossil-based plastic (Polypropylene). Stoichiometric calculation for PP (C3H6)n: 1 kg PP yields approximately 3.14 kg CO2 (132 g CO2 / 42 g C3H6). So, 1610 kg * 3.14 kg/kg = 5055.4 kg CO2."
        },
        {
          "flow_name": "Carbon monoxide, to air",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Result of incomplete combustion of organic materials. While modern incinerators are efficient, trace amounts of CO are still emitted. An emission factor of 0.01 kg CO per ton of waste is used: 0.01 kg/t * 1.61 t = 0.0161 kg."
        },
        {
          "flow_name": "Nitrogen oxides, to air",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Emitted due to high-temperature combustion of air (thermal NOx) and any nitrogen compounds in the waste. A typical emission factor for municipal waste incinerators is around 1 kg NOx per ton of waste: 1 kg/t * 1.61 t = 1.61 kg."
        },
        {
          "flow_name": "Polychlorinated dibenzo-p-dioxins and dibenzofurans, TEQ, to air",
          "amount": 3.22e-09,
          "unit": "kg I-TEQ",
          "rationale": "Highly toxic byproducts of combustion, even at trace levels. Modern incinerators equipped with advanced flue gas treatment significantly reduce these emissions. An emission factor of 2 nanograms I-TEQ per ton of waste is used: (2e-9 kg/t) * 1.61 t = 3.22e-9 kg I-TEQ."
        },
        {
          "flow_name": "Particulates, < 2.5 um, to air",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "Fine particulate matter emitted from combustion, even with filtration. An emission factor of 0.2 kg PM2.5 per ton of waste is used: 0.2 kg/t * 1.61 t = 0.322 kg."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life: Incineration of PP Cutlery"
}
---------------------------------------


   - Mapping 49 unique flows to database via semantic search...
     - CONTEXT MATCH for 'Additives, plastic production': Found 'CUTOFF Alloying additives, at plant' in DB
     - CONTEXT MATCH for 'Ash, from plastic incineration, for landfill': Found 'CUTOFF Disposal, fly ash, to unspecified landfill' in DB
     - CONTEXT MATCH for 'BOD5, to water': Found 'BOD5, Biological Oxygen Demand' in DB
     - CONTEXT MATCH for 'COD, to water': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Calcium hydroxide': Found 'Calcium carbonate' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil, to air': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon monoxide, to air': Found 'Carbon monoxide' in DB
     - CONTEXT MATCH for 'Carbon, activated': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Catalyst, polymerization': Found 'Recovered energy, for Acrylonitrile-butadiene-styrene copolymer, CTR' in DB
     - CONTEXT MATCH for 'Crude oil, at refinery gate': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Disposable plastic cutlery set (PP), delivered to food services': Found 'Corrugate packaging, from PP thermoforming, for shipping' in DB
     - CONTEXT MATCH for 'Disposable plastic cutlery set, PP': Found 'CUTOFF Plastic band, for packaging' in DB
     - CONTEXT MATCH for 'Drilling muds, for treatment': Found 'Blasthole drill; Manufacture; For surface coal mine, at plant' in DB
     - CONTEXT MATCH for 'Electricity, at grid, production mix': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, at grid, Singapore': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Heat, from natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Heat, industrial, production mix': Found 'Thermal energy; From diesel fired equipment; Production mix' in DB
     - CONTEXT MATCH for 'Industrial waste, mixed, non-hazardous, for incineration': Found 'Waste, industrial' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Methane, fossil, to air': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Mould release agent': Found 'CUTOFF Mold-release agent, at plant' in DB
     - CONTEXT MATCH for 'Naphtha, at refinery gate': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrogen oxides, to air': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds, to air': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Packaging, primary, corrugated board': Found 'CUTOFF Corrugated cardboard' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um, to air': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Polychlorinated dibenzo-p-dioxins and dibenzofurans, TEQ, to air': Found 'Polychlorinated dibenzo-p-dioxins (2,3,7,8 - TCDD)' in DB
     - CONTEXT MATCH for 'Polypropylene (PP) granulate, virgin': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene scrap, off-spec, for recycling': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene, unsorted, for recycling': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Propylene (monomer)': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Refinery sludge, for hazardous waste treatment': Found 'CUTOFF Disposal, ash and flue gas desulfurization sludge, to unspecified reuse' in DB
     - CONTEXT MATCH for 'Spent catalyst, industrial waste, for disposal': Found 'Waste, industrial' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulfur dioxide, to air': Found 'Sulfur dioxide' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry 16-32 metric ton, EURO5/RER': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry >16 metric ton, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, unspecified': Found 'VOC, volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Waste plastic cutlery (PP) to incineration': Found 'CUTOFF Disposal, grinding residue, to sanitary landfill' in DB
     - CONTEXT MATCH for 'Waste plastic, polypropylene, post-consumer': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Wastewater, industrial, for treatment': Found 'Wastewater treatment plant; Construction; For underground coal mine' in DB
     - CONTEXT MATCH for 'Water, municipal supply': Found 'Tap water, at user' in DB
     - CONTEXT MATCH for 'Water, tap, industrial': Found 'Tap water, at user' in DB
   - Mapping complete.
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Naphtha Production from Crude Oil'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Polypropylene (PP) Granulate Production, virgin'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Manufacturing of Disposable Plastic Cutlery Sets (PP)'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Distribution of Disposable PP Cutlery to Food Services'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] End-of-Life: Incineration of PP Cutlery'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---
total_impacts: 
                     Category    Amount       Unit
0   climate change (GTP 20a)  5326.685  kg CO2-Eq
1  climate change (GTP 100a)  5225.577  kg CO2-Eq
2  climate change (GWP 100a)  5264.217  kg CO2-Eq
3   climate change (GWP 20a)  5352.606  kg CO2-Eq
envi_contributions: 
     Is input?                                               Flow                                           Category  Unit
0        True                CUTOFF Alloying additives, at plant     Manufacturing/Chemicals/Chemicals CUTOFF flows    kg
1       False                     BOD5, Biological Oxygen Demand   Elementary flows/Emission to water/surface water    kg
2       False                     Sulfur, at regional storehouse  Manufacturing/Chemicals/Fertilizers/Fertiliser...    kg
3       False                                    Nitrogen oxides       Elementary flows/Emission to air/unspecified    kg
4       False                                    Methane, fossil       Elementary flows/Emission to air/unspecified    kg
5       False                        COD, Chemical Oxygen Demand  Elementary flows/Emission to water/ground wate...    kg
6        True  Thermal energy; From diesel fired equipment; P...                   Manufacturing/Petroleum Products    MJ
7        True                                 Tap water, at user  Water supply; sewerage, waste management and r...    kg
8       False                                  Waste, industrial                 Elementary flows/Waste/unspecified    kg
9       False                             Carbon dioxide, fossil       Elementary flows/Emission to air/unspecified    kg
10       True                 electricity, high voltage, at grid         Energy/Electricity/Electricity country mix    MJ
11      False  Polypropylene scrap, from PP thermoforming, at...                 Manufacturing/Plastics and Rubbers    kg
12       True                                Propylene, at plant  Manufacturing/Chemicals/Petrochemical Manufact...    kg
13      False  NMVOC, non-methane volatile organic compounds,...       Elementary flows/Emission to air/unspecified    kg
14       True  Recovered energy, for Acrylonitrile-butadiene-...  Manufacturing/Chemicals/All Other Basic Organi...    MJ
15       True                    Transport, lorry 7.5-16t, EURO3               Transportation and Warehousing/Truck  t*km
16       True               Electricity, medium voltage, at grid  Energy/Electricity/Electricity country mix/Med...    MJ
17      False                 Particulates, > 2.5 um, and < 10um       Elementary flows/Emission to air/unspecified    kg
18      False  Polychlorinated dibenzo-p-dioxins (2,3,7,8 - T...  Elementary flows/Unmapped Elementary flows/Gab...    kg
19      False  CUTOFF Disposal, fly ash, to unspecified landfill  Waste Management and Remediation Services/Wast...    kg
20       True                  CUTOFF Activated carbon, at plant     Manufacturing/Chemicals/Chemicals CUTOFF flows    kg
21       True                                  Calcium carbonate     Elementary flows/Emission to water/unspecified    kg
22      False                                    Carbon monoxide       Elementary flows/Emission to air/unspecified    kg
get_total_flows: 
                                                  Flow                                           Category        Amount  Unit
0                 CUTOFF Alloying additives, at plant     Manufacturing/Chemicals/Chemicals CUTOFF flows  1.610000e+01    kg
1                      BOD5, Biological Oxygen Demand   Elementary flows/Emission to water/surface water  8.050000e+00    kg
2                      Sulfur, at regional storehouse  Manufacturing/Chemicals/Fertilizers/Fertiliser...  1.610000e-01    kg
3                                     Nitrogen oxides       Elementary flows/Emission to air/unspecified  2.415000e+00    kg
4                                     Methane, fossil       Elementary flows/Emission to air/unspecified  1.610000e+00    kg
5                         COD, Chemical Oxygen Demand  Elementary flows/Emission to water/ground wate...  1.610000e+01    kg
6   Thermal energy; From diesel fired equipment; P...                   Manufacturing/Petroleum Products  2.898000e+03    MJ
7                                  Tap water, at user  Water supply; sewerage, waste management and r...  3.220000e+03    kg
8                                   Waste, industrial                 Elementary flows/Waste/unspecified  1.610000e-01    kg
9                              Carbon dioxide, fossil       Elementary flows/Emission to air/unspecified  5.216400e+03    kg
10                 electricity, high voltage, at grid         Energy/Electricity/Electricity country mix  1.610000e+03    MJ
11  Polypropylene scrap, from PP thermoforming, at...                 Manufacturing/Plastics and Rubbers  1.610000e+01    kg
12                                Propylene, at plant  Manufacturing/Chemicals/Petrochemical Manufact...  1.658300e+03    kg
13  NMVOC, non-methane volatile organic compounds,...       Elementary flows/Emission to air/unspecified  8.050000e+00    kg
14  Recovered energy, for Acrylonitrile-butadiene-...  Manufacturing/Chemicals/All Other Basic Organi...  1.610000e-01    MJ
15                    Transport, lorry 7.5-16t, EURO3               Transportation and Warehousing/Truck  6.440000e+01  t*km
16               Electricity, medium voltage, at grid  Energy/Electricity/Electricity country mix/Med...  1.207500e+02    MJ
17                 Particulates, > 2.5 um, and < 10um       Elementary flows/Emission to air/unspecified  3.220000e-01    kg
18  Polychlorinated dibenzo-p-dioxins (2,3,7,8 - T...  Elementary flows/Unmapped Elementary flows/Gab...  3.220000e-09    kg
19  CUTOFF Disposal, fly ash, to unspecified landfill  Waste Management and Remediation Services/Wast...  8.050000e+00    kg
20                  CUTOFF Activated carbon, at plant     Manufacturing/Chemicals/Chemicals CUTOFF flows  1.207500e+00    kg
21                                  Calcium carbonate     Elementary flows/Emission to water/unspecified  2.415000e+01    kg
22                                    Carbon monoxide       Elementary flows/Emission to air/unspecified  1.610000e-02    kg
Product System: 
 None 

get_direct_impacts_of: 

techflows: 
                                                 Name                                    Id Category
0      [Sim] End-of-Life: Incineration of PP Cutlery  4a41bc79-7958-471c-9903-e138b0a64c49     None
1  [Sim] Polypropylene (PP) Granulate Production,...  30cb8d16-ee06-493a-8b62-99e3ab61d957     None
processes: 
                                     Process Name                            Process ID                     Method  Amount       Unit
0  [Sim] End-of-Life: Incineration of PP Cutlery  4a41bc79-7958-471c-9903-e138b0a64c49   climate change (GTP 20a)  5055.4  kg CO2-Eq
1  [Sim] End-of-Life: Incineration of PP Cutlery  4a41bc79-7958-471c-9903-e138b0a64c49  climate change (GTP 100a)  5055.4  kg CO2-Eq
2  [Sim] End-of-Life: Incineration of PP Cutlery  4a41bc79-7958-471c-9903-e138b0a64c49  climate change (GWP 100a)  5055.4  kg CO2-Eq
3  [Sim] End-of-Life: Incineration of PP Cutlery  4a41bc79-7958-471c-9903-e138b0a64c49   climate change (GWP 20a)  5055.4  kg CO2-Eq
processes: 
                                         Process Name                            Process ID                     Method   Amount       Unit
0  [Sim] Polypropylene (PP) Granulate Production,...  30cb8d16-ee06-493a-8b62-99e3ab61d957   climate change (GTP 20a)  271.285  kg CO2-Eq
1  [Sim] Polypropylene (PP) Granulate Production,...  30cb8d16-ee06-493a-8b62-99e3ab61d957  climate change (GTP 100a)  170.177  kg CO2-Eq
2  [Sim] Polypropylene (PP) Granulate Production,...  30cb8d16-ee06-493a-8b62-99e3ab61d957  climate change (GWP 100a)  208.817  kg CO2-Eq
3  [Sim] Polypropylene (PP) Granulate Production,...  30cb8d16-ee06-493a-8b62-99e3ab61d957   climate change (GWP 20a)  297.206  kg CO2-Eq

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5326.6850 kg CO2-Eq
     - climate change (GTP 100a): 5225.5770 kg CO2-Eq
     - climate change (GWP 100a): 5264.2170 kg CO2-Eq
     - climate change (GWP 20a): 5352.6060 kg CO2-Eq
   -------------------------------------


   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5326.6850 kg CO2-Eq
     - climate change (GTP 100a): 5225.5770 kg CO2-Eq
     - climate change (GWP 100a): 5264.2170 kg CO2-Eq
     - climate change (GWP 20a): 5352.6060 kg CO2-Eq
   -------------------------------------

   - Analyzing contributions for key elementary flows...
An error occurred during the generative LCA calculation: 'list' object has no attribute 'impacts'
   - Cleaning up 6 temporary objects from server...


--- [FINAL VISUAL REPORT FOR: Avoided Lifecycle of Disposable Plastic Cutlery] ---
  - CALCULATION FAILED: An unexpected error occurred: 'list' object has no attribute 'impacts'
--------------------------------------------------
