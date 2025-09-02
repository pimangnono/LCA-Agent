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


>> openLCA_Process_Engineer_Agent received calculation request for: 'Avoided Lifecycle of Disposable Plastic Cutlery'
   - Step 1a: Brainstorming key lifecycle stages...
   - Step 1b: Analysing each lifecycle stage...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Crude Oil Extraction & Naphtha Production",
      "output": {
        "flow_name": "Naphtha, petrochemical feedstock",
        "amount": 5300,
        "unit": "kg",
        "rationale": "Calculated based on the project's 'Total weight of avoided PP waste' (1,610 kg). Assuming an average of ~3.3 kg of naphtha is required to produce 1 kg of polypropylene (considering intermediate steps like propylene monomer production via steam cracking), the total naphtha needed is 1,610 kg PP * 3.3 kg Naphtha/kg PP \u2248 5,300 kg."
      },
      "inputs": [
        {
          "flow_name": "Crude oil",
          "amount": 35000,
          "unit": "kg",
          "rationale": "The primary raw material for naphtha production. Assuming an average naphtha yield of approximately 15% from crude oil in a typical refinery, the required crude oil input is 5,300 kg Naphtha / 0.15 = 35,333 kg, rounded to 35,000 kg."
        },
        {
          "flow_name": "Electricity, market mix, at grid",
          "amount": 60000,
          "unit": "MJ",
          "rationale": "Represents the grid electricity consumed for various operations including crude oil extraction (drilling, pumping), initial transportation, and refinery processes (e.g., pumps, controls, lighting). Estimated at approximately 3 kWh (10.8 MJ) per kg of naphtha produced, leading to 5,300 kg * 10.8 MJ/kg \u2248 57,240 MJ, rounded up to 60,000 MJ to cover overheads."
        },
        {
          "flow_name": "Natural gas, at natural gas pipeline",
          "amount": 53000,
          "unit": "MJ",
          "rationale": "Represents the primary fuel input for generating process heat required for crude oil distillation and other thermal operations within the refinery. Estimated at approximately 10 MJ (LHV) of natural gas per kg of naphtha produced, resulting in 5,300 kg * 10 MJ/kg = 53,000 MJ."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5300,
          "unit": "kg",
          "rationale": "The primary greenhouse gas emission resulting from the combustion of fossil fuels (natural gas, refinery fuel gas, diesel for equipment) for energy generation and process heat during crude oil extraction, transportation, and naphtha refining, as well as potential flaring. Estimated based on typical emission factors per kg of crude oil processed (e.g., 0.15 kg CO2/kg crude)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 10,
          "unit": "kg",
          "rationale": "Represents fugitive emissions of methane from upstream crude oil and natural gas extraction and handling processes, as well as minor leaks in refinery operations. Estimated as a small percentage of the crude oil extracted (e.g., 0.03% of crude by mass)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 3,
          "unit": "kg",
          "rationale": "Emissions resulting from high-temperature combustion of fuels in power generation, engines (for drilling and transport), and refinery furnaces. The amount is proportional to the total energy consumed in the process."
        },
        {
          "flow_name": "Sulfur dioxide, fossil",
          "amount": 2,
          "unit": "kg",
          "rationale": "Emissions primarily from the combustion of sulfur-containing fossil fuels (e.g., refinery fuel oil, or impurities in natural gas) and potential process emissions during crude oil refining, especially if flue gas desulfurization is not 100% efficient."
        }
      ]
    },
    {
      "name": "Polypropylene (PP) Granulate Production",
      "output": {
        "flow_name": "Polypropylene (PP) granulate, virgin",
        "amount": 1610,
        "unit": "kg",
        "rationale": "This represents the main product of this stage, corresponding to the total weight of virgin PP granulate needed to produce the avoided cutlery, as per the project context's 'total weight of avoided PP waste' assumption."
      },
      "inputs": [
        {
          "flow_name": "Propene",
          "amount": 1642.2,
          "unit": "kg",
          "rationale": "The primary monomer feedstock for polypropylene production. The amount reflects a typical conversion efficiency of propene to PP (e.g., 1.02 kg propene per kg PP)."
        },
        {
          "flow_name": "Electricity, medium voltage",
          "amount": 32200,
          "unit": "MJ",
          "rationale": "Significant energy input required for the polymerization process, extrusion, cooling, and general plant operations. Estimated at 20 MJ/kg of PP granulate."
        },
        {
          "flow_name": "Heat, industrial, from natural gas",
          "amount": 8050,
          "unit": "MJ",
          "rationale": "Process heat is essential for various steps in PP production, such as heating reactors and distillation. Estimated at 5 MJ/kg of PP granulate."
        },
        {
          "flow_name": "Water, fresh, unspecified",
          "amount": 0.805,
          "unit": "m3",
          "rationale": "Used for cooling systems, steam generation, and general utilities within the production facility. Estimated at 0.5 liters per kg of PP."
        },
        {
          "flow_name": "Catalyst, polymerisation, unspecified",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Catalysts (e.g., Ziegler-Natta type) are crucial for facilitating and controlling the polymerization reaction of propene monomers. Estimated at 0.005 kg per kg of PP."
        },
        {
          "flow_name": "Additives, polymer, general",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Various additives (e.g., stabilizers, antioxidants) are incorporated to enhance the properties, processability, and durability of the polypropylene granulate. Estimated at 0.005 kg per kg of PP."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 3220,
          "unit": "kg",
          "rationale": "The primary greenhouse gas emission resulting from the combustion of fossil fuels for electricity and heat generation, and minor process emissions during PP synthesis. Estimated at 2.0 kg CO2 per kg of PP granulate."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "A potent greenhouse gas released in smaller quantities due to incomplete combustion processes during energy generation within the plant. Estimated at 0.001 kg CH4 per kg of PP granulate."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Air pollutant formed during high-temperature combustion of fuels used for electricity and heat production in the manufacturing process. Estimated at 0.002 kg NOx per kg of PP granulate."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Air pollutant primarily from the combustion of fossil fuels containing sulfur for energy generation within the plant. Estimated at 0.001 kg SO2 per kg of PP granulate."
        },
        {
          "flow_name": "Wastewater, unspecified",
          "amount": 0.805,
          "unit": "m3",
          "rationale": "Treated liquid effluent discharged from the facility, originating from cooling systems, process water, and general plant cleaning. Represents a fraction of the input water."
        },
        {
          "flow_name": "Solid waste, inorganic, for final disposal",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Non-hazardous industrial waste, including spent catalysts, filter residues, and other inert materials requiring off-site disposal. Estimated at 0.001 kg per kg of PP granulate."
        }
      ]
    },
    {
      "name": "Disposable Plastic Cutlery Production",
      "output": {
        "flow_name": "Cutlery set, disposable plastic (PP)",
        "amount": 230000,
        "unit": "set",
        "rationale": "The main product of this lifecycle stage, directly derived from the project context's functional unit and total avoided sets (230,000 sets)."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, granulate",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The primary raw material required for producing the plastic cutlery. This amount is calculated from the project's assumption of 230,000 sets at 7 grams per set (230,000 * 0.007 kg/set = 1610 kg)."
        },
        {
          "flow_name": "Electricity, grid mix, medium voltage",
          "amount": 11592,
          "unit": "MJ",
          "rationale": "Energy is essential for melting the polypropylene, running the injection molding machines, cooling systems, and auxiliary equipment. A typical energy consumption for plastic molding is estimated at 2 kWh per kg of plastic processed (2 kWh/kg * 1610 kg = 3220 kWh), converted to MJ (3220 kWh * 3.6 MJ/kWh = 11592 MJ)."
        },
        {
          "flow_name": "Water, process, industrial",
          "amount": 805,
          "unit": "L",
          "rationale": "Water is commonly used in plastic molding for cooling molds and hydraulic systems. This input is estimated at 0.5 L per kg of plastic processed (0.5 L/kg * 1610 kg = 805 L)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 128.8,
          "unit": "kg",
          "rationale": "Direct CO2 emissions from the processing facility itself, which can include minor polymer degradation during heating and from auxiliary fuel combustion (e.g., natural gas for space/process heating if not purely electric). Estimated at 0.08 kg CO2 per kg of plastic processed. This is mandated for inclusion in any combustion or chemical process."
        },
        {
          "flow_name": "Non-methane volatile organic compounds, fossil",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "During the heating and molding of polypropylene, small amounts of residual monomers or degradation products can be released into the air. Estimated at 0.005 kg per kg of plastic processed."
        },
        {
          "flow_name": "Particulates, > 2.5 um",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Minor particulate matter (dust or fine plastic particles) can be emitted during material handling (e.g., feeding granulate) or from the molding process itself. Estimated at 0.001 kg per kg of plastic processed."
        },
        {
          "flow_name": "Wastewater, industrial",
          "amount": 644,
          "unit": "L",
          "rationale": "A portion of the input process water is discharged as wastewater, often requiring treatment due to elevated temperature or minor contaminants. Estimated as 80% of the input process water (0.8 * 805 L = 644 L)."
        }
      ]
    },
    {
      "name": "Product Distribution to Consumer of Disposable Plastic Cutlery",
      "output": {
        "flow_name": "Cutlery set, disposable plastic (PP), delivered",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Represents the total mass of 230,000 disposable plastic (PP) cutlery sets delivered to consumers, based on the project's assumed average weight of 7 grams per set (230,000 sets * 0.007 kg/set = 1,610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Petrol, unleaded, at refinery",
          "amount": 48300,
          "unit": "L",
          "rationale": "Fuel consumption for the last-mile delivery of 230,000 food orders, with cutlery. Assuming an average delivery distance of 7 km per order (total 1,610,000 km) and a motorcycle fuel efficiency of 0.03 L/km (3 L/100km) for this type of service."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 114200,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission from the complete combustion of 48,300 L of unleaded petrol. Calculated assuming a petrol density of 0.75 kg/L and a carbon content of 86% by mass, converting carbon to CO2 (36,225 kg petrol * 0.86 C * 44/12 = ~114,200 kg CO2)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 386.4,
          "unit": "kg",
          "rationale": "Significant air pollutant from high-temperature combustion in internal combustion engines, contributing to smog and acid rain. Estimated at 0.008 kg of NOx per liter of petrol for motorcycle emissions (48,300 L * 0.008 kg/L)."
        },
        {
          "flow_name": "Carbon monoxide, fossil",
          "amount": 3381,
          "unit": "kg",
          "rationale": "Emission resulting from incomplete combustion of petrol in motorcycle engines. Estimated at 0.07 kg of CO per liter of petrol (48,300 L * 0.07 kg/L)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 33.81,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from motorcycle exhaust, contributing to respiratory issues and air pollution. Estimated at 0.0007 kg of PM2.5 per liter of petrol (48,300 L * 0.0007 kg/L)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 4.83,
          "unit": "kg",
          "rationale": "Air pollutant emitted from the combustion of trace sulphur present in unleaded petrol, contributing to acid rain. Estimated at 0.0001 kg of SO2 per liter of petrol (48,300 L * 0.0001 kg/L)."
        }
      ]
    },
    {
      "name": "Road transport of plastic waste (PP cutlery) to treatment facility",
      "output": {
        "flow_name": "Plastic waste (PP cutlery), delivered to treatment",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Represents the specific service of moving the defined amount of plastic waste (1,610 kg) from collection points to a treatment facility, as per the project scope's end-of-life transport assumption."
      },
      "inputs": [
        {
          "flow_name": "Diesel, for heavy-duty truck",
          "amount": 12,
          "unit": "L",
          "rationale": "Fuel required for a 16-ton truck to transport the waste 40 km. This is based on an assumed fuel consumption of 30 L/100 km for heavy-duty vehicles."
        },
        {
          "flow_name": "Plastic, waste, post-consumer, polypropylene",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The material being transported and the subject of the waste management process, derived directly from project assumptions regarding the total weight of avoided PP waste."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 31.85,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emitted from the combustion of 12 L (approx. 10.08 kg) of fossil diesel fuel. Calculated assuming diesel is ~86% carbon by mass and stoichiometric conversion to CO2."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "A minor but potent greenhouse gas resulting from the incomplete combustion of diesel in the truck's engine. Based on typical emission factors for heavy-duty transport."
        },
        {
          "flow_name": "Nitrous oxide, fossil",
          "amount": 0.003,
          "unit": "kg",
          "rationale": "Another significant greenhouse gas emitted during the combustion of diesel, particularly due to high temperatures and the presence of nitrogen. Based on typical emission factors for heavy-duty transport."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.202,
          "unit": "kg",
          "rationale": "An air pollutant formed during high-temperature combustion of diesel in internal combustion engines, contributing to smog and acid rain. Based on typical emission factors."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Fine particulate matter emitted from diesel combustion, which is a key contributor to air pollution and respiratory health issues. Based on typical emission factors."
        }
      ]
    },
    {
      "name": "Incineration of polypropylene plastic waste in Singapore",
      "output": {
        "flow_name": "Service: Waste treatment, incineration, plastic waste, polypropylene",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The primary service output of this process is the treatment and disposal of the specified 1,610 kg of post-consumer polypropylene plastic waste, as per the project context's defined output for this stage."
      },
      "inputs": [
        {
          "flow_name": "Plastic, waste, post-consumer, polypropylene",
          "amount": 1610,
          "unit": "kg",
          "rationale": "This is the primary material input for the incineration process, directly based on the total weight of avoided PP waste from the project assumptions (1,610 kg)."
        },
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton, EURO5",
          "amount": 64400,
          "unit": "kg*km",
          "rationale": "Represents the transport of 1,610 kg of waste over 40 km to the incineration plant, as specified in the project assumptions (1,610 kg * 40 km = 64,400 kg*km). This accounts for the burden of moving the waste to the treatment facility."
        },
        {
          "flow_name": "Electricity, production mix, Singapore",
          "amount": 241.5,
          "unit": "kWh",
          "rationale": "Represents the auxiliary electricity required for operating the incineration plant (e.g., for fans, pumps, conveyors, flue gas treatment systems). Estimated at approximately 150 kWh per tonne of waste (1.61 tonnes * 150 kWh/tonne = 241.5 kWh)."
        },
        {
          "flow_name": "Calcium hydroxide",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Used in the flue gas treatment (FGT) system to neutralize acid gases (e.g., HCl, SOx) generated during combustion. Estimated at approximately 30 kg per tonne of waste (1.61 tonnes * 30 kg/tonne = 48.3 kg)."
        },
        {
          "flow_name": "Activated carbon",
          "amount": 0.805,
          "unit": "kg",
          "rationale": "Used in the flue gas treatment (FGT) system for the adsorption of heavy metals, dioxins, and furans. Estimated at approximately 0.5 kg per tonne of waste (1.61 tonnes * 0.5 kg/tonne = 0.805 kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5056,
          "unit": "kg",
          "rationale": "The primary greenhouse gas emission resulting from the complete combustion of fossil-based polypropylene. Calculated based on 1,610 kg PP with an estimated 85.6% carbon content by mass, converting carbon to CO2 (1,610 kg * 0.856 C content * (44/12) conversion factor = 5,055.6 kg CO2, rounded to 5,056 kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.97,
          "unit": "kg",
          "rationale": "Emissions of NOx are formed at high temperatures primarily from nitrogen in the air (thermal NOx) during combustion. Estimated at approximately 0.6 kg per tonne of waste after flue gas treatment (1.61 tonnes * 0.6 kg/tonne = 0.966 kg, rounded to 0.97 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "A minor emission resulting from incomplete combustion of the fossil-based plastic waste. Estimated at approximately 0.003 kg per tonne of waste for modern incinerators (1.61 tonnes * 0.003 kg/tonne = 0.00483 kg, rounded to 0.005 kg)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.008,
          "unit": "kg",
          "rationale": "While polypropylene itself contains negligible sulfur, trace amounts may be present in general plastic waste or auxiliary fuels. Modern waste-to-energy plants with effective FGT have very low SO2 emissions. Estimated at approximately 0.005 kg per tonne of waste (1.61 tonnes * 0.005 kg/tonne = 0.00805 kg, rounded to 0.008 kg)."
        },
        {
          "flow_name": "Carbon monoxide, fossil",
          "amount": 0.032,
          "unit": "kg",
          "rationale": "An emission indicating very minor incomplete combustion of the fossil-based carbon material. Estimated at approximately 0.02 kg per tonne of waste for modern incinerators (1.61 tonnes * 0.02 kg/tonne = 0.0322 kg, rounded to 0.032 kg)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0008,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions to air after advanced flue gas treatment systems effectively remove the majority of particulates. Estimated at approximately 0.0005 kg per tonne of waste (1.61 tonnes * 0.0005 kg/tonne = 0.000805 kg, rounded to 0.0008 kg)."
        }
      ]
    }
  ],
  "final_process_name": "Incineration of polypropylene plastic waste in Singapore"
}
---------------------------------------


   - Mapping 38 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Additives, polymer, general': Found 'Polyethylene, linear low density, resin, at plant' in DB
     - CONTEXT MATCH for 'Calcium hydroxide': Found 'Calcium carbonate' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon monoxide, fossil': Found 'Carbon monoxide, fossil' in DB
     - CONTEXT MATCH for 'Catalyst, polymerisation, unspecified': Found 'Acrylonitrile-butadiene-styrene copolymer, resin, at plant' in DB
     - CONTEXT MATCH for 'Crude oil': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Cutlery set, disposable plastic (PP)': Found 'CUTOFF Plastic band, for packaging' in DB
     - CONTEXT MATCH for 'Cutlery set, disposable plastic (PP), delivered': Found 'Corrugate packaging, from PP thermoforming, for shipping' in DB
     - CONTEXT MATCH for 'Diesel, for heavy-duty truck': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Electricity, grid mix, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, market mix, at grid': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, production mix, Singapore': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Heat, industrial, from natural gas': Found 'Natural gas, combusted in industrial equipment' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Naphtha, petrochemical feedstock': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas, at natural gas pipeline': Found 'Gas, natural, at extraction site' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide, fossil': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds, fossil': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, > 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Petrol, unleaded, at refinery': Found 'Gasoline, at refinery' in DB
     - CONTEXT MATCH for 'Plastic waste (PP cutlery), delivered to treatment': Found 'Corrugate packaging, from PP thermoforming, for shipping' in DB
     - CONTEXT MATCH for 'Plastic, waste, post-consumer, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Polypropylene (PP) granulate, virgin': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Polypropylene, granulate': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Propene': Found 'Propene' in DB
     - CONTEXT MATCH for 'Service: Waste treatment, incineration, plastic waste, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Solid waste, inorganic, for final disposal': Found 'Solid waste; For disposal; Production mix' in DB
     - CONTEXT MATCH for 'Sulfur dioxide, fossil': Found 'Sulfur dioxide' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 16-32 metric ton, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Wastewater, industrial': Found 'Treatment, sewage, to wastewater treatment, class 4' in DB
     - CONTEXT MATCH for 'Wastewater, unspecified': Found 'CUTOFF Chemicals, unspecified, used for wastewater treatment' in DB
     - CONTEXT MATCH for 'Water, fresh, unspecified': Found 'Water, fresh' in DB
     - CONTEXT MATCH for 'Water, process, industrial': Found 'Water, process, surface' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Crude oil' found in DB.
       - [OK] Input flow 'Electricity, market mix, at grid' found in DB.
       - [OK] Input flow 'Natural gas, at natural gas pipeline' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulfur dioxide, fossil' found in DB.
   - Uploading temporary process '[Sim] Crude Oil Extraction & Naphtha Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Propene' found in DB.
       - [OK] Input flow 'Electricity, medium voltage' found in DB.
       - [OK] Input flow 'Heat, industrial, from natural gas' found in DB.
       - [OK] Input flow 'Water, fresh, unspecified' found in DB.
       - [OK] Input flow 'Catalyst, polymerisation, unspecified' found in DB.
       - [OK] Input flow 'Additives, polymer, general' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Wastewater, unspecified' found in DB.
       - [OK] Emission flow 'Solid waste, inorganic, for final disposal' found in DB.
   - Uploading temporary process '[Sim] Polypropylene (PP) Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene, granulate' found in DB.
       - [OK] Input flow 'Electricity, grid mix, medium voltage' found in DB.
       - [OK] Input flow 'Water, process, industrial' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds, fossil' found in DB.
       - [OK] Emission flow 'Particulates, > 2.5 um' found in DB.
       - [OK] Emission flow 'Wastewater, industrial' found in DB.
   - Uploading temporary process '[Sim] Disposable Plastic Cutlery Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Petrol, unleaded, at refinery' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Carbon monoxide, fossil' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
   - Uploading temporary process '[Sim] Product Distribution to Consumer of Disposable Plastic Cutlery'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel, for heavy-duty truck' found in DB.
       - [OK] Input flow 'Plastic, waste, post-consumer, polypropylene' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Road transport of plastic waste (PP cutlery) to treatment facility'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Plastic, waste, post-consumer, polypropylene' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, 16-32 metric ton, EURO5' found in DB.
       - [OK] Input flow 'Electricity, production mix, Singapore' found in DB.
       - [OK] Input flow 'Calcium hydroxide' found in DB.
       - [OK] Input flow 'Activated carbon' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Carbon monoxide, fossil' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Incineration of polypropylene plastic waste in Singapore'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 8386.8346 kg CO2-Eq
     - climate change (GTP 100a): 8285.2681 kg CO2-Eq
     - climate change (GWP 100a): 8324.0955 kg CO2-Eq
     - climate change (GWP 20a): 8412.9241 kg CO2-Eq
   -------------------------------------

   - Cleaning up 7 temporary objects from server...
