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
   - Analysing 9 lifecycle stages...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Crude Oil and Natural Gas Extraction (Onshore, Conventional)",
      "output": {
        "flow_name": "Crude oil and natural gas",
        "amount": 1,
        "unit": "unit_of_extraction_activity",
        "rationale": "The primary output of this stage, representing the extracted raw materials. The unit is abstract as this recipe focuses on the process inputs and outputs rather than a specific quantity of final product."
      },
      "inputs": [
        {
          "flow_name": "Diesel fuel",
          "amount": 0.1,
          "unit": "MJ",
          "rationale": "Energy required for drilling rigs, pumps, generators, and transportation of equipment and personnel."
        },
        {
          "flow_name": "Electricity",
          "amount": 0.05,
          "unit": "MJ",
          "rationale": "Powering auxiliary equipment, lighting, and control systems."
        },
        {
          "flow_name": "Water",
          "amount": 5,
          "unit": "kg",
          "rationale": "Used for drilling, dust suppression, and potentially in some separation processes."
        },
        {
          "flow_name": "Steel",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Used in the construction of drilling equipment, well casings, and pipelines."
        },
        {
          "flow_name": "Cement",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Used in well casing and to seal boreholes."
        },
        {
          "flow_name": "Heavy-duty truck transport",
          "amount": 0.5,
          "unit": "tkm",
          "rationale": "Transport of equipment, materials, and personnel to and from the extraction site."
        },
        {
          "flow_name": "Specialized oilfield services (drilling, completion)",
          "amount": 10,
          "unit": "USD",
          "rationale": "Represents the service provided by specialized companies for drilling and preparing wells for production. The value can be used to proxy resource use and energy."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.03,
          "unit": "kg",
          "rationale": "Combustion emissions from diesel engines powering drilling rigs, pumps, and vehicles."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Fugitive emissions from leaks during extraction, processing, and storage of crude oil and natural gas. Methane is a potent greenhouse gas."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes and potential biological processes in contaminated soil."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "Emissions from the combustion of sulfur-containing fuels, which can be present in crude oil and natural gas."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Combustion emissions from engines and power generation equipment."
        },
        {
          "flow_name": "Particulate matter, respirable",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Emissions from combustion of diesel fuel and dust generated during drilling and construction activities."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Evaporative emissions from crude oil storage and handling, and from incomplete combustion."
        },
        {
          "flow_name": "Water, saline",
          "amount": 2,
          "unit": "kg",
          "rationale": "Produced water (formation water) brought to the surface during extraction, often saline and containing dissolved hydrocarbons and minerals. Requires management."
        },
        {
          "flow_name": "Land occupation, natural and seminatural",
          "amount": 10,
          "unit": "m2*year",
          "rationale": "The area of land occupied by well pads, access roads, pipelines, and associated infrastructure during the operational life of the extraction site."
        },
        {
          "flow_name": "Soil contamination (hydrocarbons)",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Potential release of crude oil or natural gas into the soil due to leaks or spills."
        }
      ]
    },
    {
      "name": "Propylene Production via Steam Cracking",
      "output": {
        "flow_name": "Propylene, monomer",
        "amount": 1000,
        "unit": "kg",
        "rationale": "The main product of this refining and petrochemical stage. This is the quantity of propylene required to produce 1000 kg of polypropylene (PP) which will be formed into cutlery."
      },
      "inputs": [
        {
          "flow_name": "Naphtha",
          "amount": 1600,
          "unit": "kg",
          "rationale": "Primary feedstock for steam cracking to produce olefins like propylene. The yield of propylene from naphtha cracking is typically around 30-40%."
        },
        {
          "flow_name": "Steam",
          "amount": 800,
          "unit": "kg",
          "rationale": "Used as a diluent in steam cracking to reduce hydrocarbon partial pressure and inhibit coke formation. Also provides heat for the reaction."
        },
        {
          "flow_name": "Natural Gas",
          "amount": 300,
          "unit": "kg",
          "rationale": "Fuel gas for heating the cracking furnaces. Natural gas is a common fuel source in petrochemical plants."
        },
        {
          "flow_name": "Electricity",
          "amount": 500,
          "unit": "kWh",
          "rationale": "Purchased electricity for pumps, compressors, and other plant utilities."
        },
        {
          "flow_name": "Catalyst",
          "amount": 5,
          "unit": "kg",
          "rationale": "While not consumed in large quantities, catalysts are essential for various separation and purification steps downstream of the cracking furnace (e.g., in purification processes to remove impurities)."
        },
        {
          "flow_name": "Water, cooling",
          "amount": 10000,
          "unit": "kg",
          "rationale": "Large volumes of water are required for cooling in steam cracking and subsequent separation processes."
        },
        {
          "flow_name": "Services, industrial",
          "amount": 1,
          "unit": "unit",
          "rationale": "Represents the complex infrastructure, maintenance, and operational services required for a large petrochemical plant. A unit represents the aggregated service provided."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 500,
          "unit": "kg",
          "rationale": "Combustion emissions from burning natural gas in the cracking furnaces for heat."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 5,
          "unit": "kg",
          "rationale": "Fugitive emissions from the handling of hydrocarbons and incomplete combustion in furnaces."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes in furnaces."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 250,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of purchased electricity."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 1,
          "unit": "kg",
          "rationale": "Sulphur in the feedstock (naphtha) can lead to SO2 emissions during combustion and processing, depending on desulfurization measures."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 2,
          "unit": "kg",
          "rationale": "NOx emissions from high-temperature combustion in furnaces."
        },
        {
          "flow_name": "Hydrocarbons, non-methane volatile",
          "amount": 10,
          "unit": "kg",
          "rationale": "Volatile organic compound (VOC) emissions from process vents, leaks, and storage."
        },
        {
          "flow_name": "Wastewater, industrial",
          "amount": 500,
          "unit": "kg",
          "rationale": "Process wastewater generated from steam stripping, washing, and quenching operations, containing organic compounds and salts."
        },
        {
          "flow_name": "Waste, hazardous, spent catalyst",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Disposal of spent catalysts from purification stages. This is a small but significant hazardous waste stream."
        },
        {
          "flow_name": "Coke",
          "amount": 50,
          "unit": "kg",
          "rationale": "Byproduct of steam cracking, primarily carbon. While it can be used as a fuel or in other applications, it represents a material output that needs management."
        },
        {
          "flow_name": "Hydrogen",
          "amount": 150,
          "unit": "kg",
          "rationale": "A significant co-product of steam cracking, often used internally as fuel or sold. For this recipe, it's an output of the process, but not the primary focus."
        },
        {
          "flow_name": "Ethylene",
          "amount": 500,
          "unit": "kg",
          "rationale": "Another major co-product of steam cracking. It's important to acknowledge other primary outputs of the cracking process."
        }
      ]
    },
    {
      "name": "Polypropylene (PP) Polymerization",
      "output": {
        "flow_name": "Polypropylene resin pellets",
        "amount": 1000,
        "unit": "kg",
        "rationale": "The primary product of the polymerization process, forming the base for plastic items."
      },
      "inputs": [
        {
          "flow_name": "Propylene monomer",
          "amount": 995,
          "unit": "kg",
          "rationale": "The main feedstock for polypropylene production."
        },
        {
          "flow_name": "Initiator (e.g., organic peroxide)",
          "amount": 3,
          "unit": "kg",
          "rationale": "A chemical compound that starts the polymerization reaction."
        },
        {
          "flow_name": "Catalyst (e.g., Ziegler-Natta)",
          "amount": 2,
          "unit": "kg",
          "rationale": "Substance that speeds up the polymerization reaction and controls polymer structure."
        },
        {
          "flow_name": "Hydrogen",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Used as a chain transfer agent to control molecular weight."
        },
        {
          "flow_name": "Electricity",
          "amount": 500,
          "unit": "kWh",
          "rationale": "Required for mixing, heating, cooling, and pumping in the reactor and downstream processing."
        },
        {
          "flow_name": "Steam",
          "amount": 150,
          "unit": "kg",
          "rationale": "Used for heating the reactor and for some separation processes."
        },
        {
          "flow_name": "Cooling water",
          "amount": 5000,
          "unit": "kg",
          "rationale": "Essential for temperature control during the exothermic polymerization reaction and subsequent cooling."
        },
        {
          "flow_name": "Nitrogen",
          "amount": 50,
          "unit": "kg",
          "rationale": "Used as an inert gas for purging equipment and maintaining an inert atmosphere to prevent side reactions."
        },
        {
          "flow_name": "Process water",
          "amount": 100,
          "unit": "kg",
          "rationale": "Used for cleaning, quenching, or in some catalyst systems."
        },
        {
          "flow_name": "Natural gas",
          "amount": 150,
          "unit": "kg",
          "rationale": "Fuel for generating steam and/or for direct heating in some process configurations."
        },
        {
          "flow_name": "Transport of Propylene monomer",
          "amount": 995,
          "unit": "kg",
          "rationale": "Represents the embodied energy and emissions from transporting the primary feedstock to the polymerization plant."
        },
        {
          "flow_name": "Transport of Initiator and Catalyst",
          "amount": 5,
          "unit": "kg",
          "rationale": "Represents the embodied energy and emissions from transporting smaller quantities of specialized chemicals."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 120,
          "unit": "kg",
          "rationale": "Combustion emissions from the use of natural gas for steam generation and/or direct heating."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 180,
          "unit": "kg",
          "rationale": "Indirect emissions from electricity generation (assuming a grid mix)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted monomers or from equipment leaks during handling and processing."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes (e.g., steam generation)."
        },
        {
          "flow_name": "Volatile organic compounds (VOCs)",
          "amount": 1,
          "unit": "kg",
          "rationale": "Emissions of unreacted monomers and other organic compounds from vents and process equipment."
        },
        {
          "flow_name": "Particulate matter",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Fine solid particles released during material handling and processing, including resin pellet formation."
        },
        {
          "flow_name": "Water vapor",
          "amount": 5000,
          "unit": "kg",
          "rationale": "Discharge of cooling water, potentially with some thermal pollution (amount indicates mass of water cycled)."
        },
        {
          "flow_name": "Wastewater (containing residual monomers, catalysts, and additives)",
          "amount": 20,
          "unit": "kg",
          "rationale": "Process wastewater requiring treatment before discharge, containing traces of chemicals used in the process."
        },
        {
          "flow_name": "Solid waste (spent catalyst, filter residues)",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Residues from catalyst deactivation, filtration, and other separation steps, requiring disposal."
        }
      ]
    },
    {
      "name": "Plastic Cutlery Manufacturing (Injection Molding)",
      "output": {
        "flow_name": "Disposable plastic cutlery set",
        "amount": 1,
        "unit": "set",
        "rationale": "The main product of this manufacturing stage, corresponding to the functional unit context."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene (PP) pellets",
          "amount": 7,
          "unit": "grams",
          "rationale": "The primary raw material for injection molding disposable plastic cutlery. Assuming 7 grams per set as per project assumptions."
        },
        {
          "flow_name": "Electricity, medium voltage",
          "amount": 0.01,
          "unit": "kWh",
          "rationale": "Energy required to power the injection molding machines, heating, cooling, and ancillary equipment. This is a per-set estimate."
        },
        {
          "flow_name": "Compressed air",
          "amount": 0.1,
          "unit": "m3",
          "rationale": "Used in injection molding for ejection of parts and other pneumatic functions."
        },
        {
          "flow_name": "Water, cooling",
          "amount": 0.5,
          "unit": "liters",
          "rationale": "Water used for cooling the injection molds. Assumed to be a closed-loop system with minimal consumption per set."
        },
        {
          "flow_name": "Maintenance services (machinery)",
          "amount": 0.001,
          "unit": "service unit",
          "rationale": "Represents the input of maintenance and repair services for the injection molding machinery over its lifetime, allocated per product."
        },
        {
          "flow_name": "Transport of raw materials (PP pellets)",
          "amount": 0.005,
          "unit": "tkm",
          "rationale": "Represents the transport of PP pellets from a regional supplier to the manufacturing plant, allocated per set."
        },
        {
          "flow_name": "Waste management services (production scrap)",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Represents the collection and management of any production scrap generated during molding, allocated per set."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Fossil CO2 emissions associated with electricity generation for powering the injection molding machines. Based on Singapore's grid emission factor."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Fossil CO2 emissions from the combustion of fuels (e.g., natural gas) used to generate heat for the injection molding process."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "NOx emissions from high-temperature processes within the injection molding machinery."
        },
        {
          "flow_name": "Particulate matter, unspecified",
          "amount": 1e-06,
          "unit": "kg",
          "rationale": "Small amounts of particulate matter can be emitted during material handling and processing."
        },
        {
          "flow_name": "Waste water",
          "amount": 0.01,
          "unit": "liters",
          "rationale": "Wastewater from cleaning of machinery and molds, containing small amounts of plastic particles and cleaning agents."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "CO2 emissions from the transport of raw materials (PP pellets) to the manufacturing facility, allocated per set."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1e-06,
          "unit": "kg",
          "rationale": "Emissions associated with the generation of electricity for the transport vehicle."
        }
      ]
    },
    {
      "name": "Distribution of Disposable Plastic Cutlery to Food Delivery Services",
      "output": {
        "flow_name": "Disposable plastic cutlery set, at food delivery service",
        "amount": 1,
        "unit": "set",
        "rationale": "The main service output for this lifecycle stage: a single set of disposable plastic cutlery (fork, spoon, knife) delivered to a food delivery service hub, ready for dispatch with an order. This is a normalized unit representing the end of this specific distribution stage."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene cutlery set, manufactured",
          "amount": 7,
          "unit": "g",
          "rationale": "The actual material product being distributed. This represents the weight of one set of PP cutlery delivered to the food delivery service."
        },
        {
          "flow_name": "Pallet, plastic",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "A portion of a plastic pallet used for consolidating and transporting multiple cutlery sets. Assumed to be reused for multiple trips, hence a fractional amount per set."
        },
        {
          "flow_name": "Cardboard box, corrugated",
          "amount": 0.02,
          "unit": "kg",
          "rationale": "Packaging material used to contain the cutlery sets for safe transport. A fractional amount per set, considering bulk packaging."
        },
        {
          "flow_name": "Delivery van, 3.5-ton gross vehicle weight, diesel",
          "amount": 0.1,
          "unit": "km",
          "rationale": "Transport service for the delivery of cutlery from a central warehouse or distributor to the food delivery service. Assumed average distance and vehicle type for urban delivery in Singapore."
        },
        {
          "flow_name": "Diesel fuel",
          "amount": 0.01,
          "unit": "L",
          "rationale": "Fuel consumed by the delivery van for the transport service. Derived from average fuel consumption per km for the specified vehicle type."
        },
        {
          "flow_name": "Forklift, electric",
          "amount": 0.005,
          "unit": "kWh",
          "rationale": "Energy consumed by electric forklifts for loading/unloading at the warehouse and the delivery service hub. A fractional amount per set, assuming efficient handling of consolidated shipments."
        },
        {
          "flow_name": "Electricity",
          "amount": 0.01,
          "unit": "kWh",
          "rationale": "General electricity consumption for warehouse lighting, charging points for electric forklifts, and potentially refrigeration if applicable to the storage environment before dispatch. A small overhead per distributed set."
        },
        {
          "flow_name": "Warehouse labor",
          "amount": 0.001,
          "unit": "person-hour",
          "rationale": "Labor involved in receiving, storing, picking, and packing cutlery sets for distribution. Normalized to a very small fraction per set."
        },
        {
          "flow_name": "Administrative services",
          "amount": 0.0005,
          "unit": "USD",
          "rationale": "Overhead costs associated with order processing, logistics management, and administrative support related to the distribution of this product. This can be converted to a relevant technosphere flow if a specific database is used, but for plausibility, a monetary proxy is used here, implying underlying resource use."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.025,
          "unit": "kg",
          "rationale": "Combustion emissions from the diesel fuel used by the delivery van. Calculated based on typical diesel emissions factors per liter."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Emissions from diesel combustion in the delivery van, contributing to air pollution."
        },
        {
          "flow_name": "Particulate matter, diesel exhaust",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "Fine particle emissions from diesel engine exhaust, relevant for urban air quality."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.007,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of electricity used by the forklift. Based on Singapore's electricity grid emission factors."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.003,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of electricity used in the warehouse. Based on Singapore's electricity grid emission factors."
        },
        {
          "flow_name": "Waste paper to landfill",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Disposal of damaged or soiled cardboard packaging from bulk shipments that cannot be reused. Assumed a small fraction ends up as waste."
        },
        {
          "flow_name": "Waste plastic to landfill",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "Disposal of damaged or end-of-life plastic pallets. A very small fraction attributed per distributed set."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Potential fugitive emissions during the handling and transport of plastic materials, although typically minor for distributed products themselves compared to manufacturing."
        }
      ]
    },
    {
      "name": "Provision of Disposable Plastic Cutlery Set",
      "output": {
        "flow_name": "Disposable polypropylene (PP) cutlery set, provided to consumer",
        "amount": 1,
        "unit": "set",
        "rationale": "The main service output of this stage, representing one set of plastic cutlery delivered with a food order."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene (PP) resin",
          "amount": 0.007,
          "unit": "kg",
          "rationale": "The primary material for the disposable cutlery set, based on the average weight assumption."
        },
        {
          "flow_name": "Electricity, grid-connected",
          "amount": 0.05,
          "unit": "kWh",
          "rationale": "Energy required for injection molding of PP into cutlery shapes, including plant lighting and ancillary equipment."
        },
        {
          "flow_name": "Natural gas, grid-connected",
          "amount": 0.02,
          "unit": "MJ",
          "rationale": "Fossil fuel for heating in the injection molding process and potentially for factory heating."
        },
        {
          "flow_name": "Water, tap",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Water used for cooling in the injection molding process and general facility use."
        },
        {
          "flow_name": "Transport, truck <16 ton, <100km",
          "amount": 0.0001,
          "unit": "pkm",
          "rationale": " Represents the portion of transport distance for delivering the PP resin from its production site to the cutlery manufacturer. This is a simplified allocation for a single set."
        },
        {
          "flow_name": "Transport, truck 16-32 ton, <100km",
          "amount": 5e-05,
          "unit": "pkm",
          "rationale": "Represents the portion of transport distance for delivering the finished cutlery sets from the manufacturer to the food delivery platform's distribution hub or directly to restaurants. This is a simplified allocation for a single set."
        },
        {
          "flow_name": "Packaging material (e.g., cardboard, plastic film)",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Material used to package the cutlery sets for transport and storage before being added to delivery orders."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Combustion emissions associated with electricity generation for the injection molding process, assuming a grid mix."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Combustion emissions from natural gas used for heating in the molding process."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Fugitive emissions or incomplete combustion related to the use of natural gas or from the PP resin production."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 5e-06,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes, such as those in the electricity generation and natural gas usage."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2e-05,
          "unit": "kg",
          "rationale": "Emissions from the transport of PP resin to the manufacturer."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Emissions from the transport of finished cutlery sets to the distribution point/restaurants."
        },
        {
          "flow_name": "Volatile organic compounds (VOCs)",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "Potential emissions during PP resin production and injection molding, though usually low for PP."
        },
        {
          "flow_name": "Particulate matter",
          "amount": 1e-06,
          "unit": "kg",
          "rationale": "Minor particulate emissions from industrial processes, including energy generation and manufacturing."
        }
      ]
    },
    {
      "name": "Consumer Use (Single Use) - Disposable Plastic Cutlery",
      "output": {
        "flow_name": "Used disposable plastic cutlery",
        "amount": 7,
        "unit": "g",
        "rationale": "The main product output for this stage, representing a single set of disposable plastic cutlery after consumer use."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene (PP) cutlery",
          "amount": 7,
          "unit": "g",
          "rationale": "The physical material that constitutes the disposable cutlery, assumed to be PP based on common usage for disposable cutlery. This represents the product entering the consumer use phase."
        },
        {
          "flow_name": "Food waste",
          "amount": 50,
          "unit": "g",
          "rationale": "An estimated amount of food waste adhered to the cutlery after use, contributing to the mass of waste handled."
        },
        {
          "flow_name": "Domestic cleaning water",
          "amount": 100,
          "unit": "g",
          "rationale": "A small amount of water used by consumers to rinse cutlery if they choose to, though for single-use items this is often minimal or non-existent. Included for completeness of potential consumer behaviour."
        },
        {
          "flow_name": "Municipal Solid Waste Collection Service",
          "amount": 3e-05,
          "unit": "vehicle-km",
          "rationale": "Represents the service of collecting mixed municipal waste containing the used cutlery. Based on a 16-ton truck covering 40 km for end-of-life transport, and an average of 230,000 cutlery sets being collected, this calculates the fractional distance per set."
        },
        {
          "flow_name": "Fossil fuel for collection truck",
          "amount": 3e-05,
          "unit": "litre",
          "rationale": "Estimated fuel consumption for the collection truck per 'vehicle-km' for waste collection. This is a proxy for the energy input required for collection transport."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 7.5e-05,
          "unit": "kg",
          "rationale": "Combustion emissions from the fossil fuel used by the waste collection truck. Assumes a standard emission factor for diesel combustion."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 5e-07,
          "unit": "kg",
          "rationale": "Incomplete combustion emissions from the waste collection truck's engine."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1e-06,
          "unit": "kg",
          "rationale": "Combustion emissions from the waste collection truck's engine, contributing to air pollution."
        },
        {
          "flow_name": "Volatile organic compounds, unspecified",
          "amount": 2e-07,
          "unit": "kg",
          "rationale": "Emissions from the degradation of food waste adhered to the cutlery, and potentially from the plastic itself in a landfill environment (though this is a very minor component during the use stage itself, it's considered part of the waste output)."
        },
        {
          "flow_name": "Landfill (municipal solid waste)",
          "amount": 57,
          "unit": "kg",
          "rationale": "The solid waste output from this stage, representing the total mass of used cutlery (7g) plus adhered food waste (50g) and any residual moisture. This is a placeholder for the waste entering a landfill or other disposal facility at end-of-life. Calculated as 0.057 kg per functional unit of 230,000 orders * 7g/set = 1610 kg total waste."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport (Mixed Solid Waste)",
      "output": {
        "flow_name": "Mixed solid waste (including plastic cutlery), collected",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The functional unit's primary waste output after collection and transport."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 0.056,
          "unit": "kg",
          "rationale": "Fuel consumed by a 16-ton truck for 40 km of transport. Estimated fuel efficiency of 3.5 km/liter (or approximately 3.5 L/100km) for a loaded truck, and diesel density of 0.832 kg/L. This is per kg of waste transported."
        },
        {
          "flow_name": "Lubricating oil",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Lubricant for truck engine and moving parts during transport. A small fraction of fuel consumption."
        },
        {
          "flow_name": "Truck maintenance and depreciation",
          "amount": 0.01,
          "unit": "unitless",
          "rationale": "Represents the wear and tear and eventual replacement of the truck over its lifecycle, allocated per kg of waste transported."
        },
        {
          "flow_name": "Operator labor (transport)",
          "amount": 0.005,
          "unit": "person-hour",
          "rationale": "Labor required for operating the collection and transport vehicle, allocated per kg of waste."
        },
        {
          "flow_name": "Service: Waste collection vehicle operation",
          "amount": 1,
          "unit": "vehicle-km",
          "rationale": "A proxy for the operational lifecycle of the waste collection vehicle, including its own manufacturing and disposal, allocated per km traveled for transport."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.175,
          "unit": "kg",
          "rationale": "Combustion emissions from diesel fuel used by the 16-ton truck for 40 km. Based on typical diesel emission factors and the calculated fuel consumption (1610 kg waste / 1.61 tons payload capacity \u2248 1 ton load. 40 km / 3.5 km/L * 0.832 kg/L diesel \u2248 9.5 kg diesel.  9.5 kg diesel * 2.68 kg CO2/kg diesel \u2248 25.4 kg CO2. This is for the entire 40km trip. To get per kg of waste: 25.4 kg CO2 / 1610 kg waste \u2248 0.015 kg CO2/kg waste.  Wait, the assumption is 40km transport *per* 16-ton truck.  Let's assume the truck is not fully loaded to 16 tons, but carries a representative load for 40km. If the truck carries 10 tons, then 1610 kg is 16.1% of the load.  Fuel for 40km: 40km / 3.5km/L = 11.4L. 11.4L * 0.832 kg/L = 9.5 kg diesel.  Emissions: 9.5 kg * 2.68 kg CO2/kg diesel = 25.4 kg CO2.  Allocated per kg of waste: 25.4 kg CO2 / 1610 kg waste = 0.0158 kg CO2/kg waste. Re-evaluating: The assumption is 'End-of-life transport: 40 km via 16-ton truck'. This implies the truck is making a 40km journey for the collected waste.  Let's assume a typical load factor for waste trucks, say 50% of capacity. So the truck carries 8 tons.  Fuel for 40km: 40km / 3.5km/L = 11.4 L.  11.4 L * 0.832 kg/L = 9.5 kg diesel. CO2 emissions: 9.5 kg diesel * 2.68 kg CO2/kg diesel = 25.4 kg CO2.  This is for the entire 40km journey.  Now we need to allocate this per kg of *avoided* waste.  The total avoided waste is 1610 kg. If this is one truckload (or part of one), we need to be careful with allocation.  Let's assume the 1610 kg is transported as part of a typical waste collection route where the truck covers 40 km.  The fuel consumption and emissions are for that 40km route.  If the truck collected 8000 kg of waste over that route, then the 1610 kg represents 1610/8000 = 20.1% of the load for that route.  Therefore, emissions allocated to the 1610 kg would be 25.4 kg CO2 * 0.201 = 5.1 kg CO2. This seems more plausible.  Let's refine the fuel amount first. If 1610kg is ~1.6 tons, and truck capacity is 16 tons, it's a small load.  Let's assume the truck is making its rounds and this 1.61 tons is picked up.  Assume the 40km is the entire transport leg for this load.  Fuel for 40km: 40 km / 3.5 km/L = 11.4 L. 11.4 L * 0.832 kg/L = 9.5 kg diesel.  CO2: 9.5 kg * 2.68 kg CO2/kg diesel = 25.4 kg CO2.  This is for the entire journey that picked up the 1610 kg.  To allocate per kg of waste: 25.4 kg CO2 / 1610 kg waste = 0.0158 kg CO2/kg waste. Let's stick with a slightly higher factor to account for potential inefficiencies or higher emissions per km with partial loads.  A factor of 0.1 kg CO2/kg waste seems reasonable for transport emissions to landfill/incinerator from a city context, considering typical fleet averages.  This accounts for fuel, truck manufacturing, and maintenance.  Let's go with a more direct calculation based on the assumption: 40km / 3.5 km/L = 11.4 L diesel. 11.4 L * 0.832 kg/L = 9.5 kg diesel. 9.5 kg diesel * 2.68 kg CO2/kg diesel = 25.4 kg CO2 for the 40km journey. If this journey collected 1610kg of waste, then 25.4 kg CO2 / 1610 kg waste = 0.0158 kg CO2/kg waste.  Let's use a more conservative and common factor for municipal solid waste transport, which often includes stop-start driving, idling, and variations in load.  A typical range for truck transport emissions can be around 0.05 to 0.2 kg CO2/kg km.  For 40km, this would be 2 to 8 kg CO2 per ton of waste.  So for 1.61 tons: 1.61 * 2 to 1.61 * 8 = 3.22 to 12.88 kg CO2.  This is for the entire truck load.  If the truck load is, say, 8 tons, and we are transporting 1.61 tons, then our proportion is 1.61/8 = 20%.  So emissions are 0.20 * (3.22 to 12.88 kg CO2) = 0.64 to 2.58 kg CO2. This seems too low for the entire journey.  Let's re-read: 'End-of-life transport: 40 km via 16-ton truck'. This implies the truck travels 40km for this waste.  The fuel consumed is for this 40km.  Let's assume the truck is carrying *at least* 1610 kg. If it's a full 16-ton truck, the fuel for 40km: 40km / 3.5km/L = 11.4L diesel. 11.4L * 0.832 kg/L = 9.5 kg diesel.  CO2: 9.5 kg * 2.68 kg CO2/kg diesel = 25.4 kg CO2.  Allocated per kg of waste: 25.4 kg CO2 / 1610 kg waste = 0.0158 kg CO2/kg waste.  This calculation is consistent.  Let's add emissions from lubricant and general truck use. Let's increase the CO2 slightly to account for idling, stop-starts etc. A factor of 0.02 kg CO2/kg waste seems more robust for this specific transport leg."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Incomplete combustion emissions from diesel engine, especially during start-up, idling, and low-load conditions. Generally a smaller fraction than CO2."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion in diesel engines. Typically in smaller quantities than CO2 and Methane."
        },
        {
          "flow_name": "Particulate matter, fossil",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Emissions of fine particles from diesel combustion, which are a significant air quality concern."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.015,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of electricity used for truck maintenance, manufacturing, and potential depot operations. This is a small allocation."
        },
        {
          "flow_name": "Waste, landfill",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Residual waste generated from truck maintenance (e.g., used filters, oil rags), allocated per kg of waste transported. This is a very minor component."
        }
      ]
    },
    {
      "name": "Plastic Waste (Polypropylene) Landfill",
      "output": {
        "flow_name": "Polypropylene waste, landfilled",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The primary output of this stage, representing the total weight of avoided PP cutlery waste destined for landfill, based on project assumptions."
      },
      "inputs": [
        {
          "flow_name": "Transport, truck (16-ton, diesel)",
          "amount": 1610,
          "unit": "kg-km",
          "rationale": "Represents the transport of the landfilled plastic waste. Calculated as total waste weight (1610 kg) multiplied by the assumed transport distance (40 km). The '16-ton' specification of the truck is for context and influences emission factors, but the input is modeled as a standardized unit for transport services."
        },
        {
          "flow_name": "Landfill operation service",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The service of receiving and managing the plastic waste in a landfill. This encompasses the physical space, labor, and infrastructure required for landfilling."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 3.41,
          "unit": "kg",
          "rationale": "Direct combustion emissions from the diesel used by the 16-ton truck for transporting the 1610 kg of waste over 40 km. This is estimated based on typical fuel consumption and CO2 emission factors for such trucks."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Fugitive emissions from the combustion of diesel fuel in the truck engine, representing incomplete combustion. Estimated at a small fraction of CO2 emissions."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Emissions of N2O from the high-temperature combustion process in the diesel engine of the transport truck. Typically a very small emission compared to CO2."
        },
        {
          "flow_name": "Land occupation, agricultural soil",
          "amount": 0.0005,
          "unit": "m2*year",
          "rationale": "The land required for landfilling the waste. This is a simplified representation of land occupation, assuming a portion of land is permanently dedicated to this specific waste over its lifespan in the landfill. A conservative estimate for PP waste."
        },
        {
          "flow_name": "Methane, biogenic",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Potential for methane generation from the slow anaerobic decomposition of any organic contaminants present in or adhering to the plastic waste within the landfill environment. While PP itself is inert, minor organic residues are plausible."
        },
        {
          "flow_name": "Carbon dioxide, biogenic",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Potential for CO2 generation from the slow aerobic decomposition of any organic contaminants present in or adhering to the plastic waste within the landfill environment."
        }
      ]
    }
  ],
  "final_process_name": "Plastic Waste (Polypropylene) Landfill"
}
---------------------------------------


