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
      "name": "Raw Material Extraction (Crude Oil) for Naphtha Production",
      "output": {
        "flow_name": "Naphtha, for chemical industry",
        "amount": 3220,
        "unit": "kg",
        "rationale": "The main product of this stage. Calculated based on 1,610 kg of avoided PP waste and an assumed average conversion factor of 2.0 kg Naphtha per kg of Polypropylene."
      },
      "inputs": [
        {
          "flow_name": "Crude oil, in ground",
          "amount": 16100,
          "unit": "kg",
          "rationale": "Primary raw material. Naphtha yield from crude oil is approximately 20%, thus 3,220 kg of Naphtha requires 16,100 kg of crude oil input (3220 / 0.20)."
        },
        {
          "flow_name": "Electricity, at grid, high voltage",
          "amount": 2415,
          "unit": "kWh",
          "rationale": "Energy input for crude oil extraction (drilling, pumping) and subsequent refining processes (distillation, cracking) to produce naphtha. Estimated at 0.15 kWh per kg of crude oil processed (0.15 kWh/kg * 16,100 kg)."
        },
        {
          "flow_name": "Natural gas, at production",
          "amount": 1127,
          "unit": "m3",
          "rationale": "Energy input for process heat in refining and direct combustion for machinery/power generation during extraction. Estimated at 0.07 m3 per kg of crude oil processed (0.07 m3/kg * 16,100 kg)."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Drilling mud, contaminated, for treatment",
          "amount": 805,
          "unit": "kg",
          "rationale": "Waste generated from the drilling activities during crude oil extraction. Estimated as approximately 5% of the crude oil extracted (0.05 * 16,100 kg)."
        },
        {
          "flow_name": "Wastewater, industrial, for treatment",
          "amount": 3220,
          "unit": "kg",
          "rationale": "Includes produced water from extraction and process wastewater from refining operations that require further treatment before discharge. Estimated as approximately 20% of the crude oil input (0.20 * 16,100 kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil, to air",
          "amount": 5796,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of natural gas and other fuels for energy, flaring, and other process-related activities during crude oil extraction and refining. Based on a cradle-to-gate CO2e footprint of 2.0 kg CO2e/kg Naphtha (total 6,440 kg CO2e), with 90% attributed to direct CO2 emissions."
        },
        {
          "flow_name": "Methane, fossil, to air",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Fugitive emissions from leaks in pipelines, storage tanks, and equipment, as well as incomplete combustion and flaring during extraction and refining. Accounts for 7% of the total CO2e emissions (6,440 kg CO2e * 0.07 / GWP 28 for CH4)."
        },
        {
          "flow_name": "Nitrous oxide, fossil, to air",
          "amount": 0.12,
          "unit": "kg",
          "rationale": "Emissions from combustion processes. Accounts for 0.5% of the total CO2e emissions (6,440 kg CO2e * 0.005 / GWP 265 for N2O)."
        },
        {
          "flow_name": "Sulfur dioxide, to air",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Emissions from the combustion of fuels (e.g., heavy fuel oil, diesel, natural gas with sulfur content) used in extraction and refining. Estimated at 0.001 kg SO2 per kg of crude oil processed (0.001 kg/kg * 16,100 kg)."
        },
        {
          "flow_name": "Nitrogen oxides, to air",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes in engines and furnaces during extraction and refining. Estimated at 0.002 kg NOx per kg of crude oil processed (0.002 kg/kg * 16,100 kg)."
        }
      ]
    },
    {
      "name": "Material Processing (Polypropylene Production)",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main useful product of this stage, representing the total weight of polypropylene granulate whose production is avoided according to the project context."
      },
      "inputs": [
        {
          "flow_name": "Propylene",
          "amount": 1658.3,
          "unit": "kg",
          "rationale": "Main monomer feedstock for the polymerization of polypropylene. An efficiency factor of 1.03 kg propylene per kg PP produced is assumed to account for minor losses and unreacted monomer."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 1288,
          "unit": "kWh",
          "rationale": "Energy required for various mechanical and electrical operations including pumps, compressors, cooling systems, and the extrusion/pelletization of the polymer. A typical consumption of 0.8 kWh per kg of PP is used."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 483,
          "unit": "m3",
          "rationale": "Primary source of thermal energy for heating reactors, steam generation, and other process heat requirements in the polymerization plant. A consumption of 0.3 m\u00b3 per kg of PP is a common industry estimate."
        },
        {
          "flow_name": "Catalyst, Ziegler-Natta type",
          "amount": 0.0805,
          "unit": "kg",
          "rationale": "Essential chemical for initiating and controlling the stereospecific polymerization of propylene monomers. Ziegler-Natta catalysts are widely used in PP production, typically in very small quantities (e.g., 0.05 kg per tonne of PP)."
        },
        {
          "flow_name": "Triethylaluminium",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "Used as a co-catalyst with Ziegler-Natta systems to activate the primary catalyst and scavenge impurities, enhancing polymerization efficiency. Assumed at 0.1 kg per tonne of PP."
        },
        {
          "flow_name": "Polymer additives, mixture",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Mixture of substances like antioxidants, UV stabilizers, and slip agents, added to enhance the properties, processability, and durability of the final polypropylene product. Typically constitute about 1% of the final polymer mass."
        },
        {
          "flow_name": "Water, process, untreated",
          "amount": 3220,
          "unit": "kg",
          "rationale": "Used for cooling reactors and other process equipment, for steam generation, and potentially for minor process washing steps. A typical estimate of 2 kg of water per kg of PP produced is used."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Waste, spent catalyst, hazardous",
          "amount": 0.12,
          "unit": "kg",
          "rationale": "Deactivated catalysts containing metals (e.g., titanium) from the polymerization process. This is a hazardous waste stream requiring specialized treatment. Quantified as 1.5 times the initial catalyst input, assuming some additional mass from support material or reaction products."
        },
        {
          "flow_name": "Wastewater, industrial, untreated",
          "amount": 2576,
          "unit": "kg",
          "rationale": "Water discharged from cooling systems and any process washings. This water requires treatment before release to the environment. Quantified as 80% of the input process water, accounting for evaporative losses and water incorporated into the product."
        },
        {
          "flow_name": "Polypropylene waste, untreated",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Off-specification, contaminated, or rejected polymer material that cannot be directly reprocessed into granulate within the plant. Assumed to be 0.5% of the main product output, requiring external waste management."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1328.25,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of natural gas used for process heating and steam generation. Calculated based on 483 m\u00b3 of natural gas and an average emission factor of 2.75 kg CO2 per m\u00b3 of natural gas."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Fugitive emissions from the handling and storage of propylene monomer (a gaseous hydrocarbon) and minor incomplete combustion from natural gas. Estimated at 0.01 kg CH4 per tonne of PP."
        },
        {
          "flow_name": "Volatile organic compounds, unspecified",
          "amount": 0.0805,
          "unit": "kg",
          "rationale": "Fugitive emissions, primarily unreacted propylene monomer and other volatile compounds, from the polymerization and handling processes. Estimated at 0.05 kg VOCs per tonne of PP."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.7245,
          "unit": "kg",
          "rationale": "Emissions resulting from the high-temperature combustion of natural gas in industrial furnaces and boilers. Calculated based on 483 m\u00b3 of natural gas and an emission factor of 0.0015 kg NOx per m\u00b3 of natural gas."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.02415,
          "unit": "kg",
          "rationale": "Minor emissions from the combustion of natural gas, which typically contains trace amounts of sulfur compounds. Calculated based on 483 m\u00b3 of natural gas and an emission factor of 0.00005 kg SO2 per m\u00b3 of natural gas."
        },
        {
          "flow_name": "Particulate matter, < 2.5 \u00b5m",
          "amount": 0.0483,
          "unit": "kg",
          "rationale": "Fine particulate emissions primarily from natural gas combustion and minor dust from solid material handling. Calculated based on 483 m\u00b3 of natural gas and an emission factor of 0.0001 kg PM2.5 per m\u00b3 of natural gas."
        }
      ]
    },
    {
      "name": "Product Manufacturing (Cutlery Production)",
      "output": {
        "flow_name": "Disposable plastic cutlery set",
        "amount": 230000,
        "unit": "set",
        "rationale": "The total quantity of disposable plastic cutlery sets manufactured, directly corresponding to the functional unit of the project (230,000 food delivery orders)."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene granulate, virgin",
          "amount": 1695,
          "unit": "kg",
          "rationale": "Primary raw material (Polypropylene, PP) for plastic cutlery production via injection molding. This quantity accounts for the 1,610 kg net product weight (230,000 sets * 7 g/set) plus an estimated 5% process loss (sprues, rejects), meaning 1610 kg / (1 - 0.05) = ~1695 kg."
        },
        {
          "flow_name": "Electricity, medium voltage, at grid",
          "amount": 4830,
          "unit": "kWh",
          "rationale": "Energy required for the injection molding process. Estimated at 3 kWh per kg of finished plastic product (1610 kg * 3 kWh/kg = 4830 kWh), representing a typical energy intensity for plastic molding."
        },
        {
          "flow_name": "Tap water, industrial",
          "amount": 1210,
          "unit": "L",
          "rationale": "Water used primarily for cooling molds and machinery during the injection molding process. Estimated at 0.75 L per kg of plastic product (1610 kg * 0.75 L/kg = ~1210 L)."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Plastic scrap, polypropylene, for recycling",
          "amount": 85,
          "unit": "kg",
          "rationale": "Production scrap, such as sprues, runners, and rejected items from the injection molding process. This represents the 5% material loss from the input granulate (1695 kg input - 1610 kg product = 85 kg), assumed to be collected for external recycling."
        },
        {
          "flow_name": "Wastewater, industrial, for treatment",
          "amount": 1210,
          "unit": "L",
          "rationale": "Discharged cooling water from the injection molding process, assumed to require treatment before release or reuse. This corresponds to the input tap water quantity."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.3,
          "unit": "kg",
          "rationale": "Minor direct emissions from the manufacturing process itself, possibly from auxiliary heating, slight material degradation, or other non-combustion process sources, distinct from upstream electricity generation emissions. A small, representative quantity for direct process CO2."
        }
      ]
    },
    {
      "name": "Distribution of disposable plastic cutlery sets",
      "output": {
        "flow_name": "Disposable plastic cutlery set, distributed",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main useful product output of this distribution stage, representing the total mass of cutlery made available for 230,000 food delivery orders in Singapore, as per the project context."
      },
      "inputs": [
        {
          "flow_name": "Disposable plastic cutlery set, in bulk",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The physical product (cutlery sets) entering the distribution stage, assumed to be manufactured elsewhere and delivered in bulk for further local distribution."
        },
        {
          "flow_name": "Transport, freight, sea, cargo ship",
          "amount": 483,
          "unit": "tonne*km",
          "rationale": "Transport service for importing the bulk plastic cutlery from a typical Southeast Asian manufacturing hub (e.g., Malaysia) to Singapore. Calculated as 1610 kg * 300 km (estimated sea distance) = 483,000 kg*km = 483 tonne*km."
        },
        {
          "flow_name": "Transport, freight, lorry >16t, EURO5",
          "amount": 193.2,
          "unit": "tonne*km",
          "rationale": "Road transport services within Singapore. This includes an estimated 20 km from the port to a central distribution warehouse and an average of 100 km for local distribution from the warehouse to various restaurants/delivery hubs. Calculated as (1610 kg * 20 km) + (1610 kg * 100 km) = 32,200 kg*km + 161,000 kg*km = 193,200 kg*km = 193.2 tonne*km."
        }
      ],
      "waste_outputs": [],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 22.7,
          "unit": "kg",
          "rationale": "Direct emissions of fossil carbon dioxide from fuel combustion during the various transport activities. Based on an estimated emission factor of 15 g CO2/tonne*km for sea freight and 80 g CO2/tonne*km for heavy road freight. Calculation: (483 tonne*km * 15 g CO2/tonne*km) + (193.2 tonne*km * 80 g CO2/tonne*km) = 7245 g + 15456 g = 22701 g = 22.7 kg."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment: Incineration of Polypropylene Waste (Singapore)",
      "output": {
        "flow_name": "Treatment of plastic waste, polypropylene, by incineration",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main output of this stage is the service of treating 1,610 kg of polypropylene plastic waste via incineration, which is the predominant end-of-life pathway for non-recyclable plastic waste in Singapore."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene waste, for incineration",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The total mass of polypropylene (PP) waste that enters the incineration process, as derived from the project context's 'total weight of avoided PP waste'."
        },
        {
          "flow_name": "Transport, freight, lorry >16 metric ton, EURO5",
          "amount": 64400,
          "unit": "kg*km",
          "rationale": "Transport of 1,610 kg of waste over 40 km to the end-of-life facility, as specified in the project assumptions (1610 kg * 40 km = 64,400 kg*km)."
        },
        {
          "flow_name": "Electricity, low voltage, Singapore grid mix",
          "amount": 161,
          "unit": "kWh",
          "rationale": "Electricity required for auxiliary operations of the incineration plant (e.g., fans, pumps, control systems, flue gas treatment). A typical modern waste-to-energy plant requires approximately 100 kWh per tonne of waste treated for these purposes (1.61 tonnes * 100 kWh/tonne)."
        },
        {
          "flow_name": "Lime, for flue gas desulphurisation",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Lime (calcium oxide) is consumed in modern waste incinerators for acid gas removal (e.g., SOx, HCl) in flue gas treatment systems. Estimated at 20 kg per tonne of waste treated (1.61 tonnes * 20 kg/tonne)."
        },
        {
          "flow_name": "Activated carbon, granular",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Activated carbon is used in flue gas treatment to adsorb heavy metals and persistent organic pollutants like dioxins and furans. Estimated at 1 kg per tonne of waste treated (1.61 tonnes * 1 kg/tonne)."
        },
        {
          "flow_name": "Water, process, tap water",
          "amount": 1.2075,
          "unit": "m3",
          "rationale": "Water is required for cooling, make-up water for scrubbers in flue gas treatment, and other process needs. Estimated at 0.75 m3 per tonne of waste treated (1.61 tonnes * 0.75 m3/tonne)."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Bottom ash, for landfill",
          "amount": 80.5,
          "unit": "kg",
          "rationale": "Non-combustible residue remaining after the incineration process. While pure PP has very low ash content, in the context of general plastic waste treated in an incinerator, a small percentage (e.g., 5%) accounts for impurities, fillers, and uncombusted material that would contribute to bottom ash (1610 kg * 0.05)."
        },
        {
          "flow_name": "Fly ash, hazardous, for special landfill",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Fine particulate matter captured from the flue gas, including residues from chemical treatment. This is typically classified as hazardous waste and requires specialized disposal. Estimated at 3% of the input waste (1610 kg * 0.03)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5066.6,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of fossil-based polypropylene. PP is approximately 85.7% carbon by mass. The carbon in 1,610 kg of PP is 1379.77 kg. Stoichiometrically, 1 kg of carbon produces 44/12 kg of CO2 (1379.77 kg C * 44/12 = 5065.8 kg CO2, rounded to 5066.6)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Emissions of nitrogen oxides (NOx) formed during high-temperature combustion. Estimated at 1 kg per tonne of waste for modern incinerators (1.61 tonnes * 1 kg/tonne)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.0805,
          "unit": "kg",
          "rationale": "Emissions of sulphur dioxide (SO2) from the combustion of sulphur content in the waste or auxiliary fuels. Modern incinerators with flue gas treatment effectively remove most SO2. Estimated at 0.05 kg per tonne of waste (1.61 tonnes * 0.05 kg/tonne)."
        },
        {
          "flow_name": "Hydrogen chloride",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Emissions of hydrogen chloride (HCl). While PP does not contain chlorine, trace amounts can arise from impurities or other co-incinerated materials, significantly reduced by acid gas scrubbers. Estimated at 0.01 kg per tonne of waste (1.61 tonnes * 0.01 kg/tonne)."
        },
        {
          "flow_name": "Dioxins, furans, TEQ",
          "amount": 1.61e-08,
          "unit": "kg",
          "rationale": "Emissions of dioxins and furans (PCDD/F), highly toxic persistent organic pollutants. Modern incineration facilities employ advanced flue gas treatment to minimize these emissions. Estimated at 10 ng I-TEQ per tonne of waste (1.61 tonnes * 10 ng/tonne = 16.1 ng = 1.61e-8 kg)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Emissions of fine particulate matter (< 2.5 um). Modern incinerators are equipped with highly efficient filters to capture these particles. Estimated at 0.01 kg per tonne of waste (1.61 tonnes * 0.01 kg/tonne)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Trace emissions of methane (CH4) from incomplete combustion of fossil-based plastic. Estimated at 0.01 kg per tonne of waste (1.61 tonnes * 0.01 kg/tonne)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0805,
          "unit": "kg",
          "rationale": "Emissions of nitrous oxide (N2O), a potent greenhouse gas, from the combustion process. Estimated at 0.05 kg per tonne of waste (1.61 tonnes * 0.05 kg/tonne)."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment: Incineration of Polypropylene Waste (Singapore)"
}
---------------------------------------


   - Mapping 49 unique flows to database via semantic search...
     - CONTEXT MATCH for 'Activated carbon, granular': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Bottom ash, for landfill': Found 'CUTOFF Disposal, fly ash, to unspecified landfill' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil, to air': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Catalyst, Ziegler-Natta type': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Crude oil, in ground': Found 'Oil, crude, in ground' in DB
     - CONTEXT MATCH for 'Dioxins, furans, TEQ': Found 'Dioxins and furans, unspecified' in DB
     - CONTEXT MATCH for 'Disposable plastic cutlery set': Found 'CUTOFF Plastic band, for packaging' in DB
     - CONTEXT MATCH for 'Disposable plastic cutlery set, distributed': Found 'Mixed recyclables, at collection, dropoff center' in DB
     - CONTEXT MATCH for 'Disposable plastic cutlery set, in bulk': Found 'CUTOFF Plastic band, for packaging' in DB
     - CONTEXT MATCH for 'Drilling mud, contaminated, for treatment': Found 'Blasthole drill; Manufacture; For surface coal mine, at plant' in DB
     - CONTEXT MATCH for 'Electricity, at grid, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, low voltage, Singapore grid mix': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, at grid': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Fly ash, hazardous, for special landfill': Found 'Fly ash' in DB
     - CONTEXT MATCH for 'Hydrogen chloride': Found 'Hydrogen chloride' in DB
     - CONTEXT MATCH for 'Lime, for flue gas desulphurisation': Found 'lime, hydrated, packed, at plant' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Methane, fossil, to air': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Naphtha, for chemical industry': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas, at production': Found 'Natural gas, processed, at plant' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrogen oxides, to air': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Nitrous oxide, fossil, to air': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Particulate matter, < 2.5 µm': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Plastic scrap, polypropylene, for recycling': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Polymer additives, mixture': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene waste, for incineration': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene waste, untreated': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Propylene': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Sulfur dioxide, to air': Found 'Sulfur dioxide' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Tap water, industrial': Found 'Tap water, at user' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry >16 metric ton, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry >16t, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, sea, cargo ship': Found 'Transport, ocean freighter, average fuel mix' in DB
     - CONTEXT MATCH for 'Treatment of plastic waste, polypropylene, by incineration': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Triethylaluminium': Found 'EDTA, ethylenediaminetetraacetic acid, at plant' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, unspecified': Found 'VOC, volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Waste, spent catalyst, hazardous': Found 'Hazardous waste (deposited)' in DB
     - CONTEXT MATCH for 'Wastewater, industrial, for treatment': Found 'Wastewater treatment plant; Construction; For underground coal mine' in DB
     - CONTEXT MATCH for 'Wastewater, industrial, untreated': Found 'Treatment, sewage, to wastewater treatment, class 2' in DB
     - CONTEXT MATCH for 'Water, process, tap water': Found 'Tap water, at user' in DB
     - CONTEXT MATCH for 'Water, process, untreated': Found 'Water, process, surface' in DB
   - Mapping complete.
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Raw Material Extraction (Crude Oil) for Naphtha Production'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Material Processing (Polypropylene Production)'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Product Manufacturing (Cutlery Production)'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Distribution of disposable plastic cutlery sets'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] End-of-Life Treatment: Incineration of Polypropylene Waste (Singapore)'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---
total_impacts: 
                     Category         Amount       Unit
