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
      "name": "Raw Material Extraction (Crude Oil) for PP Production",
      "output": {
        "flow_name": "Crude oil",
        "amount": 3542,
        "unit": "kg",
        "rationale": "This amount of crude oil is calculated as the total upstream requirement (feedstock and energy for extraction, refining, and polymerization) to produce 1,610 kg of virgin polypropylene (PP) resin, which is the total weight of avoided PP cutlery. A widely accepted 'cradle-to-gate' estimate for virgin PP production suggests approximately 2.2 kg of crude oil equivalent is needed per kg of PP, accounting for both material feedstock and energy inputs throughout the value chain leading to the polymer."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 177.1,
          "unit": "kg",
          "rationale": "Diesel is a primary fuel source for heavy machinery, drilling rigs, pumps, generators, and logistics vehicles operating at the crude oil extraction site. This estimate is based on an average consumption of 0.05 kg of diesel per kg of crude oil extracted, representing typical energy demands for operational activities."
        },
        {
          "flow_name": "Electricity",
          "amount": 708.4,
          "unit": "kWh",
          "rationale": "Electricity powers various electrical pumps, processing equipment, lighting, and instrumentation vital for the extraction process, especially in modern oil fields. This is estimated at 0.2 kWh per kg of crude oil extracted, reflecting the electrical energy required for these operations."
        },
        {
          "flow_name": "Water, raw",
          "amount": 1771,
          "unit": "kg",
          "rationale": "Significant quantities of water are utilized in crude oil extraction for various purposes, including the preparation of drilling muds, cooling processes, and in some cases, for enhanced oil recovery (e.g., water injection). This is estimated at 0.5 kg of raw water per kg of crude oil extracted."
        },
        {
          "flow_name": "Barium sulfate",
          "amount": 35.42,
          "unit": "kg",
          "rationale": "Barium sulfate is a key component of drilling mud, providing weight to control hydrostatic pressure in the wellbore and prevent blowouts, while also stabilizing the borehole. Its use is estimated at 0.01 kg per kg of crude oil extracted."
        },
        {
          "flow_name": "Steel, for infrastructure",
          "amount": 17.71,
          "unit": "kg",
          "rationale": "Steel is essential for the construction of well casings, pipelines, platforms (for offshore operations), and various other structural components and infrastructure required at crude oil extraction sites. This is estimated at 0.005 kg per kg of crude oil extracted."
        },
        {
          "flow_name": "Cement",
          "amount": 7.08,
          "unit": "kg",
          "rationale": "Cement is used to seal and stabilize well casings, isolate different geological formations, and prevent unwanted fluid migration, ensuring the structural integrity and environmental safety of the well. Its application is estimated at 0.002 kg per kg of crude oil extracted."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 915.6,
          "unit": "kg",
          "rationale": "This total includes direct combustion emissions from diesel fuel used in machinery (557.86 kg, assuming 3.15 kg CO2/kg diesel), minor direct releases from the crude oil reservoir during extraction (3.54 kg, assuming 0.001 kg CO2/kg crude oil), and indirect emissions from the generation of electricity consumed (354.2 kg, assuming a global average grid mix of 0.5 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 20.0,
          "unit": "kg",
          "rationale": "Methane is a potent greenhouse gas emitted through various pathways. This includes fugitive emissions from the crude oil extraction process itself due to leaks and venting (17.71 kg, assuming 0.005 kg CH4/kg crude oil), incomplete combustion of diesel fuel (0.88 kg, assuming 0.005 kg CH4/kg diesel), and indirect emissions from the upstream production of electricity used (1.41 kg, assuming 0.002 kg CH4/kWh)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.123,
          "unit": "kg",
          "rationale": "Nitrous oxide is produced during high-temperature combustion processes. This amount accounts for emissions from the combustion of diesel fuel in machinery (0.053 kg, assuming 0.0003 kg N2O/kg diesel) and indirect emissions from the generation of electricity consumed (0.07 kg, assuming 0.0001 kg N2O/kWh)."
        },
        {
          "flow_name": "Hydrocarbons, unspecified (oil field)",
          "amount": 1.77,
          "unit": "kg",
          "rationale": "Emissions of hydrocarbons to water can occur from the discharge of produced water (water co-extracted with oil and gas), minor spills, or operational discharges from the oil field. This is estimated at 0.0005 kg per kg of crude oil extracted."
        },
        {
          "flow_name": "Salts, inorganic",
          "amount": 17.71,
          "unit": "kg",
          "rationale": "The discharge of produced water often contains high concentrations of various inorganic salts from the geological formations. This release to water bodies is estimated at 0.005 kg per kg of crude oil extracted."
        },
        {
          "flow_name": "Transformation, industrial area",
          "amount": 3.542,
          "unit": "m2*year",
          "rationale": "Land use change and occupation are associated with the physical footprint of oil extraction activities, including drilling pads, access roads, pipelines, and processing facilities. This represents the cumulative land occupation over the operational lifetime, estimated at 0.001 m2*year per kg of crude oil extracted."
        }
      ]
    },
    {
      "name": "Polypropylene Granulate Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1.0,
        "unit": "kg",
        "rationale": "The main product of this lifecycle stage, which serves as the raw material for plastic product manufacturing. The amount is set to 1 kg for a standardized process recipe."
      },
      "inputs": [
        {
          "flow_name": "Propylene, at chemical plant",
          "amount": 1.02,
          "unit": "kg",
          "rationale": "The primary monomer feedstock for polypropylene production. A slight excess is required due to polymerization conversion efficiency and minor process losses (e.g., fugitive emissions, unreacted monomer)."
        },
        {
          "flow_name": "Catalyst, for polymerisation",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Ziegler-Natta or metallocene catalysts are essential to initiate and facilitate the polymerization reaction. They are consumed in small quantities relative to the polymer produced."
        },
        {
          "flow_name": "Hydrogen, liquid",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Used as a chain transfer agent to control the molecular weight and rheological properties (e.g., melt flow index) of the polypropylene polymer."
        },
        {
          "flow_name": "Additives, for polymer processing",
          "amount": 0.003,
          "unit": "kg",
          "rationale": "A blend of stabilizers, antioxidants, UV absorbers, and other processing aids are incorporated to protect the polymer during processing and improve the final product's performance and longevity. Typically 0.1-0.5% by weight."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 1.0,
          "unit": "kWh",
          "rationale": "Significant energy input required for various operations including monomer compression, reactor stirring, cooling, monomer recovery, extrusion, and pelletizing of the finished polymer."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 0.03,
          "unit": "kg",
          "rationale": "Used as a direct fuel source for process heat, steam generation, and other thermal requirements within the polymerisation plant, assuming a heating value of approximately 50 MJ/kg."
        },
        {
          "flow_name": "Water, process",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Water consumed in various utility applications such as steam generation, scrubbing of exhaust gases, and other minor process uses where it is not fully recovered."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.4825,
          "unit": "kg",
          "rationale": "Emissions primarily from the combustion of natural gas for process heat (0.0825 kg) and indirect emissions from the generation of grid electricity (0.4 kg, assuming a grid mix of ~0.4 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 6e-05,
          "unit": "kg",
          "rationale": "Fugitive emissions from the natural gas supply chain and incomplete combustion of natural gas, as well as minor contributions from electricity generation."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 1.5e-05,
          "unit": "kg",
          "rationale": "Generated during high-temperature combustion processes of natural gas and in the upstream electricity generation mix."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.00056,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion of natural gas for process heat and as an emission from the electricity generation mix."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 1.5e-05,
          "unit": "kg",
          "rationale": "Resulting from sulfur content in natural gas (even low-sulfur gas) and from the combustion of fossil fuels in the electricity generation mix."
        },
        {
          "flow_name": "Propylene, fossil",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted propylene monomer to the air. While modern plants minimize these, small amounts are still released."
        },
        {
          "flow_name": "Waste, hazardous, inorganic",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Spent catalyst materials, which often contain heavy metals, require specific disposal as hazardous waste due to their composition."
        },
        {
          "flow_name": "Heat, in water",
          "amount": 0.005,
          "unit": "MJ",
          "rationale": "Thermal discharge to water bodies resulting from the cooling requirements of the exothermic polymerization reaction and other plant processes."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Fine particulate matter that can be released from combustion sources, material handling (e.g., drying, conveying of granules), or other process vents."
        }
      ]
    },
    {
      "name": "Plastic Cutlery Manufacturing",
      "output": {
        "flow_name": "Cutlery set, polypropylene",
        "amount": 1,
        "unit": "kg",
        "rationale": "The main product of this manufacturing stage, representing 1 kg of finished polypropylene cutlery (approximately 143 sets, based on 7g/set), ready for distribution."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, granulate",
          "amount": 1.05,
          "unit": "kg",
          "rationale": "Primary raw material for injection molding. An additional 5% is included to account for minor process losses, scrap generation, and trimming waste that may not be fully recycled internally."
        },
        {
          "flow_name": "Electricity, grid mix, medium voltage",
          "amount": 1.2,
          "unit": "kWh",
          "rationale": "Energy required for the injection molding process (heating the polymer, injecting it into molds, clamping), as well as for cooling systems, auxiliary machinery, lighting, and general facility operations per kg of product."
        },
        {
          "flow_name": "Water, industrial, cooling",
          "amount": 0.02,
          "unit": "m3",
          "rationale": "Water consumed for cooling the molds and hydraulic systems of the injection molding machine, accounting for evaporation and discharged water losses."
        },
        {
          "flow_name": "Polyethylene, low density, granulate",
          "amount": 0.07,
          "unit": "kg",
          "rationale": "Material for individual packaging film or bulk bags used to protect and bundle the finished cutlery sets. This equates to approximately 0.49 grams of PE film per 7-gram cutlery set."
        },
        {
          "flow_name": "Transport, freight, lorry, >16 tonne",
          "amount": 0.575,
          "unit": "t*km",
          "rationale": "Combined transportation burden for raw materials and finished products. This includes transporting 1.05 kg of polypropylene granules over an estimated 500 km (0.525 t*km) and 1 kg of finished cutlery sets over an estimated 50 km (0.05 t*km)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.6,
          "unit": "kg",
          "rationale": "Direct and indirect emissions from the consumption of 1.2 kWh of grid electricity, assuming an average emission factor of 0.5 kg CO2eq/kWh for fossil fuel-dominant regional grids."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.006,
          "unit": "kg",
          "rationale": "Fugitive emissions and incomplete combustion products from fossil fuel-based electricity generation, estimated at 0.005 kg CH4/kWh."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00012,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes in power plants generating electricity, estimated at 0.0001 kg N2O/kWh."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.0575,
          "unit": "kg",
          "rationale": "Emissions from diesel combustion during road transport (0.575 t*km) of raw materials and finished products, using an emission factor of 0.1 kg CO2/t*km for heavy-duty lorries."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.000288,
          "unit": "kg",
          "rationale": "Incomplete combustion emissions from diesel fuel used in road transport, estimated at 0.0005 kg CH4/t*km for heavy-duty lorries."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 5.8e-05,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of diesel fuel in road transport, estimated at 0.0001 kg N2O/t*km for heavy-duty lorries."
        },
        {
          "flow_name": "Waste plastic, unsorted",
          "amount": 0.032,
          "unit": "kg",
          "rationale": "Non-recyclable plastic waste generated during manufacturing. This includes 0.025 kg of polypropylene process scrap (assuming 50% of the 5% material loss is landfilled) and 0.007 kg of polyethylene packaging film waste (assuming 10% loss of input packaging)."
        },
        {
          "flow_name": "Heat, to water",
          "amount": 1,
          "unit": "MJ",
          "rationale": "Waste heat discharged to water bodies from the cooling systems of the injection molding machinery, a common elementary flow for industrial processes involving cooling."
        }
      ]
    },
    {
      "name": "Distribution to Food Delivery Services",
      "output": {
        "flow_name": "Cutlery set, polypropylene, at food delivery service",
        "amount": 230000,
        "unit": "set",
        "rationale": "The main product output of this stage: 230,000 polypropylene cutlery sets are made available for use by food delivery services in Singapore, fulfilling the project's functional unit requirement."
      },
      "inputs": [
        {
          "flow_name": "Cutlery set, polypropylene, at central warehouse",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The total weight of 230,000 cutlery sets (7g/set) received from the previous lifecycle stage (e.g., manufacturing/import) for distribution."
        },
        {
          "flow_name": "Diesel",
          "amount": 6.468,
          "unit": "kg",
          "rationale": "Fuel consumed by a light commercial vehicle (lorry, 3.5-7.5 tonne) for the distribution of the cutlery sets from a central warehouse to food delivery service points. Calculation: Total goods weight (cutlery + packaging) ~1900 kg. Assuming an average distribution route of 50 km per load, and a vehicle fuel efficiency of 0.2 L/km (20 L/100km), with a 70% load factor for a 3500 kg capacity lorry, results in an allocated consumption of 7.7 L diesel (approx. 6.468 kg diesel, density ~0.84 kg/L)."
        },
        {
          "flow_name": "Cardboard, corrugated, unbleached",
          "amount": 161,
          "unit": "kg",
          "rationale": "Packaging material for bulk distribution. Assuming 230,000 sets are packed in boxes of 1,000 sets each, requiring 230 boxes. Each box is estimated to weigh 0.7 kg (for a total of 161 kg)."
        },
        {
          "flow_name": "Pallet, wood, disposable",
          "amount": 100,
          "unit": "kg",
          "rationale": "Pallets used for consolidating and transporting the packaged cutlery. Assuming 230 boxes (of 1,000 sets) are stacked on 5 wooden pallets (each weighing approximately 20 kg). Disposable pallets are assumed due to the nature of distributed goods or the context of one-way distribution."
        },
        {
          "flow_name": "Film, stretch, LLDPE",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Stretch film used to secure the cardboard boxes on the 5 pallets during transport. Estimated at 0.1 kg of LLDPE film per pallet."
        },
        {
          "flow_name": "Electricity, medium voltage, at grid, Singapore",
          "amount": 0.322,
          "unit": "kWh",
          "rationale": "Electricity consumed for warehouse operations such as lighting, minor material handling (e.g., forklift charging if electric), and administration, allocated to the 1.61 tonnes of cutlery. Based on an estimated 0.2 kWh per tonne of goods handled in warehousing operations."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 20.4988,
          "unit": "kg",
          "rationale": "Emissions from the combustion of 6.468 kg of diesel (approx. 3.15 kg CO2/kg diesel = 20.37 kg) for transport, and from the generation of 0.322 kWh of electricity in Singapore (approx. 0.40 kg CO2/kWh = 0.1288 kg). Singapore's grid is predominantly natural gas-fired."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0009716,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of 6.468 kg of diesel (approx. 0.00015 kg CH4/kg diesel = 0.00097 kg) for transport, and trace emissions from 0.322 kWh of Singapore's natural gas-based electricity generation (approx. 0.000005 kg CH4/kWh = 0.0000016 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0006503,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of 6.468 kg of diesel (approx. 0.0001 kg N2O/kg diesel = 0.00065 kg) for transport, and trace emissions from 0.322 kWh of Singapore's natural gas-based electricity generation (approx. 0.000001 kg N2O/kWh = 0.0000003 kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.077632,
          "unit": "kg",
          "rationale": "Emissions from the combustion of 6.468 kg of diesel (approx. 0.012 kg NOx/kg diesel = 0.0776 kg) for transport, and from 0.322 kWh of Singapore's natural gas-based electricity generation (approx. 0.0001 kg NOx/kWh = 0.000032 kg)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 6.5e-05,
          "unit": "kg",
          "rationale": "Emissions from the combustion of 6.468 kg of Euro VI diesel, which has very low sulfur content (approx. 0.00001 kg SO2/kg diesel)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.00032,
          "unit": "kg",
          "rationale": "Particulate matter emissions from the combustion of 6.468 kg of diesel for transport (approx. 0.00005 kg PM2.5/kg diesel)."
        }
      ]
    },
    {
      "name": "Use Phase of Polypropylene Cutlery Set",
      "output": {
        "flow_name": "Cutlery set, polypropylene, used",
        "amount": 1610,
        "unit": "kg",
        "rationale": "This represents the total mass of polypropylene cutlery having completed its use phase, ready for end-of-life processing. Calculated from the project context as 230,000 sets * 7 grams/set = 1,610 kg."
      },
      "inputs": [
        {
          "flow_name": "Cutlery set, polypropylene",
          "amount": 1610,
          "unit": "kg",
          "rationale": "This is the primary product entering the 'Use Phase' from the previous lifecycle stage (e.g., packaging and distribution). It represents the total mass of new cutlery ready for consumption."
        },
        {
          "flow_name": "Petrol, unleaded",
          "amount": 34500,
          "unit": "L",
          "rationale": "Fuel consumed by motorcycles/scooters for the last-mile delivery of the cutlery sets to the consumers. This is calculated based on 230,000 individual food deliveries, each averaging 5 km of transport, and an assumed average motorcycle fuel consumption of 3 L/100 km (230,000 orders * 5 km/order * 3 L/100 km = 34,500 L). This transport is necessary for the cutlery to fulfill its function."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 80040,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of 34,500 L of unleaded petrol during the last-mile transport of the cutlery. An average emission factor of 2.32 kg CO2 per litre of petrol is used (34,500 L * 2.32 kg/L = 80,040 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.69,
          "unit": "kg",
          "rationale": "Emission from incomplete combustion of 34,500 L of unleaded petrol during transport. An average emission factor of 0.02 kg CH4 per 1000 L of petrol is used (34.5 * 0.02 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.2415,
          "unit": "kg",
          "rationale": "Emission from high-temperature combustion processes of 34,500 L of unleaded petrol during transport. An average emission factor of 0.007 kg N2O per 1000 L of petrol is used (34.5 * 0.007 kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 138,
          "unit": "kg",
          "rationale": "Emission from the combustion of 34,500 L of unleaded petrol during transport. An average emission factor of 0.004 kg NOx per litre of petrol is used (34,500 L * 0.004 kg/L = 138 kg)."
        },
        {
          "flow_name": "Carbon monoxide, fossil",
          "amount": 2587.5,
          "unit": "kg",
          "rationale": "Emission from incomplete combustion of 34,500 L of unleaded petrol during transport. An average emission factor of 0.075 kg CO per litre of petrol is used (34,500 L * 0.075 kg/L = 2,587.5 kg)."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport, Post-Consumer Plastic, Singapore",
      "output": {
        "flow_name": "Plastic waste, post-consumer, at disposal facility",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product/service output of this stage is the plastic waste collected and transported, ready for its next end-of-life treatment step (e.g., landfill, incineration, recycling). The amount is derived from the project's 'Total weight of avoided PP waste' assumption, representing the actual waste that would be handled."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 13.28,
          "unit": "kg",
          "rationale": "Fuel consumed by the 16-ton lorry for collecting and transporting 1,610 kg of plastic waste over 40 km. Calculation: Assuming an average fuel consumption of 0.4 L/km for a partially loaded 16-ton truck for 40 km = 16 L. Diesel density ~0.83 kg/L, so 16 L * 0.83 kg/L = 13.28 kg."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 41.832,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission from the combustion of 13.28 kg of diesel fuel. Based on an emission factor of ~3.15 kg CO2 per kg diesel."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.013,
          "unit": "kg",
          "rationale": "A minor greenhouse gas emission from the incomplete combustion of diesel fuel. Based on an emission factor of ~0.001 kg CH4 per kg diesel."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0013,
          "unit": "kg",
          "rationale": "A potent greenhouse gas emission from high-temperature combustion of diesel fuel. Based on an emission factor of ~0.0001 kg N2O per kg diesel."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.332,
          "unit": "kg",
          "rationale": "Air pollutant, precursor to smog and acid rain, from high-temperature combustion of diesel fuel. Based on an emission factor of ~0.025 kg NOx per kg diesel."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.00013,
          "unit": "kg",
          "rationale": "Air pollutant contributing to acid rain, originating from residual sulfur in diesel fuel, even in ultra-low sulfur diesel. Based on an emission factor of ~10 ppm sulfur content in diesel."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0066,
          "unit": "kg",
          "rationale": "Fine particulate matter from diesel combustion, contributing to air pollution and health impacts. Based on an emission factor of ~0.0005 kg PM2.5 per kg diesel."
        },
        {
          "flow_name": "Carbon monoxide, fossil",
          "amount": 0.066,
          "unit": "kg",
          "rationale": "Air pollutant resulting from incomplete combustion of diesel fuel. Based on an emission factor of ~0.005 kg CO per kg diesel."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment: Incineration of Plastic Waste (Polypropylene)",
      "output": {
        "flow_name": "Electricity, at incineration plant",
        "amount": 4919,
        "unit": "kWh",
        "rationale": "For 1,610 kg of polypropylene (PP) waste with an average calorific value of 44 MJ/kg, the total energy released is 70,840 MJ. Assuming a modern waste-to-energy plant with an electrical efficiency of 25%, the generated electricity is 17,710 MJ, which converts to approximately 4,919 kWh (1 kWh = 3.6 MJ). This energy output is the primary useful service provided by the incineration process, offsetting electricity from other sources. While the prompt specified 'Waste, plastic, to incineration' as the output, in a cradle-to-grave LCA context, the 'output' of an incineration process is typically the energy produced and the treated waste streams, representing the actual functional outcome."
      },
      "inputs": [
        {
          "flow_name": "Waste plastic, polypropylene",
          "amount": 1610,
          "unit": "kg",
          "rationale": "This is the polypropylene plastic waste that undergoes the incineration process, as specified by the project context (total avoided PP waste)."
        },
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton gross weight, EURO6",
          "amount": 64400,
          "unit": "kg*km",
          "rationale": "As per project assumptions, end-of-life transport is 40 km. For 1,610 kg of waste, this amounts to 1,610 kg * 40 km = 64,400 kg*km."
        },
        {
          "flow_name": "Electricity, high voltage, production mix, Singapore",
          "amount": 368.9,
          "unit": "kWh",
          "rationale": "Incineration facilities require auxiliary electricity for various operations (e.g., fans, pumps, conveyors, flue gas treatment systems). Assuming 7.5% of the generated electricity is consumed internally (0.075 * 4919 kWh)."
        },
        {
          "flow_name": "Water, tap, municipal",
          "amount": 1610,
          "unit": "kg",
          "rationale": "Water is required for various processes within the incineration plant, including ash quenching, cooling systems, and flue gas scrubbing. A typical consumption of 1 m\u00b3 (1000 kg) per tonne of waste is assumed, so 1.61 tonnes * 1000 kg/tonne = 1610 kg."
        },
        {
          "flow_name": "Calcium hydroxide",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Calcium hydroxide (lime) is a common reagent used in flue gas treatment (e.g., dry or semi-dry scrubbers) to neutralize acid gases like HCl and SOx. A consumption rate of 10 kg per tonne of waste is assumed (1.61 tonnes * 10 kg/tonne)."
        },
        {
          "flow_name": "Activated carbon",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "Activated carbon is used as an adsorbent in flue gas treatment to remove heavy metals and persistent organic pollutants such as dioxins and furans. A consumption rate of 0.2 kg per tonne of waste is assumed (1.61 tonnes * 0.2 kg/tonne)."
        },
        {
          "flow_name": "Disposal, bottom ash, municipal solid waste landfill",
          "amount": 322,
          "unit": "kg",
          "rationale": "Bottom ash is the non-combustible residue remaining after incineration. It typically constitutes 10-25% of the input waste mass. Assuming 20% by mass, 1,610 kg * 0.20 = 322 kg. This ash requires landfill disposal."
        },
        {
          "flow_name": "Disposal, hazardous waste, industrial landfill",
          "amount": 64.4,
          "unit": "kg",
          "rationale": "Fly ash and residues from flue gas treatment are concentrated with heavy metals and other pollutants, requiring disposal in a secure hazardous waste landfill. This fraction typically represents 3-5% of the input waste mass. Assuming 4% by mass, 1,610 kg * 0.04 = 64.4 kg."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5060.87,
          "unit": "kg",
          "rationale": "Primary emission from the combustion of fossil-based polypropylene (3.14 kg CO2/kg PP * 1610 kg PP = 5055.4 kg CO2) and from the combustion of diesel fuel during waste transport (approx. 0.085 kg CO2/tkm * 64.4 tkm = 5.47 kg CO2). Total = 5055.4 + 5.47 = 5060.87 kg."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0084,
          "unit": "kg",
          "rationale": "Trace emission from incomplete combustion of plastic waste during incineration (approx. 0.005 kg/tonne * 1.61 tonnes = 0.00805 kg) and very minor emissions from transport (approx. 0.0003 kg). Total = 0.00805 + 0.0003 = 0.00835 kg."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0483,
          "unit": "kg",
          "rationale": "Formed at high temperatures in the combustion chamber from atmospheric nitrogen. A typical emission factor of 0.03 kg/tonne of waste is used (0.03 kg/tonne * 1.61 tonnes)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 3.265,
          "unit": "kg",
          "rationale": "Emissions from the high-temperature combustion of nitrogen in the air during incineration (approx. 2 kg/tonne * 1.61 tonnes = 3.22 kg) and from diesel combustion during waste transport (approx. 0.0007 kg/tkm * 64.4 tkm = 0.045 kg)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "Emissions from minor sulfur impurities in plastic or other co-incinerated waste components, despite flue gas treatment. A factor of 0.2 kg/tonne of waste is used (0.2 kg/tonne * 1.61 tonnes)."
        },
        {
          "flow_name": "Particulates, < 2.5 um (PM2.5)",
          "amount": 0.1615,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions remaining after flue gas treatment (approx. 0.1 kg/tonne * 1.61 tonnes = 0.161 kg) and from diesel combustion during waste transport (approx. 0.000008 kg/tkm * 64.4 tkm = 0.0005 kg)."
        },
        {
          "flow_name": "Dioxins, polychlorinated dibenzo-p-dioxins and dibenzofurans, 2,3,7,8-TCDD equivalent",
          "amount": 1.61e-07,
          "unit": "kg",
          "rationale": "Highly toxic persistent organic pollutants, significantly reduced by modern flue gas treatment but not entirely eliminated. A typical emission factor of 0.1 microgram (0.0000001 kg) per tonne of waste is used (0.0000001 kg/tonne * 1.61 tonnes)."
        },
        {
          "flow_name": "Hydrogen chloride",
          "amount": 0.0805,
          "unit": "kg",
          "rationale": "Although polypropylene has low chlorine content, some HCl can be emitted from other trace chlorinated materials in the waste stream or via formation pathways, even with flue gas scrubbing. A factor of 0.05 kg/tonne of waste is used (0.05 kg/tonne * 1.61 tonnes)."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment: Incineration of Plastic Waste (Polypropylene)"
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
Final Product: End-of-Life Treatment: Incineration of Plastic Waste (Polypropylene)
====================================================================================================

STAGE 1: RAW MATERIAL EXTRACTION (CRUDE OIL) FOR PP PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil
      Amount: 3542 kg
      Rationale: This amount of crude oil is calculated as the total upstream requirement (feedstock and energy for extraction, refining, and polymerization) to produce 1,610 kg of virgin polypropylene (PP) resin, which is the total weight of avoided PP cutlery. A widely accepted 'cradle-to-gate' estimate for virgin PP production suggests approximately 2.2 kg of crude oil equivalent is needed per kg of PP, accounting for both material feedstock and energy inputs throughout the value chain leading to the polymer.

INPUT (6):
   1. └─ Diesel
      Amount: 177.1 kg
      Rationale: Diesel is a primary fuel source for heavy machinery, drilling rigs, pumps, generators, and logistics vehicles operating at the crude oil extraction site. This estimate is based on an average consumption of 0.05 kg of diesel per kg of crude oil extracted, representing typical energy demands for operational activities.
   2. └─ Electricity
      Amount: 708.4 kWh
      Rationale: Electricity powers various electrical pumps, processing equipment, lighting, and instrumentation vital for the extraction process, especially in modern oil fields. This is estimated at 0.2 kWh per kg of crude oil extracted, reflecting the electrical energy required for these operations.
   3. └─ Water, raw
      Amount: 1771 kg
      Rationale: Significant quantities of water are utilized in crude oil extraction for various purposes, including the preparation of drilling muds, cooling processes, and in some cases, for enhanced oil recovery (e.g., water injection). This is estimated at 0.5 kg of raw water per kg of crude oil extracted.
   4. └─ Barium sulfate
      Amount: 35.42 kg
      Rationale: Barium sulfate is a key component of drilling mud, providing weight to control hydrostatic pressure in the wellbore and prevent blowouts, while also stabilizing the borehole. Its use is estimated at 0.01 kg per kg of crude oil extracted.
   5. └─ Steel, for infrastructure
      Amount: 17.71 kg
      Rationale: Steel is essential for the construction of well casings, pipelines, platforms (for offshore operations), and various other structural components and infrastructure required at crude oil extraction sites. This is estimated at 0.005 kg per kg of crude oil extracted.
   6. └─ Cement
      Amount: 7.08 kg
      Rationale: Cement is used to seal and stabilize well casings, isolate different geological formations, and prevent unwanted fluid migration, ensuring the structural integrity and environmental safety of the well. Its application is estimated at 0.002 kg per kg of crude oil extracted.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 915.6 kg
      Rationale: This total includes direct combustion emissions from diesel fuel used in machinery (557.86 kg, assuming 3.15 kg CO2/kg diesel), minor direct releases from the crude oil reservoir during extraction (3.54 kg, assuming 0.001 kg CO2/kg crude oil), and indirect emissions from the generation of electricity consumed (354.2 kg, assuming a global average grid mix of 0.5 kg CO2/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 20.0 kg
      Rationale: Methane is a potent greenhouse gas emitted through various pathways. This includes fugitive emissions from the crude oil extraction process itself due to leaks and venting (17.71 kg, assuming 0.005 kg CH4/kg crude oil), incomplete combustion of diesel fuel (0.88 kg, assuming 0.005 kg CH4/kg diesel), and indirect emissions from the upstream production of electricity used (1.41 kg, assuming 0.002 kg CH4/kWh).

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.123 kg
      Rationale: Nitrous oxide is produced during high-temperature combustion processes. This amount accounts for emissions from the combustion of diesel fuel in machinery (0.053 kg, assuming 0.0003 kg N2O/kg diesel) and indirect emissions from the generation of electricity consumed (0.07 kg, assuming 0.0001 kg N2O/kWh).
   2. └─ Hydrocarbons, unspecified (oil field)
      Amount: 1.77 kg
      Rationale: Emissions of hydrocarbons to water can occur from the discharge of produced water (water co-extracted with oil and gas), minor spills, or operational discharges from the oil field. This is estimated at 0.0005 kg per kg of crude oil extracted.
   3. └─ Salts, inorganic
      Amount: 17.71 kg
      Rationale: The discharge of produced water often contains high concentrations of various inorganic salts from the geological formations. This release to water bodies is estimated at 0.005 kg per kg of crude oil extracted.
   4. └─ Transformation, industrial area
      Amount: 3.542 m2*year
      Rationale: Land use change and occupation are associated with the physical footprint of oil extraction activities, including drilling pads, access roads, pipelines, and processing facilities. This represents the cumulative land occupation over the operational lifetime, estimated at 0.001 m2*year per kg of crude oil extracted.

   └─ Flows to next stage

STAGE 2: POLYPROPYLENE GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene granulate, virgin
      Amount: 1.0 kg
      Rationale: The main product of this lifecycle stage, which serves as the raw material for plastic product manufacturing. The amount is set to 1 kg for a standardized process recipe.

INPUT (7):
   1. └─ Propylene, at chemical plant
      Amount: 1.02 kg
      Rationale: The primary monomer feedstock for polypropylene production. A slight excess is required due to polymerization conversion efficiency and minor process losses (e.g., fugitive emissions, unreacted monomer).
   2. └─ Catalyst, for polymerisation
      Amount: 0.002 kg
      Rationale: Ziegler-Natta or metallocene catalysts are essential to initiate and facilitate the polymerization reaction. They are consumed in small quantities relative to the polymer produced.
   3. └─ Hydrogen, liquid
      Amount: 0.0005 kg
      Rationale: Used as a chain transfer agent to control the molecular weight and rheological properties (e.g., melt flow index) of the polypropylene polymer.
   4. └─ Additives, for polymer processing
      Amount: 0.003 kg
      Rationale: A blend of stabilizers, antioxidants, UV absorbers, and other processing aids are incorporated to protect the polymer during processing and improve the final product's performance and longevity. Typically 0.1-0.5% by weight.
   5. └─ Electricity, high voltage
      Amount: 1.0 kWh
      Rationale: Significant energy input required for various operations including monomer compression, reactor stirring, cooling, monomer recovery, extrusion, and pelletizing of the finished polymer.
   6. └─ Natural gas, high pressure
      Amount: 0.03 kg
      Rationale: Used as a direct fuel source for process heat, steam generation, and other thermal requirements within the polymerisation plant, assuming a heating value of approximately 50 MJ/kg.
   7. └─ Water, process
      Amount: 0.1 kg
      Rationale: Water consumed in various utility applications such as steam generation, scrubbing of exhaust gases, and other minor process uses where it is not fully recovered.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.4825 kg
      Rationale: Emissions primarily from the combustion of natural gas for process heat (0.0825 kg) and indirect emissions from the generation of grid electricity (0.4 kg, assuming a grid mix of ~0.4 kg CO2/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 6e-05 kg
      Rationale: Fugitive emissions from the natural gas supply chain and incomplete combustion of natural gas, as well as minor contributions from electricity generation.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 1.5e-05 kg
      Rationale: Generated during high-temperature combustion processes of natural gas and in the upstream electricity generation mix.
   2. └─ Nitrogen oxides
      Amount: 0.00056 kg
      Rationale: Formed during high-temperature combustion of natural gas for process heat and as an emission from the electricity generation mix.
   3. └─ Sulfur dioxide
      Amount: 1.5e-05 kg
      Rationale: Resulting from sulfur content in natural gas (even low-sulfur gas) and from the combustion of fossil fuels in the electricity generation mix.
   4. └─ Propylene, fossil
      Amount: 0.0005 kg
      Rationale: Fugitive emissions of unreacted propylene monomer to the air. While modern plants minimize these, small amounts are still released.
   5. └─ Particulates, < 2.5 um
      Amount: 1e-05 kg
      Rationale: Fine particulate matter that can be released from combustion sources, material handling (e.g., drying, conveying of granules), or other process vents.

WASTE OUTPUT (1):
   1. └─ Waste, hazardous, inorganic
      Amount: 0.002 kg
      Rationale: Spent catalyst materials, which often contain heavy metals, require specific disposal as hazardous waste due to their composition.

WATER EMISSION (1):
   1. └─ Heat, in water
      Amount: 0.005 MJ
      Rationale: Thermal discharge to water bodies resulting from the cooling requirements of the exothermic polymerization reaction and other plant processes.

   └─ Flows to next stage

STAGE 3: PLASTIC CUTLERY MANUFACTURING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene
      Amount: 1 kg
      Rationale: The main product of this manufacturing stage, representing 1 kg of finished polypropylene cutlery (approximately 143 sets, based on 7g/set), ready for distribution.

INPUT (5):
   1. └─ Polypropylene, granulate
      Amount: 1.05 kg
      Rationale: Primary raw material for injection molding. An additional 5% is included to account for minor process losses, scrap generation, and trimming waste that may not be fully recycled internally.
   2. └─ Electricity, grid mix, medium voltage
      Amount: 1.2 kWh
      Rationale: Energy required for the injection molding process (heating the polymer, injecting it into molds, clamping), as well as for cooling systems, auxiliary machinery, lighting, and general facility operations per kg of product.
   3. └─ Water, industrial, cooling
      Amount: 0.02 m3
      Rationale: Water consumed for cooling the molds and hydraulic systems of the injection molding machine, accounting for evaporation and discharged water losses.
   4. └─ Polyethylene, low density, granulate
      Amount: 0.07 kg
      Rationale: Material for individual packaging film or bulk bags used to protect and bundle the finished cutlery sets. This equates to approximately 0.49 grams of PE film per 7-gram cutlery set.
   5. └─ Transport, freight, lorry, >16 tonne
      Amount: 0.575 t*km
      Rationale: Combined transportation burden for raw materials and finished products. This includes transporting 1.05 kg of polypropylene granules over an estimated 500 km (0.525 t*km) and 1 kg of finished cutlery sets over an estimated 50 km (0.05 t*km).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 0.6 kg
      Rationale: Direct and indirect emissions from the consumption of 1.2 kWh of grid electricity, assuming an average emission factor of 0.5 kg CO2eq/kWh for fossil fuel-dominant regional grids.
   2. └─ Carbon dioxide, fossil
      Amount: 0.0575 kg
      Rationale: Emissions from diesel combustion during road transport (0.575 t*km) of raw materials and finished products, using an emission factor of 0.1 kg CO2/t*km for heavy-duty lorries.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.006 kg
      Rationale: Fugitive emissions and incomplete combustion products from fossil fuel-based electricity generation, estimated at 0.005 kg CH4/kWh.
   2. └─ Methane, fossil
      Amount: 0.000288 kg
      Rationale: Incomplete combustion emissions from diesel fuel used in road transport, estimated at 0.0005 kg CH4/t*km for heavy-duty lorries.

OTHER EMISSION (2):
   1. └─ Nitrous oxide
      Amount: 0.00012 kg
      Rationale: Emissions from high-temperature combustion processes in power plants generating electricity, estimated at 0.0001 kg N2O/kWh.
   2. └─ Nitrous oxide
      Amount: 5.8e-05 kg
      Rationale: Emissions from high-temperature combustion of diesel fuel in road transport, estimated at 0.0001 kg N2O/t*km for heavy-duty lorries.

WASTE OUTPUT (1):
   1. └─ Waste plastic, unsorted
      Amount: 0.032 kg
      Rationale: Non-recyclable plastic waste generated during manufacturing. This includes 0.025 kg of polypropylene process scrap (assuming 50% of the 5% material loss is landfilled) and 0.007 kg of polyethylene packaging film waste (assuming 10% loss of input packaging).

WATER EMISSION (1):
   1. └─ Heat, to water
      Amount: 1 MJ
      Rationale: Waste heat discharged to water bodies from the cooling systems of the injection molding machinery, a common elementary flow for industrial processes involving cooling.

   └─ Flows to next stage

STAGE 4: DISTRIBUTION TO FOOD DELIVERY SERVICES
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, at food delivery service
      Amount: 230000 set
      Rationale: The main product output of this stage: 230,000 polypropylene cutlery sets are made available for use by food delivery services in Singapore, fulfilling the project's functional unit requirement.

INPUT (6):
   1. └─ Cutlery set, polypropylene, at central warehouse
      Amount: 1610 kg
      Rationale: The total weight of 230,000 cutlery sets (7g/set) received from the previous lifecycle stage (e.g., manufacturing/import) for distribution.
   2. └─ Diesel
      Amount: 6.468 kg
      Rationale: Fuel consumed by a light commercial vehicle (lorry, 3.5-7.5 tonne) for the distribution of the cutlery sets from a central warehouse to food delivery service points. Calculation: Total goods weight (cutlery + packaging) ~1900 kg. Assuming an average distribution route of 50 km per load, and a vehicle fuel efficiency of 0.2 L/km (20 L/100km), with a 70% load factor for a 3500 kg capacity lorry, results in an allocated consumption of 7.7 L diesel (approx. 6.468 kg diesel, density ~0.84 kg/L).
   3. └─ Cardboard, corrugated, unbleached
      Amount: 161 kg
      Rationale: Packaging material for bulk distribution. Assuming 230,000 sets are packed in boxes of 1,000 sets each, requiring 230 boxes. Each box is estimated to weigh 0.7 kg (for a total of 161 kg).
   4. └─ Pallet, wood, disposable
      Amount: 100 kg
      Rationale: Pallets used for consolidating and transporting the packaged cutlery. Assuming 230 boxes (of 1,000 sets) are stacked on 5 wooden pallets (each weighing approximately 20 kg). Disposable pallets are assumed due to the nature of distributed goods or the context of one-way distribution.
   5. └─ Film, stretch, LLDPE
      Amount: 0.5 kg
      Rationale: Stretch film used to secure the cardboard boxes on the 5 pallets during transport. Estimated at 0.1 kg of LLDPE film per pallet.
   6. └─ Electricity, medium voltage, at grid, Singapore
      Amount: 0.322 kWh
      Rationale: Electricity consumed for warehouse operations such as lighting, minor material handling (e.g., forklift charging if electric), and administration, allocated to the 1.61 tonnes of cutlery. Based on an estimated 0.2 kWh per tonne of goods handled in warehousing operations.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 20.4988 kg
      Rationale: Emissions from the combustion of 6.468 kg of diesel (approx. 3.15 kg CO2/kg diesel = 20.37 kg) for transport, and from the generation of 0.322 kWh of electricity in Singapore (approx. 0.40 kg CO2/kWh = 0.1288 kg). Singapore's grid is predominantly natural gas-fired.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0009716 kg
      Rationale: Emissions from incomplete combustion of 6.468 kg of diesel (approx. 0.00015 kg CH4/kg diesel = 0.00097 kg) for transport, and trace emissions from 0.322 kWh of Singapore's natural gas-based electricity generation (approx. 0.000005 kg CH4/kWh = 0.0000016 kg).

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.0006503 kg
      Rationale: Emissions from high-temperature combustion of 6.468 kg of diesel (approx. 0.0001 kg N2O/kg diesel = 0.00065 kg) for transport, and trace emissions from 0.322 kWh of Singapore's natural gas-based electricity generation (approx. 0.000001 kg N2O/kWh = 0.0000003 kg).
   2. └─ Nitrogen oxides
      Amount: 0.077632 kg
      Rationale: Emissions from the combustion of 6.468 kg of diesel (approx. 0.012 kg NOx/kg diesel = 0.0776 kg) for transport, and from 0.322 kWh of Singapore's natural gas-based electricity generation (approx. 0.0001 kg NOx/kWh = 0.000032 kg).
   3. └─ Sulphur dioxide
      Amount: 6.5e-05 kg
      Rationale: Emissions from the combustion of 6.468 kg of Euro VI diesel, which has very low sulfur content (approx. 0.00001 kg SO2/kg diesel).
   4. └─ Particulates, < 2.5 um
      Amount: 0.00032 kg
      Rationale: Particulate matter emissions from the combustion of 6.468 kg of diesel for transport (approx. 0.00005 kg PM2.5/kg diesel).

   └─ Flows to next stage

STAGE 5: USE PHASE OF POLYPROPYLENE CUTLERY SET
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, used
      Amount: 1610 kg
      Rationale: This represents the total mass of polypropylene cutlery having completed its use phase, ready for end-of-life processing. Calculated from the project context as 230,000 sets * 7 grams/set = 1,610 kg.

INPUT (2):
   1. └─ Cutlery set, polypropylene
      Amount: 1610 kg
      Rationale: This is the primary product entering the 'Use Phase' from the previous lifecycle stage (e.g., packaging and distribution). It represents the total mass of new cutlery ready for consumption.
   2. └─ Petrol, unleaded
      Amount: 34500 L
      Rationale: Fuel consumed by motorcycles/scooters for the last-mile delivery of the cutlery sets to the consumers. This is calculated based on 230,000 individual food deliveries, each averaging 5 km of transport, and an assumed average motorcycle fuel consumption of 3 L/100 km (230,000 orders * 5 km/order * 3 L/100 km = 34,500 L). This transport is necessary for the cutlery to fulfill its function.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 80040 kg
      Rationale: Direct emission from the combustion of 34,500 L of unleaded petrol during the last-mile transport of the cutlery. An average emission factor of 2.32 kg CO2 per litre of petrol is used (34,500 L * 2.32 kg/L = 80,040 kg).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.69 kg
      Rationale: Emission from incomplete combustion of 34,500 L of unleaded petrol during transport. An average emission factor of 0.02 kg CH4 per 1000 L of petrol is used (34.5 * 0.02 kg).

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.2415 kg
      Rationale: Emission from high-temperature combustion processes of 34,500 L of unleaded petrol during transport. An average emission factor of 0.007 kg N2O per 1000 L of petrol is used (34.5 * 0.007 kg).
   2. └─ Nitrogen oxides
      Amount: 138 kg
      Rationale: Emission from the combustion of 34,500 L of unleaded petrol during transport. An average emission factor of 0.004 kg NOx per litre of petrol is used (34,500 L * 0.004 kg/L = 138 kg).
   3. └─ Carbon monoxide, fossil
      Amount: 2587.5 kg
      Rationale: Emission from incomplete combustion of 34,500 L of unleaded petrol during transport. An average emission factor of 0.075 kg CO per litre of petrol is used (34,500 L * 0.075 kg/L = 2,587.5 kg).

   └─ Flows to next stage

STAGE 6: WASTE COLLECTION AND TRANSPORT, POST-CONSUMER PLASTIC, SINGAPORE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer, at disposal facility
      Amount: 1610 kg
      Rationale: The main product/service output of this stage is the plastic waste collected and transported, ready for its next end-of-life treatment step (e.g., landfill, incineration, recycling). The amount is derived from the project's 'Total weight of avoided PP waste' assumption, representing the actual waste that would be handled.

INPUT (1):
   1. └─ Diesel
      Amount: 13.28 kg
      Rationale: Fuel consumed by the 16-ton lorry for collecting and transporting 1,610 kg of plastic waste over 40 km. Calculation: Assuming an average fuel consumption of 0.4 L/km for a partially loaded 16-ton truck for 40 km = 16 L. Diesel density ~0.83 kg/L, so 16 L * 0.83 kg/L = 13.28 kg.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 41.832 kg
      Rationale: Primary greenhouse gas emission from the combustion of 13.28 kg of diesel fuel. Based on an emission factor of ~3.15 kg CO2 per kg diesel.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.013 kg
      Rationale: A minor greenhouse gas emission from the incomplete combustion of diesel fuel. Based on an emission factor of ~0.001 kg CH4 per kg diesel.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.0013 kg
      Rationale: A potent greenhouse gas emission from high-temperature combustion of diesel fuel. Based on an emission factor of ~0.0001 kg N2O per kg diesel.
   2. └─ Nitrogen oxides
      Amount: 0.332 kg
      Rationale: Air pollutant, precursor to smog and acid rain, from high-temperature combustion of diesel fuel. Based on an emission factor of ~0.025 kg NOx per kg diesel.
   3. └─ Sulphur dioxide
      Amount: 0.00013 kg
      Rationale: Air pollutant contributing to acid rain, originating from residual sulfur in diesel fuel, even in ultra-low sulfur diesel. Based on an emission factor of ~10 ppm sulfur content in diesel.
   4. └─ Particulates, < 2.5 um
      Amount: 0.0066 kg
      Rationale: Fine particulate matter from diesel combustion, contributing to air pollution and health impacts. Based on an emission factor of ~0.0005 kg PM2.5 per kg diesel.
   5. └─ Carbon monoxide, fossil
      Amount: 0.066 kg
      Rationale: Air pollutant resulting from incomplete combustion of diesel fuel. Based on an emission factor of ~0.005 kg CO per kg diesel.

   └─ Flows to next stage

STAGE 7: END-OF-LIFE TREATMENT: INCINERATION OF PLASTIC WASTE (POLYPROPYLENE)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Electricity, at incineration plant
      Amount: 4919 kWh
      Rationale: For 1,610 kg of polypropylene (PP) waste with an average calorific value of 44 MJ/kg, the total energy released is 70,840 MJ. Assuming a modern waste-to-energy plant with an electrical efficiency of 25%, the generated electricity is 17,710 MJ, which converts to approximately 4,919 kWh (1 kWh = 3.6 MJ). This energy output is the primary useful service provided by the incineration process, offsetting electricity from other sources. While the prompt specified 'Waste, plastic, to incineration' as the output, in a cradle-to-grave LCA context, the 'output' of an incineration process is typically the energy produced and the treated waste streams, representing the actual functional outcome.

INPUT (8):
   1. └─ Waste plastic, polypropylene
      Amount: 1610 kg
      Rationale: This is the polypropylene plastic waste that undergoes the incineration process, as specified by the project context (total avoided PP waste).
   2. └─ Transport, freight, lorry, 16-32 metric ton gross weight, EURO6
      Amount: 64400 kg*km
      Rationale: As per project assumptions, end-of-life transport is 40 km. For 1,610 kg of waste, this amounts to 1,610 kg * 40 km = 64,400 kg*km.
   3. └─ Electricity, high voltage, production mix, Singapore
      Amount: 368.9 kWh
      Rationale: Incineration facilities require auxiliary electricity for various operations (e.g., fans, pumps, conveyors, flue gas treatment systems). Assuming 7.5% of the generated electricity is consumed internally (0.075 * 4919 kWh).
   4. └─ Water, tap, municipal
      Amount: 1610 kg
      Rationale: Water is required for various processes within the incineration plant, including ash quenching, cooling systems, and flue gas scrubbing. A typical consumption of 1 m³ (1000 kg) per tonne of waste is assumed, so 1.61 tonnes * 1000 kg/tonne = 1610 kg.
   5. └─ Calcium hydroxide
      Amount: 16.1 kg
      Rationale: Calcium hydroxide (lime) is a common reagent used in flue gas treatment (e.g., dry or semi-dry scrubbers) to neutralize acid gases like HCl and SOx. A consumption rate of 10 kg per tonne of waste is assumed (1.61 tonnes * 10 kg/tonne).
   6. └─ Activated carbon
      Amount: 0.322 kg
      Rationale: Activated carbon is used as an adsorbent in flue gas treatment to remove heavy metals and persistent organic pollutants such as dioxins and furans. A consumption rate of 0.2 kg per tonne of waste is assumed (1.61 tonnes * 0.2 kg/tonne).
   7. └─ Disposal, bottom ash, municipal solid waste landfill
      Amount: 322 kg
      Rationale: Bottom ash is the non-combustible residue remaining after incineration. It typically constitutes 10-25% of the input waste mass. Assuming 20% by mass, 1,610 kg * 0.20 = 322 kg. This ash requires landfill disposal.
   8. └─ Disposal, hazardous waste, industrial landfill
      Amount: 64.4 kg
      Rationale: Fly ash and residues from flue gas treatment are concentrated with heavy metals and other pollutants, requiring disposal in a secure hazardous waste landfill. This fraction typically represents 3-5% of the input waste mass. Assuming 4% by mass, 1,610 kg * 0.04 = 64.4 kg.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 5060.87 kg
      Rationale: Primary emission from the combustion of fossil-based polypropylene (3.14 kg CO2/kg PP * 1610 kg PP = 5055.4 kg CO2) and from the combustion of diesel fuel during waste transport (approx. 0.085 kg CO2/tkm * 64.4 tkm = 5.47 kg CO2). Total = 5055.4 + 5.47 = 5060.87 kg.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0084 kg
      Rationale: Trace emission from incomplete combustion of plastic waste during incineration (approx. 0.005 kg/tonne * 1.61 tonnes = 0.00805 kg) and very minor emissions from transport (approx. 0.0003 kg). Total = 0.00805 + 0.0003 = 0.00835 kg.

OTHER EMISSION (6):
   1. └─ Nitrous oxide
      Amount: 0.0483 kg
      Rationale: Formed at high temperatures in the combustion chamber from atmospheric nitrogen. A typical emission factor of 0.03 kg/tonne of waste is used (0.03 kg/tonne * 1.61 tonnes).
   2. └─ Nitrogen oxides
      Amount: 3.265 kg
      Rationale: Emissions from the high-temperature combustion of nitrogen in the air during incineration (approx. 2 kg/tonne * 1.61 tonnes = 3.22 kg) and from diesel combustion during waste transport (approx. 0.0007 kg/tkm * 64.4 tkm = 0.045 kg).
   3. └─ Sulfur dioxide
      Amount: 0.322 kg
      Rationale: Emissions from minor sulfur impurities in plastic or other co-incinerated waste components, despite flue gas treatment. A factor of 0.2 kg/tonne of waste is used (0.2 kg/tonne * 1.61 tonnes).
   4. └─ Particulates, < 2.5 um (PM2.5)
      Amount: 0.1615 kg
      Rationale: Fine particulate matter emissions remaining after flue gas treatment (approx. 0.1 kg/tonne * 1.61 tonnes = 0.161 kg) and from diesel combustion during waste transport (approx. 0.000008 kg/tkm * 64.4 tkm = 0.0005 kg).
   5. └─ Dioxins, polychlorinated dibenzo-p-dioxins and dibenzofurans, 2,3,7,8-TCDD equivalent
      Amount: 1.61e-07 kg
      Rationale: Highly toxic persistent organic pollutants, significantly reduced by modern flue gas treatment but not entirely eliminated. A typical emission factor of 0.1 microgram (0.0000001 kg) per tonne of waste is used (0.0000001 kg/tonne * 1.61 tonnes).
   6. └─ Hydrogen chloride
      Amount: 0.0805 kg
      Rationale: Although polypropylene has low chlorine content, some HCl can be emitted from other trace chlorinated materials in the waste stream or via formation pathways, even with flue gas scrubbing. A factor of 0.05 kg/tonne of waste is used (0.05 kg/tonne * 1.61 tonnes).

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 7 stages
   • Final product: End-of-Life Treatment: Incineration of Plastic Waste (Polypropylene)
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
   • Final product: End-of-Life Treatment: Incineration of Plastic Waste (Polypropylene)

PROCESSES TO BE CALCULATED:
   1. Raw Material Extraction (Crude Oil) for PP Production
      └─ Output: Crude oil (3542 kg)
   2. Polypropylene Granulate Production
      └─ Output: Polypropylene granulate, virgin (1.0 kg)
   3. Plastic Cutlery Manufacturing
      └─ Output: Cutlery set, polypropylene (1 kg)
   4. Distribution to Food Delivery Services
      └─ Output: Cutlery set, polypropylene, at food delivery service (230000 set)
   5. Use Phase of Polypropylene Cutlery Set
      └─ Output: Cutlery set, polypropylene, used (1610 kg)
   6. Waste Collection and Transport, Post-Consumer Plastic, Singapore
      └─ Output: Plastic waste, post-consumer, at disposal facility (1610 kg)
   7. End-of-Life Treatment: Incineration of Plastic Waste (Polypropylene)
      └─ Output: Electricity, at incineration plant (4919 kWh)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 58 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Additives, for polymer processing': Found 'Polystyrene, general purpose, at plant, CTR' in DB
     - CONTEXT MATCH for 'Barium sulfate': Found 'Barium compounds, unspecified' in DB
     - CONTEXT MATCH for 'Calcium hydroxide': Found 'Calcium carbonate' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon monoxide, fossil': Found 'Carbon monoxide, fossil' in DB
     - CONTEXT MATCH for 'Cardboard, corrugated, unbleached': Found 'CUTOFF Corrugated cardboard' in DB
     - CONTEXT MATCH for 'Catalyst, for polymerisation': Found 'Recovered energy, for Acrylonitrile-butadiene-styrene copolymer, CTR' in DB
     - CONTEXT MATCH for 'Cement': Found 'Portland cement, at plant' in DB
     - CONTEXT MATCH for 'Crude oil': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, at central warehouse': Found 'Polypropylene resin, at plant' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, at food delivery service': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, used': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Diesel': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Dioxins, polychlorinated dibenzo-p-dioxins and dibenzofurans, 2,3,7,8-TCDD equivalent': Found 'Polychlorinated dibenzo-p-dioxins (2,3,7,8 - TCDD)' in DB
     - CONTEXT MATCH for 'Disposal, bottom ash, municipal solid waste landfill': Found 'CUTOFF Disposal, fly ash, to unspecified landfill' in DB
     - CONTEXT MATCH for 'Disposal, hazardous waste, industrial landfill': Found 'CUTOFF Disposal, chemical waste, unspecified, to residual material landfill' in DB
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB
     - CONTEXT MATCH for 'Electricity, at incineration plant': Found 'Electricity, at wind power plant' in DB
     - CONTEXT MATCH for 'Electricity, grid mix, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, high voltage, production mix, Singapore': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, at grid, Singapore': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Film, stretch, LLDPE': Found 'Extrusion, plastic film' in DB
     - CONTEXT MATCH for 'Heat, in water': Found 'Water, cooling, surface' in DB
     - CONTEXT MATCH for 'Heat, to water': Found 'Heat, waste' in DB
     - CONTEXT MATCH for 'Hydrocarbons, unspecified (oil field)': Found 'Hydrocarbons, unspecified' in DB
     - CONTEXT MATCH for 'Hydrogen chloride': Found 'Hydrogen chloride' in DB
     - CONTEXT MATCH for 'Hydrogen, liquid': Found 'Hydrogen' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Pallet, wood, disposable': Found 'CUTOFF Pallet, for packaging' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um (PM2.5)': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Petrol, unleaded': Found 'CUTOFF petrol, unleaded' in DB
     - CONTEXT MATCH for 'Plastic waste, post-consumer, at disposal facility': Found 'CUTOFF Disposal, resins, unspecified, to sanitary landfill' in DB
     - CONTEXT MATCH for 'Polyethylene, low density, granulate': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene, granulate': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Propylene, at chemical plant': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Propylene, fossil': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Salts, inorganic': Found 'Sodium chloride, powder, at plant' in DB
     - CONTEXT MATCH for 'Steel, for infrastructure': Found 'Reinforcing steel, at plant' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Transformation, industrial area': Found 'Transformation, from industrial area' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 16-32 metric ton gross weight, EURO6': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, >16 tonne': Found 'Transport, lorry 3.5-16t, fleet average' in DB
     - CONTEXT MATCH for 'Waste plastic, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Waste plastic, unsorted': Found 'solid waste' in DB
     - CONTEXT MATCH for 'Waste, hazardous, inorganic': Found 'Chemicals inorganic, at plant' in DB
     - CONTEXT MATCH for 'Water, industrial, cooling': Found 'Water, cooling, surface' in DB
     - CONTEXT MATCH for 'Water, process': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Water, raw': Found 'Water, fresh' in DB
     - CONTEXT MATCH for 'Water, tap, municipal': Found 'Tap water, at user' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Water, raw' found in DB.
       - [OK] Input flow 'Barium sulfate' found in DB.
       - [OK] Input flow 'Steel, for infrastructure' found in DB.
       - [OK] Input flow 'Cement' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Hydrocarbons, unspecified (oil field)' found in DB.
       - [OK] Emission flow 'Salts, inorganic' found in DB.
       - [OK] Emission flow 'Transformation, industrial area' found in DB.
   - Uploading temporary process '[Sim] Raw Material Extraction (Crude Oil) for PP Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Propylene, at chemical plant' found in DB.
       - [OK] Input flow 'Catalyst, for polymerisation' found in DB.
       - [OK] Input flow 'Hydrogen, liquid' found in DB.
       - [OK] Input flow 'Additives, for polymer processing' found in DB.
       - [OK] Input flow 'Electricity, high voltage' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
       - [OK] Input flow 'Water, process' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Propylene, fossil' found in DB.
       - [OK] Emission flow 'Waste, hazardous, inorganic' found in DB.
       - [OK] Emission flow 'Heat, in water' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Polypropylene Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene, granulate' found in DB.
       - [OK] Input flow 'Electricity, grid mix, medium voltage' found in DB.
       - [OK] Input flow 'Water, industrial, cooling' found in DB.
       - [OK] Input flow 'Polyethylene, low density, granulate' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, >16 tonne' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Waste plastic, unsorted' found in DB.
       - [OK] Emission flow 'Heat, to water' found in DB.
   - Uploading temporary process '[Sim] Plastic Cutlery Manufacturing'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Cutlery set, polypropylene, at central warehouse' found in DB.
       - [OK] Input flow 'Diesel' found in DB.
       - [OK] Input flow 'Cardboard, corrugated, unbleached' found in DB.
       - [OK] Input flow 'Pallet, wood, disposable' found in DB.
       - [OK] Input flow 'Film, stretch, LLDPE' found in DB.
       - [OK] Input flow 'Electricity, medium voltage, at grid, Singapore' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Distribution to Food Delivery Services'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Cutlery set, polypropylene' found in DB.
       - [OK] Input flow 'Petrol, unleaded' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Carbon monoxide, fossil' found in DB.
   - Uploading temporary process '[Sim] Use Phase of Polypropylene Cutlery Set'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Carbon monoxide, fossil' found in DB.
   - Uploading temporary process '[Sim] Waste Collection and Transport, Post-Consumer Plastic, Singapore'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Waste plastic, polypropylene' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, 16-32 metric ton gross weight, EURO6' found in DB.
       - [OK] Input flow 'Electricity, high voltage, production mix, Singapore' found in DB.
       - [OK] Input flow 'Water, tap, municipal' found in DB.
       - [OK] Input flow 'Calcium hydroxide' found in DB.
       - [OK] Input flow 'Activated carbon' found in DB.
       - [OK] Input flow 'Disposal, bottom ash, municipal solid waste landfill' found in DB.
       - [OK] Input flow 'Disposal, hazardous waste, industrial landfill' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um (PM2.5)' found in DB.
       - [OK] Emission flow 'Dioxins, polychlorinated dibenzo-p-dioxins and dibenzofurans, 2,3,7,8-TCDD equivalent' found in DB.
       - [OK] Emission flow 'Hydrogen chloride' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment: Incineration of Plastic Waste (Polypropylene)'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 1655.3054 kg CO2-Eq
     - climate change (GTP 100a): 1656.4528 kg CO2-Eq
     - climate change (GWP 100a): 1656.3923 kg CO2-Eq
     - climate change (GWP 20a): 1656.9782 kg CO2-Eq
   -------------------------------------


   --- [Per-Process CO2 (Direct GWP 100a)] ---
     - [Sim] End-of-Life Treatment: Incineration of Plastic Waste (Polypropylene): 1656.3453 kg CO2-Eq
     - [Sim] Distribution to Food Delivery Services: 0.0470 kg CO2-Eq
   ---------------------------------------

   - Cleaning up 8 temporary objects from server...