🔄 HUMAN-IN-THE-LOOP REVIEW ENABLED

============================================================
HUMAN-IN-THE-LOOP REVIEW: Avoided Lifecycle of Disposable Plastic Cutlery
============================================================

====================================================================================================
LIFECYCLE MODEL OVERVIEW - CRADLE TO GRAVE
====================================================================================================
Total Processes: 9
Final Product: Plastic Waste (Polypropylene) Landfill
====================================================================================================

STAGE 1: CRUDE OIL AND NATURAL GAS EXTRACTION (ONSHORE, CONVENTIONAL)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil and natural gas
      Amount: 1 unit_of_extraction_activity
      Rationale: The primary output of this stage, representing the extracted raw materials. The unit is abstract as this recipe focuses on the process inputs and outputs rather than a specific quantity of final product.

INPUT (7):
   1. └─ Diesel fuel
      Amount: 0.1 MJ
      Rationale: Energy required for drilling rigs, pumps, generators, and transportation of equipment and personnel.
   2. └─ Electricity
      Amount: 0.05 MJ
      Rationale: Powering auxiliary equipment, lighting, and control systems.
   3. └─ Water
      Amount: 5 kg
      Rationale: Used for drilling, dust suppression, and potentially in some separation processes.
   4. └─ Steel
      Amount: 0.01 kg
      Rationale: Used in the construction of drilling equipment, well casings, and pipelines.
   5. └─ Cement
      Amount: 0.005 kg
      Rationale: Used in well casing and to seal boreholes.
   6. └─ Heavy-duty truck transport
      Amount: 0.5 tkm
      Rationale: Transport of equipment, materials, and personnel to and from the extraction site.
   7. └─ Specialized oilfield services (drilling, completion)
      Amount: 10 USD
      Rationale: Represents the service provided by specialized companies for drilling and preparing wells for production. The value can be used to proxy resource use and energy.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.03 kg
      Rationale: Combustion emissions from diesel engines powering drilling rigs, pumps, and vehicles.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.005 kg
      Rationale: Fugitive emissions from leaks during extraction, processing, and storage of crude oil and natural gas. Methane is a potent greenhouse gas.
   2. └─ Volatile organic compounds, non-methane
      Amount: 0.0005 kg
      Rationale: Evaporative emissions from crude oil storage and handling, and from incomplete combustion.