0   climate change (GTP 20a)  273738.856710  kg CO2-Eq
1  climate change (GTP 100a)  273427.423791  kg CO2-Eq
2  climate change (GWP 100a)  273560.805558  kg CO2-Eq
3   climate change (GWP 20a)  273905.480147  kg CO2-Eq
envi_contributions: 
     Is input?                                               Flow                                           Category  Unit
0       False            Polyethylene, LDPE, granulate, at plant                 Manufacturing/Plastics and Rubbers    kg
1       False                   sulphuric acid, liquid, at plant                            Manufacturing/Chemicals    kg
2       False  Polypropylene scrap, from PP thermoforming, at...                 Manufacturing/Plastics and Rubbers    kg
3        True                 electricity, high voltage, at grid         Energy/Electricity/Electricity country mix    MJ
4        True                           Gas, natural, in ground               Elementary flows/Resource/unspecified    m3
5       False                 Particulates, > 2.5 um, and < 10um       Elementary flows/Emission to air/unspecified    kg
6        True                                Propylene, at plant  Manufacturing/Chemicals/Petrochemical Manufact...    kg
7        True                            Water, process, surface                 Elementary flows/Resource/in water    kg
8       False  Treatment, sewage, to wastewater treatment, cl...  Water supply; sewerage, waste management and r...    m3
9       False                             Carbon dioxide, fossil       Elementary flows/Emission to air/unspecified    kg
10      False                                    Methane, fossil       Elementary flows/Emission to air/unspecified    kg
11       True    EDTA, ethylenediaminetetraacetic acid, at plant                    Manufacturing/Chemicals/Organic    kg
12       True      Natural gas, burned in gas motor, for storage                                             Energy    MJ
13      False                                    Nitrogen oxides       Elementary flows/Emission to air/unspecified    kg
14      False                        Hazardous waste (deposited)  Manufacturing/Metals/Primary Metal Manufacturi...    kg
15      False  VOC, volatile organic compounds, unspecified o...       Elementary flows/Emission to air/unspecified    kg
16       True                                 Tap water, at user  Water supply; sewerage, waste management and r...    kg
17      False  CUTOFF Disposal, fly ash, to unspecified landfill  Waste Management and Remediation Services/Wast...    kg
18      False                                            Fly ash                 Elementary flows/Waste/unspecified    kg
19      False                                  Hydrogen chloride     Elementary flows/Emission to water/unspecified    kg
20      False                    Dioxins and furans, unspecified       Elementary flows/Emission to air/unspecified    kg
21       True                   lime, hydrated, packed, at plant                            Manufacturing/Chemicals    kg
22       True                    Transport, lorry 7.5-16t, EURO3               Transportation and Warehousing/Truck  t*km
23       True                  CUTOFF Activated carbon, at plant     Manufacturing/Chemicals/Chemicals CUTOFF flows    kg
24      False                                       Nitric oxide       Elementary flows/Emission to air/unspecified    kg
get_total_flows: 
                                                  Flow                                           Category        Amount  Unit
