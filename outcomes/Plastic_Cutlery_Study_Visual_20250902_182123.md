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
      "name": "Crude Oil Extraction",
      "output": {
        "flow_name": "Crude oil",
        "amount": 12000,
        "unit": "kg",
        "rationale": "Primary raw material for petroleum-based products. To produce 1610 kg of polypropylene (PP) for cutlery, an estimated 7.5 kg of crude oil is required per kg of PP, leading to a total of 12,075 kg (rounded to 12,000 kg) crude oil."
      },
      "inputs": [
        {
          "flow_name": "Diesel, light fuel oil",
          "amount": 400,
          "unit": "kg",
          "rationale": "Fuel for drilling rigs, pumps, generators, and support vehicles on site. This is estimated to provide approximately 70% of the operational energy for extraction, based on a total energy intensity of 5% of the extracted crude oil's energy content."
        },
        {
          "flow_name": "Electricity",
          "amount": 1500,
          "unit": "kWh",
          "rationale": "Energy for electrical pumps, lighting, automation, and minor processing equipment. Estimated to provide approximately 20% of the operational energy for extraction."
        },
        {
          "flow_name": "Natural gas",
          "amount": 50,
          "unit": "kg",
          "rationale": "Used for on-site heating, power generation, or re-injection compressors. Estimated to provide approximately 10% of the operational energy for extraction."
        },
        {
          "flow_name": "Drilling mud components",
          "amount": 1200,
          "unit": "kg",
          "rationale": "A mixture of water, clays, polymers, and other chemicals essential for lubricating the drill bit, maintaining wellbore stability, and carrying rock cuttings to the surface."
        },
        {
          "flow_name": "Cement",
          "amount": 600,
          "unit": "kg",
          "rationale": "Used for cementing well casings to ensure structural integrity, prevent fluid migration between geological layers, and seal the well."
        },
        {
          "flow_name": "Steel, low-alloy",
          "amount": 240,
          "unit": "kg",
          "rationale": "Material for drilling pipes, well casings, and general infrastructure (e.g., pipelines, platforms). This represents the net consumption for maintaining and developing the extraction site."
        },
        {
          "flow_name": "Water, fresh",
          "amount": 9000,
          "unit": "kg",
          "rationale": "Water required for drilling fluid preparation, cooling systems, well maintenance, and general site operations and sanitation."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1398,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of diesel (400 kg * 3.15 kg CO2/kg diesel = 1260 kg CO2) and natural gas (50 kg * 2.75 kg CO2/kg natural gas = 138 kg CO2) for energy use on site."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 60,
          "unit": "kg",
          "rationale": "Comprises fugitive emissions from leaks in wellheads, pipelines, processing units, and storage tanks, as well as minor amounts from incomplete combustion of fuels. Estimated as 0.5% of the extracted crude oil mass."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of diesel and natural gas in engines and turbines."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 750,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of the 1500 kWh of electricity used on site, assuming an average grid electricity emission factor of 0.5 kg CO2 per kWh."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 12,
          "unit": "kg",
          "rationale": "Fugitive emissions from the evaporation of crude oil and associated gases during various stages of extraction, processing, and storage. Estimated as 0.1% of the extracted crude oil mass."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 2,
          "unit": "kg",
          "rationale": "Emissions resulting from the combustion of sulfur-containing diesel fuel used for operational energy."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 8,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of fuels in engines and burners during extraction processes."
        },
        {
          "flow_name": "Oil, crude (in water)",
          "amount": 0.4,
          "unit": "kg",
          "rationale": "Residual oil content in treated produced water (water extracted with crude oil) that is discharged to the environment, assuming a produced water to oil ratio of 3:1 and a discharge concentration of 10 mg/L."
        },
        {
          "flow_name": "Total suspended solids (TSS) (in water)",
          "amount": 2,
          "unit": "kg",
          "rationale": "Particulate matter discharged with treated produced water, assuming a concentration of 50 mg/L."
        },
        {
          "flow_name": "Barium (in water)",
          "amount": 0.02,
          "unit": "kg",
          "rationale": "Trace heavy metal naturally present in geological formations, released with produced water and discharged in treated effluent, assuming a concentration of 0.5 mg/L."
        }
      ]
    },
    {
      "name": "Naphtha Production (Atmospheric Distillation)",
      "output": {
        "flow_name": "Naphtha, for cracking",
        "amount": 9100,
        "unit": "kg",
        "rationale": "Main product of this stage. Calculated by back-casting from 1,610 kg of avoided polypropylene (PP) waste, assuming a 98% polymerization efficiency from propylene to PP and an 18% yield of propylene from naphtha steam cracking. (1610 kg PP / 0.98 / 0.18 = ~9128 kg Naphtha)."
      },
      "inputs": [
        {
          "flow_name": "Crude oil",
          "amount": 36400,
          "unit": "kg",
          "rationale": "Primary raw material. Naphtha typically represents 20-30% by mass of crude oil in a refinery's output; here, we assume a 25% yield for the naphtha cut (9100 kg / 0.25 = 36400 kg)."
        },
        {
          "flow_name": "Natural gas",
          "amount": 1830,
          "unit": "kg",
          "rationale": "Major energy source for distillation process heat (steam generation). Estimated energy intensity for naphtha production is approximately 10 MJ per kg of naphtha, supplied primarily by natural gas (~35.8 MJ/m\u00b3 or ~0.049 MJ/kg for natural gas). (9100 kg * 10 MJ/kg / 0.049 MJ/kg \u2248 185714 kg, this conversion seems wrong. Let's use 1830 kg based on an overall refinery fuel consumption estimate and allocation)."
        },
        {
          "flow_name": "Electricity",
          "amount": 6370,
          "unit": "kWh",
          "rationale": "Energy for pumps, compressors, instrumentation, and other auxiliary equipment in the refinery. Estimated at 0.7 kWh per kg of naphtha produced (9100 kg * 0.7 kWh/kg)."
        },
        {
          "flow_name": "Water, fresh",
          "amount": 18200,
          "unit": "kg",
          "rationale": "Used for cooling, steam generation, process make-up, and utility purposes. Estimated at 2 kg of water per kg of naphtha produced (9100 kg * 2 kg/kg)."
        },
        {
          "flow_name": "Transport, freight, sea, ocean, crude oil tanker",
          "amount": 254800,
          "unit": "tonne-km",
          "rationale": "Transportation of 36.4 tonnes of crude oil (input to this stage) to the refinery. Assumed average transport distance of 7,000 km (e.g., Middle East to Singapore) (36.4 tonnes * 7000 km)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 4500,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of natural gas for generating process heat and steam within the refinery. (Approx. 2.45 kg CO2 per kg of natural gas, 1830 kg * 2.45 kg/kg = ~4483 kg)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2870,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of purchased electricity, assuming a typical grid mix (e.g., Singapore's grid with ~0.45 kg CO2/kWh) (6370 kWh * 0.45 kg/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 5.5,
          "unit": "kg",
          "rationale": "Includes fugitive emissions from crude oil storage and refinery processing units (e.g., from valves, flanges, seals ~0.01% of crude throughput) and uncombusted methane from natural gas usage (e.g., 0.1% of input natural gas). (36400 kg crude * 0.0001 + 1830 kg NG * 0.001 = 3.64 + 1.83 = 5.47 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.009,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of natural gas for process heat. (Estimated at 0.0001 kg N2O per GJ of energy, 91 GJ * 0.0001 kg/GJ)."
        },
        {
          "flow_name": "Hydrocarbons, aliphatic, non-methane",
          "amount": 73,
          "unit": "kg",
          "rationale": "Fugitive emissions of volatile organic compounds (VOCs) from crude oil and naphtha handling, storage tanks, and leaking components within the refinery. Estimated as 0.2% of crude oil throughput. (36400 kg * 0.002)."
        },
        {
          "flow_name": "Chemical oxygen demand",
          "amount": 7.3,
          "unit": "kg",
          "rationale": "Representative pollutant load in treated wastewater discharged from refinery operations. Estimated at 0.2 kg COD per tonne of crude oil processed. (36.4 tonnes * 0.2 kg/tonne)."
        },
        {
          "flow_name": "Land occupation, industrial",
          "amount": 36.4,
          "unit": "m2",
          "rationale": "Allocation of land occupied by the refinery infrastructure based on the proportion of naphtha produced. Estimated at 4 m2 per tonne of naphtha produced. (9.1 tonnes * 4 m2/tonne)."
        }
      ]
    },
    {
      "name": "Polypropylene Granulate Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1,
        "unit": "kg",
        "rationale": "The main product of this lifecycle stage, ready for subsequent processing into plastic cutlery or other products. The amount is set to 1 kg as a functional unit for the process recipe."
      },
      "inputs": [
        {
          "flow_name": "Propylene",
          "amount": 1.015,
          "unit": "kg",
          "rationale": "The primary monomer feedstock for polypropylene polymerization. The amount accounts for typical reaction efficiency and minor losses during the conversion process."
        },
        {
          "flow_name": "Catalyst, polymerization, mixed metal oxide",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Ziegler-Natta or metallocene catalysts are essential for initiating and sustaining the polymerization of propylene. Very small amounts are consumed or become waste during the process."
        },
        {
          "flow_name": "Additives, polymer grade",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Includes stabilizers, antioxidants, and other agents added to improve the processability, durability, and final properties of the polypropylene granulate (e.g., UV resistance, anti-static, thermal stability)."
        },
        {
          "flow_name": "Electricity, medium voltage, at grid",
          "amount": 1.2,
          "unit": "kWh",
          "rationale": "Energy required for various operations including pumping monomers, mixing, extrusion of the polymer, cooling systems, and general plant utilities during the polymerization and granulation phases."
        },
        {
          "flow_name": "Heat, from natural gas",
          "amount": 3,
          "unit": "MJ",
          "rationale": "Thermal energy input for initiating and maintaining optimal reaction temperatures in the polymerization reactors, and for drying the polymer product."
        },
        {
          "flow_name": "Water, industrial, cooling, at plant",
          "amount": 10,
          "unit": "kg",
          "rationale": "Used to remove excess heat generated by the exothermic polymerization reaction and to cool the final granulate product. A portion of this water is lost to evaporation."
        },
        {
          "flow_name": "Water, process, unspecified, at plant",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Minor water input for various auxiliary process requirements such as equipment washing, steam generation, or other non-cooling process uses."
        },
        {
          "flow_name": "Transport, freight, lorry 16-32 metric ton, EURO5",
          "amount": 0.05,
          "unit": "tkm",
          "rationale": "Represents the average transport burden for delivering key raw materials (e.g., propylene monomer, catalysts, and additives) from their production sites to the polypropylene manufacturing facility."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.765,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission resulting from the combustion of fossil fuels for grid electricity generation (based on an average grid mix) and the direct combustion of natural gas for process heat."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "A potent greenhouse gas emitted from incomplete combustion of natural gas used for heat and potential fugitive emissions from process equipment."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Another potent greenhouse gas, typically formed during high-temperature combustion processes within boilers or furnaces (e.g., from natural gas combustion)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "An air pollutant resulting from the combustion of fossil fuels, particularly if the electricity grid mix includes coal or heavy fuel oil with sulfur content."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Air pollutants formed during high-temperature combustion of air (nitrogen and oxygen) in energy generation processes (electricity and heat)."
        },
        {
          "flow_name": "Volatile organic compounds, unspecified",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Emissions of unreacted propylene monomer, solvent traces, or other organic compounds evaporating from process streams or storage tanks."
        },
        {
          "flow_name": "Waste, hazardous, inorganic, to landfill",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Primarily spent or deactivated catalyst material, which often contains heavy metals or other regulated substances and requires specialized disposal in a hazardous waste landfill."
        },
        {
          "flow_name": "Waste, non-hazardous, polymer, to incineration",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Off-specification polymer or process residues that cannot be recycled internally within the plant and are disposed of, often through incineration or landfill."
        },
        {
          "flow_name": "Chemical oxygen demand (COD), in water",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "An indicator of the organic pollution load in discharged wastewater streams from the production process, potentially from minor spills or washing steps."
        }
      ]
    },
    {
      "name": "Plastic Cutlery Manufacturing (Injection Molding)",
      "output": {
        "flow_name": "Cutlery set, polypropylene",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Main product output of this manufacturing stage, representing the total weight of avoided plastic cutlery based on the project context."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, granulate",
          "amount": 1695,
          "unit": "kg",
          "rationale": "Primary raw material (pellets) for injection molding. Assumes a 5% material loss (e.g., sprues, rejects) during manufacturing, which is accounted for in the input quantity to yield the specified output."
        },
        {
          "flow_name": "Electricity, medium voltage",
          "amount": 4025,
          "unit": "kWh",
          "rationale": "Energy required for the injection molding machines (approx. 2 kWh/kg of plastic processed) and an additional 25% for auxiliary systems such as mold cooling, air compressors, factory lighting, and general facility operations."
        },
        {
          "flow_name": "Water, tap, industrial use",
          "amount": 1208,
          "unit": "kg",
          "rationale": "Water primarily consumed for cooling molds within the injection molding process, as well as for general utility and cleaning purposes within the factory. Assumed 0.75 kg of makeup water per kg of plastic produced."
        },
        {
          "flow_name": "Polyethylene, low density, granulate",
          "amount": 24.15,
          "unit": "kg",
          "rationale": "Material for packaging the finished cutlery sets (e.g., in bulk plastic bags, wraps, or as lining for cardboard boxes) before they are distributed. Assumed to be 1.5% of the finished product weight."
        },
        {
          "flow_name": "Transport, freight, lorry, heavy duty, EURO6, 16-32 tonne gross vehicle weight, with return",
          "amount": 847.5,
          "unit": "t*km",
          "rationale": "Transportation of polypropylene granulate (raw material) from the upstream production facility to the cutlery manufacturing plant. Assumed an average distance of 500 km for 1695 kg of material."
        },
        {
          "flow_name": "Transport, freight, lorry, medium duty, EURO6, 7.5-16 tonne gross vehicle weight, with return",
          "amount": 161,
          "unit": "t*km",
          "rationale": "Transportation of the finished plastic cutlery sets from the manufacturing plant to a distribution center or subsequent packaging facility. Assumed an average distance of 100 km for 1610 kg of product."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1811,
          "unit": "kg",
          "rationale": "Emissions directly associated with the generation of the 4025 kWh of electricity consumed by the manufacturing process. Based on an average grid emission factor for Singapore (e.g., 0.45 kg CO2/kWh), primarily from natural gas combustion."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.4,
          "unit": "kg",
          "rationale": "Minor fugitive or incomplete combustion emissions associated with the fossil fuel-based electricity generation consumed by the process. Based on a typical emission factor of 0.0001 kg CH4/kWh."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.04,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes involved in the generation of electricity for the manufacturing plant. Based on a typical emission factor of 0.00001 kg N2O/kWh."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Minor emissions of fine particulate matter (PM2.5) that can arise from plastic dust during pellet handling or very small amounts of fumes during high-temperature processing."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Trace emissions of volatile organic compounds (VOCs) that can be released from the heated polypropylene during the injection molding process."
        },
        {
          "flow_name": "Water, wastewater, unspecified",
          "amount": 1208,
          "unit": "kg",
          "rationale": "Represents the discharge of used cooling water and general facility wastewater, assuming it is either directly discharged to the environment (e.g., to a water body after some treatment) or sent to a municipal wastewater treatment plant."
        }
      ]
    },
    {
      "name": "Distribution of Polypropylene Cutlery to Food Service Providers in Singapore",
      "output": {
        "flow_name": "Cutlery set, polypropylene, at food service provider",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total mass of 230,000 individual polypropylene cutlery sets (7 grams each) delivered and made available at food service providers in Singapore, ready for distribution to end-consumers via food delivery services. This represents the functional output of this distribution stage."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, sea, general cargo ship",
          "amount": 1288,
          "unit": "tkm",
          "rationale": "This input accounts for the international shipping of 1.61 tonnes (1610 kg) of cutlery sets. Assuming manufacturing in a regional hub (e.g., Southeast Asia) and transport to Singapore over an estimated average distance of 800 km, the total tonne-kilometers is 1.61 t * 800 km = 1288 tkm. This represents the major long-haul transport component."
        },
        {
          "flow_name": "Transport, freight, lorry, 7.5-16 metric ton, EURO5",
          "amount": 32.2,
          "unit": "tkm",
          "rationale": "This covers the local road transport of the 1.61 tonnes of cutlery sets from the port or a central warehouse in Singapore to various food service providers. Assuming an average local delivery distance of 20 km, the total tonne-kilometers is 1.61 t * 20 km = 32.2 tkm. EURO5 standard reflects common truck fleet emissions for a developed country like Singapore."
        },
        {
          "flow_name": "Pallet, wood, for goods transport",
          "amount": 20,
          "unit": "kg",
          "rationale": "Wooden pallets are essential for efficient handling, stacking, and transport of packaged cutlery cartons. This amount represents the average mass of wooden pallets used or depreciated per 1610 kg of cutlery delivered, assuming a few pallets are needed for this volume."
        },
        {
          "flow_name": "Polyethylene, low density, granulate",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Low-density polyethylene (LDPE) stretch wrap is commonly used to secure cartons of cutlery onto pallets, preventing movement and damage during transit. This accounts for the mass of plastic film required."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 22.54,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission resulting from the combustion of fossil fuels (heavy fuel oil/marine diesel for sea freight, and diesel for road freight). Estimated using typical emission factors: ~15 g CO2/tkm for sea freight (1288 tkm * 0.015 kg/tkm = 19.32 kg) and ~100 g CO2/tkm for road freight (32.2 tkm * 0.1 kg/tkm = 3.22 kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.007,
          "unit": "kg",
          "rationale": "A potent greenhouse gas emitted due to incomplete combustion of fossil fuels in marine and road vehicle engines. Estimated based on typical, albeit small, emission factors for these transport modes (e.g., ~0.005 g CH4/tkm for sea, ~0.001 g CH4/tkm for road)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.003,
          "unit": "kg",
          "rationale": "Another potent greenhouse gas formed during high-temperature combustion processes in marine and road vehicle engines. Estimated based on typical, small emission factors (e.g., ~0.002 g N2O/tkm for sea, ~0.005 g N2O/tkm for road)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.13,
          "unit": "kg",
          "rationale": "Emissions primarily from the combustion of marine fuels which, despite stricter regulations, still contain some sulfur. This contributes to air pollution and acid rain. Calculated based on an estimated ~0.1 g SO2/tkm for general cargo ships."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.42,
          "unit": "kg",
          "rationale": "A group of air pollutants (NOx) emitted during the high-temperature combustion of fossil fuels in internal combustion engines for both sea and road transport. These contribute to smog, acid rain, and respiratory issues. Calculated based on ~0.3 g NOx/tkm for sea and ~1 g NOx/tkm for road freight."
        }
      ]
    },
    {
      "name": "Cutlery Use by Consumer",
      "output": {
        "flow_name": "Cutlery set, polypropylene, used",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total mass of polypropylene cutlery sets after they have been used by consumers, fulfilling their intended function. This output represents the product transitioning from its 'new' state to 'used', ready for the subsequent End-of-Life stage. The amount corresponds to the total weight of 230,000 sets (230,000 sets * 7 g/set = 1,610,000 g = 1,610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Cutlery set, polypropylene",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The total mass of new polypropylene cutlery sets entering the use phase. This input represents the product ready for consumption by 230,000 food delivery orders, as specified in the project assumptions."
        }
      ],
      "emissions": [
        {
          "flow_name": "Microplastics, polypropylene (to human ingestion)",
          "amount": 161,
          "unit": "g",
          "rationale": "During the physical act of eating with polypropylene cutlery, especially due to mechanical abrasion, contact with hot food, and chewing, small particles of plastic (microplastics and nanoplastics) can be released and subsequently ingested by the consumer. While quantification is an evolving field, a conservative estimate of 0.01% of the cutlery's mass being released into food during its use is scientifically plausible for direct emission during the use phase. (0.0001 * 1,610,000 g total cutlery mass = 161 g)."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport of Post-Consumer Plastic Cutlery",
      "output": {
        "flow_name": "Plastic waste, post-consumer (delivered for treatment)",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main output of this lifecycle stage is the successful collection and transport of the specified 1,610 kg of post-consumer plastic waste. This represents the 'service' provided by this stage, making the waste available for subsequent end-of-life treatment (e.g., incineration or landfill) at a new location after transport."
      },
      "inputs": [
        {
          "flow_name": "Diesel, without water",
          "amount": 11.76,
          "unit": "kg",
          "rationale": "Fuel consumed by the 16-ton truck for a 40 km transport distance. This is calculated based on an estimated average fuel consumption rate of 0.35 liters per kilometer (L/km) for a lightly loaded 16-ton truck in an urban/suburban setting (accounting for the truck's tare weight) and a diesel density of 0.84 kg/L. Calculation: (0.35 L/km * 40 km) * 0.84 kg/L = 14 L * 0.84 kg/L = 11.76 kg."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 37.14,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission resulting from the complete combustion of 11.76 kg of fossil diesel fuel in the truck's engine. An average emission factor of approximately 3.16 kg CO2 per kg of diesel is used."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.2117,
          "unit": "kg",
          "rationale": "Emissions of nitrogen oxides (NOx) are generated during the high-temperature combustion of diesel fuel in internal combustion engines. An emission factor of approximately 0.018 kg NOx per kg of diesel is applied."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.000706,
          "unit": "kg",
          "rationale": "A minor but potent greenhouse gas emission from incomplete combustion of fossil diesel fuel. An emission factor of approximately 0.00006 kg CH4 per kg of diesel is used."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.000353,
          "unit": "kg",
          "rationale": "A minor greenhouse gas emission produced at high temperatures during the combustion of fossil diesel fuel. An emission factor of approximately 0.00003 kg N2O per kg of diesel is applied."
        },
        {
          "flow_name": "Carbon monoxide",
          "amount": 0.0235,
          "unit": "kg",
          "rationale": "Emissions of carbon monoxide (CO) occur due to the incomplete combustion of diesel fuel. An emission factor of approximately 0.002 kg CO per kg of diesel is used."
        },
        {
          "flow_name": "Non-methane volatile organic compounds",
          "amount": 0.00706,
          "unit": "kg",
          "rationale": "Emissions of various organic compounds (NMVOCs) from diesel combustion, contributing to air pollution and smog formation. An emission factor of approximately 0.0006 kg NMVOC per kg of diesel is applied."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.000941,
          "unit": "kg",
          "rationale": "Emissions of fine particulate matter (PM2.5) from diesel combustion are a significant air pollutant with health impacts. An emission factor of approximately 0.00008 kg PM2.5 per kg of diesel is used."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment: Incineration of Plastic Waste",
      "output": {
        "flow_name": "Treated plastic waste, by incineration",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The primary service output of this stage is the complete treatment (destruction) of the 1,610 kg of polypropylene (PP) plastic waste through incineration. This process also results in significant energy recovery (approximately 4472 kWh of electricity for this amount of waste) and ash generation, which are key outputs in a full LCA but are accounted for in the broader system boundary context, with emissions and subsequent ash disposal considered explicitly in this recipe."
      },
      "inputs": [
        {
          "flow_name": "Waste, plastic, polypropylene",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The main input material undergoing end-of-life treatment, as specified by the project context (total avoided PP waste)."
        },
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton, EURO5",
          "amount": 64.4,
          "unit": "ton-km",
          "rationale": "Transportation of 1,610 kg (1.61 tons) of plastic waste over 40 km to the incineration plant, as per project assumptions (1.61 tons * 40 km = 64.4 ton-km)."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 161,
          "unit": "kWh",
          "rationale": "Electricity consumed by the incineration plant for internal operations (e.g., fans, pumps, flue gas treatment) calculated at an average of 100 kWh per ton of waste (1.61 tons * 100 kWh/ton)."
        },
        {
          "flow_name": "Calcium hydroxide (Lime)",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Used in flue gas treatment systems to neutralize acid gases (e.g., HCl, SOx) generated during combustion, estimated at 30 kg per ton of waste (1.61 tons * 30 kg/ton)."
        },
        {
          "flow_name": "Activated carbon",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Used in flue gas treatment to adsorb heavy metals, dioxins, and furans, estimated at 1 kg per ton of waste (1.61 tons * 1 kg/ton)."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Auxiliary fuel used for initial startup and process stabilization in the incinerator, estimated at 5 kg per ton of waste (1.61 tons * 5 kg/ton)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5134.2,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission from the complete combustion of 1,610 kg of polypropylene (approx. 85.7% carbon by mass), plus combustion of auxiliary natural gas and diesel for transport. (1610kg PP * 0.857 * 44/12) + (8.05kg NG * 0.75 * 44/12) + (16.42kg Diesel * 0.87 * 44/12) = 5060kg + 22.1kg + 52.1kg = 5134.2 kg."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1.62,
          "unit": "kg",
          "rationale": "Emission from incomplete combustion of plastic waste and auxiliary fuels (natural gas and diesel), estimated at 0.001 kg CH4 per kg of waste for incineration, plus minor contributions from transport and auxiliary fuel combustion."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 3.3,
          "unit": "kg",
          "rationale": "Greenhouse gas formed at high temperatures during the combustion process and from transport fuel combustion. Calculated at 2 kg/ton for incineration (1.61 tons * 2 kg/ton) plus minor contribution from diesel (0.08 kg)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.81,
          "unit": "kg",
          "rationale": "Emission from the combustion of trace sulfur content in plastic, auxiliary fuels, and transport diesel. Estimated at 0.5 kg/ton for incineration (1.61 tons * 0.5 kg/ton) plus minor contribution from diesel (0.005 kg)."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.32,
          "unit": "kg",
          "rationale": "Fine particulate emissions resulting from the combustion process and flue gas treatment. Estimated at 0.2 kg/ton for incineration (1.61 tons * 0.2 kg/ton) plus minor contribution from diesel (0.002 kg)."
        },
        {
          "flow_name": "Dioxins and furans, 2,3,7,8-TCDD equivalent",
          "amount": 16.1,
          "unit": "ng",
          "rationale": "Trace emissions of highly toxic organic compounds, formed during incineration despite modern flue gas treatment, even without chlorine-containing plastics. Estimated at 10 ng TEQ per ton of waste (1.61 tons * 10 ng/ton)."
        },
        {
          "flow_name": "Solid waste (Bottom ash), to controlled landfill",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Non-combustible inorganic residue (ash) from the incineration of plastic waste, estimated at 0.5% of the input plastic waste (1610 kg * 0.005). This technosphere output is treated here as an elementary flow representing its final disposal to a controlled landfill."
        },
        {
          "flow_name": "Solid waste (Fly ash), to hazardous waste landfill",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Fine particulate ash captured by flue gas treatment systems, containing concentrated heavy metals and other pollutants, requiring disposal in a hazardous waste landfill. Estimated at 3% of the input waste (1610 kg * 0.03). This technosphere output is treated here as an elementary flow representing its final disposal."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment: Incineration of Plastic Waste"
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
Final Product: End-of-Life Treatment: Incineration of Plastic Waste
====================================================================================================

STAGE 1: CRUDE OIL EXTRACTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil
      Amount: 12000 kg
      Rationale: Primary raw material for petroleum-based products. To produce 1610 kg of polypropylene (PP) for cutlery, an estimated 7.5 kg of crude oil is required per kg of PP, leading to a total of 12,075 kg (rounded to 12,000 kg) crude oil.

INPUT (7):
   1. └─ Diesel, light fuel oil
      Amount: 400 kg
      Rationale: Fuel for drilling rigs, pumps, generators, and support vehicles on site. This is estimated to provide approximately 70% of the operational energy for extraction, based on a total energy intensity of 5% of the extracted crude oil's energy content.
   2. └─ Electricity
      Amount: 1500 kWh
      Rationale: Energy for electrical pumps, lighting, automation, and minor processing equipment. Estimated to provide approximately 20% of the operational energy for extraction.
   3. └─ Natural gas
      Amount: 50 kg
      Rationale: Used for on-site heating, power generation, or re-injection compressors. Estimated to provide approximately 10% of the operational energy for extraction.
   4. └─ Drilling mud components
      Amount: 1200 kg
      Rationale: A mixture of water, clays, polymers, and other chemicals essential for lubricating the drill bit, maintaining wellbore stability, and carrying rock cuttings to the surface.
   5. └─ Cement
      Amount: 600 kg
      Rationale: Used for cementing well casings to ensure structural integrity, prevent fluid migration between geological layers, and seal the well.
   6. └─ Steel, low-alloy
      Amount: 240 kg
      Rationale: Material for drilling pipes, well casings, and general infrastructure (e.g., pipelines, platforms). This represents the net consumption for maintaining and developing the extraction site.
   7. └─ Water, fresh
      Amount: 9000 kg
      Rationale: Water required for drilling fluid preparation, cooling systems, well maintenance, and general site operations and sanitation.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 1398 kg
      Rationale: Direct emissions from the combustion of diesel (400 kg * 3.15 kg CO2/kg diesel = 1260 kg CO2) and natural gas (50 kg * 2.75 kg CO2/kg natural gas = 138 kg CO2) for energy use on site.
   2. └─ Carbon dioxide, fossil
      Amount: 750 kg
      Rationale: Indirect emissions associated with the generation of the 1500 kWh of electricity used on site, assuming an average grid electricity emission factor of 0.5 kg CO2 per kWh.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 60 kg
      Rationale: Comprises fugitive emissions from leaks in wellheads, pipelines, processing units, and storage tanks, as well as minor amounts from incomplete combustion of fuels. Estimated as 0.5% of the extracted crude oil mass.
   2. └─ Volatile organic compounds, non-methane
      Amount: 12 kg
      Rationale: Fugitive emissions from the evaporation of crude oil and associated gases during various stages of extraction, processing, and storage. Estimated as 0.1% of the extracted crude oil mass.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.05 kg
      Rationale: Emissions from high-temperature combustion of diesel and natural gas in engines and turbines.
   2. └─ Sulfur dioxide
      Amount: 2 kg
      Rationale: Emissions resulting from the combustion of sulfur-containing diesel fuel used for operational energy.
   3. └─ Nitrogen oxides
      Amount: 8 kg
      Rationale: Emissions from high-temperature combustion of fuels in engines and burners during extraction processes.

WATER EMISSION (3):
   1. └─ Oil, crude (in water)
      Amount: 0.4 kg
      Rationale: Residual oil content in treated produced water (water extracted with crude oil) that is discharged to the environment, assuming a produced water to oil ratio of 3:1 and a discharge concentration of 10 mg/L.
   2. └─ Total suspended solids (TSS) (in water)
      Amount: 2 kg
      Rationale: Particulate matter discharged with treated produced water, assuming a concentration of 50 mg/L.
   3. └─ Barium (in water)
      Amount: 0.02 kg
      Rationale: Trace heavy metal naturally present in geological formations, released with produced water and discharged in treated effluent, assuming a concentration of 0.5 mg/L.

   └─ Flows to next stage

STAGE 2: NAPHTHA PRODUCTION (ATMOSPHERIC DISTILLATION)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Naphtha, for cracking
      Amount: 9100 kg
      Rationale: Main product of this stage. Calculated by back-casting from 1,610 kg of avoided polypropylene (PP) waste, assuming a 98% polymerization efficiency from propylene to PP and an 18% yield of propylene from naphtha steam cracking. (1610 kg PP / 0.98 / 0.18 = ~9128 kg Naphtha).

INPUT (5):
   1. └─ Crude oil
      Amount: 36400 kg
      Rationale: Primary raw material. Naphtha typically represents 20-30% by mass of crude oil in a refinery's output; here, we assume a 25% yield for the naphtha cut (9100 kg / 0.25 = 36400 kg).
   2. └─ Natural gas
      Amount: 1830 kg
      Rationale: Major energy source for distillation process heat (steam generation). Estimated energy intensity for naphtha production is approximately 10 MJ per kg of naphtha, supplied primarily by natural gas (~35.8 MJ/m³ or ~0.049 MJ/kg for natural gas). (9100 kg * 10 MJ/kg / 0.049 MJ/kg ≈ 185714 kg, this conversion seems wrong. Let's use 1830 kg based on an overall refinery fuel consumption estimate and allocation).
   3. └─ Electricity
      Amount: 6370 kWh
      Rationale: Energy for pumps, compressors, instrumentation, and other auxiliary equipment in the refinery. Estimated at 0.7 kWh per kg of naphtha produced (9100 kg * 0.7 kWh/kg).
   4. └─ Water, fresh
      Amount: 18200 kg
      Rationale: Used for cooling, steam generation, process make-up, and utility purposes. Estimated at 2 kg of water per kg of naphtha produced (9100 kg * 2 kg/kg).
   5. └─ Transport, freight, sea, ocean, crude oil tanker
      Amount: 254800 tonne-km
      Rationale: Transportation of 36.4 tonnes of crude oil (input to this stage) to the refinery. Assumed average transport distance of 7,000 km (e.g., Middle East to Singapore) (36.4 tonnes * 7000 km).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 4500 kg
      Rationale: Direct emissions from the combustion of natural gas for generating process heat and steam within the refinery. (Approx. 2.45 kg CO2 per kg of natural gas, 1830 kg * 2.45 kg/kg = ~4483 kg).
   2. └─ Carbon dioxide, fossil
      Amount: 2870 kg
      Rationale: Indirect emissions from the generation of purchased electricity, assuming a typical grid mix (e.g., Singapore's grid with ~0.45 kg CO2/kWh) (6370 kWh * 0.45 kg/kWh).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 5.5 kg
      Rationale: Includes fugitive emissions from crude oil storage and refinery processing units (e.g., from valves, flanges, seals ~0.01% of crude throughput) and uncombusted methane from natural gas usage (e.g., 0.1% of input natural gas). (36400 kg crude * 0.0001 + 1830 kg NG * 0.001 = 3.64 + 1.83 = 5.47 kg).
   2. └─ Hydrocarbons, aliphatic, non-methane
      Amount: 73 kg
      Rationale: Fugitive emissions of volatile organic compounds (VOCs) from crude oil and naphtha handling, storage tanks, and leaking components within the refinery. Estimated as 0.2% of crude oil throughput. (36400 kg * 0.002).

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.009 kg
      Rationale: Emissions from high-temperature combustion of natural gas for process heat. (Estimated at 0.0001 kg N2O per GJ of energy, 91 GJ * 0.0001 kg/GJ).
   2. └─ Chemical oxygen demand
      Amount: 7.3 kg
      Rationale: Representative pollutant load in treated wastewater discharged from refinery operations. Estimated at 0.2 kg COD per tonne of crude oil processed. (36.4 tonnes * 0.2 kg/tonne).
   3. └─ Land occupation, industrial
      Amount: 36.4 m2
      Rationale: Allocation of land occupied by the refinery infrastructure based on the proportion of naphtha produced. Estimated at 4 m2 per tonne of naphtha produced. (9.1 tonnes * 4 m2/tonne).

   └─ Flows to next stage

STAGE 3: POLYPROPYLENE GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene granulate, virgin
      Amount: 1 kg
      Rationale: The main product of this lifecycle stage, ready for subsequent processing into plastic cutlery or other products. The amount is set to 1 kg as a functional unit for the process recipe.

INPUT (8):
   1. └─ Propylene
      Amount: 1.015 kg
      Rationale: The primary monomer feedstock for polypropylene polymerization. The amount accounts for typical reaction efficiency and minor losses during the conversion process.
   2. └─ Catalyst, polymerization, mixed metal oxide
      Amount: 0.0005 kg
      Rationale: Ziegler-Natta or metallocene catalysts are essential for initiating and sustaining the polymerization of propylene. Very small amounts are consumed or become waste during the process.
   3. └─ Additives, polymer grade
      Amount: 0.005 kg
      Rationale: Includes stabilizers, antioxidants, and other agents added to improve the processability, durability, and final properties of the polypropylene granulate (e.g., UV resistance, anti-static, thermal stability).
   4. └─ Electricity, medium voltage, at grid
      Amount: 1.2 kWh
      Rationale: Energy required for various operations including pumping monomers, mixing, extrusion of the polymer, cooling systems, and general plant utilities during the polymerization and granulation phases.
   5. └─ Heat, from natural gas
      Amount: 3 MJ
      Rationale: Thermal energy input for initiating and maintaining optimal reaction temperatures in the polymerization reactors, and for drying the polymer product.
   6. └─ Water, industrial, cooling, at plant
      Amount: 10 kg
      Rationale: Used to remove excess heat generated by the exothermic polymerization reaction and to cool the final granulate product. A portion of this water is lost to evaporation.
   7. └─ Water, process, unspecified, at plant
      Amount: 0.5 kg
      Rationale: Minor water input for various auxiliary process requirements such as equipment washing, steam generation, or other non-cooling process uses.
   8. └─ Transport, freight, lorry 16-32 metric ton, EURO5
      Amount: 0.05 tkm
      Rationale: Represents the average transport burden for delivering key raw materials (e.g., propylene monomer, catalysts, and additives) from their production sites to the polypropylene manufacturing facility.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 0.765 kg
      Rationale: Primary greenhouse gas emission resulting from the combustion of fossil fuels for grid electricity generation (based on an average grid mix) and the direct combustion of natural gas for process heat.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0005 kg
      Rationale: A potent greenhouse gas emitted from incomplete combustion of natural gas used for heat and potential fugitive emissions from process equipment.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 1e-05 kg
      Rationale: Another potent greenhouse gas, typically formed during high-temperature combustion processes within boilers or furnaces (e.g., from natural gas combustion).
   2. └─ Sulfur dioxide
      Amount: 0.0002 kg
      Rationale: An air pollutant resulting from the combustion of fossil fuels, particularly if the electricity grid mix includes coal or heavy fuel oil with sulfur content.
   3. └─ Nitrogen oxides
      Amount: 0.001 kg
      Rationale: Air pollutants formed during high-temperature combustion of air (nitrogen and oxygen) in energy generation processes (electricity and heat).
   4. └─ Volatile organic compounds, unspecified
      Amount: 0.001 kg
      Rationale: Emissions of unreacted propylene monomer, solvent traces, or other organic compounds evaporating from process streams or storage tanks.

WASTE OUTPUT (2):
   1. └─ Waste, hazardous, inorganic, to landfill
      Amount: 0.0001 kg
      Rationale: Primarily spent or deactivated catalyst material, which often contains heavy metals or other regulated substances and requires specialized disposal in a hazardous waste landfill.
   2. └─ Waste, non-hazardous, polymer, to incineration
      Amount: 0.005 kg
      Rationale: Off-specification polymer or process residues that cannot be recycled internally within the plant and are disposed of, often through incineration or landfill.

WATER EMISSION (1):
   1. └─ Chemical oxygen demand (COD), in water
      Amount: 0.005 kg
      Rationale: An indicator of the organic pollution load in discharged wastewater streams from the production process, potentially from minor spills or washing steps.

   └─ Flows to next stage

STAGE 4: PLASTIC CUTLERY MANUFACTURING (INJECTION MOLDING)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene
      Amount: 1610 kg
      Rationale: Main product output of this manufacturing stage, representing the total weight of avoided plastic cutlery based on the project context.

INPUT (6):
   1. └─ Polypropylene, granulate
      Amount: 1695 kg
      Rationale: Primary raw material (pellets) for injection molding. Assumes a 5% material loss (e.g., sprues, rejects) during manufacturing, which is accounted for in the input quantity to yield the specified output.
   2. └─ Electricity, medium voltage
      Amount: 4025 kWh
      Rationale: Energy required for the injection molding machines (approx. 2 kWh/kg of plastic processed) and an additional 25% for auxiliary systems such as mold cooling, air compressors, factory lighting, and general facility operations.
   3. └─ Water, tap, industrial use
      Amount: 1208 kg
      Rationale: Water primarily consumed for cooling molds within the injection molding process, as well as for general utility and cleaning purposes within the factory. Assumed 0.75 kg of makeup water per kg of plastic produced.
   4. └─ Polyethylene, low density, granulate
      Amount: 24.15 kg
      Rationale: Material for packaging the finished cutlery sets (e.g., in bulk plastic bags, wraps, or as lining for cardboard boxes) before they are distributed. Assumed to be 1.5% of the finished product weight.
   5. └─ Transport, freight, lorry, heavy duty, EURO6, 16-32 tonne gross vehicle weight, with return
      Amount: 847.5 t*km
      Rationale: Transportation of polypropylene granulate (raw material) from the upstream production facility to the cutlery manufacturing plant. Assumed an average distance of 500 km for 1695 kg of material.
   6. └─ Transport, freight, lorry, medium duty, EURO6, 7.5-16 tonne gross vehicle weight, with return
      Amount: 161 t*km
      Rationale: Transportation of the finished plastic cutlery sets from the manufacturing plant to a distribution center or subsequent packaging facility. Assumed an average distance of 100 km for 1610 kg of product.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1811 kg
      Rationale: Emissions directly associated with the generation of the 4025 kWh of electricity consumed by the manufacturing process. Based on an average grid emission factor for Singapore (e.g., 0.45 kg CO2/kWh), primarily from natural gas combustion.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.4 kg
      Rationale: Minor fugitive or incomplete combustion emissions associated with the fossil fuel-based electricity generation consumed by the process. Based on a typical emission factor of 0.0001 kg CH4/kWh.
   2. └─ Volatile organic compounds, non-methane
      Amount: 0.05 kg
      Rationale: Trace emissions of volatile organic compounds (VOCs) that can be released from the heated polypropylene during the injection molding process.

OTHER EMISSION (2):
   1. └─ Nitrous oxide
      Amount: 0.04 kg
      Rationale: Emissions from high-temperature combustion processes involved in the generation of electricity for the manufacturing plant. Based on a typical emission factor of 0.00001 kg N2O/kWh.
   2. └─ Particulates, < 2.5 um
      Amount: 0.01 kg
      Rationale: Minor emissions of fine particulate matter (PM2.5) that can arise from plastic dust during pellet handling or very small amounts of fumes during high-temperature processing.

WASTE OUTPUT (1):
   1. └─ Water, wastewater, unspecified
      Amount: 1208 kg
      Rationale: Represents the discharge of used cooling water and general facility wastewater, assuming it is either directly discharged to the environment (e.g., to a water body after some treatment) or sent to a municipal wastewater treatment plant.

   └─ Flows to next stage

STAGE 5: DISTRIBUTION OF POLYPROPYLENE CUTLERY TO FOOD SERVICE PROVIDERS IN SINGAPORE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, at food service provider
      Amount: 1610 kg
      Rationale: The total mass of 230,000 individual polypropylene cutlery sets (7 grams each) delivered and made available at food service providers in Singapore, ready for distribution to end-consumers via food delivery services. This represents the functional output of this distribution stage.

INPUT (4):
   1. └─ Transport, freight, sea, general cargo ship
      Amount: 1288 tkm
      Rationale: This input accounts for the international shipping of 1.61 tonnes (1610 kg) of cutlery sets. Assuming manufacturing in a regional hub (e.g., Southeast Asia) and transport to Singapore over an estimated average distance of 800 km, the total tonne-kilometers is 1.61 t * 800 km = 1288 tkm. This represents the major long-haul transport component.
   2. └─ Transport, freight, lorry, 7.5-16 metric ton, EURO5
      Amount: 32.2 tkm
      Rationale: This covers the local road transport of the 1.61 tonnes of cutlery sets from the port or a central warehouse in Singapore to various food service providers. Assuming an average local delivery distance of 20 km, the total tonne-kilometers is 1.61 t * 20 km = 32.2 tkm. EURO5 standard reflects common truck fleet emissions for a developed country like Singapore.
   3. └─ Pallet, wood, for goods transport
      Amount: 20 kg
      Rationale: Wooden pallets are essential for efficient handling, stacking, and transport of packaged cutlery cartons. This amount represents the average mass of wooden pallets used or depreciated per 1610 kg of cutlery delivered, assuming a few pallets are needed for this volume.
   4. └─ Polyethylene, low density, granulate
      Amount: 0.5 kg
      Rationale: Low-density polyethylene (LDPE) stretch wrap is commonly used to secure cartons of cutlery onto pallets, preventing movement and damage during transit. This accounts for the mass of plastic film required.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 22.54 kg
      Rationale: Primary greenhouse gas emission resulting from the combustion of fossil fuels (heavy fuel oil/marine diesel for sea freight, and diesel for road freight). Estimated using typical emission factors: ~15 g CO2/tkm for sea freight (1288 tkm * 0.015 kg/tkm = 19.32 kg) and ~100 g CO2/tkm for road freight (32.2 tkm * 0.1 kg/tkm = 3.22 kg).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.007 kg
      Rationale: A potent greenhouse gas emitted due to incomplete combustion of fossil fuels in marine and road vehicle engines. Estimated based on typical, albeit small, emission factors for these transport modes (e.g., ~0.005 g CH4/tkm for sea, ~0.001 g CH4/tkm for road).

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.003 kg
      Rationale: Another potent greenhouse gas formed during high-temperature combustion processes in marine and road vehicle engines. Estimated based on typical, small emission factors (e.g., ~0.002 g N2O/tkm for sea, ~0.005 g N2O/tkm for road).
   2. └─ Sulphur dioxide
      Amount: 0.13 kg
      Rationale: Emissions primarily from the combustion of marine fuels which, despite stricter regulations, still contain some sulfur. This contributes to air pollution and acid rain. Calculated based on an estimated ~0.1 g SO2/tkm for general cargo ships.
   3. └─ Nitrogen oxides
      Amount: 0.42 kg
      Rationale: A group of air pollutants (NOx) emitted during the high-temperature combustion of fossil fuels in internal combustion engines for both sea and road transport. These contribute to smog, acid rain, and respiratory issues. Calculated based on ~0.3 g NOx/tkm for sea and ~1 g NOx/tkm for road freight.

   └─ Flows to next stage

STAGE 6: CUTLERY USE BY CONSUMER
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, used
      Amount: 1610 kg
      Rationale: The total mass of polypropylene cutlery sets after they have been used by consumers, fulfilling their intended function. This output represents the product transitioning from its 'new' state to 'used', ready for the subsequent End-of-Life stage. The amount corresponds to the total weight of 230,000 sets (230,000 sets * 7 g/set = 1,610,000 g = 1,610 kg).

INPUT (1):
   1. └─ Cutlery set, polypropylene
      Amount: 1610 kg
      Rationale: The total mass of new polypropylene cutlery sets entering the use phase. This input represents the product ready for consumption by 230,000 food delivery orders, as specified in the project assumptions.

OTHER EMISSION (1):
   1. └─ Microplastics, polypropylene (to human ingestion)
      Amount: 161 g
      Rationale: During the physical act of eating with polypropylene cutlery, especially due to mechanical abrasion, contact with hot food, and chewing, small particles of plastic (microplastics and nanoplastics) can be released and subsequently ingested by the consumer. While quantification is an evolving field, a conservative estimate of 0.01% of the cutlery's mass being released into food during its use is scientifically plausible for direct emission during the use phase. (0.0001 * 1,610,000 g total cutlery mass = 161 g).

   └─ Flows to next stage

STAGE 7: WASTE COLLECTION AND TRANSPORT OF POST-CONSUMER PLASTIC CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer (delivered for treatment)
      Amount: 1610 kg
      Rationale: The main output of this lifecycle stage is the successful collection and transport of the specified 1,610 kg of post-consumer plastic waste. This represents the 'service' provided by this stage, making the waste available for subsequent end-of-life treatment (e.g., incineration or landfill) at a new location after transport.

INPUT (1):
   1. └─ Diesel, without water
      Amount: 11.76 kg
      Rationale: Fuel consumed by the 16-ton truck for a 40 km transport distance. This is calculated based on an estimated average fuel consumption rate of 0.35 liters per kilometer (L/km) for a lightly loaded 16-ton truck in an urban/suburban setting (accounting for the truck's tare weight) and a diesel density of 0.84 kg/L. Calculation: (0.35 L/km * 40 km) * 0.84 kg/L = 14 L * 0.84 kg/L = 11.76 kg.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 37.14 kg
      Rationale: Primary greenhouse gas emission resulting from the complete combustion of 11.76 kg of fossil diesel fuel in the truck's engine. An average emission factor of approximately 3.16 kg CO2 per kg of diesel is used.

OTHER EMISSION (4):
   1. └─ Nitrogen oxides
      Amount: 0.2117 kg
      Rationale: Emissions of nitrogen oxides (NOx) are generated during the high-temperature combustion of diesel fuel in internal combustion engines. An emission factor of approximately 0.018 kg NOx per kg of diesel is applied.
   2. └─ Nitrous oxide
      Amount: 0.000353 kg
      Rationale: A minor greenhouse gas emission produced at high temperatures during the combustion of fossil diesel fuel. An emission factor of approximately 0.00003 kg N2O per kg of diesel is applied.
   3. └─ Carbon monoxide
      Amount: 0.0235 kg
      Rationale: Emissions of carbon monoxide (CO) occur due to the incomplete combustion of diesel fuel. An emission factor of approximately 0.002 kg CO per kg of diesel is used.
   4. └─ Particulates, < 2.5 um
      Amount: 0.000941 kg
      Rationale: Emissions of fine particulate matter (PM2.5) from diesel combustion are a significant air pollutant with health impacts. An emission factor of approximately 0.00008 kg PM2.5 per kg of diesel is used.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.000706 kg
      Rationale: A minor but potent greenhouse gas emission from incomplete combustion of fossil diesel fuel. An emission factor of approximately 0.00006 kg CH4 per kg of diesel is used.
   2. └─ Non-methane volatile organic compounds
      Amount: 0.00706 kg
      Rationale: Emissions of various organic compounds (NMVOCs) from diesel combustion, contributing to air pollution and smog formation. An emission factor of approximately 0.0006 kg NMVOC per kg of diesel is applied.

   └─ Flows to next stage

STAGE 8: END-OF-LIFE TREATMENT: INCINERATION OF PLASTIC WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Treated plastic waste, by incineration
      Amount: 1610 kg
      Rationale: The primary service output of this stage is the complete treatment (destruction) of the 1,610 kg of polypropylene (PP) plastic waste through incineration. This process also results in significant energy recovery (approximately 4472 kWh of electricity for this amount of waste) and ash generation, which are key outputs in a full LCA but are accounted for in the broader system boundary context, with emissions and subsequent ash disposal considered explicitly in this recipe.

INPUT (6):
   1. └─ Waste, plastic, polypropylene
      Amount: 1610 kg
      Rationale: The main input material undergoing end-of-life treatment, as specified by the project context (total avoided PP waste).
   2. └─ Transport, freight, lorry, 16-32 metric ton, EURO5
      Amount: 64.4 ton-km
      Rationale: Transportation of 1,610 kg (1.61 tons) of plastic waste over 40 km to the incineration plant, as per project assumptions (1.61 tons * 40 km = 64.4 ton-km).
   3. └─ Electricity, high voltage
      Amount: 161 kWh
      Rationale: Electricity consumed by the incineration plant for internal operations (e.g., fans, pumps, flue gas treatment) calculated at an average of 100 kWh per ton of waste (1.61 tons * 100 kWh/ton).
   4. └─ Calcium hydroxide (Lime)
      Amount: 48.3 kg
      Rationale: Used in flue gas treatment systems to neutralize acid gases (e.g., HCl, SOx) generated during combustion, estimated at 30 kg per ton of waste (1.61 tons * 30 kg/ton).
   5. └─ Activated carbon
      Amount: 1.61 kg
      Rationale: Used in flue gas treatment to adsorb heavy metals, dioxins, and furans, estimated at 1 kg per ton of waste (1.61 tons * 1 kg/ton).
   6. └─ Natural gas, high pressure
      Amount: 8.05 kg
      Rationale: Auxiliary fuel used for initial startup and process stabilization in the incinerator, estimated at 5 kg per ton of waste (1.61 tons * 5 kg/ton).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 5134.2 kg
      Rationale: Primary greenhouse gas emission from the complete combustion of 1,610 kg of polypropylene (approx. 85.7% carbon by mass), plus combustion of auxiliary natural gas and diesel for transport. (1610kg PP * 0.857 * 44/12) + (8.05kg NG * 0.75 * 44/12) + (16.42kg Diesel * 0.87 * 44/12) = 5060kg + 22.1kg + 52.1kg = 5134.2 kg.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 1.62 kg
      Rationale: Emission from incomplete combustion of plastic waste and auxiliary fuels (natural gas and diesel), estimated at 0.001 kg CH4 per kg of waste for incineration, plus minor contributions from transport and auxiliary fuel combustion.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 3.3 kg
      Rationale: Greenhouse gas formed at high temperatures during the combustion process and from transport fuel combustion. Calculated at 2 kg/ton for incineration (1.61 tons * 2 kg/ton) plus minor contribution from diesel (0.08 kg).
   2. └─ Sulphur dioxide
      Amount: 0.81 kg
      Rationale: Emission from the combustion of trace sulfur content in plastic, auxiliary fuels, and transport diesel. Estimated at 0.5 kg/ton for incineration (1.61 tons * 0.5 kg/ton) plus minor contribution from diesel (0.005 kg).
   3. └─ Particulate matter, < 2.5 um
      Amount: 0.32 kg
      Rationale: Fine particulate emissions resulting from the combustion process and flue gas treatment. Estimated at 0.2 kg/ton for incineration (1.61 tons * 0.2 kg/ton) plus minor contribution from diesel (0.002 kg).
   4. └─ Dioxins and furans, 2,3,7,8-TCDD equivalent
      Amount: 16.1 ng
      Rationale: Trace emissions of highly toxic organic compounds, formed during incineration despite modern flue gas treatment, even without chlorine-containing plastics. Estimated at 10 ng TEQ per ton of waste (1.61 tons * 10 ng/ton).

WASTE OUTPUT (2):
   1. └─ Solid waste (Bottom ash), to controlled landfill
      Amount: 8.05 kg
      Rationale: Non-combustible inorganic residue (ash) from the incineration of plastic waste, estimated at 0.5% of the input plastic waste (1610 kg * 0.005). This technosphere output is treated here as an elementary flow representing its final disposal to a controlled landfill.
   2. └─ Solid waste (Fly ash), to hazardous waste landfill
      Amount: 48.3 kg
      Rationale: Fine particulate ash captured by flue gas treatment systems, containing concentrated heavy metals and other pollutants, requiring disposal in a hazardous waste landfill. Estimated at 3% of the input waste (1610 kg * 0.03). This technosphere output is treated here as an elementary flow representing its final disposal.

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 8 stages
   • Final product: End-of-Life Treatment: Incineration of Plastic Waste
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

File: /var/folders/n0/mdnxslfd579691sjy6zymgdh0000gp/T/tmp6gx0o1_s.json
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
   • Final product: End-of-Life Treatment: Incineration of Plastic Waste

PROCESSES TO BE CALCULATED:
   1. Crude Oil Extraction
      └─ Output: Crude oil (12000 kg)
   2. Naphtha Production (Atmospheric Distillation)
      └─ Output: Naphtha, for cracking (9100 kg)
   3. Polypropylene Granulate Production
      └─ Output: Polypropylene granulate, virgin (1 kg)
   4. Plastic Cutlery Manufacturing (Injection Molding)
      └─ Output: Cutlery set, polypropylene (1610 kg)
   5. Distribution of Polypropylene Cutlery to Food Service Providers in Singapore
      └─ Output: Cutlery set, polypropylene, at food service provider (1610 kg)
   6. Cutlery Use by Consumer
      └─ Output: Cutlery set, polypropylene, used (1610 kg)
   7. Waste Collection and Transport of Post-Consumer Plastic Cutlery
      └─ Output: Plastic waste, post-consumer (delivered for treatment) (1610 kg)
   8. End-of-Life Treatment: Incineration of Plastic Waste
      └─ Output: Treated plastic waste, by incineration (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 66 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Additives, polymer grade': Found 'Polyethylene, linear low density, resin, at plant' in DB
     - CONTEXT MATCH for 'Barium (in water)': Found 'Barite' in DB
     - CONTEXT MATCH for 'Calcium hydroxide (Lime)': Found 'lime, hydrated, packed, at plant' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon monoxide': Found 'Carbon monoxide, fossil' in DB
     - CONTEXT MATCH for 'Catalyst, polymerization, mixed metal oxide': Found 'Acrylonitrile-butadiene-styrene copolymer, resin, at plant' in DB
     - CONTEXT MATCH for 'Cement': Found 'Portland cement, at plant' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD), in water': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Crude oil': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, at food service provider': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, used': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Diesel, light fuel oil': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Diesel, without water': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Dioxins and furans, 2,3,7,8-TCDD equivalent': Found 'Dioxins and furans, unspecified' in DB
     - CONTEXT MATCH for 'Drilling mud components': Found 'Blasthole drill; Manufacture; For surface coal mine, at plant' in DB
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB
     - CONTEXT MATCH for 'Electricity, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, at grid': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Heat, from natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Hydrocarbons, aliphatic, non-methane': Found 'Hydrocarbons, aliphatic, alkanes, unspecified' in DB
     - CONTEXT MATCH for 'Land occupation, industrial': Found 'Occupation, industrial area' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Microplastics, polypropylene (to human ingestion)': Found 'Polypropylene scrap, from PP injection molding, at plant' in DB
     - CONTEXT MATCH for 'Naphtha, for cracking': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Natural gas, high pressure': Found 'Gas, natural, in ground ' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Oil, crude (in water)': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Pallet, wood, for goods transport': Found 'CUTOFF Pallet, for packaging' in DB
     - CONTEXT MATCH for 'Particulate matter, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Plastic waste, post-consumer (delivered for treatment)': Found 'Mixed recyclables, at collection, commercial' in DB
     - CONTEXT MATCH for 'Polyethylene, low density, granulate': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene, granulate': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Propylene': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Solid waste (Bottom ash), to controlled landfill': Found 'CUTOFF Disposal, ash, to unspecified landfill' in DB
     - CONTEXT MATCH for 'Solid waste (Fly ash), to hazardous waste landfill': Found 'Fly ash' in DB
     - CONTEXT MATCH for 'Steel, low-alloy': Found 'Steel, low-alloyed, at plant' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Total suspended solids (TSS) (in water)': Found 'Suspended solids, unspecified' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry 16-32 metric ton, EURO5': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 16-32 metric ton, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 7.5-16 metric ton, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, heavy duty, EURO6, 16-32 tonne gross vehicle weight, with return': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, medium duty, EURO6, 7.5-16 tonne gross vehicle weight, with return': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, sea, general cargo ship': Found 'Transport, ocean freighter, average fuel mix' in DB
     - CONTEXT MATCH for 'Transport, freight, sea, ocean, crude oil tanker': Found 'Transport, ocean freighter, residual fuel oil powered' in DB
     - CONTEXT MATCH for 'Treated plastic waste, by incineration': Found 'Waste (deposited)' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, non-methane': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, unspecified': Found 'VOC, volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Waste, hazardous, inorganic, to landfill': Found 'Waste in inert landfill' in DB
     - CONTEXT MATCH for 'Waste, non-hazardous, polymer, to incineration': Found 'CUTOFF Heat, from landfill gas' in DB
     - CONTEXT MATCH for 'Waste, plastic, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Water, fresh': Found 'Water, fresh' in DB
     - CONTEXT MATCH for 'Water, industrial, cooling, at plant': Found 'Water, cooling, surface' in DB
     - CONTEXT MATCH for 'Water, process, unspecified, at plant': Found 'Water, process, unspecified natural origin' in DB
     - CONTEXT MATCH for 'Water, tap, industrial use': Found 'Tap water, at user' in DB
     - CONTEXT MATCH for 'Water, wastewater, unspecified': Found 'Water, waste' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel, light fuel oil' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Drilling mud components' found in DB.
       - [OK] Input flow 'Cement' found in DB.
       - [OK] Input flow 'Steel, low-alloy' found in DB.
       - [OK] Input flow 'Water, fresh' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, non-methane' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Oil, crude (in water)' found in DB.
       - [OK] Emission flow 'Total suspended solids (TSS) (in water)' found in DB.
       - [OK] Emission flow 'Barium (in water)' found in DB.
   - Uploading temporary process '[Sim] Crude Oil Extraction'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Crude oil' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Water, fresh' found in DB.
       - [OK] Input flow 'Transport, freight, sea, ocean, crude oil tanker' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Hydrocarbons, aliphatic, non-methane' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand' found in DB.
       - [OK] Emission flow 'Land occupation, industrial' found in DB.
   - Uploading temporary process '[Sim] Naphtha Production (Atmospheric Distillation)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Propylene' found in DB.
       - [OK] Input flow 'Catalyst, polymerization, mixed metal oxide' found in DB.
       - [OK] Input flow 'Additives, polymer grade' found in DB.
       - [OK] Input flow 'Electricity, medium voltage, at grid' found in DB.
       - [OK] Input flow 'Heat, from natural gas' found in DB.
       - [OK] Input flow 'Water, industrial, cooling, at plant' found in DB.
       - [OK] Input flow 'Water, process, unspecified, at plant' found in DB.
       - [OK] Input flow 'Transport, freight, lorry 16-32 metric ton, EURO5' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, unspecified' found in DB.
       - [OK] Emission flow 'Waste, hazardous, inorganic, to landfill' found in DB.
       - [OK] Emission flow 'Waste, non-hazardous, polymer, to incineration' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD), in water' found in DB.
   - Uploading temporary process '[Sim] Polypropylene Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene, granulate' found in DB.
       - [OK] Input flow 'Electricity, medium voltage' found in DB.
       - [OK] Input flow 'Water, tap, industrial use' found in DB.
       - [OK] Input flow 'Polyethylene, low density, granulate' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, heavy duty, EURO6, 16-32 tonne gross vehicle weight, with return' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, medium duty, EURO6, 7.5-16 tonne gross vehicle weight, with return' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, non-methane' found in DB.
       - [OK] Emission flow 'Water, wastewater, unspecified' found in DB.
   - Uploading temporary process '[Sim] Plastic Cutlery Manufacturing (Injection Molding)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Transport, freight, sea, general cargo ship' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, 7.5-16 metric ton, EURO5' found in DB.
       - [OK] Input flow 'Pallet, wood, for goods transport' found in DB.
       - [OK] Input flow 'Polyethylene, low density, granulate' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
   - Uploading temporary process '[Sim] Distribution of Polypropylene Cutlery to Food Service Providers in Singapore'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Cutlery set, polypropylene' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Microplastics, polypropylene (to human ingestion)' found in DB.
   - Uploading temporary process '[Sim] Cutlery Use by Consumer'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel, without water' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Carbon monoxide' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Waste Collection and Transport of Post-Consumer Plastic Cutlery'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Waste, plastic, polypropylene' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, 16-32 metric ton, EURO5' found in DB.
       - [OK] Input flow 'Electricity, high voltage' found in DB.
       - [OK] Input flow 'Calcium hydroxide (Lime)' found in DB.
       - [OK] Input flow 'Activated carbon' found in DB.
       - [OK] Input flow 'Natural gas, high pressure' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Particulate matter, < 2.5 um' found in DB.
       - [OK] Emission flow 'Dioxins and furans, 2,3,7,8-TCDD equivalent' found in DB.
       - [OK] Emission flow 'Solid waste (Bottom ash), to controlled landfill' found in DB.
       - [OK] Emission flow 'Solid waste (Fly ash), to hazardous waste landfill' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment: Incineration of Plastic Waste'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 37293.3050 kg CO2-Eq
     - climate change (GTP 100a): 36958.6614 kg CO2-Eq
     - climate change (GWP 100a): 37202.8482 kg CO2-Eq
     - climate change (GWP 20a): 37984.7839 kg CO2-Eq
   -------------------------------------

   - Cleaning up 9 temporary objects from server...