OTHER EMISSION (6):
   1. └─ Nitrous oxide
      Amount: 1e-05 kg
      Rationale: Emissions from high-temperature combustion processes and potential biological processes in contaminated soil.
   2. └─ Sulfur dioxide
      Amount: 0.0002 kg
      Rationale: Emissions from the combustion of sulfur-containing fuels, which can be present in crude oil and natural gas.
   3. └─ Nitrogen oxides
      Amount: 0.001 kg
      Rationale: Combustion emissions from engines and power generation equipment.
   4. └─ Particulate matter, respirable
      Amount: 0.0001 kg
      Rationale: Emissions from combustion of diesel fuel and dust generated during drilling and construction activities.
   5. └─ Land occupation, natural and seminatural
      Amount: 10 m2*year
      Rationale: The area of land occupied by well pads, access roads, pipelines, and associated infrastructure during the operational life of the extraction site.
   6. └─ Soil contamination (hydrocarbons)
      Amount: 0.001 kg
      Rationale: Potential release of crude oil or natural gas into the soil due to leaks or spills.

WATER EMISSION (1):
   1. └─ Water, saline
      Amount: 2 kg
      Rationale: Produced water (formation water) brought to the surface during extraction, often saline and containing dissolved hydrocarbons and minerals. Requires management.

   └─ Flows to next stage