0             Polyethylene, LDPE, granulate, at plant                 Manufacturing/Plastics and Rubbers  3.220000e+05    kg
1                    sulphuric acid, liquid, at plant                            Manufacturing/Chemicals  4.959288e+00    kg
2   Polypropylene scrap, from PP thermoforming, at...                 Manufacturing/Plastics and Rubbers  1.626263e+01    kg
3                  electricity, high voltage, at grid         Energy/Electricity/Electricity country mix  2.603630e+05    MJ
4                            Gas, natural, in ground               Elementary flows/Resource/unspecified  9.757576e+04    m3
5                  Particulates, > 2.5 um, and < 10um       Elementary flows/Emission to air/unspecified  9.773676e+00    kg
6                                 Propylene, at plant  Manufacturing/Chemicals/Petrochemical Manufact...  3.350101e+05    kg
7                             Water, process, surface                 Elementary flows/Resource/in water  6.505051e+05    kg
8   Treatment, sewage, to wastewater treatment, cl...  Water supply; sewerage, waste management and r...  5.204040e+05    m3
9                              Carbon dioxide, fossil       Elementary flows/Emission to air/unspecified  2.733999e+05    kg
10                                    Methane, fossil       Elementary flows/Emission to air/unspecified  3.268625e+00    kg
11    EDTA, ethylenediaminetetraacetic acid, at plant                    Manufacturing/Chemicals/Organic  3.252525e+01    kg
12      Natural gas, burned in gas motor, for storage                                             Energy  1.626263e+01    MJ
13                                    Nitrogen oxides       Elementary flows/Emission to air/unspecified  1.479736e+02    kg
14                        Hazardous waste (deposited)  Manufacturing/Metals/Primary Metal Manufacturi...  2.424242e+01    kg
15  VOC, volatile organic compounds, unspecified o...       Elementary flows/Emission to air/unspecified  1.626263e+01    kg
16                                 Tap water, at user  Water supply; sewerage, waste management and r...  1.207500e+00    kg
17  CUTOFF Disposal, fly ash, to unspecified landfill  Waste Management and Remediation Services/Wast...  8.050000e+01    kg
18                                            Fly ash                 Elementary flows/Waste/unspecified  4.830000e+01    kg
19                                  Hydrogen chloride     Elementary flows/Emission to water/unspecified  1.610000e-02    kg
20                    Dioxins and furans, unspecified       Elementary flows/Emission to air/unspecified  1.610000e-08    kg
21                   lime, hydrated, packed, at plant                            Manufacturing/Chemicals  3.220000e+01    kg
22                    Transport, lorry 7.5-16t, EURO3               Transportation and Warehousing/Truck  6.440000e+04  t*km
23                  CUTOFF Activated carbon, at plant     Manufacturing/Chemicals/Chemicals CUTOFF flows  1.610000e+00    kg
24                                       Nitric oxide       Elementary flows/Emission to air/unspecified  8.050000e-02    kg
get_direct_impacts_of: 

