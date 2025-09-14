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
      "name": "Raw Material Extraction (Crude Oil)",
      "output": {
        "flow_name": "Crude oil",
        "amount": 3220,
        "unit": "kg",
        "rationale": "The main product output of this stage. Calculated based on 1,610 kg of avoided PP waste and a conservative factor of 2 kg crude oil required per 1 kg of polypropylene (PP) including upstream processing and feedstock conversion losses."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 100,
          "unit": "kg",
          "rationale": "Fuel for drilling rigs, pumps, generators, and field-internal transportation of equipment and personnel. Represents a significant energy input for operational machinery."
        },
        {
          "flow_name": "Electricity, production mix",
          "amount": 500,
          "unit": "kWh",
          "rationale": "Electrical energy used for various operations such as downhole pumps, processing equipment, lighting, and control systems. Often sourced from on-site generators (diesel/natural gas) or grid connection."
        },
        {
          "flow_name": "Water, unspecified natural origin",
          "amount": 1000,
          "unit": "kg",
          "rationale": "Water used in drilling fluids (muds), waterflooding for enhanced oil recovery (EOR), cooling, and various processing steps. Amounts are highly variable but represent a typical consumption for extraction."
        },
        {
          "flow_name": "Bentonite",
          "amount": 50,
          "unit": "kg",
          "rationale": "A primary component of drilling muds, providing viscosity and suspending drill cuttings. Consumed during the drilling process."
        },
        {
          "flow_name": "Barite",
          "amount": 100,
          "unit": "kg",
          "rationale": "A weighting agent used in drilling muds to control formation pressures and prevent blowouts. Consumed during drilling."
        },
        {
          "flow_name": "Chemicals, unspecified organic",
          "amount": 10,
          "unit": "kg",
          "rationale": "Various chemicals such as corrosion inhibitors, demulsifiers, biocides, and surfactants used in drilling, well stimulation, and initial crude oil processing to separate water and impurities."
        },
        {
          "flow_name": "Steel, unalloyed",
          "amount": 150,
          "unit": "kg",
          "rationale": "Used for well casing, tubing, and other infrastructure components (e.g., pipelines, platforms). This amount represents the amortized steel consumption over the lifetime of the well per unit of crude extracted."
        },
        {
          "flow_name": "Cement, clinker based",
          "amount": 50,
          "unit": "kg",
          "rationale": "Used to cement well casings in place, providing structural integrity and zonal isolation in the wellbore."
        },
        {
          "flow_name": "Transport, freight, lorry 16-32 metric ton, EURO6",
          "amount": 150,
          "unit": "tkm",
          "rationale": "Transportation of equipment, drilling materials, chemicals, and personnel to the oil field, as well as the initial transport of extracted crude oil to a primary collection/processing hub or pipeline entrance."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 315,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 100 kg of diesel fuel in extraction machinery and generators (assuming ~3.15 kg CO2/kg diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.3,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of diesel fuel in engines and small amounts of fugitive methane associated with fuel handling."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Minor emissions from high-temperature combustion of diesel fuel in engines."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Emissions from the combustion of low-sulfur diesel fuel."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 2,
          "unit": "kg",
          "rationale": "Emissions from the combustion of diesel fuel, formed at high temperatures in engines."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 250,
          "unit": "kg",
          "rationale": "Indirect emissions from the upstream generation of 500 kWh of electricity (assuming an average global grid mix emission factor of ~0.5 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Fugitive emissions from leaks in extraction equipment, pipelines, and venting/flaring of associated natural gas, a significant contributor to the carbon footprint of crude oil extraction (estimated ~0.005 kg CH4/kg crude oil)."
        },
        {
          "flow_name": "Hydrocarbons, non-methane volatile organic compounds, fossil",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Fugitive emissions from crude oil and associated gas handling, storage, and processing, contributing to air pollution (estimated ~0.001 kg NMVOC/kg crude oil)."
        },
        {
          "flow_name": "Carbon monoxide, fossil",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion processes, potentially from flaring of associated gas or inefficient engines in the field."
        },
        {
          "flow_name": "Hydrocarbons, unspecified (to water)",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Discharges to water from produced water, spills, or operational wastewater, containing dissolved or dispersed oil components (estimated ~0.0005 kg hydrocarbons/kg crude oil)."
        },
        {
          "flow_name": "Sodium chloride (to water)",
          "amount": 161,
          "unit": "kg",
          "rationale": "Major component of 'produced water' (brine) which is often separated from crude oil and can be discharged to water bodies after treatment or re-injected (estimated ~0.05 kg NaCl/kg crude oil)."
        },
        {
          "flow_name": "Lead (to water)",
          "amount": 0.00322,
          "unit": "kg",
          "rationale": "Trace heavy metal emissions to water, potentially from produced water or chemical usage (estimated ~0.000001 kg Pb/kg crude oil)."
        },
        {
          "flow_name": "Land use, transformation, industrial",
          "amount": 0.322,
          "unit": "m2*year",
          "rationale": "Land occupied and transformed for well pads, access roads, pipelines, and other infrastructure, amortized over the operating life of the oil field (estimated ~0.0001 m2*year/kg crude oil)."
        }
      ]
    },
    {
      "name": "Naphtha Production via Atmospheric Distillation",
      "output": {
        "flow_name": "Naphtha, for cracking",
        "amount": 10733,
        "unit": "kg",
        "rationale": "Naphtha is the primary product, an intermediate for propylene (and thus polypropylene). This quantity is derived from the need to produce 1,610 kg of polypropylene (PP) for the functional unit, assuming an average 15% yield of propylene from naphtha cracking and a 1:1 conversion of propylene to PP."
      },
      "inputs": [
        {
          "flow_name": "Crude oil",
          "amount": 53665,
          "unit": "kg",
          "rationale": "The primary raw material. Naphtha typically constitutes 15-25% of crude oil by weight, so 10,733 kg naphtha requires approximately 53,665 kg of crude oil (assuming a 20% yield)."
        },
        {
          "flow_name": "Natural gas",
          "amount": 772.7,
          "unit": "kg",
          "rationale": "Used as fuel for process heaters and steam generation during distillation. Based on an energy demand of ~0.2 kWh_thermal per kg of crude oil processed (10,733 kWh_thermal total), and the lower heating value of natural gas."
        },
        {
          "flow_name": "Electricity, at grid mix",
          "amount": 3756,
          "unit": "kWh",
          "rationale": "Electrical energy for pumps, compressors, controls, and other auxiliary refinery equipment. Estimated at approximately 0.07 kWh per kg of crude oil processed."
        },
        {
          "flow_name": "Water, river",
          "amount": 40248,
          "unit": "kg",
          "rationale": "Water is extensively used for cooling, steam generation, desalting crude oil, and other utility purposes in a refinery. Estimated at 0.75 kg per kg of crude oil processed."
        },
        {
          "flow_name": "Process chemicals, organic",
          "amount": 53.7,
          "unit": "kg",
          "rationale": "Various chemicals are used for crude oil pre-treatment (e.g., desalting agents, demulsifiers), corrosion inhibition, and other process aids. Estimated at 0.001 kg per kg of crude oil processed."
        },
        {
          "flow_name": "Transport, crude oil, by ocean tanker, >3000km",
          "amount": 268325,
          "unit": "tkm",
          "rationale": "Crude oil is typically transported long distances from extraction sites to refineries. This represents the transport of 53.665 tonnes of crude oil over an average distance of 5000 km (53.665 t * 5000 km = 268,325 tkm)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2125,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of natural gas used for heat generation within the refinery processes. Calculated based on the CO2 emission factor for natural gas combustion (approx. 2.75 kg CO2 per kg CH4)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1.5,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of natural gas in refinery heaters, representing a small fraction of the fuel input."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.077,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of natural gas, a potent greenhouse gas formed in trace amounts."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1690,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of electricity consumed by the refinery. Calculated assuming an average grid emission factor of approximately 0.45 kg CO2 per kWh."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 53.7,
          "unit": "kg",
          "rationale": "Fugitive emissions (unintended releases) of methane from crude oil storage tanks, processing units, valves, and flanges in the refinery. Estimated as 0.001 kg CH4 per kg crude oil processed."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.54,
          "unit": "kg",
          "rationale": "Emissions from the combustion of fuels (e.g., residual fuel oil or process gases) and from the processing of crude oil which contains sulfur compounds. This assumes a small amount (0.01 kg SO2 per tonne crude processed)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 5.8,
          "unit": "kg",
          "rationale": "Emissions of NOx (NO and NO2) from the high-temperature combustion of natural gas in refinery heaters. Calculated based on typical NOx emission factors for natural gas combustion (0.15 kg NOx per GJ of energy released)."
        },
        {
          "flow_name": "Wastewater, industrial, non-hazardous",
          "amount": 40248,
          "unit": "kg",
          "rationale": "Discharge of treated industrial wastewater from various refinery operations, including cooling water blowdown, desalting effluent, and process water. Assumed to be non-hazardous after treatment, and largely corresponds to the water input."
        }
      ]
    },
    {
      "name": "Polypropylene Granulate Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1,
        "unit": "kg",
        "rationale": "The main product of this lifecycle stage, normalized to 1 kg for creating a process recipe that can be scaled."
      },
      "inputs": [
        {
          "flow_name": "Naphtha",
          "amount": 6.0,
          "unit": "kg",
          "rationale": "Primary petrochemical feedstock for propylene monomer production via steam cracking. Approximately 6 kg of naphtha is typically required to yield the necessary propylene monomer for 1 kg of polypropylene granulate, considering co-product allocation from the cracking process."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 0.25,
          "unit": "kg",
          "rationale": "Used as fuel for furnaces in the steam cracking process (which produces propylene from naphtha) and for general heat and steam generation in the polymerization plant."
        },
        {
          "flow_name": "Electricity, production mix",
          "amount": 1.5,
          "unit": "kWh",
          "rationale": "Energy required for pumps, compressors, extrusion processes, cooling systems, and general plant operations during monomer purification, polymerization, and granulation. Assumes a typical industrial electricity mix."
        },
        {
          "flow_name": "Catalyst system, Ziegler-Natta",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Ziegler-Natta or metallocene catalysts are essential for the stereospecific polymerization of propylene monomer into polypropylene. Although used in small quantities, their production has an environmental footprint."
        },
        {
          "flow_name": "Additives, polymer processing",
          "amount": 0.007,
          "unit": "kg",
          "rationale": "Includes stabilizers, antioxidants, nucleating agents, and other agents added to improve the processability, stability, and end-use properties of polypropylene granulate."
        },
        {
          "flow_name": "Water, river",
          "amount": 7.0,
          "unit": "kg",
          "rationale": "Used primarily for cooling, steam generation (if not fully covered by natural gas), and general utilities within the production facility. Assumed to be sourced from a river for industrial use."
        },
        {
          "flow_name": "Transport, freight, lorry >16 metric ton-km",
          "amount": 0.6,
          "unit": "t*km",
          "rationale": "Represents the transport service for moving the primary feedstock (naphtha) from a refinery to the polypropylene production plant. Calculated as 6 kg of naphtha transported for an assumed average distance of 100 km (0.006 t * 100 km = 0.6 t*km)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1.4975,
          "unit": "kg",
          "rationale": "Total direct emissions from the combustion of natural gas for heat and steam (0.6875 kg CO2 from 0.25 kg NG), indirect emissions from the generation of consumed electricity (0.75 kg CO2 from 1.5 kWh at 0.5 kg CO2/kWh), and emissions from the transport of naphtha (0.06 kg CO2 from 0.6 t*km at 0.1 kg CO2/t*km)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00053,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of natural gas (0.000025 kg), minor emissions from transport (0.0000006 kg), and fugitive emissions during feedstock (naphtha, propylene monomer) and product handling within the petrochemical plant (estimated 0.0005 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 5e-06,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of natural gas (0.000005 kg) and minor contributions from electricity generation and transport."
        },
        {
          "flow_name": "Hydrocarbons, non-methane, volatile organic compounds",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Fugitive emissions during the handling of naphtha, propylene monomer, and other volatile organic chemicals throughout the cracking and polymerization processes, as well as from incomplete combustion."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "Emissions primarily from the combustion of sulfur-containing impurities in natural gas and other fuels, as well as a contribution from the electricity generation mix."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion of natural gas in furnaces and from emissions associated with electricity generation."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Fine particulate matter emitted from combustion processes (natural gas, electricity generation) and minor dust from granulate handling and storage."
        },
        {
          "flow_name": "Heat, waste, to water",
          "amount": 5.0,
          "unit": "MJ",
          "rationale": "Excess heat released to cooling water systems during the exothermic propylene polymerization reaction and other cooling processes within the plant. This represents thermal pollution to water bodies."
        },
        {
          "flow_name": "Water, wastewater, inorganic, unspecified",
          "amount": 5.0,
          "unit": "kg",
          "rationale": "Discharge of treated industrial process water (e.g., from cooling tower blowdown, process washings) containing inorganic substances. Although treated, it still represents a burden to water resources."
        }
      ]
    },
    {
      "name": "Plastic Cutlery (PP) Injection Molding",
      "output": {
        "flow_name": "Plastic cutlery set, disposable, at factory",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Main product output, representing the total weight of 230,000 plastic cutlery sets as per project context."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, granulate, virgin",
          "amount": 1694.7,
          "unit": "kg",
          "rationale": "Primary raw material for plastic cutlery production. Assumes a 5% material loss during injection molding (sprues, rejects, flash) meaning 1610 kg / 0.95 = 1694.7 kg input."
        },
        {
          "flow_name": "Electricity, medium voltage",
          "amount": 1610,
          "unit": "kWh",
          "rationale": "Energy for injection molding machines, mold heating, cooling systems, auxiliary equipment, and factory lighting. Estimated at 1.0 kWh per kg of finished plastic product."
        },
        {
          "flow_name": "Water, tap, industrial use",
          "amount": 241.5,
          "unit": "kg",
          "rationale": "Mainly for cooling molds and hydraulic systems. Assumes net consumption of 0.15 kg water per kg of plastic produced after accounting for recirculation."
        },
        {
          "flow_name": "Lubricant, industrial",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Used for machine maintenance. A small amount, estimated at 0.001 kg per kg of plastic product."
        },
        {
          "flow_name": "Packaging film, plastic (LDPE)",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Used for primary packaging of individual cutlery pieces or sets. Estimated at 3% of the finished product weight."
        },
        {
          "flow_name": "Cardboard, corrugated, unbleached",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Used for secondary packaging (e.g., bulk boxes for transport from factory). Estimated at 2% of the finished product weight."
        },
        {
          "flow_name": "Freight transport, lorry, 16-32 metric ton, EURO5",
          "amount": 847.35,
          "unit": "tkm",
          "rationale": "Transport of polypropylene pellets (1694.7 kg or 1.6947 tonnes) from supplier to manufacturing plant over an estimated distance of 500 km (1.6947 t * 500 km = 847.35 tkm)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 728.7,
          "unit": "kg",
          "rationale": "Combustion emissions from electricity generation (1610 kWh * 0.4 kg/kWh = 644 kg) and lorry transport (847.35 tkm * 0.1 kg/tkm = 84.7 kg). Summed and rounded."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.123,
          "unit": "kg",
          "rationale": "Fugitive emissions from electricity generation (1610 kWh * 0.00005 kg/kWh = 0.0805 kg) and incomplete combustion from lorry transport (847.35 tkm * 0.00005 kg/tkm = 0.0423 kg). Summed and rounded."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.025,
          "unit": "kg",
          "rationale": "From high-temperature combustion processes in electricity generation (1610 kWh * 0.00001 kg/kWh = 0.0161 kg) and lorry transport (847.35 tkm * 0.00001 kg/tkm = 0.00847 kg). Summed and rounded."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.165,
          "unit": "kg",
          "rationale": "From combustion of fossil fuels for electricity generation (1610 kWh * 0.00005 kg/kWh = 0.0805 kg) and lorry transport (847.35 tkm * 0.0001 kg/tkm = 0.0847 kg). Summed and rounded."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1.398,
          "unit": "kg",
          "rationale": "From high-temperature combustion in electricity generation (1610 kWh * 0.0005 kg/kWh = 0.805 kg) and lorry transport (847.35 tkm * 0.0007 kg/tkm = 0.593 kg). Summed."
        },
        {
          "flow_name": "Particulates, < 2.5 um (PM2.5)",
          "amount": 0.049,
          "unit": "kg",
          "rationale": "From combustion emissions of electricity generation (1610 kWh * 0.00001 kg/kWh = 0.0161 kg), lorry transport (847.35 tkm * 0.00002 kg/tkm = 0.0169 kg), and minor release during plastic grinding/reprocessing (1610 kg * 0.00001 kg/kg = 0.0161 kg). Summed and rounded."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Direct emissions from heating and processing of plastics during injection molding. Estimated at 0.001 kg per kg of product."
        },
        {
          "flow_name": "Chemical oxygen demand (COD)",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "From discharged process water, potentially containing minor polymer residues or cleaning agents. Estimated at 0.001 kg per kg of product."
        },
        {
          "flow_name": "Waste plastic, unsalvageable",
          "amount": 42.4,
          "unit": "kg",
          "rationale": "Solid waste from manufacturing rejects, sprues, or contaminated material that cannot be reground and reused internally. Assumes 50% of the 5% material loss (84.7 kg) is unsalvageable waste."
        },
        {
          "flow_name": "Waste, packaging, non-hazardous",
          "amount": 10,
          "unit": "kg",
          "rationale": "Waste from the packaging of incoming raw materials (e.g., PP pellet bags) and other ancillary supplies to the factory. An estimated additional amount."
        }
      ]
    },
    {
      "name": "Distribution to Delivery Service of Plastic Cutlery",
      "output": {
        "flow_name": "Plastic cutlery set, disposable, at delivery service",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product output of this stage, representing 230,000 sets each weighing 7g, which are successfully distributed and made available for customer delivery. Total mass: 230,000 sets * 0.007 kg/set = 1,610 kg."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 5.635,
          "unit": "L",
          "rationale": "Fuel for bulk transport (e.g., 7.5-16 ton lorry) from a central distributor to individual restaurants or delivery hubs. This considers the share for 1,610 kg of cutlery as part of a larger consignment delivered over an estimated 100 km total distance, assuming a truck fuel efficiency of 0.35 L/km and a nominal load of 10,000 kg (100 km * 0.35 L/km * (1610 kg / 10000 kg) = 5.635 L)."
        },
        {
          "flow_name": "Petrol",
          "amount": 345,
          "unit": "L",
          "rationale": "Fuel for the final delivery to the customer (primarily by motorcycle/scooter in Singapore). Calculated based on 230,000 individual delivery orders at an average of 5 km per delivery trip. A conservative allocation of 1% of the total fuel consumption for these delivery trips is attributed to the cutlery service, acknowledging its ancillary nature to the primary food delivery (230,000 orders * 5 km/order * 0.03 L/km_scooter * 0.01 allocation factor = 345 L)."
        },
        {
          "flow_name": "Electricity, grid mix, Singapore",
          "amount": 161,
          "unit": "kWh",
          "rationale": "Electricity consumed for storage, lighting, and general handling of the cutlery at restaurants or delivery hubs over the one-month period. Estimated at 0.1 kWh per kg of cutlery for this stage (1,610 kg * 0.1 kWh/kg = 161 kWh)."
        },
        {
          "flow_name": "Polypropylene film (PP film)",
          "amount": 115,
          "unit": "kg",
          "rationale": "Individual packaging film for each cutlery set. These sets typically arrive pre-packaged at the distribution or restaurant stage. Assuming an average weight of 0.5g of PP film per set for 230,000 sets (230,000 sets * 0.0005 kg/set = 115 kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 17.93,
          "unit": "kg",
          "rationale": "Emissions from the combustion of 5.635 L of diesel for bulk transport (using a typical emission factor of approx. 3.18 kg CO2/L for diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0017,
          "unit": "kg",
          "rationale": "Trace emissions from the incomplete combustion of 5.635 L of diesel for bulk transport (using a typical emission factor of approx. 0.0003 kg CH4/L)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00034,
          "unit": "kg",
          "rationale": "Trace emissions from high-temperature combustion of 5.635 L of diesel for bulk transport (using a typical emission factor of approx. 0.00006 kg N2O/L)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 800.4,
          "unit": "kg",
          "rationale": "Emissions from the combustion of 345 L of petrol for final delivery (using a typical emission factor of approx. 2.32 kg CO2/L for petrol)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.138,
          "unit": "kg",
          "rationale": "Emissions from the incomplete combustion of 345 L of petrol for final delivery (using a typical emission factor of approx. 0.0004 kg CH4/L)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0138,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of 345 L of petrol for final delivery (using a typical emission factor of approx. 0.00004 kg N2O/L)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1.38,
          "unit": "kg",
          "rationale": "Common air pollutant from the combustion of 345 L of petrol in internal combustion engines (using a typical emission factor of approx. 0.004 kg NOx/L)."
        },
        {
          "flow_name": "Carbon monoxide",
          "amount": 3.45,
          "unit": "kg",
          "rationale": "Common air pollutant from incomplete combustion of 345 L of petrol in internal combustion engines (using a typical emission factor of approx. 0.01 kg CO/L)."
        },
        {
          "flow_name": "Particulate matter (PM2.5)",
          "amount": 0.0345,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from the combustion of 345 L of petrol in internal combustion engines (using a typical emission factor of approx. 0.0001 kg PM2.5/L)."
        },
        {
          "flow_name": "Volatile organic compounds (VOCs)",
          "amount": 1.035,
          "unit": "kg",
          "rationale": "Emissions of various organic compounds from incomplete combustion and evaporation of 345 L of petrol in internal combustion engines (using a typical emission factor of approx. 0.003 kg VOC/L)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 66.01,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of 161 kWh of electricity in Singapore, where the grid mix is predominantly (around 95%) natural gas-fired (using an approximate emission factor of 0.41 kg CO2/kWh for Singapore's grid)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.008,
          "unit": "kg",
          "rationale": "Indirect emissions from natural gas leakage and incomplete combustion during 161 kWh of electricity generation in Singapore (using an approximate emission factor of 0.00005 kg CH4/kWh)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0016,
          "unit": "kg",
          "rationale": "Indirect emissions from high-temperature combustion during 161 kWh of electricity generation in Singapore (using an approximate emission factor of 0.00001 kg N2O/kWh)."
        }
      ]
    },
    {
      "name": "Use Phase of Disposable Plastic Cutlery (Singapore)",
      "output": {
        "flow_name": "Plastic cutlery set, disposable, used",
        "amount": 1601.95,
        "unit": "kg",
        "rationale": "The main product output after serving its function, now considered waste ready for end-of-life processing. This accounts for the total avoided weight (1610 kg) minus the estimated portion lost to littering in the environment."
      },
      "inputs": [
        {
          "flow_name": "Plastic cutlery set, disposable, new (from production phase)",
          "amount": 1610.0,
          "unit": "kg",
          "rationale": "The total weight of new plastic cutlery sets entering the use phase, calculated from 230,000 sets at 7 grams each (230,000 * 0.007 kg = 1,610 kg). This represents the product manufactured and delivered, awaiting use."
        }
      ],
      "emissions": [
        {
          "flow_name": "Polypropylene, to water",
          "amount": 4.025,
          "unit": "kg",
          "rationale": "For disposable items, the use phase is where littering can occur. Assuming a conservative 0.5% of the total plastic cutlery (1610 kg) is littered into the environment, split equally between aquatic and terrestrial environments. This represents unmanaged plastic waste directly entering the environment."
        },
        {
          "flow_name": "Polypropylene, to soil",
          "amount": 4.025,
          "unit": "kg",
          "rationale": "For disposable items, the use phase is where littering can occur. Assuming a conservative 0.5% of the total plastic cutlery (1610 kg) is littered into the environment, split equally between aquatic and terrestrial environments. This represents unmanaged plastic waste directly entering the environment."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport of Plastic Cutlery",
      "output": {
        "flow_name": "Plastic waste, post-consumer, to end-of-life facility",
        "amount": 1610,
        "unit": "kg",
        "rationale": "This represents the total mass of post-consumer plastic cutlery waste collected and transported, based on the project context's 'total weight of avoided PP waste'."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 10.08,
          "unit": "kg",
          "rationale": "Fuel consumed by a 16-ton truck for waste collection and transport. Calculation: Assuming an average fuel consumption of 0.3 L/km for a 16-ton truck operating in urban/suburban conditions for 40 km, and a diesel density of 0.84 kg/L (0.3 L/km * 40 km * 0.84 kg/L = 10.08 kg)."
        },
        {
          "flow_name": "Polyethylene, high density, film",
          "amount": 9.66,
          "unit": "kg",
          "rationale": "Material for refuse bags used to contain the plastic cutlery waste. Assuming 1610 kg of waste is placed into standard ~60L HDPE refuse bags, each weighing approximately 60g and holding around 10 kg of mixed waste for collection (1610 kg / 10 kg/bag = 161 bags; 161 bags * 0.06 kg/bag = 9.66 kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 31.75,
          "unit": "kg",
          "rationale": "Direct combustion emissions from the diesel fuel used for waste collection and transport. Calculation based on typical emission factor of ~3.15 kg CO2 per kg diesel (10.08 kg diesel * 3.15 kg CO2/kg diesel = 31.75 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.003,
          "unit": "kg",
          "rationale": "Minor emission from incomplete combustion of diesel fuel. Calculation based on typical emission factor of ~0.0003 kg CH4 per kg diesel (10.08 kg diesel * 0.0003 kg CH4/kg diesel = 0.003 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0003,
          "unit": "kg",
          "rationale": "Emission from high-temperature combustion of diesel fuel. Calculation based on typical emission factor of ~0.00003 kg N2O per kg diesel (10.08 kg diesel * 0.00003 kg N2O/kg diesel = 0.0003 kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.2016,
          "unit": "kg",
          "rationale": "Significant air pollutant formed during the high-temperature combustion of diesel fuel. Calculation based on an emission factor of ~0.02 kg NOx per kg diesel for modern trucks (10.08 kg diesel * 0.02 kg NOx/kg diesel = 0.2016 kg)."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Fine particulate emissions from diesel combustion, a relevant air pollutant. Calculation based on an emission factor of ~0.0002 kg PM2.5 per kg diesel for modern trucks (10.08 kg diesel * 0.0002 kg PM2.5/kg diesel = 0.002 kg)."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment: Incineration of Polypropylene (PP) Waste",
      "output": {
        "flow_name": "Waste, plastic, to incineration",
        "amount": 1610,
        "unit": "kg",
        "rationale": "This flow represents the 1,610 kg of polypropylene plastic waste that undergoes incineration treatment, thus defining the functional output of this waste management process. In the context of avoided impact, the environmental burdens associated with this process are the savings achieved by not incinerating the waste."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton gross weight",
          "amount": 64.4,
          "unit": "tkm",
          "rationale": "Transportation of 1,610 kg (1.61 tonnes) of plastic waste from collection points to the incineration facility, over an assumed distance of 40 km, calculated as 1.61 tonnes * 40 km."
        },
        {
          "flow_name": "Electricity, at grid, Singapore",
          "amount": 161,
          "unit": "kWh",
          "rationale": "Energy required for the operation of the incineration plant's auxiliary equipment, such as fans, pumps, conveyors, and pollution control systems. Assumed to be 100 kWh per tonne of waste incinerated (1.61 tonnes * 100 kWh/tonne)."
        },
        {
          "flow_name": "Water, process",
          "amount": 483,
          "unit": "kg",
          "rationale": "Water consumed within the incineration plant for various purposes including cooling, flue gas scrubbing, and ash quenching. Assumed at 300 kg per tonne of waste incinerated (1.61 tonnes * 300 kg/tonne)."
        },
        {
          "flow_name": "Calcium hydroxide",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Chemical reagent used in the flue gas treatment system to neutralize acidic gases like sulfur dioxide (SOx). Assumed at 5 kg per tonne of waste (1.61 tonnes * 5 kg/tonne)."
        },
        {
          "flow_name": "Activated carbon",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "Adsorbent used in flue gas treatment to capture and remove trace pollutants such as heavy metals and persistent organic pollutants (e.g., dioxins/furans). Assumed at 0.2 kg per tonne of waste (1.61 tonnes * 0.2 kg/tonne)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5050,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission resulting from the complete combustion of 1,610 kg of fossil-derived polypropylene (PP). Based on the stoichiometry of PP (C3H6)n, approximately 3.137 kg of CO2 is emitted per kg of PP combusted (1,610 kg * 3.137 kg CO2/kg PP)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Emissions formed at high temperatures during the combustion process from nitrogen in the air (thermal NOx) and potentially from nitrogen compounds in the waste (fuel NOx). Assumed at 2 kg NOx per tonne of waste (1.61 tonnes * 2 kg/tonne)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "Emissions resulting from the combustion of trace sulfur impurities present in the plastic waste or any auxiliary fuels used. Assumed at 0.2 kg SO2 per tonne of waste (1.61 tonnes * 0.2 kg/tonne)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00805,
          "unit": "kg",
          "rationale": "A minor greenhouse gas emission from incomplete combustion, even in efficient incineration processes. Assumed at 0.005 kg CH4 per tonne of waste (1.61 tonnes * 0.005 kg/tonne)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0322,
          "unit": "kg",
          "rationale": "A potent greenhouse gas formed at high temperatures during combustion, often associated with specific combustion conditions. Assumed at 0.02 kg N2O per tonne of waste (1.61 tonnes * 0.02 kg/tonne)."
        },
        {
          "flow_name": "Particulates, < 2.5 um (PM2.5)",
          "amount": 0.0805,
          "unit": "kg",
          "rationale": "Fine particulate matter that escapes modern flue gas filtration systems, contributing to air quality impacts. Assumed at 0.05 kg PM2.5 per tonne of waste (1.61 tonnes * 0.05 kg/tonne)."
        },
        {
          "flow_name": "Ash, bottom, from municipal waste incineration",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "Non-combustible inorganic residue remaining after the incineration of plastic waste, representing trace impurities in the PP. Assumed at a very low rate of 0.01% of the input waste (1,610 kg * 0.0001)."
        },
        {
          "flow_name": "Ash, fly, from municipal waste incineration",
          "amount": 0.0805,
          "unit": "kg",
          "rationale": "Very fine inorganic particles carried with the flue gases and subsequently captured by air pollution control devices. Assumed at a very low rate of 0.005% of the input waste (1,610 kg * 0.00005)."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment: Incineration of Polypropylene (PP) Waste"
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
Final Product: End-of-Life Treatment: Incineration of Polypropylene (PP) Waste
====================================================================================================

STAGE 1: RAW MATERIAL EXTRACTION (CRUDE OIL)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil
      Amount: 3220 kg
      Rationale: The main product output of this stage. Calculated based on 1,610 kg of avoided PP waste and a conservative factor of 2 kg crude oil required per 1 kg of polypropylene (PP) including upstream processing and feedstock conversion losses.

INPUT (9):
   1. └─ Diesel
      Amount: 100 kg
      Rationale: Fuel for drilling rigs, pumps, generators, and field-internal transportation of equipment and personnel. Represents a significant energy input for operational machinery.
   2. └─ Electricity, production mix
      Amount: 500 kWh
      Rationale: Electrical energy used for various operations such as downhole pumps, processing equipment, lighting, and control systems. Often sourced from on-site generators (diesel/natural gas) or grid connection.
   3. └─ Water, unspecified natural origin
      Amount: 1000 kg
      Rationale: Water used in drilling fluids (muds), waterflooding for enhanced oil recovery (EOR), cooling, and various processing steps. Amounts are highly variable but represent a typical consumption for extraction.
   4. └─ Bentonite
      Amount: 50 kg
      Rationale: A primary component of drilling muds, providing viscosity and suspending drill cuttings. Consumed during the drilling process.
   5. └─ Barite
      Amount: 100 kg
      Rationale: A weighting agent used in drilling muds to control formation pressures and prevent blowouts. Consumed during drilling.
   6. └─ Chemicals, unspecified organic
      Amount: 10 kg
      Rationale: Various chemicals such as corrosion inhibitors, demulsifiers, biocides, and surfactants used in drilling, well stimulation, and initial crude oil processing to separate water and impurities.
   7. └─ Steel, unalloyed
      Amount: 150 kg
      Rationale: Used for well casing, tubing, and other infrastructure components (e.g., pipelines, platforms). This amount represents the amortized steel consumption over the lifetime of the well per unit of crude extracted.
   8. └─ Cement, clinker based
      Amount: 50 kg
      Rationale: Used to cement well casings in place, providing structural integrity and zonal isolation in the wellbore.
   9. └─ Transport, freight, lorry 16-32 metric ton, EURO6
      Amount: 150 tkm
      Rationale: Transportation of equipment, drilling materials, chemicals, and personnel to the oil field, as well as the initial transport of extracted crude oil to a primary collection/processing hub or pipeline entrance.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 315 kg
      Rationale: Direct emissions from the combustion of 100 kg of diesel fuel in extraction machinery and generators (assuming ~3.15 kg CO2/kg diesel).
   2. └─ Carbon dioxide, fossil
      Amount: 250 kg
      Rationale: Indirect emissions from the upstream generation of 500 kWh of electricity (assuming an average global grid mix emission factor of ~0.5 kg CO2/kWh).

METHANE EMISSION (3):
   1. └─ Methane, fossil
      Amount: 0.3 kg
      Rationale: Emissions from incomplete combustion of diesel fuel in engines and small amounts of fugitive methane associated with fuel handling.
   2. └─ Methane, fossil
      Amount: 16.1 kg
      Rationale: Fugitive emissions from leaks in extraction equipment, pipelines, and venting/flaring of associated natural gas, a significant contributor to the carbon footprint of crude oil extraction (estimated ~0.005 kg CH4/kg crude oil).
   3. └─ Hydrocarbons, non-methane volatile organic compounds, fossil
      Amount: 3.22 kg
      Rationale: Fugitive emissions from crude oil and associated gas handling, storage, and processing, contributing to air pollution (estimated ~0.001 kg NMVOC/kg crude oil).

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.01 kg
      Rationale: Minor emissions from high-temperature combustion of diesel fuel in engines.
   2. └─ Sulfur dioxide
      Amount: 0.1 kg
      Rationale: Emissions from the combustion of low-sulfur diesel fuel.
   3. └─ Nitrogen oxides
      Amount: 2 kg
      Rationale: Emissions from the combustion of diesel fuel, formed at high temperatures in engines.
   4. └─ Carbon monoxide, fossil
      Amount: 0.5 kg
      Rationale: Emissions from incomplete combustion processes, potentially from flaring of associated gas or inefficient engines in the field.
   5. └─ Land use, transformation, industrial
      Amount: 0.322 m2*year
      Rationale: Land occupied and transformed for well pads, access roads, pipelines, and other infrastructure, amortized over the operating life of the oil field (estimated ~0.0001 m2*year/kg crude oil).

WATER EMISSION (3):
   1. └─ Hydrocarbons, unspecified (to water)
      Amount: 1.61 kg
      Rationale: Discharges to water from produced water, spills, or operational wastewater, containing dissolved or dispersed oil components (estimated ~0.0005 kg hydrocarbons/kg crude oil).
   2. └─ Sodium chloride (to water)
      Amount: 161 kg
      Rationale: Major component of 'produced water' (brine) which is often separated from crude oil and can be discharged to water bodies after treatment or re-injected (estimated ~0.05 kg NaCl/kg crude oil).
   3. └─ Lead (to water)
      Amount: 0.00322 kg
      Rationale: Trace heavy metal emissions to water, potentially from produced water or chemical usage (estimated ~0.000001 kg Pb/kg crude oil).

   └─ Flows to next stage

STAGE 2: NAPHTHA PRODUCTION VIA ATMOSPHERIC DISTILLATION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Naphtha, for cracking
      Amount: 10733 kg
      Rationale: Naphtha is the primary product, an intermediate for propylene (and thus polypropylene). This quantity is derived from the need to produce 1,610 kg of polypropylene (PP) for the functional unit, assuming an average 15% yield of propylene from naphtha cracking and a 1:1 conversion of propylene to PP.

INPUT (6):
   1. └─ Crude oil
      Amount: 53665 kg
      Rationale: The primary raw material. Naphtha typically constitutes 15-25% of crude oil by weight, so 10,733 kg naphtha requires approximately 53,665 kg of crude oil (assuming a 20% yield).
   2. └─ Natural gas
      Amount: 772.7 kg
      Rationale: Used as fuel for process heaters and steam generation during distillation. Based on an energy demand of ~0.2 kWh_thermal per kg of crude oil processed (10,733 kWh_thermal total), and the lower heating value of natural gas.
   3. └─ Electricity, at grid mix
      Amount: 3756 kWh
      Rationale: Electrical energy for pumps, compressors, controls, and other auxiliary refinery equipment. Estimated at approximately 0.07 kWh per kg of crude oil processed.
   4. └─ Water, river
      Amount: 40248 kg
      Rationale: Water is extensively used for cooling, steam generation, desalting crude oil, and other utility purposes in a refinery. Estimated at 0.75 kg per kg of crude oil processed.
   5. └─ Process chemicals, organic
      Amount: 53.7 kg
      Rationale: Various chemicals are used for crude oil pre-treatment (e.g., desalting agents, demulsifiers), corrosion inhibition, and other process aids. Estimated at 0.001 kg per kg of crude oil processed.
   6. └─ Transport, crude oil, by ocean tanker, >3000km
      Amount: 268325 tkm
      Rationale: Crude oil is typically transported long distances from extraction sites to refineries. This represents the transport of 53.665 tonnes of crude oil over an average distance of 5000 km (53.665 t * 5000 km = 268,325 tkm).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 2125 kg
      Rationale: Direct emissions from the combustion of natural gas used for heat generation within the refinery processes. Calculated based on the CO2 emission factor for natural gas combustion (approx. 2.75 kg CO2 per kg CH4).
   2. └─ Carbon dioxide, fossil
      Amount: 1690 kg
      Rationale: Indirect emissions from the generation of electricity consumed by the refinery. Calculated assuming an average grid emission factor of approximately 0.45 kg CO2 per kWh.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 1.5 kg
      Rationale: Emissions from incomplete combustion of natural gas in refinery heaters, representing a small fraction of the fuel input.
   2. └─ Methane, fossil
      Amount: 53.7 kg
      Rationale: Fugitive emissions (unintended releases) of methane from crude oil storage tanks, processing units, valves, and flanges in the refinery. Estimated as 0.001 kg CH4 per kg crude oil processed.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.077 kg
      Rationale: Emissions from high-temperature combustion of natural gas, a potent greenhouse gas formed in trace amounts.
   2. └─ Sulfur dioxide
      Amount: 0.54 kg
      Rationale: Emissions from the combustion of fuels (e.g., residual fuel oil or process gases) and from the processing of crude oil which contains sulfur compounds. This assumes a small amount (0.01 kg SO2 per tonne crude processed).
   3. └─ Nitrogen oxides
      Amount: 5.8 kg
      Rationale: Emissions of NOx (NO and NO2) from the high-temperature combustion of natural gas in refinery heaters. Calculated based on typical NOx emission factors for natural gas combustion (0.15 kg NOx per GJ of energy released).

WASTE OUTPUT (1):
   1. └─ Wastewater, industrial, non-hazardous
      Amount: 40248 kg
      Rationale: Discharge of treated industrial wastewater from various refinery operations, including cooling water blowdown, desalting effluent, and process water. Assumed to be non-hazardous after treatment, and largely corresponds to the water input.

   └─ Flows to next stage

STAGE 3: POLYPROPYLENE GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene granulate, virgin
      Amount: 1 kg
      Rationale: The main product of this lifecycle stage, normalized to 1 kg for creating a process recipe that can be scaled.

INPUT (7):
   1. └─ Naphtha
      Amount: 6.0 kg
      Rationale: Primary petrochemical feedstock for propylene monomer production via steam cracking. Approximately 6 kg of naphtha is typically required to yield the necessary propylene monomer for 1 kg of polypropylene granulate, considering co-product allocation from the cracking process.
   2. └─ Natural gas, high pressure
      Amount: 0.25 kg
      Rationale: Used as fuel for furnaces in the steam cracking process (which produces propylene from naphtha) and for general heat and steam generation in the polymerization plant.
   3. └─ Electricity, production mix
      Amount: 1.5 kWh
      Rationale: Energy required for pumps, compressors, extrusion processes, cooling systems, and general plant operations during monomer purification, polymerization, and granulation. Assumes a typical industrial electricity mix.
   4. └─ Catalyst system, Ziegler-Natta
      Amount: 0.002 kg
      Rationale: Ziegler-Natta or metallocene catalysts are essential for the stereospecific polymerization of propylene monomer into polypropylene. Although used in small quantities, their production has an environmental footprint.
   5. └─ Additives, polymer processing
      Amount: 0.007 kg
      Rationale: Includes stabilizers, antioxidants, nucleating agents, and other agents added to improve the processability, stability, and end-use properties of polypropylene granulate.
   6. └─ Water, river
      Amount: 7.0 kg
      Rationale: Used primarily for cooling, steam generation (if not fully covered by natural gas), and general utilities within the production facility. Assumed to be sourced from a river for industrial use.
   7. └─ Transport, freight, lorry >16 metric ton-km
      Amount: 0.6 t*km
      Rationale: Represents the transport service for moving the primary feedstock (naphtha) from a refinery to the polypropylene production plant. Calculated as 6 kg of naphtha transported for an assumed average distance of 100 km (0.006 t * 100 km = 0.6 t*km).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1.4975 kg
      Rationale: Total direct emissions from the combustion of natural gas for heat and steam (0.6875 kg CO2 from 0.25 kg NG), indirect emissions from the generation of consumed electricity (0.75 kg CO2 from 1.5 kWh at 0.5 kg CO2/kWh), and emissions from the transport of naphtha (0.06 kg CO2 from 0.6 t*km at 0.1 kg CO2/t*km).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.00053 kg
      Rationale: Emissions from incomplete combustion of natural gas (0.000025 kg), minor emissions from transport (0.0000006 kg), and fugitive emissions during feedstock (naphtha, propylene monomer) and product handling within the petrochemical plant (estimated 0.0005 kg).
   2. └─ Hydrocarbons, non-methane, volatile organic compounds
      Amount: 0.001 kg
      Rationale: Fugitive emissions during the handling of naphtha, propylene monomer, and other volatile organic chemicals throughout the cracking and polymerization processes, as well as from incomplete combustion.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 5e-06 kg
      Rationale: Emissions from high-temperature combustion of natural gas (0.000005 kg) and minor contributions from electricity generation and transport.
   2. └─ Sulfur dioxide
      Amount: 5e-05 kg
      Rationale: Emissions primarily from the combustion of sulfur-containing impurities in natural gas and other fuels, as well as a contribution from the electricity generation mix.
   3. └─ Nitrogen oxides
      Amount: 0.0005 kg
      Rationale: Formed during high-temperature combustion of natural gas in furnaces and from emissions associated with electricity generation.
   4. └─ Particulates, < 2.5 um
      Amount: 1e-05 kg
      Rationale: Fine particulate matter emitted from combustion processes (natural gas, electricity generation) and minor dust from granulate handling and storage.

WASTE OUTPUT (2):
   1. └─ Heat, waste, to water
      Amount: 5.0 MJ
      Rationale: Excess heat released to cooling water systems during the exothermic propylene polymerization reaction and other cooling processes within the plant. This represents thermal pollution to water bodies.
   2. └─ Water, wastewater, inorganic, unspecified
      Amount: 5.0 kg
      Rationale: Discharge of treated industrial process water (e.g., from cooling tower blowdown, process washings) containing inorganic substances. Although treated, it still represents a burden to water resources.

   └─ Flows to next stage

STAGE 4: PLASTIC CUTLERY (PP) INJECTION MOLDING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic cutlery set, disposable, at factory
      Amount: 1610 kg
      Rationale: Main product output, representing the total weight of 230,000 plastic cutlery sets as per project context.

INPUT (7):
   1. └─ Polypropylene, granulate, virgin
      Amount: 1694.7 kg
      Rationale: Primary raw material for plastic cutlery production. Assumes a 5% material loss during injection molding (sprues, rejects, flash) meaning 1610 kg / 0.95 = 1694.7 kg input.
   2. └─ Electricity, medium voltage
      Amount: 1610 kWh
      Rationale: Energy for injection molding machines, mold heating, cooling systems, auxiliary equipment, and factory lighting. Estimated at 1.0 kWh per kg of finished plastic product.
   3. └─ Water, tap, industrial use
      Amount: 241.5 kg
      Rationale: Mainly for cooling molds and hydraulic systems. Assumes net consumption of 0.15 kg water per kg of plastic produced after accounting for recirculation.
   4. └─ Lubricant, industrial
      Amount: 1.61 kg
      Rationale: Used for machine maintenance. A small amount, estimated at 0.001 kg per kg of plastic product.
   5. └─ Packaging film, plastic (LDPE)
      Amount: 48.3 kg
      Rationale: Used for primary packaging of individual cutlery pieces or sets. Estimated at 3% of the finished product weight.
   6. └─ Cardboard, corrugated, unbleached
      Amount: 32.2 kg
      Rationale: Used for secondary packaging (e.g., bulk boxes for transport from factory). Estimated at 2% of the finished product weight.
   7. └─ Freight transport, lorry, 16-32 metric ton, EURO5
      Amount: 847.35 tkm
      Rationale: Transport of polypropylene pellets (1694.7 kg or 1.6947 tonnes) from supplier to manufacturing plant over an estimated distance of 500 km (1.6947 t * 500 km = 847.35 tkm).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 728.7 kg
      Rationale: Combustion emissions from electricity generation (1610 kWh * 0.4 kg/kWh = 644 kg) and lorry transport (847.35 tkm * 0.1 kg/tkm = 84.7 kg). Summed and rounded.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.123 kg
      Rationale: Fugitive emissions from electricity generation (1610 kWh * 0.00005 kg/kWh = 0.0805 kg) and incomplete combustion from lorry transport (847.35 tkm * 0.00005 kg/tkm = 0.0423 kg). Summed and rounded.
   2. └─ Volatile organic compounds, non-methane
      Amount: 1.61 kg
      Rationale: Direct emissions from heating and processing of plastics during injection molding. Estimated at 0.001 kg per kg of product.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.025 kg
      Rationale: From high-temperature combustion processes in electricity generation (1610 kWh * 0.00001 kg/kWh = 0.0161 kg) and lorry transport (847.35 tkm * 0.00001 kg/tkm = 0.00847 kg). Summed and rounded.
   2. └─ Sulphur dioxide
      Amount: 0.165 kg
      Rationale: From combustion of fossil fuels for electricity generation (1610 kWh * 0.00005 kg/kWh = 0.0805 kg) and lorry transport (847.35 tkm * 0.0001 kg/tkm = 0.0847 kg). Summed and rounded.
   3. └─ Nitrogen oxides
      Amount: 1.398 kg
      Rationale: From high-temperature combustion in electricity generation (1610 kWh * 0.0005 kg/kWh = 0.805 kg) and lorry transport (847.35 tkm * 0.0007 kg/tkm = 0.593 kg). Summed.
   4. └─ Particulates, < 2.5 um (PM2.5)
      Amount: 0.049 kg
      Rationale: From combustion emissions of electricity generation (1610 kWh * 0.00001 kg/kWh = 0.0161 kg), lorry transport (847.35 tkm * 0.00002 kg/tkm = 0.0169 kg), and minor release during plastic grinding/reprocessing (1610 kg * 0.00001 kg/kg = 0.0161 kg). Summed and rounded.
   5. └─ Chemical oxygen demand (COD)
      Amount: 1.61 kg
      Rationale: From discharged process water, potentially containing minor polymer residues or cleaning agents. Estimated at 0.001 kg per kg of product.

WASTE OUTPUT (2):
   1. └─ Waste plastic, unsalvageable
      Amount: 42.4 kg
      Rationale: Solid waste from manufacturing rejects, sprues, or contaminated material that cannot be reground and reused internally. Assumes 50% of the 5% material loss (84.7 kg) is unsalvageable waste.
   2. └─ Waste, packaging, non-hazardous
      Amount: 10 kg
      Rationale: Waste from the packaging of incoming raw materials (e.g., PP pellet bags) and other ancillary supplies to the factory. An estimated additional amount.

   └─ Flows to next stage

STAGE 5: DISTRIBUTION TO DELIVERY SERVICE OF PLASTIC CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic cutlery set, disposable, at delivery service
      Amount: 1610 kg
      Rationale: The main product output of this stage, representing 230,000 sets each weighing 7g, which are successfully distributed and made available for customer delivery. Total mass: 230,000 sets * 0.007 kg/set = 1,610 kg.

INPUT (4):
   1. └─ Diesel
      Amount: 5.635 L
      Rationale: Fuel for bulk transport (e.g., 7.5-16 ton lorry) from a central distributor to individual restaurants or delivery hubs. This considers the share for 1,610 kg of cutlery as part of a larger consignment delivered over an estimated 100 km total distance, assuming a truck fuel efficiency of 0.35 L/km and a nominal load of 10,000 kg (100 km * 0.35 L/km * (1610 kg / 10000 kg) = 5.635 L).
   2. └─ Petrol
      Amount: 345 L
      Rationale: Fuel for the final delivery to the customer (primarily by motorcycle/scooter in Singapore). Calculated based on 230,000 individual delivery orders at an average of 5 km per delivery trip. A conservative allocation of 1% of the total fuel consumption for these delivery trips is attributed to the cutlery service, acknowledging its ancillary nature to the primary food delivery (230,000 orders * 5 km/order * 0.03 L/km_scooter * 0.01 allocation factor = 345 L).
   3. └─ Electricity, grid mix, Singapore
      Amount: 161 kWh
      Rationale: Electricity consumed for storage, lighting, and general handling of the cutlery at restaurants or delivery hubs over the one-month period. Estimated at 0.1 kWh per kg of cutlery for this stage (1,610 kg * 0.1 kWh/kg = 161 kWh).
   4. └─ Polypropylene film (PP film)
      Amount: 115 kg
      Rationale: Individual packaging film for each cutlery set. These sets typically arrive pre-packaged at the distribution or restaurant stage. Assuming an average weight of 0.5g of PP film per set for 230,000 sets (230,000 sets * 0.0005 kg/set = 115 kg).

CO2 EMISSION 🔥 (3):
   1. └─ Carbon dioxide, fossil
      Amount: 17.93 kg
      Rationale: Emissions from the combustion of 5.635 L of diesel for bulk transport (using a typical emission factor of approx. 3.18 kg CO2/L for diesel).
   2. └─ Carbon dioxide, fossil
      Amount: 800.4 kg
      Rationale: Emissions from the combustion of 345 L of petrol for final delivery (using a typical emission factor of approx. 2.32 kg CO2/L for petrol).
   3. └─ Carbon dioxide, fossil
      Amount: 66.01 kg
      Rationale: Indirect emissions from the generation of 161 kWh of electricity in Singapore, where the grid mix is predominantly (around 95%) natural gas-fired (using an approximate emission factor of 0.41 kg CO2/kWh for Singapore's grid).

METHANE EMISSION (3):
   1. └─ Methane, fossil
      Amount: 0.0017 kg
      Rationale: Trace emissions from the incomplete combustion of 5.635 L of diesel for bulk transport (using a typical emission factor of approx. 0.0003 kg CH4/L).
   2. └─ Methane, fossil
      Amount: 0.138 kg
      Rationale: Emissions from the incomplete combustion of 345 L of petrol for final delivery (using a typical emission factor of approx. 0.0004 kg CH4/L).
   3. └─ Methane, fossil
      Amount: 0.008 kg
      Rationale: Indirect emissions from natural gas leakage and incomplete combustion during 161 kWh of electricity generation in Singapore (using an approximate emission factor of 0.00005 kg CH4/kWh).

OTHER EMISSION (7):
   1. └─ Nitrous oxide
      Amount: 0.00034 kg
      Rationale: Trace emissions from high-temperature combustion of 5.635 L of diesel for bulk transport (using a typical emission factor of approx. 0.00006 kg N2O/L).
   2. └─ Nitrous oxide
      Amount: 0.0138 kg
      Rationale: Emissions from high-temperature combustion of 345 L of petrol for final delivery (using a typical emission factor of approx. 0.00004 kg N2O/L).
   3. └─ Nitrogen oxides
      Amount: 1.38 kg
      Rationale: Common air pollutant from the combustion of 345 L of petrol in internal combustion engines (using a typical emission factor of approx. 0.004 kg NOx/L).
   4. └─ Carbon monoxide
      Amount: 3.45 kg
      Rationale: Common air pollutant from incomplete combustion of 345 L of petrol in internal combustion engines (using a typical emission factor of approx. 0.01 kg CO/L).
   5. └─ Particulate matter (PM2.5)
      Amount: 0.0345 kg
      Rationale: Fine particulate matter emissions from the combustion of 345 L of petrol in internal combustion engines (using a typical emission factor of approx. 0.0001 kg PM2.5/L).
   6. └─ Volatile organic compounds (VOCs)
      Amount: 1.035 kg
      Rationale: Emissions of various organic compounds from incomplete combustion and evaporation of 345 L of petrol in internal combustion engines (using a typical emission factor of approx. 0.003 kg VOC/L).
   7. └─ Nitrous oxide
      Amount: 0.0016 kg
      Rationale: Indirect emissions from high-temperature combustion during 161 kWh of electricity generation in Singapore (using an approximate emission factor of 0.00001 kg N2O/kWh).

   └─ Flows to next stage

STAGE 6: USE PHASE OF DISPOSABLE PLASTIC CUTLERY (SINGAPORE)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic cutlery set, disposable, used
      Amount: 1601.95 kg
      Rationale: The main product output after serving its function, now considered waste ready for end-of-life processing. This accounts for the total avoided weight (1610 kg) minus the estimated portion lost to littering in the environment.

INPUT (1):
   1. └─ Plastic cutlery set, disposable, new (from production phase)
      Amount: 1610.0 kg
      Rationale: The total weight of new plastic cutlery sets entering the use phase, calculated from 230,000 sets at 7 grams each (230,000 * 0.007 kg = 1,610 kg). This represents the product manufactured and delivered, awaiting use.

WATER EMISSION (1):
   1. └─ Polypropylene, to water
      Amount: 4.025 kg
      Rationale: For disposable items, the use phase is where littering can occur. Assuming a conservative 0.5% of the total plastic cutlery (1610 kg) is littered into the environment, split equally between aquatic and terrestrial environments. This represents unmanaged plastic waste directly entering the environment.

OTHER EMISSION (1):
   1. └─ Polypropylene, to soil
      Amount: 4.025 kg
      Rationale: For disposable items, the use phase is where littering can occur. Assuming a conservative 0.5% of the total plastic cutlery (1610 kg) is littered into the environment, split equally between aquatic and terrestrial environments. This represents unmanaged plastic waste directly entering the environment.

   └─ Flows to next stage

STAGE 7: WASTE COLLECTION AND TRANSPORT OF PLASTIC CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer, to end-of-life facility
      Amount: 1610 kg
      Rationale: This represents the total mass of post-consumer plastic cutlery waste collected and transported, based on the project context's 'total weight of avoided PP waste'.

INPUT (2):
   1. └─ Diesel
      Amount: 10.08 kg
      Rationale: Fuel consumed by a 16-ton truck for waste collection and transport. Calculation: Assuming an average fuel consumption of 0.3 L/km for a 16-ton truck operating in urban/suburban conditions for 40 km, and a diesel density of 0.84 kg/L (0.3 L/km * 40 km * 0.84 kg/L = 10.08 kg).
   2. └─ Polyethylene, high density, film
      Amount: 9.66 kg
      Rationale: Material for refuse bags used to contain the plastic cutlery waste. Assuming 1610 kg of waste is placed into standard ~60L HDPE refuse bags, each weighing approximately 60g and holding around 10 kg of mixed waste for collection (1610 kg / 10 kg/bag = 161 bags; 161 bags * 0.06 kg/bag = 9.66 kg).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 31.75 kg
      Rationale: Direct combustion emissions from the diesel fuel used for waste collection and transport. Calculation based on typical emission factor of ~3.15 kg CO2 per kg diesel (10.08 kg diesel * 3.15 kg CO2/kg diesel = 31.75 kg).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.003 kg
      Rationale: Minor emission from incomplete combustion of diesel fuel. Calculation based on typical emission factor of ~0.0003 kg CH4 per kg diesel (10.08 kg diesel * 0.0003 kg CH4/kg diesel = 0.003 kg).

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.0003 kg
      Rationale: Emission from high-temperature combustion of diesel fuel. Calculation based on typical emission factor of ~0.00003 kg N2O per kg diesel (10.08 kg diesel * 0.00003 kg N2O/kg diesel = 0.0003 kg).
   2. └─ Nitrogen oxides
      Amount: 0.2016 kg
      Rationale: Significant air pollutant formed during the high-temperature combustion of diesel fuel. Calculation based on an emission factor of ~0.02 kg NOx per kg diesel for modern trucks (10.08 kg diesel * 0.02 kg NOx/kg diesel = 0.2016 kg).
   3. └─ Particulate matter, < 2.5 um
      Amount: 0.002 kg
      Rationale: Fine particulate emissions from diesel combustion, a relevant air pollutant. Calculation based on an emission factor of ~0.0002 kg PM2.5 per kg diesel for modern trucks (10.08 kg diesel * 0.0002 kg PM2.5/kg diesel = 0.002 kg).

   └─ Flows to next stage

STAGE 8: END-OF-LIFE TREATMENT: INCINERATION OF POLYPROPYLENE (PP) WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Waste, plastic, to incineration
      Amount: 1610 kg
      Rationale: This flow represents the 1,610 kg of polypropylene plastic waste that undergoes incineration treatment, thus defining the functional output of this waste management process. In the context of avoided impact, the environmental burdens associated with this process are the savings achieved by not incinerating the waste.

INPUT (5):
   1. └─ Transport, freight, lorry, 16-32 metric ton gross weight
      Amount: 64.4 tkm
      Rationale: Transportation of 1,610 kg (1.61 tonnes) of plastic waste from collection points to the incineration facility, over an assumed distance of 40 km, calculated as 1.61 tonnes * 40 km.
   2. └─ Electricity, at grid, Singapore
      Amount: 161 kWh
      Rationale: Energy required for the operation of the incineration plant's auxiliary equipment, such as fans, pumps, conveyors, and pollution control systems. Assumed to be 100 kWh per tonne of waste incinerated (1.61 tonnes * 100 kWh/tonne).
   3. └─ Water, process
      Amount: 483 kg
      Rationale: Water consumed within the incineration plant for various purposes including cooling, flue gas scrubbing, and ash quenching. Assumed at 300 kg per tonne of waste incinerated (1.61 tonnes * 300 kg/tonne).
   4. └─ Calcium hydroxide
      Amount: 8.05 kg
      Rationale: Chemical reagent used in the flue gas treatment system to neutralize acidic gases like sulfur dioxide (SOx). Assumed at 5 kg per tonne of waste (1.61 tonnes * 5 kg/tonne).
   5. └─ Activated carbon
      Amount: 0.322 kg
      Rationale: Adsorbent used in flue gas treatment to capture and remove trace pollutants such as heavy metals and persistent organic pollutants (e.g., dioxins/furans). Assumed at 0.2 kg per tonne of waste (1.61 tonnes * 0.2 kg/tonne).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 5050 kg
      Rationale: Primary greenhouse gas emission resulting from the complete combustion of 1,610 kg of fossil-derived polypropylene (PP). Based on the stoichiometry of PP (C3H6)n, approximately 3.137 kg of CO2 is emitted per kg of PP combusted (1,610 kg * 3.137 kg CO2/kg PP).

OTHER EMISSION (4):
   1. └─ Nitrogen oxides
      Amount: 3.22 kg
      Rationale: Emissions formed at high temperatures during the combustion process from nitrogen in the air (thermal NOx) and potentially from nitrogen compounds in the waste (fuel NOx). Assumed at 2 kg NOx per tonne of waste (1.61 tonnes * 2 kg/tonne).
   2. └─ Sulfur dioxide
      Amount: 0.322 kg
      Rationale: Emissions resulting from the combustion of trace sulfur impurities present in the plastic waste or any auxiliary fuels used. Assumed at 0.2 kg SO2 per tonne of waste (1.61 tonnes * 0.2 kg/tonne).
   3. └─ Nitrous oxide
      Amount: 0.0322 kg
      Rationale: A potent greenhouse gas formed at high temperatures during combustion, often associated with specific combustion conditions. Assumed at 0.02 kg N2O per tonne of waste (1.61 tonnes * 0.02 kg/tonne).
   4. └─ Particulates, < 2.5 um (PM2.5)
      Amount: 0.0805 kg
      Rationale: Fine particulate matter that escapes modern flue gas filtration systems, contributing to air quality impacts. Assumed at 0.05 kg PM2.5 per tonne of waste (1.61 tonnes * 0.05 kg/tonne).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.00805 kg
      Rationale: A minor greenhouse gas emission from incomplete combustion, even in efficient incineration processes. Assumed at 0.005 kg CH4 per tonne of waste (1.61 tonnes * 0.005 kg/tonne).

WASTE OUTPUT (2):
   1. └─ Ash, bottom, from municipal waste incineration
      Amount: 0.161 kg
      Rationale: Non-combustible inorganic residue remaining after the incineration of plastic waste, representing trace impurities in the PP. Assumed at a very low rate of 0.01% of the input waste (1,610 kg * 0.0001).
   2. └─ Ash, fly, from municipal waste incineration
      Amount: 0.0805 kg
      Rationale: Very fine inorganic particles carried with the flue gases and subsequently captured by air pollution control devices. Assumed at a very low rate of 0.005% of the input waste (1,610 kg * 0.00005).

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 8 stages
   • Final product: End-of-Life Treatment: Incineration of Polypropylene (PP) Waste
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
1. Raw Material Extraction (Crude Oil)
2. Naphtha Production via Atmospheric Distillation
3. Polypropylene Granulate Production
4. Plastic Cutlery (PP) Injection Molding
5. Distribution to Delivery Service of Plastic Cutlery
6. Use Phase of Disposable Plastic Cutlery (Singapore)
7. Waste Collection and Transport of Plastic Cutlery
8. End-of-Life Treatment: Incineration of Polypropylene (PP) Waste
Select process to remove (1-8): ✅ Removed process: Raw Material Extraction (Crude Oil)

Enter your choice (1-6): 
Available processes (1-7):
1. Naphtha Production via Atmospheric Distillation
2. Polypropylene Granulate Production
3. Plastic Cutlery (PP) Injection Molding
4. Distribution to Delivery Service of Plastic Cutlery
5. Use Phase of Disposable Plastic Cutlery (Singapore)
6. Waste Collection and Transport of Plastic Cutlery
7. End-of-Life Treatment: Incineration of Polypropylene (PP) Waste
Select process to remove (1-7): ✅ Removed process: Distribution to Delivery Service of Plastic Cutlery

Enter your choice (1-6): 
Available processes (1-6):
1. Naphtha Production via Atmospheric Distillation
2. Polypropylene Granulate Production
3. Plastic Cutlery (PP) Injection Molding
4. Use Phase of Disposable Plastic Cutlery (Singapore)
5. Waste Collection and Transport of Plastic Cutlery
6. End-of-Life Treatment: Incineration of Polypropylene (PP) Waste
Select process to remove (1-6): ✅ Removed process: Use Phase of Disposable Plastic Cutlery (Singapore)

Enter your choice (1-6): 
Available processes (1-5):
1. Naphtha Production via Atmospheric Distillation
2. Polypropylene Granulate Production
3. Plastic Cutlery (PP) Injection Molding
4. Waste Collection and Transport of Plastic Cutlery
5. End-of-Life Treatment: Incineration of Polypropylene (PP) Waste
Select process to remove (1-5): ✅ Removed process: Waste Collection and Transport of Plastic Cutlery

Enter your choice (1-6): 
Validating recipe structure...
Recipe validation successful!
Ready to proceed with calculation.

================================================================================
FINAL CONFIRMATION - READY FOR LCA CALCULATION
================================================================================
LIFECYCLE MODEL SUMMARY:
   • Total processes: 4
   • Analysis type: Cradle-to-grave
   • Final product: End-of-Life Treatment: Incineration of Polypropylene (PP) Waste

PROCESSES TO BE CALCULATED:
   1. Naphtha Production via Atmospheric Distillation
      └─ Output: Naphtha, for cracking (10733 kg)
   2. Polypropylene Granulate Production
      └─ Output: Polypropylene granulate, virgin (1 kg)
   3. Plastic Cutlery (PP) Injection Molding
      └─ Output: Plastic cutlery set, disposable, at factory (1610 kg)
   4. End-of-Life Treatment: Incineration of Polypropylene (PP) Waste
      └─ Output: Waste, plastic, to incineration (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 46 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Additives, polymer processing': Found 'Polystyrene, general purpose, at plant, CTR' in DB
     - CONTEXT MATCH for 'Ash, bottom, from municipal waste incineration': Found 'Fly ash' in DB
     - CONTEXT MATCH for 'Ash, fly, from municipal waste incineration': Found 'Fly ash' in DB
     - CONTEXT MATCH for 'Calcium hydroxide': Found 'Calcium carbonate' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Cardboard, corrugated, unbleached': Found 'CUTOFF Corrugated cardboard' in DB
     - CONTEXT MATCH for 'Catalyst system, Ziegler-Natta': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD)': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Crude oil': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Electricity, at grid mix': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, at grid, Singapore': Found 'Electricity, at Grid, SERC, 2008' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, production mix': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Freight transport, lorry, 16-32 metric ton, EURO5': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Heat, waste, to water': Found 'Heat, waste' in DB
     - CONTEXT MATCH for 'Hydrocarbons, non-methane, volatile organic compounds': Found 'VOC, volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Lubricant, industrial': Found 'Lubricating oil, at plant' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Naphtha': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Naphtha, for cracking': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Packaging film, plastic (LDPE)': Found 'Corrugate packaging, from LDPE injection molding, for shipping' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um (PM2.5)': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Plastic cutlery set, disposable, at factory': Found 'CUTOFF Plastic band, for packaging' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene, granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Process chemicals, organic': Found 'Chemicals organic, at plant' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Transport, crude oil, by ocean tanker, >3000km': Found 'Transport, ocean freighter, residual fuel oil powered' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry >16 metric ton-km': Found 'Transport, lorry 3.5-16t, fleet average' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 16-32 metric ton gross weight': Found 'Transport, lorry 3.5-16t, fleet average' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, non-methane': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Waste plastic, unsalvageable': Found 'solid waste' in DB
     - CONTEXT MATCH for 'Waste, packaging, non-hazardous': Found 'Hazardous waste (deposited)' in DB
     - CONTEXT MATCH for 'Waste, plastic, to incineration': Found 'CUTOFF Disposal, solid waste, unspecified, to incineration with energy recovery' in DB
     - CONTEXT MATCH for 'Wastewater, industrial, non-hazardous': Found 'Treatment, sewage, to wastewater treatment, class 3' in DB
     - CONTEXT MATCH for 'Water, process': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Water, river': Found 'Water, river' in DB
     - CONTEXT MATCH for 'Water, tap, industrial use': Found 'Tap water, at user' in DB
     - CONTEXT MATCH for 'Water, wastewater, inorganic, unspecified': Found 'Inorganic salts and acids, unspecified' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Crude oil' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Electricity, at grid mix' found in DB.
       - [OK] Input flow 'Water, river' found in DB.
       - [OK] Input flow 'Process chemicals, organic' found in DB.
       - [OK] Input flow 'Transport, crude oil, by ocean tanker, >3000km' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Wastewater, industrial, non-hazardous' found in DB.
   - Uploading temporary process '[Sim] Naphtha Production via Atmospheric Distillation'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Naphtha' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
       - [OK] Input flow 'Electricity, production mix' found in DB.
       - [OK] Input flow 'Catalyst system, Ziegler-Natta' found in DB.
       - [OK] Input flow 'Additives, polymer processing' found in DB.
       - [OK] Input flow 'Water, river' found in DB.
       - [OK] Input flow 'Transport, freight, lorry >16 metric ton-km' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Hydrocarbons, non-methane, volatile organic compounds' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Heat, waste, to water' found in DB.
       - [OK] Emission flow 'Water, wastewater, inorganic, unspecified' found in DB.
   - Uploading temporary process '[Sim] Polypropylene Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene, granulate, virgin' found in DB.
       - [OK] Input flow 'Electricity, medium voltage' found in DB.
       - [OK] Input flow 'Water, tap, industrial use' found in DB.
       - [OK] Input flow 'Lubricant, industrial' found in DB.
       - [OK] Input flow 'Packaging film, plastic (LDPE)' found in DB.
       - [OK] Input flow 'Cardboard, corrugated, unbleached' found in DB.
       - [OK] Input flow 'Freight transport, lorry, 16-32 metric ton, EURO5' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um (PM2.5)' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, non-methane' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD)' found in DB.
       - [OK] Emission flow 'Waste plastic, unsalvageable' found in DB.
       - [OK] Emission flow 'Waste, packaging, non-hazardous' found in DB.
   - Uploading temporary process '[Sim] Plastic Cutlery (PP) Injection Molding'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Transport, freight, lorry, 16-32 metric ton gross weight' found in DB.
       - [OK] Input flow 'Electricity, at grid, Singapore' found in DB.
       - [OK] Input flow 'Water, process' found in DB.
       - [OK] Input flow 'Calcium hydroxide' found in DB.
       - [OK] Input flow 'Activated carbon' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um (PM2.5)' found in DB.
       - [OK] Emission flow 'Ash, bottom, from municipal waste incineration' found in DB.
       - [OK] Emission flow 'Ash, fly, from municipal waste incineration' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment: Incineration of Polypropylene (PP) Waste'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5047.7726 kg CO2-Eq
     - climate change (GTP 100a): 5049.9557 kg CO2-Eq
     - climate change (GWP 100a): 5049.8913 kg CO2-Eq
     - climate change (GWP 20a): 5051.2188 kg CO2-Eq
   -------------------------------------


   --- [Per-Process CO2 (Direct GWP 100a)] ---
     - [Sim] End-of-Life Treatment: Incineration of Polypropylene (PP) Waste: 5049.8913 kg CO2-Eq
   ---------------------------------------

   - Cleaning up 5 temporary objects from server...