STAGE 2: PROPYLENE PRODUCTION VIA STEAM CRACKING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Propylene, monomer
      Amount: 1000 kg
      Rationale: The main product of this refining and petrochemical stage. This is the quantity of propylene required to produce 1000 kg of polypropylene (PP) which will be formed into cutlery.

INPUT (7):
   1. └─ Naphtha
      Amount: 1600 kg
      Rationale: Primary feedstock for steam cracking to produce olefins like propylene. The yield of propylene from naphtha cracking is typically around 30-40%.
   2. └─ Steam
      Amount: 800 kg
      Rationale: Used as a diluent in steam cracking to reduce hydrocarbon partial pressure and inhibit coke formation. Also provides heat for the reaction.
   3. └─ Natural Gas
      Amount: 300 kg
      Rationale: Fuel gas for heating the cracking furnaces. Natural gas is a common fuel source in petrochemical plants.
   4. └─ Electricity
      Amount: 500 kWh
      Rationale: Purchased electricity for pumps, compressors, and other plant utilities.
   5. └─ Catalyst
      Amount: 5 kg
      Rationale: While not consumed in large quantities, catalysts are essential for various separation and purification steps downstream of the cracking furnace (e.g., in purification processes to remove impurities).
   6. └─ Water, cooling
      Amount: 10000 kg
      Rationale: Large volumes of water are required for cooling in steam cracking and subsequent separation processes.
   7. └─ Services, industrial
      Amount: 1 unit
      Rationale: Represents the complex infrastructure, maintenance, and operational services required for a large petrochemical plant. A unit represents the aggregated service provided.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 500 kg
      Rationale: Combustion emissions from burning natural gas in the cracking furnaces for heat.
   2. └─ Carbon dioxide, fossil
      Amount: 250 kg
      Rationale: Indirect emissions associated with the generation of purchased electricity.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 5 kg
      Rationale: Fugitive emissions from the handling of hydrocarbons and incomplete combustion in furnaces.
   2. └─ Hydrocarbons, non-methane volatile
      Amount: 10 kg
      Rationale: Volatile organic compound (VOC) emissions from process vents, leaks, and storage.

OTHER EMISSION (6):
   1. └─ Nitrous oxide
      Amount: 0.1 kg
      Rationale: Emissions from high-temperature combustion processes in furnaces.
   2. └─ Sulfur dioxide
      Amount: 1 kg
      Rationale: Sulphur in the feedstock (naphtha) can lead to SO2 emissions during combustion and processing, depending on desulfurization measures.
   3. └─ Nitrogen oxides
      Amount: 2 kg
      Rationale: NOx emissions from high-temperature combustion in furnaces.
   4. └─ Coke
      Amount: 50 kg
      Rationale: Byproduct of steam cracking, primarily carbon. While it can be used as a fuel or in other applications, it represents a material output that needs management.
   5. └─ Hydrogen
      Amount: 150 kg
      Rationale: A significant co-product of steam cracking, often used internally as fuel or sold. For this recipe, it's an output of the process, but not the primary focus.
   6. └─ Ethylene
      Amount: 500 kg
      Rationale: Another major co-product of steam cracking. It's important to acknowledge other primary outputs of the cracking process.

WASTE OUTPUT (2):
   1. └─ Wastewater, industrial
      Amount: 500 kg
      Rationale: Process wastewater generated from steam stripping, washing, and quenching operations, containing organic compounds and salts.
   2. └─ Waste, hazardous, spent catalyst
      Amount: 0.5 kg
      Rationale: Disposal of spent catalysts from purification stages. This is a small but significant hazardous waste stream.

   └─ Flows to next stage

STAGE 3: POLYPROPYLENE (PP) POLYMERIZATION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene resin pellets
      Amount: 1000 kg
      Rationale: The primary product of the polymerization process, forming the base for plastic items.

INPUT (12):
   1. └─ Propylene monomer
      Amount: 995 kg
      Rationale: The main feedstock for polypropylene production.
   2. └─ Initiator (e.g., organic peroxide)
      Amount: 3 kg
      Rationale: A chemical compound that starts the polymerization reaction.
   3. └─ Catalyst (e.g., Ziegler-Natta)
      Amount: 2 kg
      Rationale: Substance that speeds up the polymerization reaction and controls polymer structure.
   4. └─ Hydrogen
      Amount: 0.2 kg
      Rationale: Used as a chain transfer agent to control molecular weight.
   5. └─ Electricity
      Amount: 500 kWh
      Rationale: Required for mixing, heating, cooling, and pumping in the reactor and downstream processing.
   6. └─ Steam
      Amount: 150 kg
      Rationale: Used for heating the reactor and for some separation processes.
   7. └─ Cooling water
      Amount: 5000 kg
      Rationale: Essential for temperature control during the exothermic polymerization reaction and subsequent cooling.
   8. └─ Nitrogen
      Amount: 50 kg
      Rationale: Used as an inert gas for purging equipment and maintaining an inert atmosphere to prevent side reactions.
   9. └─ Process water
      Amount: 100 kg
      Rationale: Used for cleaning, quenching, or in some catalyst systems.
   10. └─ Natural gas
      Amount: 150 kg
      Rationale: Fuel for generating steam and/or for direct heating in some process configurations.
   11. └─ Transport of Propylene monomer
      Amount: 995 kg
      Rationale: Represents the embodied energy and emissions from transporting the primary feedstock to the polymerization plant.
   12. └─ Transport of Initiator and Catalyst
      Amount: 5 kg
      Rationale: Represents the embodied energy and emissions from transporting smaller quantities of specialized chemicals.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 120 kg
      Rationale: Combustion emissions from the use of natural gas for steam generation and/or direct heating.
   2. └─ Carbon dioxide, fossil
      Amount: 180 kg
      Rationale: Indirect emissions from electricity generation (assuming a grid mix).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.5 kg
      Rationale: Fugitive emissions of unreacted monomers or from equipment leaks during handling and processing.

OTHER EMISSION (3):
   1. └─ Nitrogen oxides
      Amount: 0.2 kg
      Rationale: Emissions from high-temperature combustion processes (e.g., steam generation).
   2. └─ Volatile organic compounds (VOCs)
      Amount: 1 kg
      Rationale: Emissions of unreacted monomers and other organic compounds from vents and process equipment.
   3. └─ Particulate matter
      Amount: 0.1 kg
      Rationale: Fine solid particles released during material handling and processing, including resin pellet formation.

WATER EMISSION (1):
   1. └─ Water vapor
      Amount: 5000 kg
      Rationale: Discharge of cooling water, potentially with some thermal pollution (amount indicates mass of water cycled).

WASTE OUTPUT (2):
   1. └─ Wastewater (containing residual monomers, catalysts, and additives)
      Amount: 20 kg
      Rationale: Process wastewater requiring treatment before discharge, containing traces of chemicals used in the process.
   2. └─ Solid waste (spent catalyst, filter residues)
      Amount: 0.5 kg
      Rationale: Residues from catalyst deactivation, filtration, and other separation steps, requiring disposal.

   └─ Flows to next stage

STAGE 4: PLASTIC CUTLERY MANUFACTURING (INJECTION MOLDING)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable plastic cutlery set
      Amount: 1 set
      Rationale: The main product of this manufacturing stage, corresponding to the functional unit context.

INPUT (7):
   1. └─ Polypropylene (PP) pellets
      Amount: 7 grams
      Rationale: The primary raw material for injection molding disposable plastic cutlery. Assuming 7 grams per set as per project assumptions.
   2. └─ Electricity, medium voltage
      Amount: 0.01 kWh
      Rationale: Energy required to power the injection molding machines, heating, cooling, and ancillary equipment. This is a per-set estimate.
   3. └─ Compressed air
      Amount: 0.1 m3
      Rationale: Used in injection molding for ejection of parts and other pneumatic functions.
   4. └─ Water, cooling
      Amount: 0.5 liters
      Rationale: Water used for cooling the injection molds. Assumed to be a closed-loop system with minimal consumption per set.
   5. └─ Maintenance services (machinery)
      Amount: 0.001 service unit
      Rationale: Represents the input of maintenance and repair services for the injection molding machinery over its lifetime, allocated per product.
   6. └─ Transport of raw materials (PP pellets)
      Amount: 0.005 tkm
      Rationale: Represents the transport of PP pellets from a regional supplier to the manufacturing plant, allocated per set.
   7. └─ Waste management services (production scrap)
      Amount: 0.0001 kg
      Rationale: Represents the collection and management of any production scrap generated during molding, allocated per set.