techflows: 
 [TechFlow(flow=Ref(id='e60dcbad-cde4-3c69-8f30-649c401ad2e5', category='Manufacturing/Plastics and Rubbers', description=None, flow_type=<FlowType.PRODUCT_FLOW: 'PRODUCT_FLOW'>, library=None, location='RNA', name='Polypropylene scrap, from PP thermoforming, at plant', process_type=None, ref_unit='kg', ref_type=<RefType.Flow: 'Flow'>), provider=Ref(id='b9c2340c-cbad-455d-b0c7-1685283dd152', category=None, description=None, flow_type=<FlowType.PRODUCT_FLOW: 'PRODUCT_FLOW'>, library=None, location=None, name='[Sim] End-of-Life Treatment: Incineration of Polypropylene Waste (Singapore)', process_type=<ProcessType.UNIT_PROCESS: 'UNIT_PROCESS'>, ref_unit=None, ref_type=<RefType.Process: 'Process'>)), TechFlow(flow=Ref(id='31cf1746-9725-3316-a50a-48b188527f13', category='Manufacturing/Plastics and Rubbers', description=None, flow_type=<FlowType.PRODUCT_FLOW: 'PRODUCT_FLOW'>, library=None, location='US', name='Polyethylene, LDPE, granulate, at plant', process_type=None, ref_unit='kg', ref_type=<RefType.Flow: 'Flow'>), provider=Ref(id='37be16b0-5497-4ac2-87e0-cbd25a86adee', category=None, description=None, flow_type=<FlowType.PRODUCT_FLOW: 'PRODUCT_FLOW'>, library=None, location=None, name='[Sim] Material Processing (Polypropylene Production)', process_type=<ProcessType.UNIT_PROCESS: 'UNIT_PROCESS'>, ref_unit=None, ref_type=<RefType.Process: 'Process'>)), TechFlow(flow=Ref(id='e60dcbad-cde4-3c69-8f30-649c401ad2e5', category='Manufacturing/Plastics and Rubbers', description=None, flow_type=<FlowType.PRODUCT_FLOW: 'PRODUCT_FLOW'>, library=None, location='RNA', name='Polypropylene scrap, from PP thermoforming, at plant', process_type=None, ref_unit='kg', ref_type=<RefType.Flow: 'Flow'>), provider=Ref(id='37be16b0-5497-4ac2-87e0-cbd25a86adee', category=None, description=None, flow_type=<FlowType.PRODUCT_FLOW: 'PRODUCT_FLOW'>, library=None, location=None, name='[Sim] Material Processing (Polypropylene Production)', process_type=<ProcessType.UNIT_PROCESS: 'UNIT_PROCESS'>, ref_unit=None, ref_type=<RefType.Process: 'Process'>))] 

