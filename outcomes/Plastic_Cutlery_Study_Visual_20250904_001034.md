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
      "name": "Raw Material Extraction (Crude Oil)",
      "output": {
        "flow_name": "Crude oil, from ground",
        "amount": 3200,
        "unit": "kg",
        "rationale": "Primary raw material for the production of petrochemicals, including propylene for polypropylene plastic, which is the material for the avoided cutlery. This amount is estimated to be sufficient to produce approximately 1,610 kg of polypropylene, considering typical refining and polymerization yields."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 300,
          "unit": "kg",
          "rationale": "Primary fuel for heavy machinery, drilling rigs, pumps, and generators operating at the crude oil extraction site. This accounts for significant energy demand for drilling, pumping, and onsite operations."
        },
        {
          "flow_name": "Electricity",
          "amount": 150,
          "unit": "kWh",
          "rationale": "Grid electricity or internally generated power used for various auxiliary processing units, lighting, communication, and camp facilities not solely powered by diesel generators."
        },
        {
          "flow_name": "Barite",
          "amount": 150,
          "unit": "kg",
          "rationale": "Key component of drilling muds, which are essential for controlling well pressure, lubricating drill bits, and efficiently removing drill cuttings from the wellbore."
        },
        {
          "flow_name": "Steel, low-alloy",
          "amount": 160,
          "unit": "kg",
          "rationale": "Used for well casing, tubing, drill pipes, and structural components of the drilling rig and associated permanent infrastructure, which are integral to well construction and operation."
        },
        {
          "flow_name": "Cement, Portland",
          "amount": 50,
          "unit": "kg",
          "rationale": "Used extensively for cementing casing strings in place, sealing off permeable zones, and providing structural integrity to the wellbore, preventing fluid migration."
        },
        {
          "flow_name": "Water, fresh",
          "amount": 3200,
          "unit": "kg",
          "rationale": "Consumed for various purposes including preparation of drilling muds, well completion fluids, minor hydraulic fracturing operations (if applicable for a given well), and general site operations and personnel use."
        },
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton, EURO5, RER",
          "amount": 200,
          "unit": "tkm",
          "rationale": "Represents the transportation of drilling equipment, heavy materials (e.g., steel, cement, barite), and personnel to and from the remote crude oil extraction site via heavy-duty lorries."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 810,
          "unit": "kg",
          "rationale": "Direct emissions resulting from the complete combustion of 300 kg of diesel fuel in the engines and generators powering the drilling and extraction machinery (assuming ~2.7 kg CO2 per kg diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.6,
          "unit": "kg",
          "rationale": "Emissions of methane due to incomplete combustion of diesel fuel in internal combustion engines used at the extraction site."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.045,
          "unit": "kg",
          "rationale": "Emissions of nitrous oxide, a potent greenhouse gas, formed during high-temperature combustion of diesel fuel in machinery engines."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 32,
          "unit": "kg",
          "rationale": "Fugitive emissions (unintended releases) of methane (a primary component of natural gas often associated with crude oil) from wellheads, processing equipment, and pipelines, representing leakage during extraction and initial handling."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 200,
          "unit": "kg",
          "rationale": "Emissions from the combustion (flaring) or direct release (venting, followed by partial oxidation) of associated natural gas that is not economically captured or processed, a common practice in many crude oil extraction operations."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 75,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of 150 kWh of grid electricity consumed at the extraction site, calculated based on an average carbon intensity of the regional electricity mix (e.g., 0.5 kg CO2 per kWh)."
        },
        {
          "flow_name": "Hydrocarbons, aliphatic, >C12",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Emissions to water bodies resulting from minor operational oil spills, leaks, or the discharge of treated produced water that still contains residual hydrocarbons."
        },
        {
          "flow_name": "Heavy metals, unspecified",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Emissions to water from the discharge of produced water, which can contain naturally occurring heavy metals (e.g., lead, cadmium) mobilized from the geological formation during extraction."
        },
        {
          "flow_name": "Occupation, agricultural, non-irrigated",
          "amount": 10,
          "unit": "m2*year",
          "rationale": "Represents the temporary or permanent land occupation and transformation for the construction of well pads, access roads, pipelines, and associated facilities, diverting land from its previous use, such as agriculture."
        }
      ]
    },
    {
      "name": "Polypropylene Granulate Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1,
        "unit": "kg",
        "rationale": "The primary product of this lifecycle stage, serving as the raw material for plastic product manufacturing. The recipe is defined for 1 kg of granulate to allow for easy scaling to the project's total avoided weight."
      },
      "inputs": [
        {
          "flow_name": "Propylene monomer",
          "amount": 1.02,
          "unit": "kg",
          "rationale": "The primary petrochemical feedstock for polypropylene production. A slight excess over stoichiometric 1:1 conversion is accounted for due to process losses and unreacted monomer."
        },
        {
          "flow_name": "Catalyst, mixed metal (Ziegler-Natta type)",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Catalysts are essential for initiating and controlling the polymerization of propylene. Used in very small quantities relative to the polymer produced."
        },
        {
          "flow_name": "Triethylaluminium (TEA), co-catalyst",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "A common co-catalyst used with Ziegler-Natta systems to activate the main catalyst and improve polymerization efficiency, used in small amounts."
        },
        {
          "flow_name": "Polymer additives, mixed",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Includes stabilizers (antioxidants), clarifiers, nucleating agents, etc., added to improve the processability, thermal stability, and final properties of the polypropylene granulate. Typically 0.1-1% by weight of the final product."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 1.0,
          "unit": "kWh",
          "rationale": "Energy required for various operations including polymerization reactor agitation, cooling systems, pumps, compressors, material handling, and extrusion of the polymer into granulates. Represents a typical consumption for modern PP plants."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 0.15,
          "unit": "kg",
          "rationale": "Used for process heat, steam generation (for heating or purging), and potentially as a fuel for dryers or other thermal processes within the plant. Represents a typical energy input."
        },
        {
          "flow_name": "Water, cooling",
          "amount": 5.0,
          "unit": "kg",
          "rationale": "Water is critical for cooling the exothermic polymerization reaction, heat exchangers, and other process equipment to maintain optimal operating temperatures."
        },
        {
          "flow_name": "Transport, freight, lorry >16t, EURO5",
          "amount": 0.05,
          "unit": "kg*km",
          "rationale": "Represents the average transport distance and mode for the input raw materials (propylene monomer, catalysts, additives) to the polypropylene production plant."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.56,
          "unit": "kg",
          "rationale": "Major greenhouse gas emission from the combustion of natural gas for process heat and steam generation, and indirect emissions from the generation of consumed electricity (based on an average global electricity grid mix)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.003,
          "unit": "kg",
          "rationale": "A potent greenhouse gas emitted from incomplete combustion of natural gas, as well as fugitive emissions from the natural gas supply chain and from electricity generation."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "A minor but potent greenhouse gas emission, typically formed during high-temperature combustion processes (e.g., natural gas burning)."
        },
        {
          "flow_name": "Non-methane volatile organic compounds (NMVOC)",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "A group of atmospheric pollutants, including unreacted monomers and other organic compounds, released from process vents, fugitive leaks, and material handling."
        },
        {
          "flow_name": "Propylene (unreacted, to air)",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Specific emission of the unreacted monomer, despite recovery systems, contributing to air pollution."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions originating from granulate handling (dust) and from the combustion of fuels (e.g., natural gas) in boilers and heaters."
        },
        {
          "flow_name": "Chemical oxygen demand (COD) in water",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Represents the organic pollutant load in treated wastewater discharges, originating from process residues, cooling tower blowdown, and washing steps."
        },
        {
          "flow_name": "Titanium (to water)",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Trace heavy metal emission to water, primarily from the catalyst residue (Ziegler-Natta catalysts often contain titanium) that may be present in the treated wastewater effluent."
        }
      ]
    },
    {
      "name": "Plastic Cutlery Manufacturing",
      "output": {
        "flow_name": "Cutlery set, disposable, polypropylene",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product of this lifecycle stage, representing 230,000 individual cutlery sets as per the functional unit (230,000 sets * 7 g/set = 1,610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, granulate",
          "amount": 1695,
          "unit": "kg",
          "rationale": "Primary raw material for injection molding. This amount accounts for approximately 5% process scrap generated during manufacturing, which is then treated as a waste output."
        },
        {
          "flow_name": "Additives, plastic processing",
          "amount": 8,
          "unit": "kg",
          "rationale": "Minor components like colorants, UV stabilizers, and processing aids used to achieve desired product properties (estimated at approx. 0.5% of the final product weight)."
        },
        {
          "flow_name": "Electricity, medium voltage",
          "amount": 1100,
          "unit": "kWh",
          "rationale": "Energy consumed for injection molding machines (melting, injection, cooling), auxiliary equipment (conveyors, chillers), lighting, and facility HVAC. This is estimated at approximately 0.65 kWh per kg of processed plastic including auxiliaries."
        },
        {
          "flow_name": "Polyethylene, granulate, low density",
          "amount": 115,
          "unit": "kg",
          "rationale": "Material for primary packaging, such as individual plastic sleeves or small bundles for the 230,000 cutlery sets (estimated at 0.5g per set)."
        },
        {
          "flow_name": "Corrugated board, unbleached",
          "amount": 615,
          "unit": "kg",
          "rationale": "Material for secondary/tertiary packaging, such as cardboard boxes used for bulk transport and storage of the finished cutlery sets (estimated for packaging 230,000 sets)."
        },
        {
          "flow_name": "Water, industrial, cooling",
          "amount": 500,
          "unit": "kg",
          "rationale": "Make-up water for cooling systems used in injection molding processes, specifically for mold cooling and hydraulic fluid cooling."
        },
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton, EURO6",
          "amount": 242.5,
          "unit": "t*km",
          "rationale": "Local transport of raw materials (polypropylene granules, polyethylene, and corrugated board) from local distribution hubs to the manufacturing plant (approximately 2.4 tonnes over 100 km)."
        },
        {
          "flow_name": "Transport, freight, sea, transoceanic ship",
          "amount": 9050,
          "unit": "t*km",
          "rationale": "International transport of primary plastic raw materials (polypropylene and polyethylene) to the region, reflecting a typical global supply chain for plastics (approximately 1.81 tonnes over 5,000 km)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 440,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission resulting from the combustion of fossil fuels (predominantly natural gas in Singapore's electricity grid mix) for the electricity consumed. (1100 kWh * 0.4 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.033,
          "unit": "kg",
          "rationale": "Fugitive emissions and incomplete combustion products associated with natural gas extraction, transport, and combustion for electricity generation. (1100 kWh * 0.00003 kg CH4/kWh)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0077,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes in natural gas power generation. (1100 kWh * 0.000007 kg N2O/kWh)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.022,
          "unit": "kg",
          "rationale": "Emissions from the trace sulfur content present in natural gas during combustion for electricity generation. (1100 kWh * 0.00002 kg SO2/kWh)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.22,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes in natural gas power generation. (1100 kWh * 0.0002 kg NOx/kWh)."
        },
        {
          "flow_name": "Non-methane volatile organic compounds",
          "amount": 0.16,
          "unit": "kg",
          "rationale": "Minor fugitive emissions that can arise from plastic processing (e.g., slight polymer degradation, release of residual monomers or additives) (approx. 0.0001 kg/kg of final product)."
        },
        {
          "flow_name": "Waste plastic, unsorted, to incineration",
          "amount": 42.5,
          "unit": "kg",
          "rationale": "Non-recyclable process scrap (e.g., sprues, flash, defective parts) generated during the injection molding process, assumed to be sent for incineration as is common in Singapore for non-recyclable plastic waste (50% of the 5% scrap rate)."
        },
        {
          "flow_name": "Waste, mixed, municipal, to incineration",
          "amount": 30,
          "unit": "kg",
          "rationale": "General factory waste, including packaging waste from incoming raw materials (e.g., stretch wrap, pallets, labels), assumed to be sent for incineration."
        }
      ]
    },
    {
      "name": "Distribution to Delivery Services (Singapore)",
      "output": {
        "flow_name": "Cutlery set, disposable, polypropylene, at food service provider",
        "amount": 230000,
        "unit": "piece",
        "rationale": "The provision of 230,000 polypropylene cutlery sets, available at the food service provider, ready for inclusion in food delivery orders. This stage encompasses the supply chain logistics and the attributed burden of last-mile delivery to the customer."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, light commercial vehicle, <3.5t, Euro 6, urban delivery / GLO",
          "amount": 40.25,
          "unit": "tonne*kilometre",
          "rationale": "Represents the bulk transportation of 1,610 kg (230,000 sets * 7g/set) of cutlery from a central distribution point in Singapore to various food service providers. An average one-way distance of 25 km is assumed for this intra-city distribution (1.61 tonnes * 25 km = 40.25 tkm)."
        },
        {
          "flow_name": "Transport, passenger car, gasoline, Euro 6 / RER",
          "amount": 16100,
          "unit": "vehicle*kilometre",
          "rationale": "Represents the allocated burden of last-mile delivery of the 230,000 cutlery sets to end customers. Assuming an average food order mass of 500g and an average last-mile delivery distance of 5 km per order. The cutlery (7g) constitutes ~1.4% of the average food order mass (7g / 500g). Thus, 1.4% of the total vehicle-km (230,000 orders * 5 km/order = 1,150,000 vkm) is allocated to the cutlery (1,150,000 vkm * 0.014 = 16,100 vkm)."
        },
        {
          "flow_name": "Corrugated board production / GLO",
          "amount": 92,
          "unit": "kg",
          "rationale": "Primary material for the cardboard boxes used to package the bulk cutlery sets. Assuming 230,000 sets are packed in boxes of 500 sets each (460 boxes), with each box containing 0.2 kg of corrugated board."
        },
        {
          "flow_name": "Polyethylene, low density, film production / GLO",
          "amount": 9.2,
          "unit": "kg",
          "rationale": "Plastic film used for internal wrapping or sealing of cutlery within bulk boxes. Assuming 460 boxes, with each box containing 0.02 kg of LDPE film."
        },
        {
          "flow_name": "Electricity, medium voltage / Singapore",
          "amount": 10,
          "unit": "kWh",
          "rationale": "Energy consumed for lighting, minor climate control, and material handling equipment (e.g., electric forklifts) within the distribution warehouse during the storage and handling of the 1,610 kg of cutlery."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2425.1075,
          "unit": "kg",
          "rationale": "Total fossil CO2 emissions from the combustion of fuels for both light commercial vehicle transport (6.0375 kg from 40.25 tkm * 0.15 kg/tkm) and allocated passenger car last-mile delivery (2415 kg from 16100 vkm * 0.15 kg/vkm), plus emissions from Singapore electricity generation (4.07 kg from 10 kWh * 0.407 kg/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.165425,
          "unit": "kg",
          "rationale": "Total fossil methane emissions from incomplete combustion during transport (0.004025 kg from LCV + 0.161 kg from passenger car) and minor emissions from electricity generation (0.0004 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.08075125,
          "unit": "kg",
          "rationale": "Total nitrous oxide emissions from high-temperature combustion processes in transport (0.00020125 kg from LCV + 0.0805 kg from passenger car) and minor emissions from electricity generation (0.00005 kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1.65525,
          "unit": "kg",
          "rationale": "Total nitrogen oxides emissions from fuel combustion in transport vehicles (0.04025 kg from LCV + 1.61 kg from passenger car) and electricity generation (0.005 kg)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.004525,
          "unit": "kg",
          "rationale": "Total sulfur dioxide emissions primarily from fuel combustion in transport vehicles (0.004025 kg from LCV) and electricity generation (0.0005 kg), assuming low sulfur fuels typical in Singapore."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0165025,
          "unit": "kg",
          "rationale": "Total fine particulate matter emissions from fuel combustion in transport vehicles (0.0004025 kg from LCV + 0.0161 kg from passenger car)."
        }
      ]
    },
    {
      "name": "Use Phase of Disposable Polypropylene Cutlery",
      "output": {
        "flow_name": "Cutlery set, disposable, polypropylene, used",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The primary product of this lifecycle stage, representing the total mass of disposable polypropylene cutlery after it has been used by consumers. This output serves as the input for the subsequent End-of-Life stage and directly aligns with the project's assumed total weight of 1,610 kg for 230,000 sets."
      },
      "inputs": [
        {
          "flow_name": "Cutlery set, disposable, polypropylene, unused",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The main technosphere input to this stage, representing the fresh, unused polypropylene cutlery that is provided to the end-user. This material originates from the previous 'manufacturing' lifecycle stage and is consumed in the 'use' phase to fulfill its function. The amount corresponds to the total weight for 230,000 sets as per project assumptions."
        },
        {
          "flow_name": "Petrol, unleaded",
          "amount": 261.85,
          "unit": "kg",
          "rationale": "Fuel required for the last-mile delivery of the cutlery to end-users as part of food delivery orders. This amount is calculated based on: 230,000 orders * 7 km/order average delivery distance = 1,610,000 km total distance. Assuming a motorcycle fuel efficiency of 2.5 L/100 km and petrol density of 0.75 kg/L, the total petrol is 30,187.5 kg. This total is then allocated to the cutlery based on its weight fraction (7g cutlery / (800g average food order + 7g cutlery)) = 0.8674%."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 835.37,
          "unit": "kg",
          "rationale": "Direct emission to air resulting from the complete combustion of unleaded petrol in the delivery motorcycles during the transport of the cutlery. Calculated using a standard emission factor of 3.19 kg CO2 per kg of petrol burned (261.85 kg * 3.19 kg/kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0785,
          "unit": "kg",
          "rationale": "Emission to air resulting from incomplete combustion of unleaded petrol in delivery motorcycles. This is a common minor greenhouse gas emission from vehicle engines. Calculated using an emission factor of 0.0003 kg CH4 per kg of petrol burned (261.85 kg * 0.0003 kg/kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0131,
          "unit": "kg",
          "rationale": "Emission to air resulting from high-temperature combustion processes in vehicle engines, contributing to the greenhouse effect. Calculated using an emission factor of 0.00005 kg N2O per kg of petrol burned (261.85 kg * 0.00005 kg/kg)."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport",
      "output": {
        "flow_name": "Plastic waste, post-consumer, collected and transported",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total quantity of post-consumer polypropylene (PP) waste that requires collection and transport to a waste treatment facility (e.g., landfill, incinerator, or sorting facility). This amount is derived directly from the project's assumed avoided waste (1,610 kg) and represents the environmental burden associated with handling this specific quantity of waste, which would otherwise be avoided."
      },
      "inputs": [
        {
          "flow_name": "Diesel, low-sulphur",
          "amount": 11.8,
          "unit": "kg",
          "rationale": "Fuel consumed by a 16-ton waste collection truck to transport 1,610 kg of plastic waste over 40 km, as specified in the project context's end-of-life transport assumption. An estimated fuel efficiency of 0.35 L/km for a medium-heavy duty truck (considering load and urban/inter-urban driving conditions in Singapore) over 40 km results in 14 L of diesel. Using a typical diesel density of 0.84 kg/L, this equates to 11.8 kg of diesel."
        },
        {
          "flow_name": "Lubricating oil",
          "amount": 0.06,
          "unit": "kg",
          "rationale": "Estimated consumption of lubricating oil for the truck engine over the 40 km transport distance. A typical ratio of lubricating oil to fuel consumption for heavy-duty vehicles is approximately 0.005 kg oil per kg fuel (11.8 kg fuel * 0.005 = 0.059 kg, rounded to 0.06 kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 37.4,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission resulting from the complete combustion of 11.8 kg of diesel fuel in the waste collection truck. (Typical emission factor for diesel combustion: approx. 3.17 kg CO2 per kg diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00035,
          "unit": "kg",
          "rationale": "Minor greenhouse gas emission resulting from incomplete combustion of diesel fuel in the truck engine. (Typical emission factor: approx. 0.00003 kg CH4 per kg diesel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00059,
          "unit": "kg",
          "rationale": "Greenhouse gas emission from high-temperature combustion of diesel fuel in the truck engine. (Typical emission factor: approx. 0.00005 kg N2O per kg diesel)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.177,
          "unit": "kg",
          "rationale": "Air pollutant emitted from diesel combustion, contributing to smog formation and acid rain. (Typical emission factor: approx. 0.015 kg NOx per kg diesel)."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.0059,
          "unit": "kg",
          "rationale": "Fine particulate matter emitted from diesel combustion, which impacts human respiratory health and contributes to air pollution. (Typical emission factor: approx. 0.0005 kg PM2.5 per kg diesel)."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste",
      "output": {
        "flow_name": "Treatment service, for plastic waste (PP), by incineration with energy recovery",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The primary service provided by this lifecycle stage is the safe and efficient disposal of plastic waste while recovering energy. The amount represents the total mass of polypropylene waste processed."
      },
      "inputs": [
        {
          "flow_name": "Waste, plastic (PP), for incineration",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The main material input to the incineration process, representing the total avoided polypropylene waste from the project context."
        },
        {
          "flow_name": "Transport, by road, lorry 16-32 metric ton, EURO5",
          "amount": 64.4,
          "unit": "tkm",
          "rationale": "Calculation: 1,610 kg (1.61 tons) of waste transported 40 km, resulting in 1.61 tons * 40 km = 64.4 tkm. This accounts for the transportation of waste from collection points to the incineration facility."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 74.06,
          "unit": "kg",
          "rationale": "Auxiliary fuel required for initial startup, maintaining stable combustion temperatures, and ensuring complete burnout, especially during fluctuating waste compositions. Estimated as 5% of the total energy content of the plastic waste (1610 kg * 46 MJ/kg * 0.05 = 3703 MJ, with Natural Gas LHV ~50 MJ/kg)."
        },
        {
          "flow_name": "Water, treated, from tap",
          "amount": 1288,
          "unit": "kg",
          "rationale": "Water is used for various purposes within the incinerator, including cooling systems, steam generation (if directly injected), and especially in flue gas scrubbing processes to clean exhaust gases. Estimated at 0.8 kg water per kg of waste."
        },
        {
          "flow_name": "Lime",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Used as a reagent in the flue gas treatment system (scrubber) to neutralize acidic gases such as sulfur dioxide (SO2) and hydrogen chloride (HCl, though minimal for PP waste) before they are released into the atmosphere. Estimated at 0.02 kg lime per kg of waste."
        },
        {
          "flow_name": "Activated carbon",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Used in the flue gas treatment system to adsorb and remove heavy metals (like mercury) and persistent organic pollutants (like dioxins and furans) from the exhaust gases. Estimated at 0.002 kg activated carbon per kg of waste."
        },
        {
          "flow_name": "Electricity, grid mix, Singapore",
          "amount": 161,
          "unit": "kWh",
          "rationale": "Electricity is required to power various auxiliary equipment within the incineration plant, including fans for air supply, pumps for water and chemicals, conveyors for waste and ash, and control systems. Estimated at 100 kWh per tonne (100 kWh/1000 kg) of waste processed."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5039.3,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission resulting from the complete combustion of the fossil-based carbon content in 1,610 kg of polypropylene (approx. 85.6% carbon content by mass: 1610 kg * 0.856 * (44/12) = 5039.3 kg)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 203.6,
          "unit": "kg",
          "rationale": "Emissions from the combustion of 74.06 kg of fossil-based natural gas used as auxiliary fuel (approx. 75% carbon content: 74.06 kg * 0.75 * (44/12) = 203.6 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.008,
          "unit": "kg",
          "rationale": "A small amount of methane is emitted due to incomplete combustion of the polypropylene waste. Estimated at 0.005 kg CH4 per tonne of waste (1.61 tonnes * 0.005 kg/tonne = 0.008 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.074,
          "unit": "kg",
          "rationale": "Fugitive emissions of methane associated with the extraction, processing, and transport of natural gas used as auxiliary fuel. Estimated at 0.001 kg CH4 per kg of natural gas."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0008,
          "unit": "kg",
          "rationale": "Nitrous oxide is a potent greenhouse gas formed during high-temperature combustion processes. Estimated at 0.0005 kg N2O per tonne of waste (1.61 tonnes * 0.0005 kg/tonne = 0.0008 kg)."
        },
        {
          "flow_name": "Nitrogen oxides (NOx)",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Emissions of nitrogen oxides (NOx), formed at high temperatures from the reaction of atmospheric nitrogen and oxygen, as well as from any nitrogen compounds present in the waste or auxiliary fuel. Estimated at 0.002 kg NOx per kg of waste (1610 kg * 0.002 kg/kg = 3.22 kg)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "Minor emissions from the combustion of trace sulfur impurities present in the plastic waste or auxiliary natural gas, despite flue gas treatment. Estimated at 0.0001 kg SO2 per kg of waste."
        },
        {
          "flow_name": "Particulates, < 2.5 um (PM2.5)",
          "amount": 0.008,
          "unit": "kg",
          "rationale": "Fine particulate matter that escapes the sophisticated flue gas filtration systems. Estimated at 0.005 kg PM2.5 per tonne of waste (1.61 tonnes * 0.005 kg/tonne = 0.008 kg)."
        },
        {
          "flow_name": "Dioxins, polyhalogenated, total (I-TEQ)",
          "amount": 1.61e-09,
          "unit": "kg",
          "rationale": "Trace amounts of highly toxic dioxins and furans, formed during incomplete combustion, even in well-controlled modern incinerators. Values are typically very low for modern plants. Estimated at 0.000000001 kg I-TEQ per tonne of waste."
        },
        {
          "flow_name": "Cadmium",
          "amount": 1.61e-08,
          "unit": "kg",
          "rationale": "Trace heavy metal emissions from potential impurities in the plastic or auxiliary materials, despite advanced filtration. Estimated at 0.00000001 kg Cadmium per tonne of waste."
        },
        {
          "flow_name": "Lead",
          "amount": 1.61e-07,
          "unit": "kg",
          "rationale": "Trace heavy metal emissions from potential impurities in the plastic or auxiliary materials, despite advanced filtration. Estimated at 0.0000001 kg Lead per tonne of waste."
        },
        {
          "flow_name": "Waste, hazardous, fly ash, to landfill",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Fly ash and other residues from the flue gas treatment system are typically classified as hazardous waste due to concentrated heavy metals and other pollutants, requiring specialized landfill disposal. Estimated at 2% of the input waste mass (1610 kg * 0.02 = 32.2 kg)."
        },
        {
          "flow_name": "Waste, municipal solid, bottom ash, to landfill",
          "amount": 80.5,
          "unit": "kg",
          "rationale": "The non-combustible solid residue remaining after the incineration process. While often valorized as construction material, its ultimate disposal path is typically landfill in the absence of specific reuse applications. Estimated at 5% of the input waste mass (1610 kg * 0.05 = 80.5 kg)."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste"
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
Final Product: End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste
====================================================================================================

STAGE 1: RAW MATERIAL EXTRACTION (CRUDE OIL)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil, from ground
      Amount: 3200 kg
      Rationale: Primary raw material for the production of petrochemicals, including propylene for polypropylene plastic, which is the material for the avoided cutlery. This amount is estimated to be sufficient to produce approximately 1,610 kg of polypropylene, considering typical refining and polymerization yields.

INPUT (7):
   1. └─ Diesel
      Amount: 300 kg
      Rationale: Primary fuel for heavy machinery, drilling rigs, pumps, and generators operating at the crude oil extraction site. This accounts for significant energy demand for drilling, pumping, and onsite operations.
   2. └─ Electricity
      Amount: 150 kWh
      Rationale: Grid electricity or internally generated power used for various auxiliary processing units, lighting, communication, and camp facilities not solely powered by diesel generators.
   3. └─ Barite
      Amount: 150 kg
      Rationale: Key component of drilling muds, which are essential for controlling well pressure, lubricating drill bits, and efficiently removing drill cuttings from the wellbore.
   4. └─ Steel, low-alloy
      Amount: 160 kg
      Rationale: Used for well casing, tubing, drill pipes, and structural components of the drilling rig and associated permanent infrastructure, which are integral to well construction and operation.
   5. └─ Cement, Portland
      Amount: 50 kg
      Rationale: Used extensively for cementing casing strings in place, sealing off permeable zones, and providing structural integrity to the wellbore, preventing fluid migration.
   6. └─ Water, fresh
      Amount: 3200 kg
      Rationale: Consumed for various purposes including preparation of drilling muds, well completion fluids, minor hydraulic fracturing operations (if applicable for a given well), and general site operations and personnel use.
   7. └─ Transport, freight, lorry, 16-32 metric ton, EURO5, RER
      Amount: 200 tkm
      Rationale: Represents the transportation of drilling equipment, heavy materials (e.g., steel, cement, barite), and personnel to and from the remote crude oil extraction site via heavy-duty lorries.

CO2 EMISSION 🔥 (3):
   1. └─ Carbon dioxide, fossil
      Amount: 810 kg
      Rationale: Direct emissions resulting from the complete combustion of 300 kg of diesel fuel in the engines and generators powering the drilling and extraction machinery (assuming ~2.7 kg CO2 per kg diesel).
   2. └─ Carbon dioxide, fossil
      Amount: 200 kg
      Rationale: Emissions from the combustion (flaring) or direct release (venting, followed by partial oxidation) of associated natural gas that is not economically captured or processed, a common practice in many crude oil extraction operations.
   3. └─ Carbon dioxide, fossil
      Amount: 75 kg
      Rationale: Indirect emissions associated with the generation of 150 kWh of grid electricity consumed at the extraction site, calculated based on an average carbon intensity of the regional electricity mix (e.g., 0.5 kg CO2 per kWh).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.6 kg
      Rationale: Emissions of methane due to incomplete combustion of diesel fuel in internal combustion engines used at the extraction site.
   2. └─ Methane, fossil
      Amount: 32 kg
      Rationale: Fugitive emissions (unintended releases) of methane (a primary component of natural gas often associated with crude oil) from wellheads, processing equipment, and pipelines, representing leakage during extraction and initial handling.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.045 kg
      Rationale: Emissions of nitrous oxide, a potent greenhouse gas, formed during high-temperature combustion of diesel fuel in machinery engines.
   2. └─ Hydrocarbons, aliphatic, >C12
      Amount: 0.5 kg
      Rationale: Emissions to water bodies resulting from minor operational oil spills, leaks, or the discharge of treated produced water that still contains residual hydrocarbons.
   3. └─ Heavy metals, unspecified
      Amount: 0.01 kg
      Rationale: Emissions to water from the discharge of produced water, which can contain naturally occurring heavy metals (e.g., lead, cadmium) mobilized from the geological formation during extraction.
   4. └─ Occupation, agricultural, non-irrigated
      Amount: 10 m2*year
      Rationale: Represents the temporary or permanent land occupation and transformation for the construction of well pads, access roads, pipelines, and associated facilities, diverting land from its previous use, such as agriculture.

   └─ Flows to next stage

STAGE 2: POLYPROPYLENE GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene granulate, virgin
      Amount: 1 kg
      Rationale: The primary product of this lifecycle stage, serving as the raw material for plastic product manufacturing. The recipe is defined for 1 kg of granulate to allow for easy scaling to the project's total avoided weight.

INPUT (8):
   1. └─ Propylene monomer
      Amount: 1.02 kg
      Rationale: The primary petrochemical feedstock for polypropylene production. A slight excess over stoichiometric 1:1 conversion is accounted for due to process losses and unreacted monomer.
   2. └─ Catalyst, mixed metal (Ziegler-Natta type)
      Amount: 0.002 kg
      Rationale: Catalysts are essential for initiating and controlling the polymerization of propylene. Used in very small quantities relative to the polymer produced.
   3. └─ Triethylaluminium (TEA), co-catalyst
      Amount: 0.001 kg
      Rationale: A common co-catalyst used with Ziegler-Natta systems to activate the main catalyst and improve polymerization efficiency, used in small amounts.
   4. └─ Polymer additives, mixed
      Amount: 0.005 kg
      Rationale: Includes stabilizers (antioxidants), clarifiers, nucleating agents, etc., added to improve the processability, thermal stability, and final properties of the polypropylene granulate. Typically 0.1-1% by weight of the final product.
   5. └─ Electricity, high voltage
      Amount: 1.0 kWh
      Rationale: Energy required for various operations including polymerization reactor agitation, cooling systems, pumps, compressors, material handling, and extrusion of the polymer into granulates. Represents a typical consumption for modern PP plants.
   6. └─ Natural gas, high pressure
      Amount: 0.15 kg
      Rationale: Used for process heat, steam generation (for heating or purging), and potentially as a fuel for dryers or other thermal processes within the plant. Represents a typical energy input.
   7. └─ Water, cooling
      Amount: 5.0 kg
      Rationale: Water is critical for cooling the exothermic polymerization reaction, heat exchangers, and other process equipment to maintain optimal operating temperatures.
   8. └─ Transport, freight, lorry >16t, EURO5
      Amount: 0.05 kg*km
      Rationale: Represents the average transport distance and mode for the input raw materials (propylene monomer, catalysts, additives) to the polypropylene production plant.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.56 kg
      Rationale: Major greenhouse gas emission from the combustion of natural gas for process heat and steam generation, and indirect emissions from the generation of consumed electricity (based on an average global electricity grid mix).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.003 kg
      Rationale: A potent greenhouse gas emitted from incomplete combustion of natural gas, as well as fugitive emissions from the natural gas supply chain and from electricity generation.
   2. └─ Non-methane volatile organic compounds (NMVOC)
      Amount: 0.005 kg
      Rationale: A group of atmospheric pollutants, including unreacted monomers and other organic compounds, released from process vents, fugitive leaks, and material handling.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 5e-05 kg
      Rationale: A minor but potent greenhouse gas emission, typically formed during high-temperature combustion processes (e.g., natural gas burning).
   2. └─ Propylene (unreacted, to air)
      Amount: 0.001 kg
      Rationale: Specific emission of the unreacted monomer, despite recovery systems, contributing to air pollution.
   3. └─ Particulates, < 2.5 um
      Amount: 0.0001 kg
      Rationale: Fine particulate matter emissions originating from granulate handling (dust) and from the combustion of fuels (e.g., natural gas) in boilers and heaters.

WATER EMISSION (2):
   1. └─ Chemical oxygen demand (COD) in water
      Amount: 0.005 kg
      Rationale: Represents the organic pollutant load in treated wastewater discharges, originating from process residues, cooling tower blowdown, and washing steps.
   2. └─ Titanium (to water)
      Amount: 1e-05 kg
      Rationale: Trace heavy metal emission to water, primarily from the catalyst residue (Ziegler-Natta catalysts often contain titanium) that may be present in the treated wastewater effluent.

   └─ Flows to next stage

STAGE 3: PLASTIC CUTLERY MANUFACTURING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, disposable, polypropylene
      Amount: 1610 kg
      Rationale: The main product of this lifecycle stage, representing 230,000 individual cutlery sets as per the functional unit (230,000 sets * 7 g/set = 1,610 kg).

INPUT (8):
   1. └─ Polypropylene, granulate
      Amount: 1695 kg
      Rationale: Primary raw material for injection molding. This amount accounts for approximately 5% process scrap generated during manufacturing, which is then treated as a waste output.
   2. └─ Additives, plastic processing
      Amount: 8 kg
      Rationale: Minor components like colorants, UV stabilizers, and processing aids used to achieve desired product properties (estimated at approx. 0.5% of the final product weight).
   3. └─ Electricity, medium voltage
      Amount: 1100 kWh
      Rationale: Energy consumed for injection molding machines (melting, injection, cooling), auxiliary equipment (conveyors, chillers), lighting, and facility HVAC. This is estimated at approximately 0.65 kWh per kg of processed plastic including auxiliaries.
   4. └─ Polyethylene, granulate, low density
      Amount: 115 kg
      Rationale: Material for primary packaging, such as individual plastic sleeves or small bundles for the 230,000 cutlery sets (estimated at 0.5g per set).
   5. └─ Corrugated board, unbleached
      Amount: 615 kg
      Rationale: Material for secondary/tertiary packaging, such as cardboard boxes used for bulk transport and storage of the finished cutlery sets (estimated for packaging 230,000 sets).
   6. └─ Water, industrial, cooling
      Amount: 500 kg
      Rationale: Make-up water for cooling systems used in injection molding processes, specifically for mold cooling and hydraulic fluid cooling.
   7. └─ Transport, freight, lorry, 16-32 metric ton, EURO6
      Amount: 242.5 t*km
      Rationale: Local transport of raw materials (polypropylene granules, polyethylene, and corrugated board) from local distribution hubs to the manufacturing plant (approximately 2.4 tonnes over 100 km).
   8. └─ Transport, freight, sea, transoceanic ship
      Amount: 9050 t*km
      Rationale: International transport of primary plastic raw materials (polypropylene and polyethylene) to the region, reflecting a typical global supply chain for plastics (approximately 1.81 tonnes over 5,000 km).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 440 kg
      Rationale: Primary greenhouse gas emission resulting from the combustion of fossil fuels (predominantly natural gas in Singapore's electricity grid mix) for the electricity consumed. (1100 kWh * 0.4 kg CO2/kWh).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.033 kg
      Rationale: Fugitive emissions and incomplete combustion products associated with natural gas extraction, transport, and combustion for electricity generation. (1100 kWh * 0.00003 kg CH4/kWh).
   2. └─ Non-methane volatile organic compounds
      Amount: 0.16 kg
      Rationale: Minor fugitive emissions that can arise from plastic processing (e.g., slight polymer degradation, release of residual monomers or additives) (approx. 0.0001 kg/kg of final product).

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.0077 kg
      Rationale: Emissions from high-temperature combustion processes in natural gas power generation. (1100 kWh * 0.000007 kg N2O/kWh).
   2. └─ Sulfur dioxide
      Amount: 0.022 kg
      Rationale: Emissions from the trace sulfur content present in natural gas during combustion for electricity generation. (1100 kWh * 0.00002 kg SO2/kWh).
   3. └─ Nitrogen oxides
      Amount: 0.22 kg
      Rationale: Emissions from high-temperature combustion processes in natural gas power generation. (1100 kWh * 0.0002 kg NOx/kWh).

WASTE OUTPUT (2):
   1. └─ Waste plastic, unsorted, to incineration
      Amount: 42.5 kg
      Rationale: Non-recyclable process scrap (e.g., sprues, flash, defective parts) generated during the injection molding process, assumed to be sent for incineration as is common in Singapore for non-recyclable plastic waste (50% of the 5% scrap rate).
   2. └─ Waste, mixed, municipal, to incineration
      Amount: 30 kg
      Rationale: General factory waste, including packaging waste from incoming raw materials (e.g., stretch wrap, pallets, labels), assumed to be sent for incineration.

   └─ Flows to next stage

STAGE 4: DISTRIBUTION TO DELIVERY SERVICES (SINGAPORE)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, disposable, polypropylene, at food service provider
      Amount: 230000 piece
      Rationale: The provision of 230,000 polypropylene cutlery sets, available at the food service provider, ready for inclusion in food delivery orders. This stage encompasses the supply chain logistics and the attributed burden of last-mile delivery to the customer.

INPUT (5):
   1. └─ Transport, freight, light commercial vehicle, <3.5t, Euro 6, urban delivery / GLO
      Amount: 40.25 tonne*kilometre
      Rationale: Represents the bulk transportation of 1,610 kg (230,000 sets * 7g/set) of cutlery from a central distribution point in Singapore to various food service providers. An average one-way distance of 25 km is assumed for this intra-city distribution (1.61 tonnes * 25 km = 40.25 tkm).
   2. └─ Transport, passenger car, gasoline, Euro 6 / RER
      Amount: 16100 vehicle*kilometre
      Rationale: Represents the allocated burden of last-mile delivery of the 230,000 cutlery sets to end customers. Assuming an average food order mass of 500g and an average last-mile delivery distance of 5 km per order. The cutlery (7g) constitutes ~1.4% of the average food order mass (7g / 500g). Thus, 1.4% of the total vehicle-km (230,000 orders * 5 km/order = 1,150,000 vkm) is allocated to the cutlery (1,150,000 vkm * 0.014 = 16,100 vkm).
   3. └─ Corrugated board production / GLO
      Amount: 92 kg
      Rationale: Primary material for the cardboard boxes used to package the bulk cutlery sets. Assuming 230,000 sets are packed in boxes of 500 sets each (460 boxes), with each box containing 0.2 kg of corrugated board.
   4. └─ Polyethylene, low density, film production / GLO
      Amount: 9.2 kg
      Rationale: Plastic film used for internal wrapping or sealing of cutlery within bulk boxes. Assuming 460 boxes, with each box containing 0.02 kg of LDPE film.
   5. └─ Electricity, medium voltage / Singapore
      Amount: 10 kWh
      Rationale: Energy consumed for lighting, minor climate control, and material handling equipment (e.g., electric forklifts) within the distribution warehouse during the storage and handling of the 1,610 kg of cutlery.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 2425.1075 kg
      Rationale: Total fossil CO2 emissions from the combustion of fuels for both light commercial vehicle transport (6.0375 kg from 40.25 tkm * 0.15 kg/tkm) and allocated passenger car last-mile delivery (2415 kg from 16100 vkm * 0.15 kg/vkm), plus emissions from Singapore electricity generation (4.07 kg from 10 kWh * 0.407 kg/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.165425 kg
      Rationale: Total fossil methane emissions from incomplete combustion during transport (0.004025 kg from LCV + 0.161 kg from passenger car) and minor emissions from electricity generation (0.0004 kg).

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.08075125 kg
      Rationale: Total nitrous oxide emissions from high-temperature combustion processes in transport (0.00020125 kg from LCV + 0.0805 kg from passenger car) and minor emissions from electricity generation (0.00005 kg).
   2. └─ Nitrogen oxides
      Amount: 1.65525 kg
      Rationale: Total nitrogen oxides emissions from fuel combustion in transport vehicles (0.04025 kg from LCV + 1.61 kg from passenger car) and electricity generation (0.005 kg).
   3. └─ Sulfur dioxide
      Amount: 0.004525 kg
      Rationale: Total sulfur dioxide emissions primarily from fuel combustion in transport vehicles (0.004025 kg from LCV) and electricity generation (0.0005 kg), assuming low sulfur fuels typical in Singapore.
   4. └─ Particulates, < 2.5 um
      Amount: 0.0165025 kg
      Rationale: Total fine particulate matter emissions from fuel combustion in transport vehicles (0.0004025 kg from LCV + 0.0161 kg from passenger car).

   └─ Flows to next stage

STAGE 5: USE PHASE OF DISPOSABLE POLYPROPYLENE CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, disposable, polypropylene, used
      Amount: 1610 kg
      Rationale: The primary product of this lifecycle stage, representing the total mass of disposable polypropylene cutlery after it has been used by consumers. This output serves as the input for the subsequent End-of-Life stage and directly aligns with the project's assumed total weight of 1,610 kg for 230,000 sets.

INPUT (2):
   1. └─ Cutlery set, disposable, polypropylene, unused
      Amount: 1610 kg
      Rationale: The main technosphere input to this stage, representing the fresh, unused polypropylene cutlery that is provided to the end-user. This material originates from the previous 'manufacturing' lifecycle stage and is consumed in the 'use' phase to fulfill its function. The amount corresponds to the total weight for 230,000 sets as per project assumptions.
   2. └─ Petrol, unleaded
      Amount: 261.85 kg
      Rationale: Fuel required for the last-mile delivery of the cutlery to end-users as part of food delivery orders. This amount is calculated based on: 230,000 orders * 7 km/order average delivery distance = 1,610,000 km total distance. Assuming a motorcycle fuel efficiency of 2.5 L/100 km and petrol density of 0.75 kg/L, the total petrol is 30,187.5 kg. This total is then allocated to the cutlery based on its weight fraction (7g cutlery / (800g average food order + 7g cutlery)) = 0.8674%.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 835.37 kg
      Rationale: Direct emission to air resulting from the complete combustion of unleaded petrol in the delivery motorcycles during the transport of the cutlery. Calculated using a standard emission factor of 3.19 kg CO2 per kg of petrol burned (261.85 kg * 3.19 kg/kg).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0785 kg
      Rationale: Emission to air resulting from incomplete combustion of unleaded petrol in delivery motorcycles. This is a common minor greenhouse gas emission from vehicle engines. Calculated using an emission factor of 0.0003 kg CH4 per kg of petrol burned (261.85 kg * 0.0003 kg/kg).

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 0.0131 kg
      Rationale: Emission to air resulting from high-temperature combustion processes in vehicle engines, contributing to the greenhouse effect. Calculated using an emission factor of 0.00005 kg N2O per kg of petrol burned (261.85 kg * 0.00005 kg/kg).

   └─ Flows to next stage

STAGE 6: WASTE COLLECTION AND TRANSPORT
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer, collected and transported
      Amount: 1610 kg
      Rationale: The total quantity of post-consumer polypropylene (PP) waste that requires collection and transport to a waste treatment facility (e.g., landfill, incinerator, or sorting facility). This amount is derived directly from the project's assumed avoided waste (1,610 kg) and represents the environmental burden associated with handling this specific quantity of waste, which would otherwise be avoided.

INPUT (2):
   1. └─ Diesel, low-sulphur
      Amount: 11.8 kg
      Rationale: Fuel consumed by a 16-ton waste collection truck to transport 1,610 kg of plastic waste over 40 km, as specified in the project context's end-of-life transport assumption. An estimated fuel efficiency of 0.35 L/km for a medium-heavy duty truck (considering load and urban/inter-urban driving conditions in Singapore) over 40 km results in 14 L of diesel. Using a typical diesel density of 0.84 kg/L, this equates to 11.8 kg of diesel.
   2. └─ Lubricating oil
      Amount: 0.06 kg
      Rationale: Estimated consumption of lubricating oil for the truck engine over the 40 km transport distance. A typical ratio of lubricating oil to fuel consumption for heavy-duty vehicles is approximately 0.005 kg oil per kg fuel (11.8 kg fuel * 0.005 = 0.059 kg, rounded to 0.06 kg).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 37.4 kg
      Rationale: Primary greenhouse gas emission resulting from the complete combustion of 11.8 kg of diesel fuel in the waste collection truck. (Typical emission factor for diesel combustion: approx. 3.17 kg CO2 per kg diesel).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.00035 kg
      Rationale: Minor greenhouse gas emission resulting from incomplete combustion of diesel fuel in the truck engine. (Typical emission factor: approx. 0.00003 kg CH4 per kg diesel).

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.00059 kg
      Rationale: Greenhouse gas emission from high-temperature combustion of diesel fuel in the truck engine. (Typical emission factor: approx. 0.00005 kg N2O per kg diesel).
   2. └─ Nitrogen oxides
      Amount: 0.177 kg
      Rationale: Air pollutant emitted from diesel combustion, contributing to smog formation and acid rain. (Typical emission factor: approx. 0.015 kg NOx per kg diesel).
   3. └─ Particulate matter, < 2.5 um
      Amount: 0.0059 kg
      Rationale: Fine particulate matter emitted from diesel combustion, which impacts human respiratory health and contributes to air pollution. (Typical emission factor: approx. 0.0005 kg PM2.5 per kg diesel).

   └─ Flows to next stage

STAGE 7: END-OF-LIFE TREATMENT (INCINERATION WITH ENERGY RECOVERY) OF PP WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Treatment service, for plastic waste (PP), by incineration with energy recovery
      Amount: 1610 kg
      Rationale: The primary service provided by this lifecycle stage is the safe and efficient disposal of plastic waste while recovering energy. The amount represents the total mass of polypropylene waste processed.

INPUT (7):
   1. └─ Waste, plastic (PP), for incineration
      Amount: 1610 kg
      Rationale: The main material input to the incineration process, representing the total avoided polypropylene waste from the project context.
   2. └─ Transport, by road, lorry 16-32 metric ton, EURO5
      Amount: 64.4 tkm
      Rationale: Calculation: 1,610 kg (1.61 tons) of waste transported 40 km, resulting in 1.61 tons * 40 km = 64.4 tkm. This accounts for the transportation of waste from collection points to the incineration facility.
   3. └─ Natural gas, high pressure
      Amount: 74.06 kg
      Rationale: Auxiliary fuel required for initial startup, maintaining stable combustion temperatures, and ensuring complete burnout, especially during fluctuating waste compositions. Estimated as 5% of the total energy content of the plastic waste (1610 kg * 46 MJ/kg * 0.05 = 3703 MJ, with Natural Gas LHV ~50 MJ/kg).
   4. └─ Water, treated, from tap
      Amount: 1288 kg
      Rationale: Water is used for various purposes within the incinerator, including cooling systems, steam generation (if directly injected), and especially in flue gas scrubbing processes to clean exhaust gases. Estimated at 0.8 kg water per kg of waste.
   5. └─ Lime
      Amount: 32.2 kg
      Rationale: Used as a reagent in the flue gas treatment system (scrubber) to neutralize acidic gases such as sulfur dioxide (SO2) and hydrogen chloride (HCl, though minimal for PP waste) before they are released into the atmosphere. Estimated at 0.02 kg lime per kg of waste.
   6. └─ Activated carbon
      Amount: 3.22 kg
      Rationale: Used in the flue gas treatment system to adsorb and remove heavy metals (like mercury) and persistent organic pollutants (like dioxins and furans) from the exhaust gases. Estimated at 0.002 kg activated carbon per kg of waste.
   7. └─ Electricity, grid mix, Singapore
      Amount: 161 kWh
      Rationale: Electricity is required to power various auxiliary equipment within the incineration plant, including fans for air supply, pumps for water and chemicals, conveyors for waste and ash, and control systems. Estimated at 100 kWh per tonne (100 kWh/1000 kg) of waste processed.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 5039.3 kg
      Rationale: Primary greenhouse gas emission resulting from the complete combustion of the fossil-based carbon content in 1,610 kg of polypropylene (approx. 85.6% carbon content by mass: 1610 kg * 0.856 * (44/12) = 5039.3 kg).
   2. └─ Carbon dioxide, fossil
      Amount: 203.6 kg
      Rationale: Emissions from the combustion of 74.06 kg of fossil-based natural gas used as auxiliary fuel (approx. 75% carbon content: 74.06 kg * 0.75 * (44/12) = 203.6 kg).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.008 kg
      Rationale: A small amount of methane is emitted due to incomplete combustion of the polypropylene waste. Estimated at 0.005 kg CH4 per tonne of waste (1.61 tonnes * 0.005 kg/tonne = 0.008 kg).
   2. └─ Methane, fossil
      Amount: 0.074 kg
      Rationale: Fugitive emissions of methane associated with the extraction, processing, and transport of natural gas used as auxiliary fuel. Estimated at 0.001 kg CH4 per kg of natural gas.

OTHER EMISSION (7):
   1. └─ Nitrous oxide
      Amount: 0.0008 kg
      Rationale: Nitrous oxide is a potent greenhouse gas formed during high-temperature combustion processes. Estimated at 0.0005 kg N2O per tonne of waste (1.61 tonnes * 0.0005 kg/tonne = 0.0008 kg).
   2. └─ Nitrogen oxides (NOx)
      Amount: 3.22 kg
      Rationale: Emissions of nitrogen oxides (NOx), formed at high temperatures from the reaction of atmospheric nitrogen and oxygen, as well as from any nitrogen compounds present in the waste or auxiliary fuel. Estimated at 0.002 kg NOx per kg of waste (1610 kg * 0.002 kg/kg = 3.22 kg).
   3. └─ Sulfur dioxide
      Amount: 0.161 kg
      Rationale: Minor emissions from the combustion of trace sulfur impurities present in the plastic waste or auxiliary natural gas, despite flue gas treatment. Estimated at 0.0001 kg SO2 per kg of waste.
   4. └─ Particulates, < 2.5 um (PM2.5)
      Amount: 0.008 kg
      Rationale: Fine particulate matter that escapes the sophisticated flue gas filtration systems. Estimated at 0.005 kg PM2.5 per tonne of waste (1.61 tonnes * 0.005 kg/tonne = 0.008 kg).
   5. └─ Dioxins, polyhalogenated, total (I-TEQ)
      Amount: 1.61e-09 kg
      Rationale: Trace amounts of highly toxic dioxins and furans, formed during incomplete combustion, even in well-controlled modern incinerators. Values are typically very low for modern plants. Estimated at 0.000000001 kg I-TEQ per tonne of waste.
   6. └─ Cadmium
      Amount: 1.61e-08 kg
      Rationale: Trace heavy metal emissions from potential impurities in the plastic or auxiliary materials, despite advanced filtration. Estimated at 0.00000001 kg Cadmium per tonne of waste.
   7. └─ Lead
      Amount: 1.61e-07 kg
      Rationale: Trace heavy metal emissions from potential impurities in the plastic or auxiliary materials, despite advanced filtration. Estimated at 0.0000001 kg Lead per tonne of waste.

WASTE OUTPUT (2):
   1. └─ Waste, hazardous, fly ash, to landfill
      Amount: 32.2 kg
      Rationale: Fly ash and other residues from the flue gas treatment system are typically classified as hazardous waste due to concentrated heavy metals and other pollutants, requiring specialized landfill disposal. Estimated at 2% of the input waste mass (1610 kg * 0.02 = 32.2 kg).
   2. └─ Waste, municipal solid, bottom ash, to landfill
      Amount: 80.5 kg
      Rationale: The non-combustible solid residue remaining after the incineration process. While often valorized as construction material, its ultimate disposal path is typically landfill in the absence of specific reuse applications. Estimated at 5% of the input waste mass (1610 kg * 0.05 = 80.5 kg).

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 7 stages
   • Final product: End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste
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
1. Raw Material Extraction (Crude Oil)
2. Polypropylene Granulate Production
3. Plastic Cutlery Manufacturing
4. Distribution to Delivery Services (Singapore)
5. Use Phase of Disposable Polypropylene Cutlery
6. Waste Collection and Transport
7. End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste
Select process to remove (1-7): ✅ Removed process: Raw Material Extraction (Crude Oil)

Enter your choice (1-6): 
Available processes (1-6):
1. Polypropylene Granulate Production
2. Plastic Cutlery Manufacturing
3. Distribution to Delivery Services (Singapore)
4. Use Phase of Disposable Polypropylene Cutlery
5. Waste Collection and Transport
6. End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste
Select process to remove (1-6): ✅ Removed process: Distribution to Delivery Services (Singapore)

Enter your choice (1-6): 
Available processes (1-5):
1. Polypropylene Granulate Production
2. Plastic Cutlery Manufacturing
3. Use Phase of Disposable Polypropylene Cutlery
4. Waste Collection and Transport
5. End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste
Select process to remove (1-5): ✅ Removed process: Use Phase of Disposable Polypropylene Cutlery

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
   • Final product: End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste

PROCESSES TO BE CALCULATED:
   1. Polypropylene Granulate Production
      └─ Output: Polypropylene granulate, virgin (1 kg)
   2. Plastic Cutlery Manufacturing
      └─ Output: Cutlery set, disposable, polypropylene (1610 kg)
   3. Waste Collection and Transport
      └─ Output: Plastic waste, post-consumer, collected and transported (1610 kg)
   4. End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste
      └─ Output: Treatment service, for plastic waste (PP), by incineration with energy recovery (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 49 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Additives, plastic processing': Found 'CUTOFF Alloying additives, at plant' in DB
     - CONTEXT MATCH for 'Cadmium': Found 'Cadmium, 0.30% in sulfide, Cd 0.18%, Pb, Zn, Ag, In, in ground' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Catalyst, mixed metal (Ziegler-Natta type)': Found 'Zinc oxide, at plant' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD) in water': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Corrugated board, unbleached': Found 'CUTOFF Corrugated cardboard' in DB
     - CONTEXT MATCH for 'Cutlery set, disposable, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Diesel, low-sulphur': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Dioxins, polyhalogenated, total (I-TEQ)': Found 'Dioxins, measured as 2,3,7,8-tetrachlorodibenzo-p-dioxin' in DB
     - CONTEXT MATCH for 'Electricity, grid mix, Singapore': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Lead': Found 'Lead' in DB
     - CONTEXT MATCH for 'Lime': Found 'lime, hydrated, packed, at plant' in DB
     - CONTEXT MATCH for 'Lubricating oil': Found 'Lubricating oil, at plant' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrogen oxides (NOx)': Found 'Potassium nitrate, as N, at regional storehouse' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds (NMVOC)': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Particulate matter, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um (PM2.5)': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Plastic waste, post-consumer, collected and transported': Found 'Mixed recyclables, at collection, curbside, weight basis' in DB
     - CONTEXT MATCH for 'Polyethylene, granulate, low density': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polymer additives, mixed': Found 'Polyethylene, linear low density, resin, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene, granulate': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Propylene (unreacted, to air)': Found 'Propylene oxide' in DB
     - CONTEXT MATCH for 'Propylene monomer': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Titanium (to water)': Found 'Titanium' in DB
     - CONTEXT MATCH for 'Transport, by road, lorry 16-32 metric ton, EURO5': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry >16t, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 16-32 metric ton, EURO6': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, sea, transoceanic ship': Found 'Transport, ocean freighter, average fuel mix' in DB
     - CONTEXT MATCH for 'Treatment service, for plastic waste (PP), by incineration with energy recovery': Found 'CUTOFF Disposal, solid waste, unspecified, to incineration with energy recovery' in DB
     - CONTEXT MATCH for 'Triethylaluminium (TEA), co-catalyst': Found 'EDTA, ethylenediaminetetraacetic acid, at plant' in DB
     - CONTEXT MATCH for 'Waste plastic, unsorted, to incineration': Found 'CUTOFF Disposal, solid waste, unspecified, to unspecified incinerator' in DB
     - CONTEXT MATCH for 'Waste, hazardous, fly ash, to landfill': Found 'CUTOFF Disposal, fly ash, to unspecified landfill' in DB
     - CONTEXT MATCH for 'Waste, mixed, municipal, to incineration': Found 'CUTOFF Disposal, solid waste, unspecified, to municipal incineration' in DB
     - CONTEXT MATCH for 'Waste, municipal solid, bottom ash, to landfill': Found 'CUTOFF Disposal, fly ash, to unspecified landfill' in DB
     - CONTEXT MATCH for 'Waste, plastic (PP), for incineration': Found 'CUTOFF Disposal, solid waste, unspecified, to incineration with energy recovery' in DB
     - CONTEXT MATCH for 'Water, cooling': Found 'Water, cooling, surface' in DB
     - CONTEXT MATCH for 'Water, industrial, cooling': Found 'Water, cooling, surface' in DB
     - CONTEXT MATCH for 'Water, treated, from tap': Found 'Tap water, at user' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Propylene monomer' found in DB.
       - [OK] Input flow 'Catalyst, mixed metal (Ziegler-Natta type)' found in DB.
       - [OK] Input flow 'Triethylaluminium (TEA), co-catalyst' found in DB.
       - [OK] Input flow 'Polymer additives, mixed' found in DB.
       - [OK] Input flow 'Electricity, high voltage' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
       - [OK] Input flow 'Water, cooling' found in DB.
       - [OK] Input flow 'Transport, freight, lorry >16t, EURO5' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds (NMVOC)' found in DB.
       - [OK] Emission flow 'Propylene (unreacted, to air)' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD) in water' found in DB.
       - [OK] Emission flow 'Titanium (to water)' found in DB.
   - Uploading temporary process '[Sim] Polypropylene Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene, granulate' found in DB.
       - [OK] Input flow 'Additives, plastic processing' found in DB.
       - [OK] Input flow 'Electricity, medium voltage' found in DB.
       - [OK] Input flow 'Polyethylene, granulate, low density' found in DB.
       - [OK] Input flow 'Corrugated board, unbleached' found in DB.
       - [OK] Input flow 'Water, industrial, cooling' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, 16-32 metric ton, EURO6' found in DB.
       - [OK] Input flow 'Transport, freight, sea, transoceanic ship' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds' found in DB.
       - [OK] Emission flow 'Waste plastic, unsorted, to incineration' found in DB.
       - [OK] Emission flow 'Waste, mixed, municipal, to incineration' found in DB.
   - Uploading temporary process '[Sim] Plastic Cutlery Manufacturing'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel, low-sulphur' found in DB.
       - [OK] Input flow 'Lubricating oil' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulate matter, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Waste Collection and Transport'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Waste, plastic (PP), for incineration' found in DB.
       - [OK] Input flow 'Transport, by road, lorry 16-32 metric ton, EURO5' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
       - [OK] Input flow 'Water, treated, from tap' found in DB.
       - [OK] Input flow 'Lime' found in DB.
       - [OK] Input flow 'Activated carbon' found in DB.
       - [OK] Input flow 'Electricity, grid mix, Singapore' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides (NOx)' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um (PM2.5)' found in DB.
       - [OK] Emission flow 'Dioxins, polyhalogenated, total (I-TEQ)' found in DB.
       - [OK] Emission flow 'Cadmium' found in DB.
       - [OK] Emission flow 'Lead' found in DB.
       - [OK] Emission flow 'Waste, hazardous, fly ash, to landfill' found in DB.
       - [OK] Emission flow 'Waste, municipal solid, bottom ash, to landfill' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste'...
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


   --- [Per-Process CO2 (Direct GWP 100a)] ---
     - [Sim] End-of-Life Treatment (Incineration with Energy Recovery) of PP Waste: 0.0000 kg CO2-Eq
   ---------------------------------------

   - Cleaning up 5 temporary objects from server...