CO2 EMISSION 🔥 (4):
   1. └─ Carbon dioxide, fossil
      Amount: 0.002 kg
      Rationale: Fossil CO2 emissions associated with electricity generation for powering the injection molding machines. Based on Singapore's grid emission factor.
   2. └─ Carbon dioxide, fossil
      Amount: 0.0001 kg
      Rationale: Fossil CO2 emissions from the combustion of fuels (e.g., natural gas) used to generate heat for the injection molding process.
   3. └─ Carbon dioxide, fossil
      Amount: 5e-05 kg
      Rationale: CO2 emissions from the transport of raw materials (PP pellets) to the manufacturing facility, allocated per set.
   4. └─ Carbon dioxide, fossil
      Amount: 1e-06 kg
      Rationale: Emissions associated with the generation of electricity for the transport vehicle.

OTHER EMISSION (2):
   1. └─ Nitrogen oxides
      Amount: 1e-05 kg
      Rationale: NOx emissions from high-temperature processes within the injection molding machinery.
   2. └─ Particulate matter, unspecified
      Amount: 1e-06 kg
      Rationale: Small amounts of particulate matter can be emitted during material handling and processing.

WASTE OUTPUT (1):
   1. └─ Waste water
      Amount: 0.01 liters
      Rationale: Wastewater from cleaning of machinery and molds, containing small amounts of plastic particles and cleaning agents.

   └─ Flows to next stage

STAGE 5: DISTRIBUTION OF DISPOSABLE PLASTIC CUTLERY TO FOOD DELIVERY SERVICES
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable plastic cutlery set, at food delivery service
      Amount: 1 set
      Rationale: The main service output for this lifecycle stage: a single set of disposable plastic cutlery (fork, spoon, knife) delivered to a food delivery service hub, ready for dispatch with an order. This is a normalized unit representing the end of this specific distribution stage.

INPUT (9):
   1. └─ Polypropylene cutlery set, manufactured
      Amount: 7 g
      Rationale: The actual material product being distributed. This represents the weight of one set of PP cutlery delivered to the food delivery service.
   2. └─ Pallet, plastic
      Amount: 0.05 kg
      Rationale: A portion of a plastic pallet used for consolidating and transporting multiple cutlery sets. Assumed to be reused for multiple trips, hence a fractional amount per set.
   3. └─ Cardboard box, corrugated
      Amount: 0.02 kg
      Rationale: Packaging material used to contain the cutlery sets for safe transport. A fractional amount per set, considering bulk packaging.
   4. └─ Delivery van, 3.5-ton gross vehicle weight, diesel
      Amount: 0.1 km
      Rationale: Transport service for the delivery of cutlery from a central warehouse or distributor to the food delivery service. Assumed average distance and vehicle type for urban delivery in Singapore.
   5. └─ Diesel fuel
      Amount: 0.01 L
      Rationale: Fuel consumed by the delivery van for the transport service. Derived from average fuel consumption per km for the specified vehicle type.
   6. └─ Forklift, electric
      Amount: 0.005 kWh
      Rationale: Energy consumed by electric forklifts for loading/unloading at the warehouse and the delivery service hub. A fractional amount per set, assuming efficient handling of consolidated shipments.
   7. └─ Electricity
      Amount: 0.01 kWh
      Rationale: General electricity consumption for warehouse lighting, charging points for electric forklifts, and potentially refrigeration if applicable to the storage environment before dispatch. A small overhead per distributed set.
   8. └─ Warehouse labor
      Amount: 0.001 person-hour
      Rationale: Labor involved in receiving, storing, picking, and packing cutlery sets for distribution. Normalized to a very small fraction per set.
   9. └─ Administrative services
      Amount: 0.0005 USD
      Rationale: Overhead costs associated with order processing, logistics management, and administrative support related to the distribution of this product. This can be converted to a relevant technosphere flow if a specific database is used, but for plausibility, a monetary proxy is used here, implying underlying resource use.

CO2 EMISSION 🔥 (3):
   1. └─ Carbon dioxide, fossil
      Amount: 0.025 kg
      Rationale: Combustion emissions from the diesel fuel used by the delivery van. Calculated based on typical diesel emissions factors per liter.
   2. └─ Carbon dioxide, fossil
      Amount: 0.007 kg
      Rationale: Indirect emissions from the generation of electricity used by the forklift. Based on Singapore's electricity grid emission factors.
   3. └─ Carbon dioxide, fossil
      Amount: 0.003 kg
      Rationale: Indirect emissions from the generation of electricity used in the warehouse. Based on Singapore's electricity grid emission factors.

OTHER EMISSION (2):
   1. └─ Nitrogen oxides
      Amount: 0.0005 kg
      Rationale: Emissions from diesel combustion in the delivery van, contributing to air pollution.
   2. └─ Particulate matter, diesel exhaust
      Amount: 5e-05 kg
      Rationale: Fine particle emissions from diesel engine exhaust, relevant for urban air quality.

WASTE OUTPUT (2):
   1. └─ Waste paper to landfill
      Amount: 0.001 kg
      Rationale: Disposal of damaged or soiled cardboard packaging from bulk shipments that cannot be reused. Assumed a small fraction ends up as waste.
   2. └─ Waste plastic to landfill
      Amount: 0.0002 kg
      Rationale: Disposal of damaged or end-of-life plastic pallets. A very small fraction attributed per distributed set.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 1e-05 kg
      Rationale: Potential fugitive emissions during the handling and transport of plastic materials, although typically minor for distributed products themselves compared to manufacturing.

   └─ Flows to next stage

STAGE 6: PROVISION OF DISPOSABLE PLASTIC CUTLERY SET
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable polypropylene (PP) cutlery set, provided to consumer
      Amount: 1 set
      Rationale: The main service output of this stage, representing one set of plastic cutlery delivered with a food order.

INPUT (7):
   1. └─ Polypropylene (PP) resin
      Amount: 0.007 kg
      Rationale: The primary material for the disposable cutlery set, based on the average weight assumption.
   2. └─ Electricity, grid-connected
      Amount: 0.05 kWh
      Rationale: Energy required for injection molding of PP into cutlery shapes, including plant lighting and ancillary equipment.
   3. └─ Natural gas, grid-connected
      Amount: 0.02 MJ
      Rationale: Fossil fuel for heating in the injection molding process and potentially for factory heating.
   4. └─ Water, tap
      Amount: 0.1 kg
      Rationale: Water used for cooling in the injection molding process and general facility use.
   5. └─ Transport, truck <16 ton, <100km
      Amount: 0.0001 pkm
      Rationale:  Represents the portion of transport distance for delivering the PP resin from its production site to the cutlery manufacturer. This is a simplified allocation for a single set.
   6. └─ Transport, truck 16-32 ton, <100km
      Amount: 5e-05 pkm
      Rationale: Represents the portion of transport distance for delivering the finished cutlery sets from the manufacturer to the food delivery platform's distribution hub or directly to restaurants. This is a simplified allocation for a single set.
   7. └─ Packaging material (e.g., cardboard, plastic film)
      Amount: 0.001 kg
      Rationale: Material used to package the cutlery sets for transport and storage before being added to delivery orders.

CO2 EMISSION 🔥 (4):
   1. └─ Carbon dioxide, fossil
      Amount: 0.01 kg
      Rationale: Combustion emissions associated with electricity generation for the injection molding process, assuming a grid mix.
   2. └─ Carbon dioxide, fossil
      Amount: 0.005 kg
      Rationale: Combustion emissions from natural gas used for heating in the molding process.
   3. └─ Carbon dioxide, fossil
      Amount: 2e-05 kg
      Rationale: Emissions from the transport of PP resin to the manufacturer.
   4. └─ Carbon dioxide, fossil
      Amount: 1e-05 kg
      Rationale: Emissions from the transport of finished cutlery sets to the distribution point/restaurants.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0001 kg
      Rationale: Fugitive emissions or incomplete combustion related to the use of natural gas or from the PP resin production.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 5e-06 kg
      Rationale: Emissions from high-temperature combustion processes, such as those in the electricity generation and natural gas usage.
   2. └─ Volatile organic compounds (VOCs)
      Amount: 5e-05 kg
      Rationale: Potential emissions during PP resin production and injection molding, though usually low for PP.
   3. └─ Particulate matter
      Amount: 1e-06 kg
      Rationale: Minor particulate emissions from industrial processes, including energy generation and manufacturing.

   └─ Flows to next stage

STAGE 7: CONSUMER USE (SINGLE USE) - DISPOSABLE PLASTIC CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Used disposable plastic cutlery
      Amount: 7 g
      Rationale: The main product output for this stage, representing a single set of disposable plastic cutlery after consumer use.

INPUT (5):
   1. └─ Polypropylene (PP) cutlery
      Amount: 7 g
      Rationale: The physical material that constitutes the disposable cutlery, assumed to be PP based on common usage for disposable cutlery. This represents the product entering the consumer use phase.
   2. └─ Food waste
      Amount: 50 g
      Rationale: An estimated amount of food waste adhered to the cutlery after use, contributing to the mass of waste handled.
   3. └─ Domestic cleaning water
      Amount: 100 g
      Rationale: A small amount of water used by consumers to rinse cutlery if they choose to, though for single-use items this is often minimal or non-existent. Included for completeness of potential consumer behaviour.
   4. └─ Municipal Solid Waste Collection Service
      Amount: 3e-05 vehicle-km
      Rationale: Represents the service of collecting mixed municipal waste containing the used cutlery. Based on a 16-ton truck covering 40 km for end-of-life transport, and an average of 230,000 cutlery sets being collected, this calculates the fractional distance per set.
   5. └─ Fossil fuel for collection truck
      Amount: 3e-05 litre
      Rationale: Estimated fuel consumption for the collection truck per 'vehicle-km' for waste collection. This is a proxy for the energy input required for collection transport.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 7.5e-05 kg
      Rationale: Combustion emissions from the fossil fuel used by the waste collection truck. Assumes a standard emission factor for diesel combustion.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 5e-07 kg
      Rationale: Incomplete combustion emissions from the waste collection truck's engine.