[ImpactValue(amount=5060.755700000001, impact_category=Ref(id='ab2d664e-76dc-4e75-bac6-02eb66fc03d0', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GTP 20a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=5066.46637, impact_category=Ref(id='2023122a-2e95-498f-80eb-78495239ae1c', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GTP 100a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=5066.208770000001, impact_category=Ref(id='439e78f3-179e-4174-8172-1c478d8bd93d', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GWP 100a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=5069.306410000001, impact_category=Ref(id='539f8f58-0efd-47e3-b303-cfde62f5a542', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GWP 20a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>))] 

[ImpactValue(amount=2686.781010101009, impact_category=Ref(id='ab2d664e-76dc-4e75-bac6-02eb66fc03d0', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GTP 20a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=2683.6095742060597, impact_category=Ref(id='2023122a-2e95-498f-80eb-78495239ae1c', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GTP 100a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=2684.9459678787866, impact_category=Ref(id='439e78f3-179e-4174-8172-1c478d8bd93d', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GWP 100a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=2688.361737373736, impact_category=Ref(id='539f8f58-0efd-47e3-b303-cfde62f5a542', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GWP 20a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>))] 

[ImpactValue(amount=265991.31999999995, impact_category=Ref(id='ab2d664e-76dc-4e75-bac6-02eb66fc03d0', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GTP 20a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=265677.34784639993, impact_category=Ref(id='2023122a-2e95-498f-80eb-78495239ae1c', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GTP 100a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=265809.65082, impact_category=Ref(id='439e78f3-179e-4174-8172-1c478d8bd93d', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GWP 100a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>)), ImpactValue(amount=266147.812, impact_category=Ref(id='539f8f58-0efd-47e3-b303-cfde62f5a542', category='IPCC 2013', description=None, flow_type=None, library=None, location=None, name='climate change (GWP 20a)', process_type=None, ref_unit='kg CO2-Eq', ref_type=<RefType.ImpactCategory: 'ImpactCategory'>))] 


   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 273738.8567 kg CO2-Eq
     - climate change (GTP 100a): 273427.4238 kg CO2-Eq
     - climate change (GWP 100a): 273560.8056 kg CO2-Eq
     - climate change (GWP 20a): 273905.4801 kg CO2-Eq
   -------------------------------------


   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 273738.8567 kg CO2-Eq
     - climate change (GTP 100a): 273427.4238 kg CO2-Eq
     - climate change (GWP 100a): 273560.8056 kg CO2-Eq
     - climate change (GWP 20a): 273905.4801 kg CO2-Eq
   -------------------------------------

   - Analyzing contributions for key elementary flows...
An error occurred during the generative LCA calculation: 'list' object has no attribute 'impacts'
   - Cleaning up 6 temporary objects from server...


--- [FINAL VISUAL REPORT FOR: Avoided Lifecycle of Disposable Plastic Cutlery] ---
  - CALCULATION FAILED: An unexpected error occurred: 'list' object has no attribute 'impacts'
--------------------------------------------------
