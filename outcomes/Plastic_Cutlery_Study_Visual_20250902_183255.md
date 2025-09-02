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
      "name": "Crude Oil Extraction (at well)",
      "output": {
        "flow_name": "Crude oil, at well",
        "amount": 1000,
        "unit": "kg",
        "rationale": "Primary feedstock for petroleum refining into fuels and petrochemicals (like polypropylene) before transport or further processing."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 70,
          "unit": "kg",
          "rationale": "Fuel for drilling rigs, pumps, generators, workover operations, and support vessels (offshore) or trucks (onshore)."
        },
        {
          "flow_name": "Electricity",
          "amount": 200,
          "unit": "kWh",
          "rationale": "Energy for lighting, controls, auxiliary pumps, and processing equipment on platforms or well sites."
        },
        {
          "flow_name": "Drilling chemicals and fluids",
          "amount": 20,
          "unit": "kg",
          "rationale": "Mixture of barite, bentonite, polymers, and other additives essential for drilling to stabilize the wellbore, lubricate the drill bit, and carry cuttings to the surface."
        },
        {
          "flow_name": "Cement",
          "amount": 5,
          "unit": "kg",
          "rationale": "Used to cement casing strings in place, providing structural integrity to the well and isolating different geological formations."
        },
        {
          "flow_name": "Steel, low-alloy",
          "amount": 10,
          "unit": "kg",
          "rationale": "For manufacturing well casing, tubing, and parts of the surface infrastructure like wellheads and flowlines."
        },
        {
          "flow_name": "Water, process",
          "amount": 200,
          "unit": "kg",
          "rationale": "Water used in drilling mud formulation, for steam generation, cooling, or as injection water for enhanced oil recovery (waterflooding)."
        },
        {
          "flow_name": "Support services, oil and gas extraction",
          "amount": 0.05,
          "unit": "service unit",
          "rationale": "Represents a share of various ancillary services required for extraction, such as well logging, maintenance, and expert personnel support."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 217,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of diesel fuel in various machinery and generators used on-site."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 100,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of purchased electricity, assuming an average fossil-fuel dominant grid mix."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 10,
          "unit": "kg",
          "rationale": "Fugitive emissions from leaks in wellheads, pipelines, and processing equipment, as well as intentional venting during operations. Methane is a potent GHG."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1.5,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of diesel fuel in engines."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.21,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of diesel fuel."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.35,
          "unit": "kg",
          "rationale": "Emissions from the combustion of sulfur-containing diesel fuel, contributing to acid rain and respiratory issues."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1.4,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of diesel fuel, contributing to smog and acid rain."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.14,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from diesel combustion, linked to respiratory and cardiovascular diseases."
        },
        {
          "flow_name": "Non-methane volatile organic compounds, unspecified",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Fugitive emissions from storage tanks, processing equipment, and uncombusted hydrocarbons, contributing to ground-level ozone formation."
        },
        {
          "flow_name": "Produced water, from oil and gas extraction, to water",
          "amount": 5000,
          "unit": "kg",
          "rationale": "Large volumes of water naturally occurring in oil and gas reservoirs, extracted along with crude oil. This water is typically saline and may contain hydrocarbons, heavy metals, and chemicals."
        },
        {
          "flow_name": "Hydrocarbons, aliphatic, expressed as C, in water",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Residual oil and other hydrocarbons present in the produced water discharged to the environment, potentially harmful to aquatic ecosystems."
        },
        {
          "flow_name": "Chloride, in water",
          "amount": 50,
          "unit": "kg",
          "rationale": "Major component of the brine in produced water, increasing salinity in receiving water bodies and potentially impacting freshwater resources."
        },
        {
          "flow_name": "Land use, occupation, industrial",
          "amount": 1,
          "unit": "m2*year",
          "rationale": "Proportional share of land permanently or temporarily occupied by well pads, access roads, and processing facilities for the production of 1000 kg of crude oil."
        }
      ]
    },
    {
      "name": "Polypropylene Granulate Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product of this lifecycle stage, scaled to the total avoided weight of PP cutlery for the project (1,610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Propylene",
          "amount": 1642.2,
          "unit": "kg",
          "rationale": "Primary monomer feedstock for polypropylene. Assumes a polymerization yield of 98%, meaning 1.02 kg of propylene is required per kg of PP granulate produced, accounting for minor losses."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 4025,
          "unit": "kWh",
          "rationale": "Energy for polymerization reactors, extrusion, pelletization, cooling systems, and general plant operations. Assumes an average electricity consumption of approximately 2.5 kWh per kg of PP granulate produced."
        },
        {
          "flow_name": "Natural gas",
          "amount": 22.54,
          "unit": "kg",
          "rationale": "Fuel for thermal energy generation (e.g., steam for heating reactors, drying) within the plant. Assumes a thermal energy demand of ~0.7 MJ per kg PP and natural gas calorific value of ~50 MJ/kg (HHV)."
        },
        {
          "flow_name": "Water, process",
          "amount": 1610,
          "unit": "kg",
          "rationale": "Water used for cooling, scrubbing of exhaust gases, and other process needs. Assumes approximately 1 kg of water input per kg of PP granulate."
        },
        {
          "flow_name": "Ziegler-Natta catalyst, production",
          "amount": 0.2415,
          "unit": "kg",
          "rationale": "Catalyst system (e.g., Titanium-Magnesium based Ziegler-Natta or metallocene) essential for the stereospecific polymerization of propylene. Assumes an average usage of ~150 mg catalyst per kg PP produced."
        },
        {
          "flow_name": "Polymer additives, unspecified",
          "amount": 4.83,
          "unit": "kg",
          "rationale": "A mixture of various additives such as stabilizers (antioxidants), UV absorbers, lubricants, and processing aids, which are incorporated into the PP to improve its properties and processing. Assumes 0.3% by weight of the final product."
        },
        {
          "flow_name": "Transport, freight, lorry, >32 metric ton, EURO5",
          "amount": 821.1,
          "unit": "tkm",
          "rationale": "Transportation of propylene monomer feedstock from its production site (e.g., a refinery or cracker) to the polypropylene manufacturing plant. Assumes an average transport distance of 500 km for 1.6422 tonnes of propylene."
        },
        {
          "flow_name": "Waste treatment, hazardous waste incineration",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Treatment of spent catalyst and other minor hazardous process residues generated during polypropylene production. Assumes 0.2% of PP output requires hazardous waste treatment."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1955.35,
          "unit": "kg",
          "rationale": "Total CO2 emissions from: (1) direct combustion of natural gas for thermal energy (61.99 kg), (2) indirect emissions from grid electricity generation (assuming Singapore's grid mix of ~0.45 kg CO2/kWh, totaling 1811.25 kg), and (3) fuel combustion for raw material transport (82.11 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.228,
          "unit": "kg",
          "rationale": "Total CH4 emissions from: (1) incomplete combustion of natural gas (0.023 kg), (2) indirect emissions from grid electricity generation (0.201 kg), and (3) transport fuel combustion (0.004 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.042,
          "unit": "kg",
          "rationale": "Total N2O emissions from: (1) high-temperature combustion processes of natural gas (0.001 kg), (2) indirect emissions from grid electricity generation (0.040 kg), and (3) transport fuel combustion (0.0008 kg)."
        },
        {
          "flow_name": "Propylene",
          "amount": 1.64,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted propylene monomer to air from polymerization reactors, monomer recovery, and handling. Assumes a loss rate of 0.1% of propylene input."
        },
        {
          "flow_name": "VOCs, unspecified",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Volatile Organic Compound emissions to air, potentially from unreacted monomers, solvent residues, or degradation of additives during processing. Assumes a conservative emission factor of 0.5% of PP output."
        },
        {
          "flow_name": "Chemical oxygen demand",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Organic pollution discharged to water in process wastewater streams, reflecting residual chemicals or organic byproducts requiring treatment. Assumes 0.01 kg COD per kg PP."
        }
      ]
    },
    {
      "name": "Plastic Cutlery Manufacturing",
      "output": {
        "flow_name": "Cutlery set, polypropylene, disposable",
        "amount": 1,
        "unit": "set",
        "rationale": "The primary product of this manufacturing stage, defined as a single set of polypropylene cutlery weighing 7 grams (as per project assumptions: 230,000 sets, 7g/set, total 1610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, granulate",
          "amount": 7.5,
          "unit": "g",
          "rationale": "Primary raw material for injection molding, accounting for slight material losses (e.g., sprues, rejects) that are not always fully recycled or for processing waste."
        },
        {
          "flow_name": "Additives, plastic",
          "amount": 0.035,
          "unit": "g",
          "rationale": "Minor components (e.g., UV stabilizers, processing aids, or colorants) added to the polypropylene for desired material properties; estimated at 0.5% of the PP weight."
        },
        {
          "flow_name": "Polyethylene, low density, granulate",
          "amount": 1.5,
          "unit": "g",
          "rationale": "Material for the individual plastic bag that typically contains a disposable cutlery set, assuming a lightweight bag."
        },
        {
          "flow_name": "Cardboard, unbleached",
          "amount": 1,
          "unit": "g",
          "rationale": "Material for corrugated cardboard boxes used for bulk packaging and transport of multiple cutlery sets, amortized per single set."
        },
        {
          "flow_name": "Electricity, production mix, at grid, Singapore",
          "amount": 0.014,
          "unit": "kWh",
          "rationale": "Energy consumed for the injection molding machine (heating, injection, cooling), auxiliary equipment (chillers, conveyors), packaging machinery, and general factory operations. Estimated at 2 kWh per kg of finished plastic product."
        },
        {
          "flow_name": "Water, tap, unspecified origin",
          "amount": 0.014,
          "unit": "kg",
          "rationale": "Water primarily used for cooling systems of the injection molding machine and its molds, as well as for general factory utility and sanitation. Estimated at 2 liters per kg of finished plastic product."
        },
        {
          "flow_name": "Transport, freight, lorry, unspecified, 7.5-16 metric ton",
          "amount": 0.000375,
          "unit": "tkm",
          "rationale": "Transport service for delivering polypropylene pellets and other raw materials from a port or supplier to the manufacturing facility. Calculated based on 7.5g raw material over an assumed 50 km distance."
        },
        {
          "flow_name": "Transport, freight, lorry, unspecified, 7.5-16 metric ton",
          "amount": 0.000475,
          "unit": "tkm",
          "rationale": "Transport service for distributing the finished, packaged cutlery sets from the manufacturing facility to a regional distribution center. Calculated based on 9.5g (cutlery + packaging) over an assumed 50 km distance."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.0053,
          "unit": "kg",
          "rationale": "Emissions of fossil carbon dioxide from the combustion of fossil fuels for electricity generation, based on Singapore's predominantly natural gas-fired grid mix (approx. 0.38 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 7e-08,
          "unit": "kg",
          "rationale": "Trace emissions of fossil methane resulting from fugitive leaks and incomplete combustion during fossil fuel extraction and electricity generation for the consumed grid electricity."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 7e-09,
          "unit": "kg",
          "rationale": "Trace emissions of nitrous oxide, a potent greenhouse gas, from high-temperature combustion processes during fossil fuel-based electricity generation."
        },
        {
          "flow_name": "Non-methane volatile organic compounds, unspecified",
          "amount": 7.5e-07,
          "unit": "kg",
          "rationale": "Minor emissions of volatile organic compounds from the thermal degradation of polypropylene and associated additives during the high-temperature injection molding process."
        },
        {
          "flow_name": "COD, Chemical oxygen demand",
          "amount": 1.4e-08,
          "unit": "kg",
          "rationale": "Small amounts of organic pollutants in wastewater discharged from cooling systems or general factory use, indicating potential for oxygen depletion in receiving waters."
        }
      ]
    },
    {
      "name": "Distribution to Food Delivery Service (PP Cutlery)",
      "output": {
        "flow_name": "Cutlery set, polypropylene, delivered to food service",
        "amount": 1610,
        "unit": "kg",
        "rationale": "This represents the total mass of 230,000 polypropylene cutlery sets (7 grams/set) that are distributed from a central warehouse or importer to various food service establishments (restaurants, hawker stalls) in Singapore. This is the main product output of this specific lifecycle stage, ready for direct use by the food delivery service for customer orders, as per the project's functional unit and assumptions."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, lorry >3.5-7.5 metric ton, Euro 5/6, average load factor",
          "amount": 40.25,
          "unit": "tkm",
          "rationale": "Logistics service required for the final distribution of the cutlery sets within Singapore. This covers the transport from a central distribution hub to the numerous food service points. An average one-way transport distance of 25 km is assumed for the 1,610 kg of cutlery (1.61 tonnes), resulting in 40.25 tonne-kilometers (1.61 t * 25 km)."
        },
        {
          "flow_name": "Electricity, medium voltage, Singapore grid mix",
          "amount": 32.2,
          "unit": "kWh",
          "rationale": "Energy consumed for general warehouse operations related to the storage and handling of the cutlery sets before distribution. This includes lighting, inventory management systems, and minor material handling (e.g., forklift usage for moving pallets). An estimate of 0.02 kWh per kg of product handled is applied (0.02 kWh/kg * 1610 kg)."
        },
        {
          "flow_name": "Corrugated board, unprinted",
          "amount": 28.98,
          "unit": "kg",
          "rationale": "Secondary packaging material used to consolidate individual cutlery sets into larger, manageable cartons for efficient bulk transport. This protects the product and facilitates handling during distribution. It is estimated to be 90% of the total secondary packaging mass, which is set at 2% of the product mass (0.90 * 0.02 * 1610 kg)."
        },
        {
          "flow_name": "Polyethylene, low density, film",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Plastic film (e.g., shrink wrap) used for bundling or wrapping cartons of cutlery sets on pallets, providing stability and protection against dust and moisture during transport and storage. It is estimated to be 10% of the total secondary packaging mass, which is set at 2% of the product mass (0.10 * 0.02 * 1610 kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 20.125,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of diesel fuel by the distribution lorries. Calculated using an approximate emission factor of 0.5 kg CO2 per tonne-kilometer for small rigid trucks (0.5 kg/tkm * 40.25 tkm)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.02,
          "unit": "kg",
          "rationale": "Emissions of methane, a potent greenhouse gas, resulting from the incomplete combustion of diesel fuel in the distribution lorries. Calculated using an approximate factor of 0.0005 kg CH4 per tkm (0.0005 kg/tkm * 40.25 tkm)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0008,
          "unit": "kg",
          "rationale": "Emissions of nitrous oxide, another potent greenhouse gas, formed during the high-temperature combustion of diesel fuel in the lorries. Calculated using an approximate factor of 0.00002 kg N2O per tkm (0.00002 kg/tkm * 40.25 tkm)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Formation of nitrogen oxides (NOx), significant air pollutants contributing to smog and acid rain, during diesel combustion in the distribution lorries. Calculated using an approximate factor of 0.005 kg NOx per tkm (0.005 kg/tkm * 40.25 tkm)."
        },
        {
          "flow_name": "Particulates, < PM2.5",
          "amount": 0.004,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from diesel combustion, which are harmful to human health and contribute to air quality issues. Calculated using an approximate factor of 0.0001 kg PM2.5 per tkm (0.0001 kg/tkm * 40.25 tkm)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.0004,
          "unit": "kg",
          "rationale": "Emissions of sulphur dioxide (SO2), an air pollutant, from the combustion of trace sulphur in diesel fuel, though modern diesel has very low sulphur content. Calculated using an approximate factor of 0.00001 kg SO2 per tkm (0.00001 kg/tkm * 40.25 tkm)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 12.88,
          "unit": "kg",
          "rationale": "Indirect emissions of carbon dioxide from the generation of electricity used in warehouse operations. Based on Singapore's electricity grid mix, which is primarily natural gas, with an approximate carbon intensity of 0.4 kg CO2 per kWh (0.4 kg/kWh * 32.2 kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Indirect emissions of methane from the upstream natural gas extraction, processing, and combustion for electricity generation in Singapore's grid. Calculated using an approximate factor of 0.0005 kg CH4 per kWh (0.0005 kg/kWh * 32.2 kWh)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.000322,
          "unit": "kg",
          "rationale": "Indirect emissions of nitrous oxide from the combustion processes at power plants generating electricity for the Singapore grid. Calculated using an approximate factor of 0.00001 kg N2O per kWh (0.00001 kg/kWh * 32.2 kWh)."
        }
      ]
    },
    {
      "name": "Use Phase (Single Use) of PP Cutlery",
      "output": {
        "flow_name": "Cutlery set, polypropylene, after single use, discarded",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total mass of polypropylene cutlery (230,000 sets * 7 g/set = 1610 kg) after completing its single intended use, ready for end-of-life processing. This represents the primary product output of this stage."
      },
      "inputs": [
        {
          "flow_name": "Cutlery set, polypropylene, unused",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The polypropylene cutlery set provided by the previous lifecycle stage (e.g., distribution) for its single intended use. This is the material input that is consumed/transformed in this phase."
        },
        {
          "flow_name": "Packaging film, polyethylene, unused",
          "amount": 115,
          "unit": "kg",
          "rationale": "Assumed packaging (e.g., small polyethylene plastic bag) for 230,000 individual cutlery sets. A typical estimate of 0.5 grams per set is used (230,000 sets * 0.0005 kg/set). This packaging is opened and discarded during the use phase, becoming a waste stream."
        }
      ],
      "emissions": [
        {
          "flow_name": "Microplastics, unspecified",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "A scientifically plausible, albeit small, fraction (0.001% by mass) of the total polypropylene is estimated to shed as microplastics during the single use, especially when interacting with food. This accounts for 0.00001 * 1610 kg = 0.0161 kg, representing an elementary flow release to the environment."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport (Post-Consumer Plastic)",
      "output": {
        "flow_name": "Plastic waste, post-consumer, transported for treatment",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total weight of post-consumer plastic waste (avoided PP cutlery) that would have been collected and transported for its end-of-life treatment, as specified by the project assumptions (Total weight of avoided PP waste: 1,610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Diesel, ultra-low sulfur",
          "amount": 4.33,
          "unit": "kg",
          "rationale": "Fuel required for both the collection activities (e.g., stop-and-go driving, compaction) and the subsequent transport of the waste to a treatment facility. This amount is calculated based on 1.61 tonnes of waste transported 40 km, using an allocated fuel consumption factor of 0.0672 kg diesel per tonne-kilometer. This factor (derived from ~0.08 L/tonne-km) accounts for the typical efficiency and load factors of a 16-ton waste collection and transport truck operating over the specified distance in a municipal setting."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 16.24,
          "unit": "kg",
          "rationale": "Direct emissions from the complete combustion of approximately 4.33 kg (equivalent to ~5.15 liters) of fossil diesel fuel used for waste collection and transport. A standard emission factor of 3.15 kg CO2 per liter of diesel is applied."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.015,
          "unit": "kg",
          "rationale": "Emissions from the incomplete combustion of fossil diesel fuel during vehicle operation. A typical emission factor of 0.003 kg CH4 per liter of diesel is used."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0015,
          "unit": "kg",
          "rationale": "Emissions resulting from high-temperature combustion processes of fossil diesel fuel, particularly from reactions between nitrogen and oxygen in the engine. A typical emission factor of 0.0003 kg N2O per liter of diesel is used."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.052,
          "unit": "kg",
          "rationale": "Formation of various nitrogen oxides (NOx) during high-temperature combustion of fossil diesel. These are significant air pollutants. A typical emission factor of 0.01 kg NOx per liter of diesel is applied."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.0026,
          "unit": "kg",
          "rationale": "Emissions from the combustion of trace amounts of sulfur present in ultra-low sulfur fossil diesel. Although sulfur content is minimized, some SO2 is still released. A typical emission factor of 0.0005 kg SO2 per liter of diesel is used."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions (PM2.5) resulting from incomplete combustion of fossil diesel, contributing to air quality issues. A typical emission factor of 0.0002 kg PM2.5 per liter of diesel is applied."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment (Incineration with Energy Recovery)",
      "output": {
        "flow_name": "Waste, plastic, to incineration with energy recovery",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product/service output of this stage is the successful treatment of 1,610 kg of polypropylene waste through incineration with energy recovery, as specified by the project context. This output represents the service performed on the waste."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, waste",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The primary material input to the incineration process, directly from the project's specified total avoided PP waste."
        },
        {
          "flow_name": "Transport, by road, lorry, 16-32 metric ton, EURO5",
          "amount": 64.4,
          "unit": "tkm",
          "rationale": "Transportation of 1,610 kg (1.61 tonnes) of waste over 40 km, as specified in the project context (1.61 t * 40 km = 64.4 tkm). This represents the logistical burden before treatment."
        },
        {
          "flow_name": "Electricity, medium voltage, from grid",
          "amount": 536.6,
          "unit": "kWh",
          "rationale": "Electricity required to operate the incineration plant's internal systems, including fans, pumps, and pollution control equipment. This is estimated as 15% of the gross electricity generated (3577.7 kWh * 0.15)."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 12.88,
          "unit": "kg",
          "rationale": "Auxiliary fuel used for initial plant start-up, maintaining stable combustion temperatures, or in case of waste with low calorific value. Estimated as 1% of the energy content of the plastic waste (1610 kg PP * 40 MJ/kg * 0.01 / 50 MJ/kg NG = 12.88 kg)."
        },
        {
          "flow_name": "Calcium hydroxide",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Reagent used in flue gas treatment for acid gas (SOx, HCl) neutralization. Estimated at 20 kg per tonne of waste incinerated (20 kg/tonne * 1.61 tonne = 32.2 kg)."
        },
        {
          "flow_name": "Activated carbon",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Adsorbent used in flue gas treatment to capture heavy metals, dioxins, and furans. Estimated at 1 kg per tonne of waste incinerated (1 kg/tonne * 1.61 tonne = 1.61 kg)."
        },
        {
          "flow_name": "Water, deionised",
          "amount": 120.75,
          "unit": "kg",
          "rationale": "Water used in various stages of the incineration process, such as quenching and scrubber systems for flue gas treatment. Estimated at 75 kg per tonne of waste incinerated (75 kg/tonne * 1.61 tonne = 120.75 kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5096.1,
          "unit": "kg",
          "rationale": "The primary greenhouse gas emission from the complete combustion of fossil-based polypropylene (1610 kg * 0.857 C * 44/12 = 5060 kg CO2) and auxiliary natural gas (12.88 kg NG * 56.1 kg CO2/GJ * 0.05 GJ/kg = 36.1 kg CO2)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.008,
          "unit": "kg",
          "rationale": "A potent greenhouse gas from incomplete combustion, typically emitted in small quantities from efficient incinerators. Estimated at 0.005 kg CH4 per tonne of waste (0.005 kg/tonne * 1.61 tonne = 0.008 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.032,
          "unit": "kg",
          "rationale": "Another potent greenhouse gas, formed at high temperatures during the combustion process, primarily from nitrogen in the air. Estimated at 0.02 kg N2O per tonne of waste (0.02 kg/tonne * 1.61 tonne = 0.032 kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Air pollutants (NOx, expressed as NO2 equivalent) contributing to acid rain and smog, formed at high temperatures. Estimated at 2 kg NOx per tonne of waste (2 kg/tonne * 1.61 tonne = 3.22 kg)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "Air pollutant (SO2) contributing to acid rain, primarily from sulfur impurities in the waste or auxiliary fuel. Estimated at 0.2 kg SO2 per tonne of waste (0.2 kg/tonne * 1.61 tonne = 0.322 kg)."
        },
        {
          "flow_name": "Hydrogen chloride",
          "amount": 0.032,
          "unit": "kg",
          "rationale": "Acid gas (HCl) from trace chlorine content in the plastic waste or other impurities, contributing to acid rain. Estimated at 0.02 kg HCl per tonne of waste (0.02 kg/tonne * 1.61 tonne = 0.032 kg)."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.081,
          "unit": "kg",
          "rationale": "Fine airborne particles (PM2.5) that can cause respiratory issues and contribute to smog. Modern incinerators with robust filtration significantly reduce PM emissions. Estimated at 0.05 kg PM2.5 per tonne of waste (0.05 kg/tonne * 1.61 tonne = 0.081 kg)."
        },
        {
          "flow_name": "Lead",
          "amount": 0.0008,
          "unit": "kg",
          "rationale": "A toxic heavy metal, emitted in trace amounts from the combustion of waste containing lead. Its release is minimized by pollution control. Estimated at 0.0005 kg Pb per tonne of waste (0.0005 kg/tonne * 1.61 tonne = 0.0008 kg)."
        },
        {
          "flow_name": "Dioxins, expressed as 2,3,7,8-TCDD equivalent",
          "amount": 1.61e-12,
          "unit": "kg",
          "rationale": "Highly toxic persistent organic pollutants (PCDD/F), formed in minute quantities during incomplete combustion and minimized by high temperatures and activated carbon injection. Estimated at 1 nanogram I-TEQ per tonne of waste (1 ng/tonne * 1.61 tonne = 1.61 ng = 1.61e-12 kg)."
        },
        {
          "flow_name": "Ash, bottom, to inert material landfill",
          "amount": 80.5,
          "unit": "kg",
          "rationale": "Non-combustible inorganic residue remaining after incineration. For plastic, this is a relatively small fraction, often inert and potentially used as secondary material, or landfilled as inert waste. Estimated at 5% of the input plastic waste (1610 kg * 0.05 = 80.5 kg)."
        },
        {
          "flow_name": "Residue, from flue gas treatment, to hazardous waste landfill",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Solid waste product from pollution control systems (e.g., fly ash, spent sorbents containing heavy metals and pollutants), typically classified as hazardous waste and requiring specialized landfilling. Estimated at 3% of the input plastic waste (1610 kg * 0.03 = 48.3 kg)."
        },
        {
          "flow_name": "Wastewater, treated, to surface water",
          "amount": 100,
          "unit": "kg",
          "rationale": "Treated liquid effluent discharged from the incineration plant, resulting from water usage in cooling or scrubbing processes. Represents water that is not evaporated or recycled internally."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment (Incineration with Energy Recovery)"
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
Final Product: End-of-Life Treatment (Incineration with Energy Recovery)
====================================================================================================

STAGE 1: CRUDE OIL EXTRACTION (AT WELL)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil, at well
      Amount: 1000 kg
      Rationale: Primary feedstock for petroleum refining into fuels and petrochemicals (like polypropylene) before transport or further processing.

INPUT (7):
   1. └─ Diesel
      Amount: 70 kg
      Rationale: Fuel for drilling rigs, pumps, generators, workover operations, and support vessels (offshore) or trucks (onshore).
   2. └─ Electricity
      Amount: 200 kWh
      Rationale: Energy for lighting, controls, auxiliary pumps, and processing equipment on platforms or well sites.
   3. └─ Drilling chemicals and fluids
      Amount: 20 kg
      Rationale: Mixture of barite, bentonite, polymers, and other additives essential for drilling to stabilize the wellbore, lubricate the drill bit, and carry cuttings to the surface.
   4. └─ Cement
      Amount: 5 kg
      Rationale: Used to cement casing strings in place, providing structural integrity to the well and isolating different geological formations.
   5. └─ Steel, low-alloy
      Amount: 10 kg
      Rationale: For manufacturing well casing, tubing, and parts of the surface infrastructure like wellheads and flowlines.
   6. └─ Water, process
      Amount: 200 kg
      Rationale: Water used in drilling mud formulation, for steam generation, cooling, or as injection water for enhanced oil recovery (waterflooding).
   7. └─ Support services, oil and gas extraction
      Amount: 0.05 service unit
      Rationale: Represents a share of various ancillary services required for extraction, such as well logging, maintenance, and expert personnel support.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 217 kg
      Rationale: Direct emissions from the combustion of diesel fuel in various machinery and generators used on-site.
   2. └─ Carbon dioxide, fossil
      Amount: 100 kg
      Rationale: Indirect emissions associated with the generation of purchased electricity, assuming an average fossil-fuel dominant grid mix.

METHANE EMISSION (3):
   1. └─ Methane, fossil
      Amount: 10 kg
      Rationale: Fugitive emissions from leaks in wellheads, pipelines, and processing equipment, as well as intentional venting during operations. Methane is a potent GHG.
   2. └─ Methane, fossil
      Amount: 1.5 kg
      Rationale: Emissions from incomplete combustion of diesel fuel in engines.
   3. └─ Non-methane volatile organic compounds, unspecified
      Amount: 0.5 kg
      Rationale: Fugitive emissions from storage tanks, processing equipment, and uncombusted hydrocarbons, contributing to ground-level ozone formation.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.21 kg
      Rationale: Emissions from high-temperature combustion of diesel fuel.
   2. └─ Sulfur dioxide
      Amount: 0.35 kg
      Rationale: Emissions from the combustion of sulfur-containing diesel fuel, contributing to acid rain and respiratory issues.
   3. └─ Nitrogen oxides
      Amount: 1.4 kg
      Rationale: Emissions from high-temperature combustion of diesel fuel, contributing to smog and acid rain.
   4. └─ Particulate matter, < 2.5 um
      Amount: 0.14 kg
      Rationale: Fine particulate matter emissions from diesel combustion, linked to respiratory and cardiovascular diseases.
   5. └─ Land use, occupation, industrial
      Amount: 1 m2*year
      Rationale: Proportional share of land permanently or temporarily occupied by well pads, access roads, and processing facilities for the production of 1000 kg of crude oil.

WATER EMISSION (3):
   1. └─ Produced water, from oil and gas extraction, to water
      Amount: 5000 kg
      Rationale: Large volumes of water naturally occurring in oil and gas reservoirs, extracted along with crude oil. This water is typically saline and may contain hydrocarbons, heavy metals, and chemicals.
   2. └─ Hydrocarbons, aliphatic, expressed as C, in water
      Amount: 0.05 kg
      Rationale: Residual oil and other hydrocarbons present in the produced water discharged to the environment, potentially harmful to aquatic ecosystems.
   3. └─ Chloride, in water
      Amount: 50 kg
      Rationale: Major component of the brine in produced water, increasing salinity in receiving water bodies and potentially impacting freshwater resources.

   └─ Flows to next stage

STAGE 2: POLYPROPYLENE GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene granulate, virgin
      Amount: 1610 kg
      Rationale: The main product of this lifecycle stage, scaled to the total avoided weight of PP cutlery for the project (1,610 kg).

INPUT (8):
   1. └─ Propylene
      Amount: 1642.2 kg
      Rationale: Primary monomer feedstock for polypropylene. Assumes a polymerization yield of 98%, meaning 1.02 kg of propylene is required per kg of PP granulate produced, accounting for minor losses.
   2. └─ Electricity, high voltage
      Amount: 4025 kWh
      Rationale: Energy for polymerization reactors, extrusion, pelletization, cooling systems, and general plant operations. Assumes an average electricity consumption of approximately 2.5 kWh per kg of PP granulate produced.
   3. └─ Natural gas
      Amount: 22.54 kg
      Rationale: Fuel for thermal energy generation (e.g., steam for heating reactors, drying) within the plant. Assumes a thermal energy demand of ~0.7 MJ per kg PP and natural gas calorific value of ~50 MJ/kg (HHV).
   4. └─ Water, process
      Amount: 1610 kg
      Rationale: Water used for cooling, scrubbing of exhaust gases, and other process needs. Assumes approximately 1 kg of water input per kg of PP granulate.
   5. └─ Ziegler-Natta catalyst, production
      Amount: 0.2415 kg
      Rationale: Catalyst system (e.g., Titanium-Magnesium based Ziegler-Natta or metallocene) essential for the stereospecific polymerization of propylene. Assumes an average usage of ~150 mg catalyst per kg PP produced.
   6. └─ Polymer additives, unspecified
      Amount: 4.83 kg
      Rationale: A mixture of various additives such as stabilizers (antioxidants), UV absorbers, lubricants, and processing aids, which are incorporated into the PP to improve its properties and processing. Assumes 0.3% by weight of the final product.
   7. └─ Transport, freight, lorry, >32 metric ton, EURO5
      Amount: 821.1 tkm
      Rationale: Transportation of propylene monomer feedstock from its production site (e.g., a refinery or cracker) to the polypropylene manufacturing plant. Assumes an average transport distance of 500 km for 1.6422 tonnes of propylene.
   8. └─ Waste treatment, hazardous waste incineration
      Amount: 3.22 kg
      Rationale: Treatment of spent catalyst and other minor hazardous process residues generated during polypropylene production. Assumes 0.2% of PP output requires hazardous waste treatment.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1955.35 kg
      Rationale: Total CO2 emissions from: (1) direct combustion of natural gas for thermal energy (61.99 kg), (2) indirect emissions from grid electricity generation (assuming Singapore's grid mix of ~0.45 kg CO2/kWh, totaling 1811.25 kg), and (3) fuel combustion for raw material transport (82.11 kg).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.228 kg
      Rationale: Total CH4 emissions from: (1) incomplete combustion of natural gas (0.023 kg), (2) indirect emissions from grid electricity generation (0.201 kg), and (3) transport fuel combustion (0.004 kg).

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.042 kg
      Rationale: Total N2O emissions from: (1) high-temperature combustion processes of natural gas (0.001 kg), (2) indirect emissions from grid electricity generation (0.040 kg), and (3) transport fuel combustion (0.0008 kg).
   2. └─ Propylene
      Amount: 1.64 kg
      Rationale: Fugitive emissions of unreacted propylene monomer to air from polymerization reactors, monomer recovery, and handling. Assumes a loss rate of 0.1% of propylene input.
   3. └─ VOCs, unspecified
      Amount: 8.05 kg
      Rationale: Volatile Organic Compound emissions to air, potentially from unreacted monomers, solvent residues, or degradation of additives during processing. Assumes a conservative emission factor of 0.5% of PP output.
   4. └─ Chemical oxygen demand
      Amount: 16.1 kg
      Rationale: Organic pollution discharged to water in process wastewater streams, reflecting residual chemicals or organic byproducts requiring treatment. Assumes 0.01 kg COD per kg PP.

   └─ Flows to next stage

STAGE 3: PLASTIC CUTLERY MANUFACTURING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, disposable
      Amount: 1 set
      Rationale: The primary product of this manufacturing stage, defined as a single set of polypropylene cutlery weighing 7 grams (as per project assumptions: 230,000 sets, 7g/set, total 1610 kg).

INPUT (8):
   1. └─ Polypropylene, granulate
      Amount: 7.5 g
      Rationale: Primary raw material for injection molding, accounting for slight material losses (e.g., sprues, rejects) that are not always fully recycled or for processing waste.
   2. └─ Additives, plastic
      Amount: 0.035 g
      Rationale: Minor components (e.g., UV stabilizers, processing aids, or colorants) added to the polypropylene for desired material properties; estimated at 0.5% of the PP weight.
   3. └─ Polyethylene, low density, granulate
      Amount: 1.5 g
      Rationale: Material for the individual plastic bag that typically contains a disposable cutlery set, assuming a lightweight bag.
   4. └─ Cardboard, unbleached
      Amount: 1 g
      Rationale: Material for corrugated cardboard boxes used for bulk packaging and transport of multiple cutlery sets, amortized per single set.
   5. └─ Electricity, production mix, at grid, Singapore
      Amount: 0.014 kWh
      Rationale: Energy consumed for the injection molding machine (heating, injection, cooling), auxiliary equipment (chillers, conveyors), packaging machinery, and general factory operations. Estimated at 2 kWh per kg of finished plastic product.
   6. └─ Water, tap, unspecified origin
      Amount: 0.014 kg
      Rationale: Water primarily used for cooling systems of the injection molding machine and its molds, as well as for general factory utility and sanitation. Estimated at 2 liters per kg of finished plastic product.
   7. └─ Transport, freight, lorry, unspecified, 7.5-16 metric ton
      Amount: 0.000375 tkm
      Rationale: Transport service for delivering polypropylene pellets and other raw materials from a port or supplier to the manufacturing facility. Calculated based on 7.5g raw material over an assumed 50 km distance.
   8. └─ Transport, freight, lorry, unspecified, 7.5-16 metric ton
      Amount: 0.000475 tkm
      Rationale: Transport service for distributing the finished, packaged cutlery sets from the manufacturing facility to a regional distribution center. Calculated based on 9.5g (cutlery + packaging) over an assumed 50 km distance.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.0053 kg
      Rationale: Emissions of fossil carbon dioxide from the combustion of fossil fuels for electricity generation, based on Singapore's predominantly natural gas-fired grid mix (approx. 0.38 kg CO2/kWh).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 7e-08 kg
      Rationale: Trace emissions of fossil methane resulting from fugitive leaks and incomplete combustion during fossil fuel extraction and electricity generation for the consumed grid electricity.
   2. └─ Non-methane volatile organic compounds, unspecified
      Amount: 7.5e-07 kg
      Rationale: Minor emissions of volatile organic compounds from the thermal degradation of polypropylene and associated additives during the high-temperature injection molding process.

OTHER EMISSION (2):
   1. └─ Nitrous oxide
      Amount: 7e-09 kg
      Rationale: Trace emissions of nitrous oxide, a potent greenhouse gas, from high-temperature combustion processes during fossil fuel-based electricity generation.
   2. └─ COD, Chemical oxygen demand
      Amount: 1.4e-08 kg
      Rationale: Small amounts of organic pollutants in wastewater discharged from cooling systems or general factory use, indicating potential for oxygen depletion in receiving waters.

   └─ Flows to next stage

STAGE 4: DISTRIBUTION TO FOOD DELIVERY SERVICE (PP CUTLERY)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, delivered to food service
      Amount: 1610 kg
      Rationale: This represents the total mass of 230,000 polypropylene cutlery sets (7 grams/set) that are distributed from a central warehouse or importer to various food service establishments (restaurants, hawker stalls) in Singapore. This is the main product output of this specific lifecycle stage, ready for direct use by the food delivery service for customer orders, as per the project's functional unit and assumptions.

INPUT (4):
   1. └─ Transport, freight, lorry >3.5-7.5 metric ton, Euro 5/6, average load factor
      Amount: 40.25 tkm
      Rationale: Logistics service required for the final distribution of the cutlery sets within Singapore. This covers the transport from a central distribution hub to the numerous food service points. An average one-way transport distance of 25 km is assumed for the 1,610 kg of cutlery (1.61 tonnes), resulting in 40.25 tonne-kilometers (1.61 t * 25 km).
   2. └─ Electricity, medium voltage, Singapore grid mix
      Amount: 32.2 kWh
      Rationale: Energy consumed for general warehouse operations related to the storage and handling of the cutlery sets before distribution. This includes lighting, inventory management systems, and minor material handling (e.g., forklift usage for moving pallets). An estimate of 0.02 kWh per kg of product handled is applied (0.02 kWh/kg * 1610 kg).
   3. └─ Corrugated board, unprinted
      Amount: 28.98 kg
      Rationale: Secondary packaging material used to consolidate individual cutlery sets into larger, manageable cartons for efficient bulk transport. This protects the product and facilitates handling during distribution. It is estimated to be 90% of the total secondary packaging mass, which is set at 2% of the product mass (0.90 * 0.02 * 1610 kg).
   4. └─ Polyethylene, low density, film
      Amount: 3.22 kg
      Rationale: Plastic film (e.g., shrink wrap) used for bundling or wrapping cartons of cutlery sets on pallets, providing stability and protection against dust and moisture during transport and storage. It is estimated to be 10% of the total secondary packaging mass, which is set at 2% of the product mass (0.10 * 0.02 * 1610 kg).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 20.125 kg
      Rationale: Direct emissions from the combustion of diesel fuel by the distribution lorries. Calculated using an approximate emission factor of 0.5 kg CO2 per tonne-kilometer for small rigid trucks (0.5 kg/tkm * 40.25 tkm).
   2. └─ Carbon dioxide, fossil
      Amount: 12.88 kg
      Rationale: Indirect emissions of carbon dioxide from the generation of electricity used in warehouse operations. Based on Singapore's electricity grid mix, which is primarily natural gas, with an approximate carbon intensity of 0.4 kg CO2 per kWh (0.4 kg/kWh * 32.2 kWh).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.02 kg
      Rationale: Emissions of methane, a potent greenhouse gas, resulting from the incomplete combustion of diesel fuel in the distribution lorries. Calculated using an approximate factor of 0.0005 kg CH4 per tkm (0.0005 kg/tkm * 40.25 tkm).
   2. └─ Methane, fossil
      Amount: 0.0161 kg
      Rationale: Indirect emissions of methane from the upstream natural gas extraction, processing, and combustion for electricity generation in Singapore's grid. Calculated using an approximate factor of 0.0005 kg CH4 per kWh (0.0005 kg/kWh * 32.2 kWh).

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.0008 kg
      Rationale: Emissions of nitrous oxide, another potent greenhouse gas, formed during the high-temperature combustion of diesel fuel in the lorries. Calculated using an approximate factor of 0.00002 kg N2O per tkm (0.00002 kg/tkm * 40.25 tkm).
   2. └─ Nitrogen oxides
      Amount: 0.2 kg
      Rationale: Formation of nitrogen oxides (NOx), significant air pollutants contributing to smog and acid rain, during diesel combustion in the distribution lorries. Calculated using an approximate factor of 0.005 kg NOx per tkm (0.005 kg/tkm * 40.25 tkm).
   3. └─ Particulates, < PM2.5
      Amount: 0.004 kg
      Rationale: Fine particulate matter emissions from diesel combustion, which are harmful to human health and contribute to air quality issues. Calculated using an approximate factor of 0.0001 kg PM2.5 per tkm (0.0001 kg/tkm * 40.25 tkm).
   4. └─ Sulphur dioxide
      Amount: 0.0004 kg
      Rationale: Emissions of sulphur dioxide (SO2), an air pollutant, from the combustion of trace sulphur in diesel fuel, though modern diesel has very low sulphur content. Calculated using an approximate factor of 0.00001 kg SO2 per tkm (0.00001 kg/tkm * 40.25 tkm).
   5. └─ Nitrous oxide
      Amount: 0.000322 kg
      Rationale: Indirect emissions of nitrous oxide from the combustion processes at power plants generating electricity for the Singapore grid. Calculated using an approximate factor of 0.00001 kg N2O per kWh (0.00001 kg/kWh * 32.2 kWh).

   └─ Flows to next stage

STAGE 5: USE PHASE (SINGLE USE) OF PP CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, after single use, discarded
      Amount: 1610 kg
      Rationale: The total mass of polypropylene cutlery (230,000 sets * 7 g/set = 1610 kg) after completing its single intended use, ready for end-of-life processing. This represents the primary product output of this stage.

INPUT (2):
   1. └─ Cutlery set, polypropylene, unused
      Amount: 1610 kg
      Rationale: The polypropylene cutlery set provided by the previous lifecycle stage (e.g., distribution) for its single intended use. This is the material input that is consumed/transformed in this phase.
   2. └─ Packaging film, polyethylene, unused
      Amount: 115 kg
      Rationale: Assumed packaging (e.g., small polyethylene plastic bag) for 230,000 individual cutlery sets. A typical estimate of 0.5 grams per set is used (230,000 sets * 0.0005 kg/set). This packaging is opened and discarded during the use phase, becoming a waste stream.

OTHER EMISSION (1):
   1. └─ Microplastics, unspecified
      Amount: 0.0161 kg
      Rationale: A scientifically plausible, albeit small, fraction (0.001% by mass) of the total polypropylene is estimated to shed as microplastics during the single use, especially when interacting with food. This accounts for 0.00001 * 1610 kg = 0.0161 kg, representing an elementary flow release to the environment.

   └─ Flows to next stage

STAGE 6: WASTE COLLECTION AND TRANSPORT (POST-CONSUMER PLASTIC)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer, transported for treatment
      Amount: 1610 kg
      Rationale: The total weight of post-consumer plastic waste (avoided PP cutlery) that would have been collected and transported for its end-of-life treatment, as specified by the project assumptions (Total weight of avoided PP waste: 1,610 kg).

INPUT (1):
   1. └─ Diesel, ultra-low sulfur
      Amount: 4.33 kg
      Rationale: Fuel required for both the collection activities (e.g., stop-and-go driving, compaction) and the subsequent transport of the waste to a treatment facility. This amount is calculated based on 1.61 tonnes of waste transported 40 km, using an allocated fuel consumption factor of 0.0672 kg diesel per tonne-kilometer. This factor (derived from ~0.08 L/tonne-km) accounts for the typical efficiency and load factors of a 16-ton waste collection and transport truck operating over the specified distance in a municipal setting.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 16.24 kg
      Rationale: Direct emissions from the complete combustion of approximately 4.33 kg (equivalent to ~5.15 liters) of fossil diesel fuel used for waste collection and transport. A standard emission factor of 3.15 kg CO2 per liter of diesel is applied.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.015 kg
      Rationale: Emissions from the incomplete combustion of fossil diesel fuel during vehicle operation. A typical emission factor of 0.003 kg CH4 per liter of diesel is used.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.0015 kg
      Rationale: Emissions resulting from high-temperature combustion processes of fossil diesel fuel, particularly from reactions between nitrogen and oxygen in the engine. A typical emission factor of 0.0003 kg N2O per liter of diesel is used.
   2. └─ Nitrogen oxides
      Amount: 0.052 kg
      Rationale: Formation of various nitrogen oxides (NOx) during high-temperature combustion of fossil diesel. These are significant air pollutants. A typical emission factor of 0.01 kg NOx per liter of diesel is applied.
   3. └─ Sulphur dioxide
      Amount: 0.0026 kg
      Rationale: Emissions from the combustion of trace amounts of sulfur present in ultra-low sulfur fossil diesel. Although sulfur content is minimized, some SO2 is still released. A typical emission factor of 0.0005 kg SO2 per liter of diesel is used.
   4. └─ Particulate matter, < 2.5 um
      Amount: 0.001 kg
      Rationale: Fine particulate matter emissions (PM2.5) resulting from incomplete combustion of fossil diesel, contributing to air quality issues. A typical emission factor of 0.0002 kg PM2.5 per liter of diesel is applied.

   └─ Flows to next stage

STAGE 7: END-OF-LIFE TREATMENT (INCINERATION WITH ENERGY RECOVERY)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Waste, plastic, to incineration with energy recovery
      Amount: 1610 kg
      Rationale: The main product/service output of this stage is the successful treatment of 1,610 kg of polypropylene waste through incineration with energy recovery, as specified by the project context. This output represents the service performed on the waste.

INPUT (7):
   1. └─ Polypropylene, waste
      Amount: 1610 kg
      Rationale: The primary material input to the incineration process, directly from the project's specified total avoided PP waste.
   2. └─ Transport, by road, lorry, 16-32 metric ton, EURO5
      Amount: 64.4 tkm
      Rationale: Transportation of 1,610 kg (1.61 tonnes) of waste over 40 km, as specified in the project context (1.61 t * 40 km = 64.4 tkm). This represents the logistical burden before treatment.
   3. └─ Electricity, medium voltage, from grid
      Amount: 536.6 kWh
      Rationale: Electricity required to operate the incineration plant's internal systems, including fans, pumps, and pollution control equipment. This is estimated as 15% of the gross electricity generated (3577.7 kWh * 0.15).
   4. └─ Natural gas, high pressure
      Amount: 12.88 kg
      Rationale: Auxiliary fuel used for initial plant start-up, maintaining stable combustion temperatures, or in case of waste with low calorific value. Estimated as 1% of the energy content of the plastic waste (1610 kg PP * 40 MJ/kg * 0.01 / 50 MJ/kg NG = 12.88 kg).
   5. └─ Calcium hydroxide
      Amount: 32.2 kg
      Rationale: Reagent used in flue gas treatment for acid gas (SOx, HCl) neutralization. Estimated at 20 kg per tonne of waste incinerated (20 kg/tonne * 1.61 tonne = 32.2 kg).
   6. └─ Activated carbon
      Amount: 1.61 kg
      Rationale: Adsorbent used in flue gas treatment to capture heavy metals, dioxins, and furans. Estimated at 1 kg per tonne of waste incinerated (1 kg/tonne * 1.61 tonne = 1.61 kg).
   7. └─ Water, deionised
      Amount: 120.75 kg
      Rationale: Water used in various stages of the incineration process, such as quenching and scrubber systems for flue gas treatment. Estimated at 75 kg per tonne of waste incinerated (75 kg/tonne * 1.61 tonne = 120.75 kg).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 5096.1 kg
      Rationale: The primary greenhouse gas emission from the complete combustion of fossil-based polypropylene (1610 kg * 0.857 C * 44/12 = 5060 kg CO2) and auxiliary natural gas (12.88 kg NG * 56.1 kg CO2/GJ * 0.05 GJ/kg = 36.1 kg CO2).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.008 kg
      Rationale: A potent greenhouse gas from incomplete combustion, typically emitted in small quantities from efficient incinerators. Estimated at 0.005 kg CH4 per tonne of waste (0.005 kg/tonne * 1.61 tonne = 0.008 kg).

OTHER EMISSION (8):
   1. └─ Nitrous oxide
      Amount: 0.032 kg
      Rationale: Another potent greenhouse gas, formed at high temperatures during the combustion process, primarily from nitrogen in the air. Estimated at 0.02 kg N2O per tonne of waste (0.02 kg/tonne * 1.61 tonne = 0.032 kg).
   2. └─ Nitrogen oxides
      Amount: 3.22 kg
      Rationale: Air pollutants (NOx, expressed as NO2 equivalent) contributing to acid rain and smog, formed at high temperatures. Estimated at 2 kg NOx per tonne of waste (2 kg/tonne * 1.61 tonne = 3.22 kg).
   3. └─ Sulfur dioxide
      Amount: 0.322 kg
      Rationale: Air pollutant (SO2) contributing to acid rain, primarily from sulfur impurities in the waste or auxiliary fuel. Estimated at 0.2 kg SO2 per tonne of waste (0.2 kg/tonne * 1.61 tonne = 0.322 kg).
   4. └─ Hydrogen chloride
      Amount: 0.032 kg
      Rationale: Acid gas (HCl) from trace chlorine content in the plastic waste or other impurities, contributing to acid rain. Estimated at 0.02 kg HCl per tonne of waste (0.02 kg/tonne * 1.61 tonne = 0.032 kg).
   5. └─ Particulate matter, < 2.5 um
      Amount: 0.081 kg
      Rationale: Fine airborne particles (PM2.5) that can cause respiratory issues and contribute to smog. Modern incinerators with robust filtration significantly reduce PM emissions. Estimated at 0.05 kg PM2.5 per tonne of waste (0.05 kg/tonne * 1.61 tonne = 0.081 kg).
   6. └─ Lead
      Amount: 0.0008 kg
      Rationale: A toxic heavy metal, emitted in trace amounts from the combustion of waste containing lead. Its release is minimized by pollution control. Estimated at 0.0005 kg Pb per tonne of waste (0.0005 kg/tonne * 1.61 tonne = 0.0008 kg).
   7. └─ Dioxins, expressed as 2,3,7,8-TCDD equivalent
      Amount: 1.61e-12 kg
      Rationale: Highly toxic persistent organic pollutants (PCDD/F), formed in minute quantities during incomplete combustion and minimized by high temperatures and activated carbon injection. Estimated at 1 nanogram I-TEQ per tonne of waste (1 ng/tonne * 1.61 tonne = 1.61 ng = 1.61e-12 kg).
   8. └─ Ash, bottom, to inert material landfill
      Amount: 80.5 kg
      Rationale: Non-combustible inorganic residue remaining after incineration. For plastic, this is a relatively small fraction, often inert and potentially used as secondary material, or landfilled as inert waste. Estimated at 5% of the input plastic waste (1610 kg * 0.05 = 80.5 kg).

WASTE OUTPUT (2):
   1. └─ Residue, from flue gas treatment, to hazardous waste landfill
      Amount: 48.3 kg
      Rationale: Solid waste product from pollution control systems (e.g., fly ash, spent sorbents containing heavy metals and pollutants), typically classified as hazardous waste and requiring specialized landfilling. Estimated at 3% of the input plastic waste (1610 kg * 0.03 = 48.3 kg).
   2. └─ Wastewater, treated, to surface water
      Amount: 100 kg
      Rationale: Treated liquid effluent discharged from the incineration plant, resulting from water usage in cooling or scrubbing processes. Represents water that is not evaporated or recycled internally.

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 7 stages
   • Final product: End-of-Life Treatment (Incineration with Energy Recovery)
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
Available processes (1-7):
1. Crude Oil Extraction (at well)
2. Polypropylene Granulate Production
3. Plastic Cutlery Manufacturing
4. Distribution to Food Delivery Service (PP Cutlery)
5. Use Phase (Single Use) of PP Cutlery
6. Waste Collection and Transport (Post-Consumer Plastic)
7. End-of-Life Treatment (Incineration with Energy Recovery)
Select process to remove (1-7): ✅ Removed process: Crude Oil Extraction (at well)

Enter your choice (1-6): 
Available processes (1-6):
1. Polypropylene Granulate Production
2. Plastic Cutlery Manufacturing
3. Distribution to Food Delivery Service (PP Cutlery)
4. Use Phase (Single Use) of PP Cutlery
5. Waste Collection and Transport (Post-Consumer Plastic)
6. End-of-Life Treatment (Incineration with Energy Recovery)
Select process to remove (1-6): ✅ Removed process: Use Phase (Single Use) of PP Cutlery

Enter your choice (1-6): 
Available processes (1-5):
1. Polypropylene Granulate Production
2. Plastic Cutlery Manufacturing
3. Distribution to Food Delivery Service (PP Cutlery)
4. Waste Collection and Transport (Post-Consumer Plastic)
5. End-of-Life Treatment (Incineration with Energy Recovery)
Select process to remove (1-5): ✅ Removed process: Waste Collection and Transport (Post-Consumer Plastic)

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
   • Final product: End-of-Life Treatment (Incineration with Energy Recovery)

PROCESSES TO BE CALCULATED:
   1. Polypropylene Granulate Production
      └─ Output: Polypropylene granulate, virgin (1610 kg)
   2. Plastic Cutlery Manufacturing
      └─ Output: Cutlery set, polypropylene, disposable (1 set)
   3. Distribution to Food Delivery Service (PP Cutlery)
      └─ Output: Cutlery set, polypropylene, delivered to food service (1610 kg)
   4. End-of-Life Treatment (Incineration with Energy Recovery)
      └─ Output: Waste, plastic, to incineration with energy recovery (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 48 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Additives, plastic': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Ash, bottom, to inert material landfill': Found 'Waste in inert landfill' in DB
     - CONTEXT MATCH for 'COD, Chemical oxygen demand': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Calcium hydroxide': Found 'Calcium carbonate' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Cardboard, unbleached': Found 'CUTOFF Cardboard - Cellulosic fiberboard' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Corrugated board, unprinted': Found 'CUTOFF Corrugated cardboard' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, delivered to food service': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, disposable': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Dioxins, expressed as 2,3,7,8-TCDD equivalent': Found 'Dioxins, measured as 2,3,7,8-tetrachlorodibenzo-p-dioxin' in DB
     - CONTEXT MATCH for 'Electricity, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, Singapore grid mix': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, from grid': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, production mix, at grid, Singapore': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Hydrogen chloride': Found 'Hydrogen chloride' in DB
     - CONTEXT MATCH for 'Lead': Found 'Lead' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds, unspecified': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Particulate matter, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < PM2.5': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Polyethylene, low density, film': Found 'CUTOFF Low Density Polyethylene Film' in DB
     - CONTEXT MATCH for 'Polyethylene, low density, granulate': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polymer additives, unspecified': Found 'Polyethylene, linear low density, resin, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene, granulate': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Polypropylene, waste': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Propylene': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Residue, from flue gas treatment, to hazardous waste landfill': Found 'Hazardous waste (deposited)' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Transport, by road, lorry, 16-32 metric ton, EURO5': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry >3.5-7.5 metric ton, Euro 5/6, average load factor': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, >32 metric ton, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, unspecified, 7.5-16 metric ton': Found 'Transport, lorry 3.5-16t, fleet average' in DB
     - CONTEXT MATCH for 'VOCs, unspecified': Found 'VOC, volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Waste treatment, hazardous waste incineration': Found 'Hazardous waste (deposited)' in DB
     - CONTEXT MATCH for 'Waste, plastic, to incineration with energy recovery': Found 'CUTOFF Disposal, solid waste, unspecified, to incineration with energy recovery' in DB
     - CONTEXT MATCH for 'Wastewater, treated, to surface water': Found 'Treatment, sewage, to wastewater treatment, class 4' in DB
     - CONTEXT MATCH for 'Water, deionised': Found 'CUTOFF Water, process, deionized' in DB
     - CONTEXT MATCH for 'Water, process': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Water, tap, unspecified origin': Found 'Water, unspecified natural origin' in DB
     - CONTEXT MATCH for 'Ziegler-Natta catalyst, production': Found 'Zinc oxide, at plant' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Propylene' found in DB.
       - [OK] Input flow 'Electricity, high voltage' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Water, process' found in DB.
       - [OK] Input flow 'Ziegler-Natta catalyst, production' found in DB.
       - [OK] Input flow 'Polymer additives, unspecified' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, >32 metric ton, EURO5' found in DB.
       - [OK] Input flow 'Waste treatment, hazardous waste incineration' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Propylene' found in DB.
       - [OK] Emission flow 'VOCs, unspecified' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand' found in DB.
   - Uploading temporary process '[Sim] Polypropylene Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene, granulate' found in DB.
       - [OK] Input flow 'Additives, plastic' found in DB.
       - [OK] Input flow 'Polyethylene, low density, granulate' found in DB.
       - [OK] Input flow 'Cardboard, unbleached' found in DB.
       - [OK] Input flow 'Electricity, production mix, at grid, Singapore' found in DB.
       - [OK] Input flow 'Water, tap, unspecified origin' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, unspecified, 7.5-16 metric ton' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, unspecified, 7.5-16 metric ton' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds, unspecified' found in DB.
       - [OK] Emission flow 'COD, Chemical oxygen demand' found in DB.
   - Uploading temporary process '[Sim] Plastic Cutlery Manufacturing'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Transport, freight, lorry >3.5-7.5 metric ton, Euro 5/6, average load factor' found in DB.
       - [OK] Input flow 'Electricity, medium voltage, Singapore grid mix' found in DB.
       - [OK] Input flow 'Corrugated board, unprinted' found in DB.
       - [OK] Input flow 'Polyethylene, low density, film' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulates, < PM2.5' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
   - Uploading temporary process '[Sim] Distribution to Food Delivery Service (PP Cutlery)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene, waste' found in DB.
       - [OK] Input flow 'Transport, by road, lorry, 16-32 metric ton, EURO5' found in DB.
       - [OK] Input flow 'Electricity, medium voltage, from grid' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
       - [OK] Input flow 'Calcium hydroxide' found in DB.
       - [OK] Input flow 'Activated carbon' found in DB.
       - [OK] Input flow 'Water, deionised' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Hydrogen chloride' found in DB.
       - [OK] Emission flow 'Particulate matter, < 2.5 um' found in DB.
       - [OK] Emission flow 'Lead' found in DB.
       - [OK] Emission flow 'Dioxins, expressed as 2,3,7,8-TCDD equivalent' found in DB.
       - [OK] Emission flow 'Ash, bottom, to inert material landfill' found in DB.
       - [OK] Emission flow 'Residue, from flue gas treatment, to hazardous waste landfill' found in DB.
       - [OK] Emission flow 'Wastewater, treated, to surface water' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment (Incineration with Energy Recovery)'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5098.8620 kg CO2-Eq
     - climate change (GTP 100a): 5099.8582 kg CO2-Eq
     - climate change (GWP 100a): 5100.1621 kg CO2-Eq
     - climate change (GWP 20a): 5102.0791 kg CO2-Eq
   -------------------------------------

   - Cleaning up 5 temporary objects from server...