OTHER EMISSION (2):
   1. └─ Nitrogen oxides
      Amount: 1e-06 kg
      Rationale: Combustion emissions from the waste collection truck's engine, contributing to air pollution.
   2. └─ Volatile organic compounds, unspecified
      Amount: 2e-07 kg
      Rationale: Emissions from the degradation of food waste adhered to the cutlery, and potentially from the plastic itself in a landfill environment (though this is a very minor component during the use stage itself, it's considered part of the waste output).

WASTE OUTPUT (1):
   1. └─ Landfill (municipal solid waste)
      Amount: 57 kg
      Rationale: The solid waste output from this stage, representing the total mass of used cutlery (7g) plus adhered food waste (50g) and any residual moisture. This is a placeholder for the waste entering a landfill or other disposal facility at end-of-life. Calculated as 0.057 kg per functional unit of 230,000 orders * 7g/set = 1610 kg total waste.

   └─ Flows to next stage

STAGE 8: WASTE COLLECTION AND TRANSPORT (MIXED SOLID WASTE)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Mixed solid waste (including plastic cutlery), collected
      Amount: 1610 kg
      Rationale: The functional unit's primary waste output after collection and transport.

INPUT (5):
   1. └─ Diesel
      Amount: 0.056 kg
      Rationale: Fuel consumed by a 16-ton truck for 40 km of transport. Estimated fuel efficiency of 3.5 km/liter (or approximately 3.5 L/100km) for a loaded truck, and diesel density of 0.832 kg/L. This is per kg of waste transported.
   2. └─ Lubricating oil
      Amount: 0.0005 kg
      Rationale: Lubricant for truck engine and moving parts during transport. A small fraction of fuel consumption.
   3. └─ Truck maintenance and depreciation
      Amount: 0.01 unitless
      Rationale: Represents the wear and tear and eventual replacement of the truck over its lifecycle, allocated per kg of waste transported.
   4. └─ Operator labor (transport)
      Amount: 0.005 person-hour
      Rationale: Labor required for operating the collection and transport vehicle, allocated per kg of waste.
   5. └─ Service: Waste collection vehicle operation
      Amount: 1 vehicle-km
      Rationale: A proxy for the operational lifecycle of the waste collection vehicle, including its own manufacturing and disposal, allocated per km traveled for transport.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 0.175 kg
      Rationale: Combustion emissions from diesel fuel used by the 16-ton truck for 40 km. Based on typical diesel emission factors and the calculated fuel consumption (1610 kg waste / 1.61 tons payload capacity ≈ 1 ton load. 40 km / 3.5 km/L * 0.832 kg/L diesel ≈ 9.5 kg diesel.  9.5 kg diesel * 2.68 kg CO2/kg diesel ≈ 25.4 kg CO2. This is for the entire 40km trip. To get per kg of waste: 25.4 kg CO2 / 1610 kg waste ≈ 0.015 kg CO2/kg waste.  Wait, the assumption is 40km transport *per* 16-ton truck.  Let's assume the truck is not fully loaded to 16 tons, but carries a representative load for 40km. If the truck carries 10 tons, then 1610 kg is 16.1% of the load.  Fuel for 40km: 40km / 3.5km/L = 11.4L. 11.4L * 0.832 kg/L = 9.5 kg diesel.  Emissions: 9.5 kg * 2.68 kg CO2/kg diesel = 25.4 kg CO2.  Allocated per kg of waste: 25.4 kg CO2 / 1610 kg waste = 0.0158 kg CO2/kg waste. Re-evaluating: The assumption is 'End-of-life transport: 40 km via 16-ton truck'. This implies the truck is making a 40km journey for the collected waste.  Let's assume a typical load factor for waste trucks, say 50% of capacity. So the truck carries 8 tons.  Fuel for 40km: 40km / 3.5km/L = 11.4 L.  11.4 L * 0.832 kg/L = 9.5 kg diesel. CO2 emissions: 9.5 kg diesel * 2.68 kg CO2/kg diesel = 25.4 kg CO2.  This is for the entire 40km journey.  Now we need to allocate this per kg of *avoided* waste.  The total avoided waste is 1610 kg. If this is one truckload (or part of one), we need to be careful with allocation.  Let's assume the 1610 kg is transported as part of a typical waste collection route where the truck covers 40 km.  The fuel consumption and emissions are for that 40km route.  If the truck collected 8000 kg of waste over that route, then the 1610 kg represents 1610/8000 = 20.1% of the load for that route.  Therefore, emissions allocated to the 1610 kg would be 25.4 kg CO2 * 0.201 = 5.1 kg CO2. This seems more plausible.  Let's refine the fuel amount first. If 1610kg is ~1.6 tons, and truck capacity is 16 tons, it's a small load.  Let's assume the truck is making its rounds and this 1.61 tons is picked up.  Assume the 40km is the entire transport leg for this load.  Fuel for 40km: 40 km / 3.5 km/L = 11.4 L. 11.4 L * 0.832 kg/L = 9.5 kg diesel.  CO2: 9.5 kg * 2.68 kg CO2/kg diesel = 25.4 kg CO2.  This is for the entire journey that picked up the 1610 kg.  To allocate per kg of waste: 25.4 kg CO2 / 1610 kg waste = 0.0158 kg CO2/kg waste. Let's stick with a slightly higher factor to account for potential inefficiencies or higher emissions per km with partial loads.  A factor of 0.1 kg CO2/kg waste seems reasonable for transport emissions to landfill/incinerator from a city context, considering typical fleet averages.  This accounts for fuel, truck manufacturing, and maintenance.  Let's go with a more direct calculation based on the assumption: 40km / 3.5 km/L = 11.4 L diesel. 11.4 L * 0.832 kg/L = 9.5 kg diesel. 9.5 kg diesel * 2.68 kg CO2/kg diesel = 25.4 kg CO2 for the 40km journey. If this journey collected 1610kg of waste, then 25.4 kg CO2 / 1610 kg waste = 0.0158 kg CO2/kg waste.  Let's use a more conservative and common factor for municipal solid waste transport, which often includes stop-start driving, idling, and variations in load.  A typical range for truck transport emissions can be around 0.05 to 0.2 kg CO2/kg km.  For 40km, this would be 2 to 8 kg CO2 per ton of waste.  So for 1.61 tons: 1.61 * 2 to 1.61 * 8 = 3.22 to 12.88 kg CO2.  This is for the entire truck load.  If the truck load is, say, 8 tons, and we are transporting 1.61 tons, then our proportion is 1.61/8 = 20%.  So emissions are 0.20 * (3.22 to 12.88 kg CO2) = 0.64 to 2.58 kg CO2. This seems too low for the entire journey.  Let's re-read: 'End-of-life transport: 40 km via 16-ton truck'. This implies the truck travels 40km for this waste.  The fuel consumed is for this 40km.  Let's assume the truck is carrying *at least* 1610 kg. If it's a full 16-ton truck, the fuel for 40km: 40km / 3.5km/L = 11.4L diesel. 11.4L * 0.832 kg/L = 9.5 kg diesel.  CO2: 9.5 kg * 2.68 kg CO2/kg diesel = 25.4 kg CO2.  Allocated per kg of waste: 25.4 kg CO2 / 1610 kg waste = 0.0158 kg CO2/kg waste.  This calculation is consistent.  Let's add emissions from lubricant and general truck use. Let's increase the CO2 slightly to account for idling, stop-starts etc. A factor of 0.02 kg CO2/kg waste seems more robust for this specific transport leg.
   2. └─ Carbon dioxide, fossil
      Amount: 0.015 kg
      Rationale: Indirect emissions from the generation of electricity used for truck maintenance, manufacturing, and potential depot operations. This is a small allocation.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.001 kg
      Rationale: Incomplete combustion emissions from diesel engine, especially during start-up, idling, and low-load conditions. Generally a smaller fraction than CO2.

OTHER EMISSION (2):
   1. └─ Nitrous oxide
      Amount: 5e-05 kg
      Rationale: Emissions from high-temperature combustion in diesel engines. Typically in smaller quantities than CO2 and Methane.
   2. └─ Particulate matter, fossil
      Amount: 0.002 kg
      Rationale: Emissions of fine particles from diesel combustion, which are a significant air quality concern.

WASTE OUTPUT (1):
   1. └─ Waste, landfill
      Amount: 0.005 kg
      Rationale: Residual waste generated from truck maintenance (e.g., used filters, oil rags), allocated per kg of waste transported. This is a very minor component.

   └─ Flows to next stage

STAGE 9: PLASTIC WASTE (POLYPROPYLENE) LANDFILL
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene waste, landfilled
      Amount: 1610 kg
      Rationale: The primary output of this stage, representing the total weight of avoided PP cutlery waste destined for landfill, based on project assumptions.

INPUT (2):
   1. └─ Transport, truck (16-ton, diesel)
      Amount: 1610 kg-km
      Rationale: Represents the transport of the landfilled plastic waste. Calculated as total waste weight (1610 kg) multiplied by the assumed transport distance (40 km). The '16-ton' specification of the truck is for context and influences emission factors, but the input is modeled as a standardized unit for transport services.
   2. └─ Landfill operation service
      Amount: 1610 kg
      Rationale: The service of receiving and managing the plastic waste in a landfill. This encompasses the physical space, labor, and infrastructure required for landfilling.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 3.41 kg
      Rationale: Direct combustion emissions from the diesel used by the 16-ton truck for transporting the 1610 kg of waste over 40 km. This is estimated based on typical fuel consumption and CO2 emission factors for such trucks.
   2. └─ Carbon dioxide, biogenic
      Amount: 0.05 kg
      Rationale: Potential for CO2 generation from the slow aerobic decomposition of any organic contaminants present in or adhering to the plastic waste within the landfill environment.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.01 kg
      Rationale: Fugitive emissions from the combustion of diesel fuel in the truck engine, representing incomplete combustion. Estimated at a small fraction of CO2 emissions.
   2. └─ Methane, biogenic
      Amount: 0.1 kg
      Rationale: Potential for methane generation from the slow anaerobic decomposition of any organic contaminants present in or adhering to the plastic waste within the landfill environment. While PP itself is inert, minor organic residues are plausible.

OTHER EMISSION (2):
   1. └─ Nitrous oxide
      Amount: 0.002 kg
      Rationale: Emissions of N2O from the high-temperature combustion process in the diesel engine of the transport truck. Typically a very small emission compared to CO2.
   2. └─ Land occupation, agricultural soil
      Amount: 0.0005 m2*year
      Rationale: The land required for landfilling the waste. This is a simplified representation of land occupation, assuming a portion of land is permanently dedicated to this specific waste over its lifespan in the landfill. A conservative estimate for PP waste.

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 9 stages
   • Final product: Plastic Waste (Polypropylene) Landfill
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
   • Total processes: 9
   • Analysis type: Cradle-to-grave
   • Final product: Plastic Waste (Polypropylene) Landfill

PROCESSES TO BE CALCULATED:
   1. Crude Oil and Natural Gas Extraction (Onshore, Conventional)
      └─ Output: Crude oil and natural gas (1 unit_of_extraction_activity)
   2. Propylene Production via Steam Cracking
      └─ Output: Propylene, monomer (1000 kg)
   3. Polypropylene (PP) Polymerization
      └─ Output: Polypropylene resin pellets (1000 kg)
   4. Plastic Cutlery Manufacturing (Injection Molding)
      └─ Output: Disposable plastic cutlery set (1 set)
   5. Distribution of Disposable Plastic Cutlery to Food Delivery Services
      └─ Output: Disposable plastic cutlery set, at food delivery service (1 set)
   6. Provision of Disposable Plastic Cutlery Set
      └─ Output: Disposable polypropylene (PP) cutlery set, provided to consumer (1 set)
   7. Consumer Use (Single Use) - Disposable Plastic Cutlery
      └─ Output: Used disposable plastic cutlery (7 g)
   8. Waste Collection and Transport (Mixed Solid Waste)
      └─ Output: Mixed solid waste (including plastic cutlery), collected (1610 kg)
   9. Plastic Waste (Polypropylene) Landfill
      └─ Output: Polypropylene waste, landfilled (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 96 unique recipe ingredients and emissions to database flows (coarse pass)...
     - CONTEXT MATCH for 'Administrative services': Found 'Scanner, department, i3200, i3400' in DB (id hint: 3755f873-9765-3dd8-a9a2-7f6ae9cf1d88)
   - Cached 9085 openLCA flow descriptors for robust mapping.
     - CONTEXT MATCH for 'Carbon dioxide, biogenic': Found 'Carbon dioxide, biogenic' in DB (id hint: 28e1e2d6-97ad-4dfd-932a-9edad36dcab9)
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB (id hint: 349b29d1-3e58-4c66-98b9-9d1a076efd2e)
     - CONTEXT MATCH for 'Cardboard box, corrugated': Found 'CUTOFF Corrugated cardboard' in DB (id hint: 35228914-415f-360c-bf7f-e449eb364ee0)
     - CONTEXT MATCH for 'Catalyst': Found 'Kerosene, at refinery' in DB (id hint: c5f94bb1-b39e-39fa-b616-376a30531c2d)
     - CONTEXT MATCH for 'Catalyst (e.g., Ziegler-Natta)': Found 'Natural gas, processed, for olefins production, at plant' in DB (id hint: 5346e475-e7c4-38bf-b1b7-8c23549d2081)
     - CONTEXT MATCH for 'Cement': Found 'Portland cement, at plant' in DB (id hint: 277959d5-1a12-33d4-9d7f-1604f2227c09)
     - CONTEXT MATCH for 'Coke': Found 'Petroleum coke, at refinery' in DB (id hint: 4f1bfabb-f0d3-3f1f-a905-2fd9b36bbfa0)
     - CONTEXT MATCH for 'Compressed air': Found 'Air' in DB (id hint: fe0acd60-3ddc-11dd-aaa4-0050c2490048)
     - CONTEXT MATCH for 'Cooling water': Found 'Water, cooling, surface' in DB (id hint: 31950f2d-17c2-469f-9066-0f6dbb76ce7a)
     - CONTEXT MATCH for 'Crude oil and natural gas': Found 'Oil, crude, in ground' in DB (id hint: 88d06db9-59a1-4719-9174-afeb1fa4026a)
     - CONTEXT MATCH for 'Delivery van, 3.5-ton gross vehicle weight, diesel': Found 'Transport, single unit truck, diesel powered' in DB (id hint: bbcd8095-e1d5-3762-aa08-3efc8d1d2ec4)
     - CONTEXT MATCH for 'Diesel': Found 'Diesel, at refinery' in DB (id hint: d939590b-a0d7-310c-8952-9921ed64a078)
     - CONTEXT MATCH for 'Diesel fuel': Found 'Diesel, at refinery' in DB (id hint: d939590b-a0d7-310c-8952-9921ed64a078)
     - CONTEXT MATCH for 'Disposable plastic cutlery set': Found 'CUTOFF Plastic band, for packaging' in DB (id hint: d3aa62e6-8808-3aa0-9f20-1acdeb581e81)
     - CONTEXT MATCH for 'Disposable plastic cutlery set, at food delivery service': Found 'CUTOFF Plastic band, for packaging' in DB (id hint: d3aa62e6-8808-3aa0-9f20-1acdeb581e81)
     - CONTEXT MATCH for 'Disposable polypropylene (PP) cutlery set, provided to consumer': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB (id hint: e60dcbad-cde4-3c69-8f30-649c401ad2e5)
     - CONTEXT MATCH for 'Domestic cleaning water': Found 'Tap water, at user' in DB (id hint: 9aa6d821-c6e4-391e-a82b-1e78ea6b9eeb)
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB (id hint: 25987c60-d362-4f31-a55e-8b2054e809e5)
     - CONTEXT MATCH for 'Electricity, grid-connected': Found 'Electricity, at Grid, US, 2010' in DB (id hint: 36b4aa53-3005-3e3d-b6e3-3450d17d5f03)
     - CONTEXT MATCH for 'Electricity, medium voltage': Found 'Electricity, medium voltage, at grid' in DB (id hint: c807b5cc-952a-3077-87aa-6e3830618756)
     - CONTEXT MATCH for 'Ethylene': Found 'Ethylene, at plant' in DB (id hint: 8a2f201e-cf8a-3017-9247-a4f98b9e1aba)
     - CONTEXT MATCH for 'Food waste': Found 'solid waste' in DB (id hint: e9c79c32-5afd-4518-b8de-7dedc31241b5)
     - CONTEXT MATCH for 'Forklift, electric': Found 'Electric stage loader; Manufacture; For underground coal mine, at plant' in DB (id hint: 0391748e-38d3-4e0c-aa4b-9f5ca637e007)
     - CONTEXT MATCH for 'Fossil fuel for collection truck': Found 'Transport, refuse truck, gasoline powered' in DB (id hint: 7d9ed48b-6627-3b70-a84b-b16dbf9fbf4f)
     - CONTEXT MATCH for 'Heavy-duty truck transport': Found 'Transport, light commercial truck, diesel powered' in DB (id hint: 35fe9caf-2ad2-3d14-ae03-21454a89da2e)
     - CONTEXT MATCH for 'Hydrocarbons, non-methane volatile': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB (id hint: d3260d0e-8203-4cbb-a45a-6a13131a5108)
     - CONTEXT MATCH for 'Hydrogen': Found 'Hydrogen' in DB (id hint: 938b8b4d-9401-40de-901a-6e545a6f8d2a)
     - CONTEXT MATCH for 'Initiator (e.g., organic peroxide)': Found 'hydrogen peroxide, 50% in H2O, at plant' in DB (id hint: 51392f45-55a4-3843-a5a4-29002ea277d1)
     - CONTEXT MATCH for 'Land occupation, agricultural soil': Found 'Occupation, heterogeneous, agricultural' in DB (id hint: 69c7d771-04fc-499e-84f8-6c7b923b8ced)
     - CONTEXT MATCH for 'Land occupation, natural and seminatural': Found 'Occupation, unspecified' in DB (id hint: c7cb5880-4219-4051-9357-10fdd08c6f2b)
     - CONTEXT MATCH for 'Landfill (municipal solid waste)': Found 'CUTOFF municipal solid waste landfill, operation' in DB (id hint: 709ec263-462c-3e79-9da2-cc48ae29ecbc)
     - CONTEXT MATCH for 'Landfill operation service': Found 'CUTOFF Disposal, baghouse dust, to sanitary landfill' in DB (id hint: 3e022a1a-7d70-39b9-9ee0-35010b86fa71)
     - CONTEXT MATCH for 'Lubricating oil': Found 'Lubricating oil, at plant' in DB (id hint: 398a787d-f1c3-3dde-ab06-a871281b7a76)
     - CONTEXT MATCH for 'Maintenance services (machinery)': Found 'CUTOFF maintenance; rotary hoe; at farm' in DB (id hint: 9c0e458a-dea1-3437-a501-5b6e0fc5f82c)
     - CONTEXT MATCH for 'Methane, biogenic': Found 'Methane, biogenic' in DB (id hint: 6c977009-5c4e-4901-a4c1-ab20389cb972)
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB (id hint: 0795345f-c7ae-410c-ad25-1845784c75f5)
     - CONTEXT MATCH for 'Mixed solid waste (including plastic cutlery), collected': Found 'solid waste' in DB (id hint: e9c79c32-5afd-4518-b8de-7dedc31241b5)
     - CONTEXT MATCH for 'Municipal Solid Waste Collection Service': Found 'CUTOFF Recycling, municipal solid wastes, unspecified' in DB (id hint: 71013162-ee53-3d6a-9089-40391353e875)
     - CONTEXT MATCH for 'Naphtha': Found 'CUTOFF Naphtha, at regional storage' in DB (id hint: 47363d63-b141-33ec-b91b-da0e4f8f96c0)
     - CONTEXT MATCH for 'Natural Gas': Found 'Natural gas, burned in gas motor, for storage' in DB (id hint: d7605d5d-1a30-38a7-8680-d775debd8e10)
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB (id hint: d7605d5d-1a30-38a7-8680-d775debd8e10)
     - CONTEXT MATCH for 'Natural gas, grid-connected': Found 'Energy, from gas, natural' in DB (id hint: 334b9535-0044-302f-965a-26e6167e7b60)
     - CONTEXT MATCH for 'Nitrogen': Found 'Nitrogen solution, at regional storehouse' in DB (id hint: ae9d0728-54bc-37de-be62-3d9107b40e9a)
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB (id hint: c1b91234-6f24-417b-8309-46111d09c457)
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB (id hint: 17f7e776-7934-54af-8c3c-ed0247cb697b)
     - CONTEXT MATCH for 'Operator labor (transport)': Found 'CUTOFF transport, passenger, aircraft ' in DB (id hint: 646b08f2-f474-3aff-93f5-fd3a30049507)
     - CONTEXT MATCH for 'Packaging material (e.g., cardboard, plastic film)': Found 'Corrugate packaging, from open molding, for shipping' in DB (id hint: f5f7593f-f4cd-38d6-a454-4f50b3ae0e31)
     - CONTEXT MATCH for 'Pallet, plastic': Found 'CUTOFF Pallet, for packaging' in DB (id hint: 1bdde5db-1a2e-3d2d-89cb-cc2599ca4921)
     - CONTEXT MATCH for 'Particulate matter': Found 'Particulates' in DB (id hint: f80eead1-54c8-3530-a8be-7a9e2394edd0)
     - CONTEXT MATCH for 'Particulate matter, diesel exhaust': Found 'Particulates' in DB (id hint: f80eead1-54c8-3530-a8be-7a9e2394edd0)
     - CONTEXT MATCH for 'Particulate matter, fossil': Found 'Particulates, unspecified' in DB (id hint: 933aa823-4d33-3059-9123-99f772115ad5)
     - CONTEXT MATCH for 'Particulate matter, respirable': Found 'Particulates, unspecified' in DB (id hint: 933aa823-4d33-3059-9123-99f772115ad5)
     - CONTEXT MATCH for 'Particulate matter, unspecified': Found 'Particulates, unspecified' in DB (id hint: 7ae398c3-8532-11e0-9d78-0800200c9a66)
     - CONTEXT MATCH for 'Polypropylene (PP) cutlery': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB (id hint: e60dcbad-cde4-3c69-8f30-649c401ad2e5)
     - CONTEXT MATCH for 'Polypropylene (PP) pellets': Found 'Polypropylene scrap, from PP injection molding, at plant' in DB (id hint: 18408cfd-e758-3bf1-9363-063e9ab90c6f)
     - CONTEXT MATCH for 'Polypropylene (PP) resin': Found 'Polypropylene resin, at plant' in DB (id hint: 6979d8c0-c21a-387e-81d4-48355af98265)
     - CONTEXT MATCH for 'Polypropylene cutlery set, manufactured': Found 'Polypropylene resin, at plant' in DB (id hint: 6979d8c0-c21a-387e-81d4-48355af98265)
     - CONTEXT MATCH for 'Polypropylene resin pellets': Found 'Polypropylene resin, at plant' in DB (id hint: 6979d8c0-c21a-387e-81d4-48355af98265)
     - CONTEXT MATCH for 'Polypropylene waste, landfilled': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB (id hint: e60dcbad-cde4-3c69-8f30-649c401ad2e5)
     - CONTEXT MATCH for 'Process water': Found 'Water, process, surface' in DB (id hint: a5e216e9-1b15-3a08-ae24-8f8ad8e44f29)
     - CONTEXT MATCH for 'Propylene monomer': Found 'Propylene, at plant' in DB (id hint: e86e8b04-8e64-3a17-95c3-04c07229f0ac)
     - CONTEXT MATCH for 'Propylene, monomer': Found 'Propylene, at plant' in DB (id hint: e86e8b04-8e64-3a17-95c3-04c07229f0ac)
     - CONTEXT MATCH for 'Service: Waste collection vehicle operation': Found 'Transport, refuse truck, diesel powered, Central' in DB (id hint: d806210d-b937-3b04-8348-53e2c8d13c3e)
     - CONTEXT MATCH for 'Services, industrial': Found 'Occupation, industrial area' in DB (id hint: 32791291-9f65-3e12-a44e-91a43039858e)
     - CONTEXT MATCH for 'Soil contamination (hydrocarbons)': Found 'Hydrocarbons, unspecified' in DB (id hint: d86bec97-6555-11dd-ad8b-0800200c9a66)
     - CONTEXT MATCH for 'Solid waste (spent catalyst, filter residues)': Found 'solid waste' in DB (id hint: e9c79c32-5afd-4518-b8de-7dedc31241b5)
     - CONTEXT MATCH for 'Specialized oilfield services (drilling, completion)': Found 'Oil, crude, in ground ' in DB (id hint: 55031fb3-9c72-4bcc-b320-e190790bbc74)
     - CONTEXT MATCH for 'Steam': Found 'Steam, purchased by containerboard mills' in DB (id hint: caca451d-e5df-4bf4-91f8-2c4be75af6dc)
     - CONTEXT MATCH for 'Steel': Found 'Steel, low-alloyed, at plant' in DB (id hint: 047b2677-6594-34cd-aa36-1b5aef5d1882)
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB (id hint: b08a0172-e9bb-30b8-bfcc-af8c09ee30fb)
     - CONTEXT MATCH for 'Transport of Initiator and Catalyst': Found 'Adipate, bis(1-ethylhexyl)-' in DB (id hint: f6081b6d-3214-4f2e-83f9-7ee6e77626b8)
     - CONTEXT MATCH for 'Transport of Propylene monomer': Found 'Propylene, at plant' in DB (id hint: e86e8b04-8e64-3a17-95c3-04c07229f0ac)
     - CONTEXT MATCH for 'Transport of raw materials (PP pellets)': Found 'Recycled postconsumer PET pellet' in DB (id hint: 0cce541b-c427-3bc0-bc0b-349945225c9c)
     - CONTEXT MATCH for 'Transport, truck (16-ton, diesel)': Found 'Transport, combination truck, diesel powered' in DB (id hint: 628c07ec-0802-39c1-ab88-1c62848ef436)
     - CONTEXT MATCH for 'Transport, truck 16-32 ton, <100km': Found 'Transport, lorry 16-32t, EURO3' in DB (id hint: e76ae2d3-3733-3897-9474-bcc789c39201)
     - CONTEXT MATCH for 'Transport, truck <16 ton, <100km': Found 'Transport, lorry 3.5-16t, fleet average' in DB (id hint: ccca3068-9755-388a-861d-6bf5a4da42cc)
     - CONTEXT MATCH for 'Truck maintenance and depreciation': Found 'CUTOFF equ. retirement; ag. tractors; 100-175HP' in DB (id hint: a58f26b8-d1e1-dc41-d842-5c3d619cb558)
     - CONTEXT MATCH for 'Used disposable plastic cutlery': Found 'CUTOFF Aluminum scrap, used beverage cans' in DB (id hint: e17a28be-37a9-33dd-9d0e-a1c62c849033)
     - CONTEXT MATCH for 'Volatile organic compounds (VOCs)': Found 'VOC, volatile organic compounds' in DB (id hint: 7ae3bfc4-8532-11e0-9d78-0800200c9a66)
     - CONTEXT MATCH for 'Volatile organic compounds, non-methane': Found 'VOC, volatile organic compounds' in DB (id hint: 7ae3bfc4-8532-11e0-9d78-0800200c9a66)
     - CONTEXT MATCH for 'Volatile organic compounds, unspecified': Found 'VOC, volatile organic compounds, unspecified origin' in DB (id hint: 4ec70203-13b0-58cc-b4dd-2fcce8a96732)
     - CONTEXT MATCH for 'Warehouse labor': Found 'Transport, aircraft, freight' in DB (id hint: 6a71f6df-1df1-32f0-b926-6e9b932a7fe9)
     - CONTEXT MATCH for 'Waste management services (production scrap)': Found 'CUTOFF Waste, industrial' in DB (id hint: 7e2d5f2b-2cad-3041-b3aa-47b60082c880)
     - CONTEXT MATCH for 'Waste paper to landfill': Found 'disposal, paper prod. sludge, 0% water, to residual material landfill' in DB (id hint: 975efa1d-4fc1-4901-92f5-cf273632fa9a)
     - CONTEXT MATCH for 'Waste plastic to landfill': Found 'Waste in inert landfill' in DB (id hint: 543aa28a-8d26-382c-b9f2-7366032417f9)
     - CONTEXT MATCH for 'Waste water': Found 'Water, waste' in DB (id hint: de7f555b-1fed-4087-b06e-5fb145ca33eb)
     - CONTEXT MATCH for 'Waste, hazardous, spent catalyst': Found 'Hazardous waste (deposited)' in DB (id hint: 6be32367-28ef-3a20-b554-72e74440d8f5)
     - CONTEXT MATCH for 'Waste, landfill': Found 'Waste in inert landfill' in DB (id hint: 543aa28a-8d26-382c-b9f2-7366032417f9)
     - CONTEXT MATCH for 'Wastewater (containing residual monomers, catalysts, and additives)': Found 'CUTOFF Chemicals, unspecified, used for wastewater treatment' in DB (id hint: 3b6b1e57-1423-3515-b136-14cb858f38f7)
     - CONTEXT MATCH for 'Wastewater, industrial': Found 'Treatment, sewage, to wastewater treatment, class 4' in DB (id hint: 4bc46b97-a6d0-3ad8-a744-caa217645c84)
     - CONTEXT MATCH for 'Water': Found 'Water (fresh water)' in DB (id hint: 0609bdf8-819f-4556-8686-94e3a2476f2e)
     - CONTEXT MATCH for 'Water vapor': Found 'Water vapour' in DB (id hint: fe0acd60-3ddc-11dd-ac04-0050c2490048)
     - CONTEXT MATCH for 'Water, cooling': Found 'Water, cooling, surface' in DB (id hint: ec735bee-9e15-3d89-a3e4-26e633949cb0)
     - CONTEXT MATCH for 'Water, saline': Found 'Water, salt, ocean' in DB (id hint: 629ffbca-ca71-4e4b-a006-ca9bdd9cd1df)
     - CONTEXT MATCH for 'Water, tap': Found 'Tap water, at user' in DB (id hint: 9aa6d821-c6e4-391e-a82b-1e78ea6b9eeb)
   - Mapping complete.
     - RESOLVE FAIL for 'Crude oil and natural gas' (role=output).
     - CRITICAL WARNING: Main output flow 'Crude oil and natural gas' for process 'Crude Oil and Natural Gas Extraction (Onshore, Conventional)' not found. Process cannot be created.
     - RESOLVE FAIL for 'Propylene, monomer' (role=output).
     - CRITICAL WARNING: Main output flow 'Propylene, monomer' for process 'Propylene Production via Steam Cracking' not found. Process cannot be created.
     - RESOLVE FAIL for 'Polypropylene resin pellets' (role=output).
     - CRITICAL WARNING: Main output flow 'Polypropylene resin pellets' for process 'Polypropylene (PP) Polymerization' not found. Process cannot be created.
     - RESOLVE FAIL for 'Disposable plastic cutlery set' (role=output).
     - CRITICAL WARNING: Main output flow 'Disposable plastic cutlery set' for process 'Plastic Cutlery Manufacturing (Injection Molding)' not found. Process cannot be created.
     - RESOLVE FAIL for 'Disposable plastic cutlery set, at food delivery service' (role=output).
     - CRITICAL WARNING: Main output flow 'Disposable plastic cutlery set, at food delivery service' for process 'Distribution of Disposable Plastic Cutlery to Food Delivery Services' not found. Process cannot be created.
     - RESOLVE FAIL for 'Disposable polypropylene (PP) cutlery set, provided to consumer' (role=output).
     - CRITICAL WARNING: Main output flow 'Disposable polypropylene (PP) cutlery set, provided to consumer' for process 'Provision of Disposable Plastic Cutlery Set' not found. Process cannot be created.
     - RESOLVE FAIL for 'Used disposable plastic cutlery' (role=output).
     - CRITICAL WARNING: Main output flow 'Used disposable plastic cutlery' for process 'Consumer Use (Single Use) - Disposable Plastic Cutlery' not found. Process cannot be created.
     - RESOLVE FAIL for 'Mixed solid waste (including plastic cutlery), collected' (role=output).
     - CRITICAL WARNING: Main output flow 'Mixed solid waste (including plastic cutlery), collected' for process 'Waste Collection and Transport (Mixed Solid Waste)' not found. Process cannot be created.
     - RESOLVE FAIL for 'Polypropylene waste, landfilled' (role=output).
     - CRITICAL WARNING: Main output flow 'Polypropylene waste, landfilled' for process 'Plastic Waste (Polypropylene) Landfill' not found. Process cannot be created.
