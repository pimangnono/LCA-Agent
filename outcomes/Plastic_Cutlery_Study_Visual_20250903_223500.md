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
      "name": "Crude Oil Extraction",
      "output": {
        "flow_name": "Crude oil",
        "amount": 1000,
        "unit": "kg",
        "rationale": "Primary raw material extracted from geological reservoirs, which serves as feedstock for petroleum-based products like polypropylene."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 40,
          "unit": "kg",
          "rationale": "Fuel for powering drilling rigs, pumps, generators, and heavy machinery used in the extraction process."
        },
        {
          "flow_name": "Electricity",
          "amount": 150,
          "unit": "kWh",
          "rationale": "Energy for lighting, control systems, some pumps, and processing units on the extraction site (either grid or self-generated)."
        },
        {
          "flow_name": "Water",
          "amount": 200,
          "unit": "kg",
          "rationale": "Used in drilling muds, well stimulation (e.g., water flooding for enhanced recovery), and various processing activities."
        },
        {
          "flow_name": "Drilling chemicals, unspecified",
          "amount": 5,
          "unit": "kg",
          "rationale": "Mixture of chemicals including bentonite, barite, polymers, lubricants, and corrosion inhibitors used in drilling fluids and well operations."
        },
        {
          "flow_name": "Steel, primary",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Material consumed for well casing, pipes, and maintenance of field infrastructure, allocated per unit of crude oil extracted."
        },
        {
          "flow_name": "Cement",
          "amount": 1,
          "unit": "kg",
          "rationale": "Used for cementing well casings to provide structural integrity and prevent fluid migration between geological formations."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 150,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of diesel fuel in on-site machinery and power generation."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 75,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the upstream generation of purchased or self-generated electricity."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 5,
          "unit": "kg",
          "rationale": "Fugitive emissions from leaks in wellheads, pipelines, processing equipment, and venting of associated natural gas."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.004,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of diesel fuel in engines and generators."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Emissions from the combustion of diesel fuel, depending on the sulfur content of the fuel."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.8,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of diesel fuel."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Fugitive emissions from crude oil and associated gas, released through leaks and evaporation from storage tanks and processing."
        },
        {
          "flow_name": "Water, produced, to water",
          "amount": 1000,
          "unit": "kg",
          "rationale": "Brine (formation water) extracted along with crude oil, which often contains dissolved solids, hydrocarbons, and heavy metals. Assumed to be treated and discharged or reinjected, but represents a management burden."
        },
        {
          "flow_name": "Hydrocarbons, unspecified, to water",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Residual hydrocarbons present in treated produced water discharged to aquatic environments or from minor spills."
        },
        {
          "flow_name": "Heavy metals, unspecified, to water",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Trace amounts of heavy metals naturally present in formation water or released from equipment, discharged with treated water."
        },
        {
          "flow_name": "Occupation, industrial area",
          "amount": 0.1,
          "unit": "m2*year",
          "rationale": "Land area required for well pads, access roads, pipelines, and processing facilities, allocated annually per unit of crude oil extracted over the lifetime of the field."
        }
      ]
    },
    {
      "name": "Naphtha Production (Crude Oil Refining via Atmospheric Distillation and Hydrotreating)",
      "output": {
        "flow_name": "Naphtha, for cracking",
        "amount": 1000,
        "unit": "kg",
        "rationale": "This is the primary product of this stage, serving as a key feedstock for petrochemical steam cracking to produce olefins (e.g., ethylene, propylene) which are precursors for plastics like polypropylene. The amount is set as a representative unit for the process recipe."
      },
      "inputs": [
        {
          "flow_name": "Crude oil",
          "amount": 5700,
          "unit": "kg",
          "rationale": "The main raw material for naphtha production. A typical refinery yields approximately 15-20% naphtha by weight from crude oil. This amount assumes an average yield of ~17.5%."
        },
        {
          "flow_name": "Natural gas",
          "amount": 90,
          "unit": "kg",
          "rationale": "Used as a primary fuel for furnaces and reboilers to heat crude oil for distillation and other process heat requirements in the refinery."
        },
        {
          "flow_name": "Electricity",
          "amount": 75,
          "unit": "kWh",
          "rationale": "Required for operating pumps, compressors, cooling systems, control systems, and other electrical equipment within the refinery."
        },
        {
          "flow_name": "Water",
          "amount": 300,
          "unit": "kg",
          "rationale": "Utilized for various purposes including cooling, desalting crude oil, steam generation, and general process make-up water."
        },
        {
          "flow_name": "Hydrogen",
          "amount": 10,
          "unit": "kg",
          "rationale": "Consumed in the hydrotreating unit, a common process to remove sulfur, nitrogen, and other impurities from naphtha, making it a cleaner and more stable feedstock for cracking. Hydrogen is typically produced within the refinery from natural gas."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 250,
          "unit": "kg",
          "rationale": "Direct emissions resulting from the combustion of natural gas in refinery furnaces and boilers for process heating."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.45,
          "unit": "kg",
          "rationale": "Emitted due to incomplete combustion of natural gas in furnaces and boilers, and minor fugitive releases from equipment."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.009,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion of natural gas as a byproduct."
        },
        {
          "flow_name": "Nitrogen oxides (NOx), unspecified",
          "amount": 0.014,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion of natural gas in furnaces and boilers."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Minor emissions from the combustion of natural gas (even 'clean' natural gas contains trace sulfur) and from the processing of crude oil if not fully captured."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 30,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the upstream generation of electricity consumed by the refinery, based on a typical grid carbon intensity (e.g., 0.4 kg CO2/kWh)."
        },
        {
          "flow_name": "Hydrocarbons, aliphatic, unspecified",
          "amount": 5,
          "unit": "kg",
          "rationale": "Fugitive emissions of volatile organic compounds (VOCs), predominantly naphtha vapors, from equipment leaks (valves, flanges), storage tanks, and process vents within the refinery."
        },
        {
          "flow_name": "Chemical oxygen demand (COD) to water",
          "amount": 5,
          "unit": "kg",
          "rationale": "Represents organic pollutants discharged in treated wastewater streams from desalting, cooling, and other process water, after treatment."
        },
        {
          "flow_name": "Oil and grease to water",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Small quantities of residual hydrocarbons discharged in treated wastewater from the refinery."
        }
      ]
    },
    {
      "name": "Propylene Monomer Production (Steam Cracking)",
      "output": {
        "flow_name": "Propylene monomer",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product of this stage, serving as the primary building block for polypropylene. The amount is derived directly from the 'Total weight of avoided PP waste: 1,610 kg' in the project context, assuming a near 1:1 mass conversion from monomer to polymer for simplicity in this upstream stage."
      },
      "inputs": [
        {
          "flow_name": "Naphtha",
          "amount": 6440,
          "unit": "kg",
          "rationale": "Primary hydrocarbon feedstock for steam cracking, which is the most common method for propylene production. This amount is based on a typical propylene yield of approximately 25% from naphtha feedstock (1610 kg propylene / 0.25 = 6440 kg naphtha)."
        },
        {
          "flow_name": "Natural gas",
          "amount": 805,
          "unit": "kg",
          "rationale": "Used as fuel for the high-temperature cracking furnaces, steam generation, and reboilers in the distillation train. Estimated based on an energy consumption of approximately 25 MJ per kg of propylene produced via steam cracking (25 MJ/kg * 1610 kg = 40,250 MJ) and assuming natural gas has an energy density of roughly 50 MJ/kg (40,250 MJ / 50 MJ/kg = 805 kg)."
        },
        {
          "flow_name": "Electricity",
          "amount": 1610,
          "unit": "kWh",
          "rationale": "Required for operating compressors, pumps, cooling systems, lighting, and general plant operations. Estimated at approximately 1 kWh per kg of propylene produced, a common industry average for such processes."
        },
        {
          "flow_name": "Water",
          "amount": 11270,
          "unit": "kg",
          "rationale": "Used extensively for steam production (required for the cracking process), cooling towers to dissipate heat, and as general process and utility water. Estimated at approximately 7 kg of water per kg of propylene produced."
        },
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton, EURO5",
          "amount": 644,
          "unit": "tkm",
          "rationale": "Represents the transportation of the naphtha feedstock from a refinery to the propylene production plant. Calculated based on 6,440 kg of naphtha transported over an assumed average distance of 100 km (6,440 kg * 100 km = 644,000 kgkm, which is 644 tkm)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2213.75,
          "unit": "kg",
          "rationale": "Direct emissions resulting from the combustion of 805 kg of natural gas in the cracking furnaces. Assuming natural gas is primarily methane, 1 kg of CH4 produces approximately 2.75 kg of CO2 (805 kg * 2.75 kg CO2/kg CH4)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 805,
          "unit": "kg",
          "rationale": "Indirect emissions attributed to the upstream generation of the 1,610 kWh of electricity consumed by the process. This is based on an average electricity grid emission factor of 0.5 kg CO2 per kWh, which is representative of many industrial electricity mixes (1610 kWh * 0.5 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.805,
          "unit": "kg",
          "rationale": "Includes fugitive emissions from natural gas handling (e.g., leaks in pipelines, storage) and minor amounts from incomplete combustion in the furnaces. Estimated at approximately 0.1% of the natural gas fuel mass."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.805,
          "unit": "kg",
          "rationale": "Indirect fugitive methane emissions associated with the upstream production and distribution of electricity, particularly from natural gas extraction and power plant operations. Estimated at approximately 0.0005 kg CH4 per kWh of electricity."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.04,
          "unit": "kg",
          "rationale": "Emissions from the high-temperature combustion of natural gas in the furnaces. Estimated at approximately 0.00005 kg N2O per kg of natural gas fuel."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.08,
          "unit": "kg",
          "rationale": "Indirect emissions from high-temperature combustion processes in power plants during electricity generation. Estimated at approximately 0.00005 kg N2O per kWh of electricity."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 5.635,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion in both the direct process furnaces (from natural gas: 805 kg * 0.005 kg NOx/kg NG = 4.025 kg) and indirectly from power plants generating electricity (from 1610 kWh: 1610 kWh * 0.001 kg NOx/kWh = 1.61 kg), totalizing 5.635 kg."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Emissions from residual sulfur content in the naphtha feedstock or natural gas fuel, or from minor process upsets. Modern refineries and chemical plants typically desulfurize feedstocks, leading to low SO2 emissions."
        },
        {
          "flow_name": "Non-methane volatile organic compounds",
          "amount": 0.032,
          "unit": "kg",
          "rationale": "Fugitive emissions from equipment leaks (e.g., valves, flanges, pumps) and uncaptured process vents during the cracking and subsequent separation/purification of propylene. Estimated at approximately 20 grams per tonne of propylene produced (1.61 tonnes * 0.02 kg/tonne)."
        },
        {
          "flow_name": "Chemical oxygen demand",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "Represents the organic pollution load in wastewater discharged from the plant, even after undergoing treatment processes. Estimated at approximately 100 grams per tonne of propylene produced (1.61 tonnes * 0.1 kg/tonne)."
        }
      ]
    },
    {
      "name": "Polypropylene Granulate Production",
      "output": {
        "flow_name": "Polypropylene (PP) granulate, virgin",
        "amount": 1.0,
        "unit": "kg",
        "rationale": "The main product output of this lifecycle stage. Polypropylene granulate is the primary form in which virgin PP is traded and used for manufacturing. The recipe is modeled per 1 kg for ease of scaling to the project's total avoided mass."
      },
      "inputs": [
        {
          "flow_name": "Propylene",
          "amount": 1.03,
          "unit": "kg",
          "rationale": "The primary monomer required for polypropylene polymerization. An amount slightly greater than 1 kg (approx. 3% excess) accounts for typical process losses, unreacted monomer, and side reactions that do not yield PP."
        },
        {
          "flow_name": "Catalyst, polymerization, mixed",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Ziegler-Natta or metallocene catalysts are essential for initiating and controlling the polymerization reaction. This amount (0.5% of final product mass) is a typical representation for various catalyst systems, including their carriers."
        },
        {
          "flow_name": "Additives, polymer",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Includes various substances like stabilizers, antioxidants, slip agents, and processing aids added to improve the final polymer's properties, durability, and processability. This represents about 1% of the final product mass, a common range for commodity plastics."
        },
        {
          "flow_name": "Electricity, medium voltage",
          "amount": 5.0,
          "unit": "kWh",
          "rationale": "Significant energy is required for various operations including driving polymerization reactors, operating extruders (for melting and pelletizing the polymer), powering pumps, cooling systems, and general plant utilities. This value represents an average for industrial PP production."
        },
        {
          "flow_name": "Heat, from natural gas",
          "amount": 0.05,
          "unit": "MJ",
          "rationale": "Process heat is needed for preheating raw materials, drying the polymer, and maintaining specific temperatures in certain polymerization stages. Assumed to be primarily generated through the combustion of natural gas."
        },
        {
          "flow_name": "Water, treated, industrial",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Used extensively for cooling processes, minor cleaning operations, and sometimes as a diluent or solvent in specific polymerization methods. While most cooling water is recirculated, a fresh input is required to compensate for evaporation and minor losses."
        },
        {
          "flow_name": "Transport, freight, average distance",
          "amount": 0.5,
          "unit": "tkm",
          "rationale": "Represents the aggregated average transport burden for delivering raw materials (propylene, catalysts, additives) to the production plant and for the finished PP granulate to a distribution hub. This value accounts for an average distance and weight of goods transported."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2.5035,
          "unit": "kg",
          "rationale": "Primarily from the combustion of fossil fuels in the upstream electricity generation mix (5 kWh * ~0.5 kg CO2/kWh = 2.5 kg CO2) and direct natural gas combustion for process heat (0.05 MJ_heat / 0.8_efficiency * 0.056 kg CO2/MJ_natural_gas = ~0.0035 kg CO2). These values are representative for average grid mixes and natural gas combustion efficiency."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0251,
          "unit": "kg",
          "rationale": "Includes fugitive emissions and incomplete combustion from fossil fuels used in electricity generation (5 kWh * ~0.005 kg CH4/kWh = 0.025 kg CH4) and minor fugitive emissions associated with natural gas use for heat (approx. 0.0001 kg CH4)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00051,
          "unit": "kg",
          "rationale": "Emitted from high-temperature combustion processes involved in electricity generation (5 kWh * ~0.0001 kg N2O/kWh = 0.0005 kg N2O) and minor amounts from natural gas combustion for heat (approx. 0.00001 kg N2O)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Emissions primarily from the combustion of sulfur-containing fossil fuels (e.g., coal, heavy fuel oil) within the upstream electricity generation mix (5 kWh * ~0.002 kg SO2/kWh for an average grid)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Formed at high temperatures during the combustion of fuels for electricity generation (5 kWh * ~0.001 kg NOx/kWh for an average grid mix)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions resulting from fossil fuel combustion, predominantly in the electricity generation processes (5 kWh * ~0.0001 kg PM2.5/kWh for an average grid mix)."
        },
        {
          "flow_name": "Propylene, to air",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted propylene monomer from reactor venting, storage tanks, and equipment leaks, despite efficient recovery and recycling systems. This represents a small fraction (approx. 0.1%) of the input propylene."
        },
        {
          "flow_name": "Waste water, industrial, untreated",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Discharge of used cooling water and minor process water that may contain trace contaminants and requires treatment before release. Assumed to be roughly equivalent to the input water that is not incorporated into the product or evaporated."
        }
      ]
    },
    {
      "name": "Plastic Cutlery Manufacturing (Injection Molding)",
      "output": {
        "flow_name": "Cutlery set, disposable plastic (PP)",
        "amount": 1,
        "unit": "kg",
        "rationale": "The main product output of this manufacturing stage, produced via injection molding of polypropylene, meeting the average weight specifications for the project context's functional unit."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, granulate",
          "amount": 1.05,
          "unit": "kg",
          "rationale": "Primary raw material for plastic cutlery. An overage (5%) is accounted for typical production losses (e.g., sprues, runners, rejects) that are not fully recycled internally, representing the net input required to produce 1 kg of finished product."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 2.5,
          "unit": "kWh",
          "rationale": "Energy required for injection molding machines (heating plastic, injection into molds, clamping), chillers for mold cooling, auxiliary equipment, and general factory operations. This value is typical for molding 1 kg of polypropylene."
        },
        {
          "flow_name": "Water, industrial, cooling",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Water used primarily for cooling the molds and hydraulic systems via chillers. While often operating in a closed-loop system, there are evaporative losses and periodic blowdown requirements that necessitate fresh water input."
        },
        {
          "flow_name": "Transport, freight, lorry >16 metric ton, EURO5",
          "amount": 0.525,
          "unit": "ton*km",
          "rationale": "Transport of polypropylene granules from a regional supplier to the manufacturing plant. This is calculated for 1.05 kg of PP over an assumed average distance of 500 km (1.05 kg * 500 km = 525 kg*km = 0.525 ton*km)."
        },
        {
          "flow_name": "Packaging, corrugated board",
          "amount": 0.02,
          "unit": "kg",
          "rationale": "Packaging material (e.g., cardboard boxes) used to pack the finished plastic cutlery for internal handling or shipment to the next stage (e.g., assembly, distribution)."
        },
        {
          "flow_name": "Packaging, film, PE-LD",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Plastic film (e.g., low-density polyethylene) used for internal packaging or wrapping of individual cutlery sets or bulk packs within the cardboard boxes."
        },
        {
          "flow_name": "Lubricants, mineral oil",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Small quantities of lubricants required for the maintenance and smooth operation of injection molding machinery and auxiliary equipment over time."
        },
        {
          "flow_name": "Waste management, plastic, non-recyclable",
          "amount": 0.02,
          "unit": "kg",
          "rationale": "Management service for plastic waste generated during the manufacturing process that cannot be re-ground and reused (e.g., contaminated, degraded, or unrecyclable material)."
        },
        {
          "flow_name": "Waste management, mixed municipal solid waste",
          "amount": 0.01,
          "unit": "kg",
          "rationale": "Management service for general factory waste, including minor office waste, non-recyclable packaging from incoming materials, and other miscellaneous refuse."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1.07,
          "unit": "kg",
          "rationale": "Primary emissions result from electricity generation (estimated 2.5 kWh * 0.4 kg CO2/kWh for Singapore's grid mix, which is heavily natural gas-based) and the combustion of diesel for raw material transport (0.525 ton*km * ~0.1 kg CO2/ton*km). This aggregates to approximately 1.0 kg from electricity and 0.05 kg from transport."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 3.5e-05,
          "unit": "kg",
          "rationale": "Minor fugitive emissions associated with natural gas extraction and combustion for electricity generation, and from incomplete combustion during heavy-duty transport."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 3.5e-06,
          "unit": "kg",
          "rationale": "Trace emissions from high-temperature combustion processes in electricity generation and heavy-duty transport."
        },
        {
          "flow_name": "Non-methane volatile organic compounds (NMVOC)",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Low-level emissions of volatile organic compounds from the heating and processing of polypropylene during injection molding, as well as minor contributions from transport fuel combustion."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.0006,
          "unit": "kg",
          "rationale": "Emissions mainly from electricity generation (due to trace sulfur in fuels or grid mix) and diesel combustion in transport."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.0025,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion processes in electricity generation (natural gas turbines) and diesel engines for transport."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 0.00015,
          "unit": "kg",
          "rationale": "Fine particulate emissions from combustion processes in electricity generation and transport."
        },
        {
          "flow_name": "Heat, waste",
          "amount": 3.0,
          "unit": "MJ",
          "rationale": "Waste heat generated by the injection molding machinery (motors, heaters, hydraulics) and cooling systems, representing energy dissipated to the environment."
        }
      ]
    },
    {
      "name": "Distribution to Delivery Services of Disposable Plastic Cutlery (Singapore)",
      "output": {
        "flow_name": "Cutlery set, disposable plastic (PP), at delivery service",
        "amount": 230000,
        "unit": "set",
        "rationale": "The functional output of this lifecycle stage, representing the provision of disposable plastic cutlery sets for 230,000 food delivery orders in Singapore, delivered to the end-consumer."
      },
      "inputs": [
        {
          "flow_name": "Diesel, low-sulfur",
          "amount": 8.064,
          "unit": "kg",
          "rationale": "Fuel for light commercial vehicles (e.g., vans or small lorries) used for bulk transport of 1,610 kg of plastic cutlery sets from a central distribution center to local food outlets/delivery hubs within Singapore. Calculation: Assumed 120 km total travel (e.g., 4 trips of 30 km each) for distributing 1.6 tonnes of cutlery * 8 L/100km (LCV efficiency) * 0.84 kg/L (diesel density)."
        },
        {
          "flow_name": "Petrol, unleaded",
          "amount": 21562.5,
          "unit": "kg",
          "rationale": "Fuel for motorbikes, the predominant mode of last-mile food delivery in Singapore, for 230,000 individual delivery trips that include the plastic cutlery sets. Calculation: 230,000 trips * 5 km/trip (estimated average last-mile distance in Singapore) / 40 km/L (typical motorbike fuel efficiency) * 0.75 kg/L (petrol density)."
        },
        {
          "flow_name": "Corrugated board, unbleached",
          "amount": 172.5,
          "unit": "kg",
          "rationale": "Secondary packaging material (cardboard cartons) used to transport the 1,610 kg of plastic cutlery in bulk from distribution centers to food outlets. These cartons are typically unpacked and discarded at the food outlets. Calculation: 230,000 sets / 1,000 sets/carton (assumed packing density) * 0.75 kg/carton (estimated carton weight)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 25.44,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of diesel fuel used in light commercial vehicles for bulk distribution of plastic cutlery. (Calculated as 9.6 L diesel * 2.65 kg CO2/L)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00192,
          "unit": "kg",
          "rationale": "Direct emissions from the incomplete combustion of diesel fuel in bulk transport vehicles. (Calculated as 9.6 L diesel * 0.0002 kg CH4/L)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00096,
          "unit": "kg",
          "rationale": "Direct emissions from high-temperature combustion of diesel fuel in bulk transport vehicles. (Calculated as 9.6 L diesel * 0.0001 kg N2O/L)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.048,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of diesel fuel in bulk transport vehicles, contributing to air pollution. (Calculated as 9.6 L diesel * 0.005 kg NOx/L)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.00096,
          "unit": "kg",
          "rationale": "Direct emissions of fine particulate matter from diesel combustion in bulk transport vehicles, affecting air quality. (Calculated as 9.6 L diesel * 0.0001 kg PM2.5/L)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 4.8e-05,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of low-sulfur diesel fuel in bulk transport vehicles. (Calculated as 9.6 L diesel * 0.000005 kg SO2/L)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 66125,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of petrol fuel used in motorbikes for 230,000 last-mile deliveries. (Calculated as 28,750 L petrol * 2.3 kg CO2/L)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 8.625,
          "unit": "kg",
          "rationale": "Direct emissions from the incomplete combustion of petrol fuel in motorbikes for last-mile deliveries. (Calculated as 28,750 L petrol * 0.0003 kg CH4/L)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 2.875,
          "unit": "kg",
          "rationale": "Direct emissions from high-temperature combustion of petrol fuel in motorbikes for last-mile deliveries. (Calculated as 28,750 L petrol * 0.0001 kg N2O/L)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 57.5,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of petrol fuel in motorbikes for last-mile deliveries, contributing to air pollution. (Calculated as 28,750 L petrol * 0.002 kg NOx/L)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 1.4375,
          "unit": "kg",
          "rationale": "Direct emissions of fine particulate matter from petrol combustion in motorbikes for last-mile deliveries, affecting air quality. (Calculated as 28,750 L petrol * 0.00005 kg PM2.5/L)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.0575,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of petrol fuel in motorbikes for last-mile deliveries. (Calculated as 28,750 L petrol * 0.000002 kg SO2/L)."
        }
      ]
    },
    {
      "name": "Use Phase: Provision and Consumption of Disposable Plastic Cutlery",
      "output": {
        "flow_name": "Disposable plastic cutlery set (PP), used",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main output of the use phase is the cutlery after it has served its function, now considered waste ready for end-of-life processing. This quantity represents the total weight of cutlery provided and used."
      },
      "inputs": [
        {
          "flow_name": "Disposable plastic cutlery set (PP)",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The primary material input is the cutlery set itself, arriving from the previous lifecycle stage (e.g., packaging and distribution) ready for use by the consumer. This represents 230,000 sets at 7g each."
        },
        {
          "flow_name": "Petrol, unleaded",
          "amount": 36225,
          "unit": "kg",
          "rationale": "Fuel consumed for the last-mile delivery of the cutlery sets to the end-consumer. For 230,000 orders, assuming an average delivery distance of 7 km per order (round trip for a rider) and a scooter fuel efficiency of 3 L/100km, this equates to 48,300 L of petrol (approx. 36,225 kg assuming 0.75 kg/L density). This transport is directly associated with providing the cutlery for use, and its impact is avoided if cutlery is opted out."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 114108.75,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 36,225 kg of unleaded petrol used for last-mile delivery. Using an emission factor of 3.15 kg CO2 per kg petrol."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 28.98,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of 36,225 kg of unleaded petrol during last-mile delivery. Using an emission factor of 0.0008 kg CH4 per kg petrol."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 1.08675,
          "unit": "kg",
          "rationale": "Emissions from the high-temperature combustion of 36,225 kg of unleaded petrol during last-mile delivery. Using an emission factor of 0.00003 kg N2O per kg petrol."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport of Plastic Waste",
      "output": {
        "flow_name": "Plastic waste, post-consumer, at disposal facility",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main output of this stage, representing the total amount of avoided plastic waste transported to a disposal facility, as per project assumptions."
      },
      "inputs": [
        {
          "flow_name": "Diesel, ultra low sulfur",
          "amount": 2.366,
          "unit": "kg",
          "rationale": "Fuel consumed by the 16-ton waste collection and transport truck. Calculated based on: 40 km transport distance * average fuel consumption rate (0.35 L/km for a heavy-duty truck) = 14 L diesel. This total diesel is then allocated to the 1,610 kg of plastic waste assuming it constitutes a fraction of an average truck payload (e.g., 8,000 kg for mixed waste). Allocation: (1,610 kg / 8,000 kg) * 14 L * 0.84 kg/L = 2.366 kg."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 7.453,
          "unit": "kg",
          "rationale": "Emissions from the combustion of 2.366 kg of diesel fuel. Calculated using a typical emission factor of 3.15 kg CO2 per kg diesel: 2.366 kg * 3.15 kg CO2/kg = 7.453 kg CO2."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.000473,
          "unit": "kg",
          "rationale": "Incomplete combustion emissions from 2.366 kg of diesel fuel. Calculated using a typical emission factor of 0.0002 kg CH4 per kg diesel: 2.366 kg * 0.0002 kg CH4/kg = 0.000473 kg CH4."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.000237,
          "unit": "kg",
          "rationale": "High-temperature combustion emissions from 2.366 kg of diesel fuel. Calculated using a typical emission factor of 0.0001 kg N2O per kg diesel: 2.366 kg * 0.0001 kg N2O/kg = 0.000237 kg N2O."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment: Incineration of Polypropylene (PP) Waste",
      "output": {
        "flow_name": "Waste, plastic, to incineration",
        "amount": 1610,
        "unit": "kg",
        "rationale": "As explicitly stated in the prompt, this flow represents the specific quantity of plastic waste (polypropylene) that is designated for incineration. In the context of the overall project goal to calculate avoided impacts, this flow identifies the waste stream that would have undergone this end-of-life treatment. While typically an input to an incineration process, for this specific request, it is defined as the functional output related to the avoided waste stream."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, lorry, 16-32 metric ton gross weight, EURO6",
          "amount": 64400,
          "unit": "t*km",
          "rationale": "Transportation of 1,610 kg of plastic waste over 40 km (1.61 t * 40 km = 64.4 t*km) from collection points to the incineration plant. Using 16-32t truck as 16t is specified, and typical for waste transport. Converted to t*km for standard LCA inventory."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 161,
          "unit": "kWh",
          "rationale": "Electricity consumed by the incineration plant for operational processes such as waste handling, furnace fans, pumps, and flue gas cleaning. A typical consumption factor of 100 kWh per tonne of waste is used (1.61 tonnes * 100 kWh/tonne)."
        },
        {
          "flow_name": "Natural gas, high pressure",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Auxiliary fuel (natural gas) used for initial startup, flame stabilization, or maintaining optimal combustion temperatures. A factor of 5 kg of natural gas per tonne of waste is assumed (1.61 tonnes * 5 kg/tonne)."
        },
        {
          "flow_name": "Water, deionised",
          "amount": 322,
          "unit": "kg",
          "rationale": "Water used for cooling, ash quenching, and flue gas treatment processes within the incineration plant. A factor of 200 kg of water per tonne of waste is assumed (1.61 tonnes * 200 kg/tonne)."
        },
        {
          "flow_name": "Calcium hydroxide",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Lime (calcium hydroxide) is a common reagent used in flue gas treatment systems (e.g., dry or semi-dry scrubbers) to neutralize acid gases (e.g., HCl, SOx). A factor of 30 kg per tonne of waste is used (1.61 tonnes * 30 kg/tonne)."
        },
        {
          "flow_name": "Activated carbon, powdered",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Activated carbon is injected into the flue gas stream to adsorb heavy metals, dioxins, and furans. A factor of 2 kg per tonne of waste is used (1.61 tonnes * 2 kg/tonne)."
        },
        {
          "flow_name": "Urea",
          "amount": 11.27,
          "unit": "kg",
          "rationale": "Urea is used in Selective Non-Catalytic Reduction (SNCR) or Selective Catalytic Reduction (SCR) systems to reduce nitrogen oxides (NOx) emissions from the combustion process. A factor of 7 kg per tonne of waste is used (1.61 tonnes * 7 kg/tonne)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5060,
          "unit": "kg",
          "rationale": "Primary emission from the complete combustion of 1,610 kg of polypropylene (PP), a fossil-derived plastic. PP contains approximately 85.7% carbon by mass. (1610 kg PP * 0.857 C * (44 kg CO2 / 12 kg C) = 5060 kg CO2)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 22.14,
          "unit": "kg",
          "rationale": "Emissions from the combustion of 8.05 kg of auxiliary natural gas (primarily methane). (8.05 kg CH4 * (44 kg CO2 / 16 kg CH4) = 22.14 kg CO2)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 72.45,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of 161 kWh of grid electricity in Singapore, assuming an average emission factor of 0.45 kg CO2/kWh for the Singapore grid. (161 kWh * 0.45 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.008,
          "unit": "kg",
          "rationale": "Minor fugitive emissions from incomplete combustion of natural gas used as auxiliary fuel. A factor of 0.001 kg CH4 per kg of natural gas is assumed (8.05 kg * 0.001)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0008,
          "unit": "kg",
          "rationale": "Minor emissions of nitrous oxide from high-temperature combustion of natural gas. A factor of 0.0001 kg N2O per kg of natural gas is assumed (8.05 kg * 0.0001)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 4.83,
          "unit": "kg",
          "rationale": "Emissions of NOx formed during high-temperature combustion from nitrogen in the air and waste, even after abatement. A factor of 3 kg NOx per tonne of waste is used (1.61 tonnes * 3 kg/tonne)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "Emissions from the combustion of trace sulfur content in the waste, even after flue gas treatment. A low factor of 0.1 kg SO2 per tonne of waste is used (1.61 tonnes * 0.1 kg/tonne)."
        },
        {
          "flow_name": "Hydrogen chloride",
          "amount": 0.08,
          "unit": "kg",
          "rationale": "Minor emissions of HCl from trace chlorine impurities in the plastic or other waste, after acid gas scrubbing. A low factor of 0.05 kg HCl per tonne of waste is used (1.61 tonnes * 0.05 kg/tonne)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from combustion, after filtration by pollution control equipment. A factor of 0.2 kg PM2.5 per tonne of waste is used (1.61 tonnes * 0.2 kg/tonne)."
        },
        {
          "flow_name": "Particulates, < 10 um",
          "amount": 1.127,
          "unit": "kg",
          "rationale": "Particulate matter emissions from combustion, after filtration by pollution control equipment. A factor of 0.7 kg PM10 per tonne of waste is used (1.61 tonnes * 0.7 kg/tonne)."
        },
        {
          "flow_name": "Lead",
          "amount": 0.000161,
          "unit": "kg",
          "rationale": "Trace emissions of heavy metals like lead to air, after advanced flue gas treatment. A factor of 0.0001 kg Lead per tonne of waste is used (1.61 tonnes * 0.0001 kg/tonne)."
        },
        {
          "flow_name": "Cadmium",
          "amount": 0.000161,
          "unit": "kg",
          "rationale": "Trace emissions of heavy metals like cadmium to air, after advanced flue gas treatment. A factor of 0.0001 kg Cadmium per tonne of waste is used (1.61 tonnes * 0.0001 kg/tonne)."
        },
        {
          "flow_name": "Mercury",
          "amount": 0.000161,
          "unit": "kg",
          "rationale": "Trace emissions of heavy metals like mercury to air, after advanced flue gas treatment. A factor of 0.0001 kg Mercury per tonne of waste is used (1.61 tonnes * 0.0001 kg/tonne)."
        },
        {
          "flow_name": "Dioxins, expressed as 2,3,7,8-TCDD equivalents",
          "amount": 1.61e-09,
          "unit": "kg",
          "rationale": "Trace emissions of highly toxic dioxins and furans to air, even with advanced pollution control. A factor of 1 microgram TEQ per tonne of waste is used (1.61 tonnes * 1e-9 kg/tonne)."
        },
        {
          "flow_name": "Chemical oxygen demand",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Chemical oxygen demand in wastewater discharges, from ash quenching or scrubber water treatment, after effluent treatment. A factor of 2 kg COD per tonne of waste is used (1.61 tonnes * 2 kg/tonne)."
        },
        {
          "flow_name": "Lead",
          "amount": 1.61e-05,
          "unit": "kg",
          "rationale": "Trace emissions of heavy metals like lead to water, from treated wastewater discharges. A factor of 0.00001 kg Lead per tonne of waste is used (1.61 tonnes * 0.00001 kg/tonne)."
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
Total Processes: 9
Final Product: End-of-Life Treatment: Incineration of Polypropylene (PP) Waste
====================================================================================================

STAGE 1: CRUDE OIL EXTRACTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil
      Amount: 1000 kg
      Rationale: Primary raw material extracted from geological reservoirs, which serves as feedstock for petroleum-based products like polypropylene.

INPUT (6):
   1. └─ Diesel
      Amount: 40 kg
      Rationale: Fuel for powering drilling rigs, pumps, generators, and heavy machinery used in the extraction process.
   2. └─ Electricity
      Amount: 150 kWh
      Rationale: Energy for lighting, control systems, some pumps, and processing units on the extraction site (either grid or self-generated).
   3. └─ Water
      Amount: 200 kg
      Rationale: Used in drilling muds, well stimulation (e.g., water flooding for enhanced recovery), and various processing activities.
   4. └─ Drilling chemicals, unspecified
      Amount: 5 kg
      Rationale: Mixture of chemicals including bentonite, barite, polymers, lubricants, and corrosion inhibitors used in drilling fluids and well operations.
   5. └─ Steel, primary
      Amount: 0.5 kg
      Rationale: Material consumed for well casing, pipes, and maintenance of field infrastructure, allocated per unit of crude oil extracted.
   6. └─ Cement
      Amount: 1 kg
      Rationale: Used for cementing well casings to provide structural integrity and prevent fluid migration between geological formations.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 150 kg
      Rationale: Direct emissions from the combustion of diesel fuel in on-site machinery and power generation.
   2. └─ Carbon dioxide, fossil
      Amount: 75 kg
      Rationale: Indirect emissions associated with the upstream generation of purchased or self-generated electricity.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 5 kg
      Rationale: Fugitive emissions from leaks in wellheads, pipelines, processing equipment, and venting of associated natural gas.
   2. └─ Volatile organic compounds, non-methane
      Amount: 0.5 kg
      Rationale: Fugitive emissions from crude oil and associated gas, released through leaks and evaporation from storage tanks and processing.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.004 kg
      Rationale: Emissions from high-temperature combustion of diesel fuel in engines and generators.
   2. └─ Sulfur dioxide
      Amount: 0.2 kg
      Rationale: Emissions from the combustion of diesel fuel, depending on the sulfur content of the fuel.
   3. └─ Nitrogen oxides
      Amount: 0.8 kg
      Rationale: Emissions from high-temperature combustion of diesel fuel.
   4. └─ Occupation, industrial area
      Amount: 0.1 m2*year
      Rationale: Land area required for well pads, access roads, pipelines, and processing facilities, allocated annually per unit of crude oil extracted over the lifetime of the field.

WATER EMISSION (3):
   1. └─ Water, produced, to water
      Amount: 1000 kg
      Rationale: Brine (formation water) extracted along with crude oil, which often contains dissolved solids, hydrocarbons, and heavy metals. Assumed to be treated and discharged or reinjected, but represents a management burden.
   2. └─ Hydrocarbons, unspecified, to water
      Amount: 0.1 kg
      Rationale: Residual hydrocarbons present in treated produced water discharged to aquatic environments or from minor spills.
   3. └─ Heavy metals, unspecified, to water
      Amount: 0.001 kg
      Rationale: Trace amounts of heavy metals naturally present in formation water or released from equipment, discharged with treated water.

   └─ Flows to next stage

STAGE 2: NAPHTHA PRODUCTION (CRUDE OIL REFINING VIA ATMOSPHERIC DISTILLATION AND HYDROTREATING)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Naphtha, for cracking
      Amount: 1000 kg
      Rationale: This is the primary product of this stage, serving as a key feedstock for petrochemical steam cracking to produce olefins (e.g., ethylene, propylene) which are precursors for plastics like polypropylene. The amount is set as a representative unit for the process recipe.

INPUT (5):
   1. └─ Crude oil
      Amount: 5700 kg
      Rationale: The main raw material for naphtha production. A typical refinery yields approximately 15-20% naphtha by weight from crude oil. This amount assumes an average yield of ~17.5%.
   2. └─ Natural gas
      Amount: 90 kg
      Rationale: Used as a primary fuel for furnaces and reboilers to heat crude oil for distillation and other process heat requirements in the refinery.
   3. └─ Electricity
      Amount: 75 kWh
      Rationale: Required for operating pumps, compressors, cooling systems, control systems, and other electrical equipment within the refinery.
   4. └─ Water
      Amount: 300 kg
      Rationale: Utilized for various purposes including cooling, desalting crude oil, steam generation, and general process make-up water.
   5. └─ Hydrogen
      Amount: 10 kg
      Rationale: Consumed in the hydrotreating unit, a common process to remove sulfur, nitrogen, and other impurities from naphtha, making it a cleaner and more stable feedstock for cracking. Hydrogen is typically produced within the refinery from natural gas.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 250 kg
      Rationale: Direct emissions resulting from the combustion of natural gas in refinery furnaces and boilers for process heating.
   2. └─ Carbon dioxide, fossil
      Amount: 30 kg
      Rationale: Indirect emissions associated with the upstream generation of electricity consumed by the refinery, based on a typical grid carbon intensity (e.g., 0.4 kg CO2/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.45 kg
      Rationale: Emitted due to incomplete combustion of natural gas in furnaces and boilers, and minor fugitive releases from equipment.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.009 kg
      Rationale: Formed during high-temperature combustion of natural gas as a byproduct.
   2. └─ Nitrogen oxides (NOx), unspecified
      Amount: 0.014 kg
      Rationale: Formed during high-temperature combustion of natural gas in furnaces and boilers.
   3. └─ Sulfur dioxide
      Amount: 0.01 kg
      Rationale: Minor emissions from the combustion of natural gas (even 'clean' natural gas contains trace sulfur) and from the processing of crude oil if not fully captured.
   4. └─ Hydrocarbons, aliphatic, unspecified
      Amount: 5 kg
      Rationale: Fugitive emissions of volatile organic compounds (VOCs), predominantly naphtha vapors, from equipment leaks (valves, flanges), storage tanks, and process vents within the refinery.

WATER EMISSION (2):
   1. └─ Chemical oxygen demand (COD) to water
      Amount: 5 kg
      Rationale: Represents organic pollutants discharged in treated wastewater streams from desalting, cooling, and other process water, after treatment.
   2. └─ Oil and grease to water
      Amount: 0.1 kg
      Rationale: Small quantities of residual hydrocarbons discharged in treated wastewater from the refinery.

   └─ Flows to next stage

STAGE 3: PROPYLENE MONOMER PRODUCTION (STEAM CRACKING)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Propylene monomer
      Amount: 1610 kg
      Rationale: The main product of this stage, serving as the primary building block for polypropylene. The amount is derived directly from the 'Total weight of avoided PP waste: 1,610 kg' in the project context, assuming a near 1:1 mass conversion from monomer to polymer for simplicity in this upstream stage.

INPUT (5):
   1. └─ Naphtha
      Amount: 6440 kg
      Rationale: Primary hydrocarbon feedstock for steam cracking, which is the most common method for propylene production. This amount is based on a typical propylene yield of approximately 25% from naphtha feedstock (1610 kg propylene / 0.25 = 6440 kg naphtha).
   2. └─ Natural gas
      Amount: 805 kg
      Rationale: Used as fuel for the high-temperature cracking furnaces, steam generation, and reboilers in the distillation train. Estimated based on an energy consumption of approximately 25 MJ per kg of propylene produced via steam cracking (25 MJ/kg * 1610 kg = 40,250 MJ) and assuming natural gas has an energy density of roughly 50 MJ/kg (40,250 MJ / 50 MJ/kg = 805 kg).
   3. └─ Electricity
      Amount: 1610 kWh
      Rationale: Required for operating compressors, pumps, cooling systems, lighting, and general plant operations. Estimated at approximately 1 kWh per kg of propylene produced, a common industry average for such processes.
   4. └─ Water
      Amount: 11270 kg
      Rationale: Used extensively for steam production (required for the cracking process), cooling towers to dissipate heat, and as general process and utility water. Estimated at approximately 7 kg of water per kg of propylene produced.
   5. └─ Transport, freight, lorry, 16-32 metric ton, EURO5
      Amount: 644 tkm
      Rationale: Represents the transportation of the naphtha feedstock from a refinery to the propylene production plant. Calculated based on 6,440 kg of naphtha transported over an assumed average distance of 100 km (6,440 kg * 100 km = 644,000 kgkm, which is 644 tkm).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 2213.75 kg
      Rationale: Direct emissions resulting from the combustion of 805 kg of natural gas in the cracking furnaces. Assuming natural gas is primarily methane, 1 kg of CH4 produces approximately 2.75 kg of CO2 (805 kg * 2.75 kg CO2/kg CH4).
   2. └─ Carbon dioxide, fossil
      Amount: 805 kg
      Rationale: Indirect emissions attributed to the upstream generation of the 1,610 kWh of electricity consumed by the process. This is based on an average electricity grid emission factor of 0.5 kg CO2 per kWh, which is representative of many industrial electricity mixes (1610 kWh * 0.5 kg CO2/kWh).

METHANE EMISSION (3):
   1. └─ Methane, fossil
      Amount: 0.805 kg
      Rationale: Includes fugitive emissions from natural gas handling (e.g., leaks in pipelines, storage) and minor amounts from incomplete combustion in the furnaces. Estimated at approximately 0.1% of the natural gas fuel mass.
   2. └─ Methane, fossil
      Amount: 0.805 kg
      Rationale: Indirect fugitive methane emissions associated with the upstream production and distribution of electricity, particularly from natural gas extraction and power plant operations. Estimated at approximately 0.0005 kg CH4 per kWh of electricity.
   3. └─ Non-methane volatile organic compounds
      Amount: 0.032 kg
      Rationale: Fugitive emissions from equipment leaks (e.g., valves, flanges, pumps) and uncaptured process vents during the cracking and subsequent separation/purification of propylene. Estimated at approximately 20 grams per tonne of propylene produced (1.61 tonnes * 0.02 kg/tonne).

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.04 kg
      Rationale: Emissions from the high-temperature combustion of natural gas in the furnaces. Estimated at approximately 0.00005 kg N2O per kg of natural gas fuel.
   2. └─ Nitrous oxide
      Amount: 0.08 kg
      Rationale: Indirect emissions from high-temperature combustion processes in power plants during electricity generation. Estimated at approximately 0.00005 kg N2O per kWh of electricity.
   3. └─ Nitrogen oxides
      Amount: 5.635 kg
      Rationale: Formed during high-temperature combustion in both the direct process furnaces (from natural gas: 805 kg * 0.005 kg NOx/kg NG = 4.025 kg) and indirectly from power plants generating electricity (from 1610 kWh: 1610 kWh * 0.001 kg NOx/kWh = 1.61 kg), totalizing 5.635 kg.
   4. └─ Sulphur dioxide
      Amount: 0.01 kg
      Rationale: Emissions from residual sulfur content in the naphtha feedstock or natural gas fuel, or from minor process upsets. Modern refineries and chemical plants typically desulfurize feedstocks, leading to low SO2 emissions.
   5. └─ Chemical oxygen demand
      Amount: 0.161 kg
      Rationale: Represents the organic pollution load in wastewater discharged from the plant, even after undergoing treatment processes. Estimated at approximately 100 grams per tonne of propylene produced (1.61 tonnes * 0.1 kg/tonne).

   └─ Flows to next stage

STAGE 4: POLYPROPYLENE GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene (PP) granulate, virgin
      Amount: 1.0 kg
      Rationale: The main product output of this lifecycle stage. Polypropylene granulate is the primary form in which virgin PP is traded and used for manufacturing. The recipe is modeled per 1 kg for ease of scaling to the project's total avoided mass.

INPUT (7):
   1. └─ Propylene
      Amount: 1.03 kg
      Rationale: The primary monomer required for polypropylene polymerization. An amount slightly greater than 1 kg (approx. 3% excess) accounts for typical process losses, unreacted monomer, and side reactions that do not yield PP.
   2. └─ Catalyst, polymerization, mixed
      Amount: 0.005 kg
      Rationale: Ziegler-Natta or metallocene catalysts are essential for initiating and controlling the polymerization reaction. This amount (0.5% of final product mass) is a typical representation for various catalyst systems, including their carriers.
   3. └─ Additives, polymer
      Amount: 0.01 kg
      Rationale: Includes various substances like stabilizers, antioxidants, slip agents, and processing aids added to improve the final polymer's properties, durability, and processability. This represents about 1% of the final product mass, a common range for commodity plastics.
   4. └─ Electricity, medium voltage
      Amount: 5.0 kWh
      Rationale: Significant energy is required for various operations including driving polymerization reactors, operating extruders (for melting and pelletizing the polymer), powering pumps, cooling systems, and general plant utilities. This value represents an average for industrial PP production.
   5. └─ Heat, from natural gas
      Amount: 0.05 MJ
      Rationale: Process heat is needed for preheating raw materials, drying the polymer, and maintaining specific temperatures in certain polymerization stages. Assumed to be primarily generated through the combustion of natural gas.
   6. └─ Water, treated, industrial
      Amount: 0.05 kg
      Rationale: Used extensively for cooling processes, minor cleaning operations, and sometimes as a diluent or solvent in specific polymerization methods. While most cooling water is recirculated, a fresh input is required to compensate for evaporation and minor losses.
   7. └─ Transport, freight, average distance
      Amount: 0.5 tkm
      Rationale: Represents the aggregated average transport burden for delivering raw materials (propylene, catalysts, additives) to the production plant and for the finished PP granulate to a distribution hub. This value accounts for an average distance and weight of goods transported.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 2.5035 kg
      Rationale: Primarily from the combustion of fossil fuels in the upstream electricity generation mix (5 kWh * ~0.5 kg CO2/kWh = 2.5 kg CO2) and direct natural gas combustion for process heat (0.05 MJ_heat / 0.8_efficiency * 0.056 kg CO2/MJ_natural_gas = ~0.0035 kg CO2). These values are representative for average grid mixes and natural gas combustion efficiency.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0251 kg
      Rationale: Includes fugitive emissions and incomplete combustion from fossil fuels used in electricity generation (5 kWh * ~0.005 kg CH4/kWh = 0.025 kg CH4) and minor fugitive emissions associated with natural gas use for heat (approx. 0.0001 kg CH4).

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.00051 kg
      Rationale: Emitted from high-temperature combustion processes involved in electricity generation (5 kWh * ~0.0001 kg N2O/kWh = 0.0005 kg N2O) and minor amounts from natural gas combustion for heat (approx. 0.00001 kg N2O).
   2. └─ Sulfur dioxide
      Amount: 0.01 kg
      Rationale: Emissions primarily from the combustion of sulfur-containing fossil fuels (e.g., coal, heavy fuel oil) within the upstream electricity generation mix (5 kWh * ~0.002 kg SO2/kWh for an average grid).
   3. └─ Nitrogen oxides
      Amount: 0.005 kg
      Rationale: Formed at high temperatures during the combustion of fuels for electricity generation (5 kWh * ~0.001 kg NOx/kWh for an average grid mix).
   4. └─ Particulates, < 2.5 um
      Amount: 0.0005 kg
      Rationale: Fine particulate matter emissions resulting from fossil fuel combustion, predominantly in the electricity generation processes (5 kWh * ~0.0001 kg PM2.5/kWh for an average grid mix).
   5. └─ Propylene, to air
      Amount: 0.001 kg
      Rationale: Fugitive emissions of unreacted propylene monomer from reactor venting, storage tanks, and equipment leaks, despite efficient recovery and recycling systems. This represents a small fraction (approx. 0.1%) of the input propylene.

WASTE OUTPUT (1):
   1. └─ Waste water, industrial, untreated
      Amount: 0.05 kg
      Rationale: Discharge of used cooling water and minor process water that may contain trace contaminants and requires treatment before release. Assumed to be roughly equivalent to the input water that is not incorporated into the product or evaporated.

   └─ Flows to next stage

STAGE 5: PLASTIC CUTLERY MANUFACTURING (INJECTION MOLDING)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, disposable plastic (PP)
      Amount: 1 kg
      Rationale: The main product output of this manufacturing stage, produced via injection molding of polypropylene, meeting the average weight specifications for the project context's functional unit.

INPUT (9):
   1. └─ Polypropylene, granulate
      Amount: 1.05 kg
      Rationale: Primary raw material for plastic cutlery. An overage (5%) is accounted for typical production losses (e.g., sprues, runners, rejects) that are not fully recycled internally, representing the net input required to produce 1 kg of finished product.
   2. └─ Electricity, high voltage
      Amount: 2.5 kWh
      Rationale: Energy required for injection molding machines (heating plastic, injection into molds, clamping), chillers for mold cooling, auxiliary equipment, and general factory operations. This value is typical for molding 1 kg of polypropylene.
   3. └─ Water, industrial, cooling
      Amount: 0.1 kg
      Rationale: Water used primarily for cooling the molds and hydraulic systems via chillers. While often operating in a closed-loop system, there are evaporative losses and periodic blowdown requirements that necessitate fresh water input.
   4. └─ Transport, freight, lorry >16 metric ton, EURO5
      Amount: 0.525 ton*km
      Rationale: Transport of polypropylene granules from a regional supplier to the manufacturing plant. This is calculated for 1.05 kg of PP over an assumed average distance of 500 km (1.05 kg * 500 km = 525 kg*km = 0.525 ton*km).
   5. └─ Packaging, corrugated board
      Amount: 0.02 kg
      Rationale: Packaging material (e.g., cardboard boxes) used to pack the finished plastic cutlery for internal handling or shipment to the next stage (e.g., assembly, distribution).
   6. └─ Packaging, film, PE-LD
      Amount: 0.005 kg
      Rationale: Plastic film (e.g., low-density polyethylene) used for internal packaging or wrapping of individual cutlery sets or bulk packs within the cardboard boxes.
   7. └─ Lubricants, mineral oil
      Amount: 0.001 kg
      Rationale: Small quantities of lubricants required for the maintenance and smooth operation of injection molding machinery and auxiliary equipment over time.
   8. └─ Waste management, plastic, non-recyclable
      Amount: 0.02 kg
      Rationale: Management service for plastic waste generated during the manufacturing process that cannot be re-ground and reused (e.g., contaminated, degraded, or unrecyclable material).
   9. └─ Waste management, mixed municipal solid waste
      Amount: 0.01 kg
      Rationale: Management service for general factory waste, including minor office waste, non-recyclable packaging from incoming materials, and other miscellaneous refuse.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1.07 kg
      Rationale: Primary emissions result from electricity generation (estimated 2.5 kWh * 0.4 kg CO2/kWh for Singapore's grid mix, which is heavily natural gas-based) and the combustion of diesel for raw material transport (0.525 ton*km * ~0.1 kg CO2/ton*km). This aggregates to approximately 1.0 kg from electricity and 0.05 kg from transport.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 3.5e-05 kg
      Rationale: Minor fugitive emissions associated with natural gas extraction and combustion for electricity generation, and from incomplete combustion during heavy-duty transport.
   2. └─ Non-methane volatile organic compounds (NMVOC)
      Amount: 0.0001 kg
      Rationale: Low-level emissions of volatile organic compounds from the heating and processing of polypropylene during injection molding, as well as minor contributions from transport fuel combustion.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 3.5e-06 kg
      Rationale: Trace emissions from high-temperature combustion processes in electricity generation and heavy-duty transport.
   2. └─ Sulfur dioxide
      Amount: 0.0006 kg
      Rationale: Emissions mainly from electricity generation (due to trace sulfur in fuels or grid mix) and diesel combustion in transport.
   3. └─ Nitrogen oxides
      Amount: 0.0025 kg
      Rationale: Emissions from high-temperature combustion processes in electricity generation (natural gas turbines) and diesel engines for transport.
   4. └─ Particulate matter, < 2.5 um
      Amount: 0.00015 kg
      Rationale: Fine particulate emissions from combustion processes in electricity generation and transport.

WASTE OUTPUT (1):
   1. └─ Heat, waste
      Amount: 3.0 MJ
      Rationale: Waste heat generated by the injection molding machinery (motors, heaters, hydraulics) and cooling systems, representing energy dissipated to the environment.

   └─ Flows to next stage

STAGE 6: DISTRIBUTION TO DELIVERY SERVICES OF DISPOSABLE PLASTIC CUTLERY (SINGAPORE)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, disposable plastic (PP), at delivery service
      Amount: 230000 set
      Rationale: The functional output of this lifecycle stage, representing the provision of disposable plastic cutlery sets for 230,000 food delivery orders in Singapore, delivered to the end-consumer.

INPUT (3):
   1. └─ Diesel, low-sulfur
      Amount: 8.064 kg
      Rationale: Fuel for light commercial vehicles (e.g., vans or small lorries) used for bulk transport of 1,610 kg of plastic cutlery sets from a central distribution center to local food outlets/delivery hubs within Singapore. Calculation: Assumed 120 km total travel (e.g., 4 trips of 30 km each) for distributing 1.6 tonnes of cutlery * 8 L/100km (LCV efficiency) * 0.84 kg/L (diesel density).
   2. └─ Petrol, unleaded
      Amount: 21562.5 kg
      Rationale: Fuel for motorbikes, the predominant mode of last-mile food delivery in Singapore, for 230,000 individual delivery trips that include the plastic cutlery sets. Calculation: 230,000 trips * 5 km/trip (estimated average last-mile distance in Singapore) / 40 km/L (typical motorbike fuel efficiency) * 0.75 kg/L (petrol density).
   3. └─ Corrugated board, unbleached
      Amount: 172.5 kg
      Rationale: Secondary packaging material (cardboard cartons) used to transport the 1,610 kg of plastic cutlery in bulk from distribution centers to food outlets. These cartons are typically unpacked and discarded at the food outlets. Calculation: 230,000 sets / 1,000 sets/carton (assumed packing density) * 0.75 kg/carton (estimated carton weight).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 25.44 kg
      Rationale: Direct emissions from the combustion of diesel fuel used in light commercial vehicles for bulk distribution of plastic cutlery. (Calculated as 9.6 L diesel * 2.65 kg CO2/L).
   2. └─ Carbon dioxide, fossil
      Amount: 66125 kg
      Rationale: Direct emissions from the combustion of petrol fuel used in motorbikes for 230,000 last-mile deliveries. (Calculated as 28,750 L petrol * 2.3 kg CO2/L).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.00192 kg
      Rationale: Direct emissions from the incomplete combustion of diesel fuel in bulk transport vehicles. (Calculated as 9.6 L diesel * 0.0002 kg CH4/L).
   2. └─ Methane, fossil
      Amount: 8.625 kg
      Rationale: Direct emissions from the incomplete combustion of petrol fuel in motorbikes for last-mile deliveries. (Calculated as 28,750 L petrol * 0.0003 kg CH4/L).

OTHER EMISSION (8):
   1. └─ Nitrous oxide
      Amount: 0.00096 kg
      Rationale: Direct emissions from high-temperature combustion of diesel fuel in bulk transport vehicles. (Calculated as 9.6 L diesel * 0.0001 kg N2O/L).
   2. └─ Nitrogen oxides
      Amount: 0.048 kg
      Rationale: Direct emissions from the combustion of diesel fuel in bulk transport vehicles, contributing to air pollution. (Calculated as 9.6 L diesel * 0.005 kg NOx/L).
   3. └─ Particulates, < 2.5 um
      Amount: 0.00096 kg
      Rationale: Direct emissions of fine particulate matter from diesel combustion in bulk transport vehicles, affecting air quality. (Calculated as 9.6 L diesel * 0.0001 kg PM2.5/L).
   4. └─ Sulfur dioxide
      Amount: 4.8e-05 kg
      Rationale: Direct emissions from the combustion of low-sulfur diesel fuel in bulk transport vehicles. (Calculated as 9.6 L diesel * 0.000005 kg SO2/L).
   5. └─ Nitrous oxide
      Amount: 2.875 kg
      Rationale: Direct emissions from high-temperature combustion of petrol fuel in motorbikes for last-mile deliveries. (Calculated as 28,750 L petrol * 0.0001 kg N2O/L).
   6. └─ Nitrogen oxides
      Amount: 57.5 kg
      Rationale: Direct emissions from the combustion of petrol fuel in motorbikes for last-mile deliveries, contributing to air pollution. (Calculated as 28,750 L petrol * 0.002 kg NOx/L).
   7. └─ Particulates, < 2.5 um
      Amount: 1.4375 kg
      Rationale: Direct emissions of fine particulate matter from petrol combustion in motorbikes for last-mile deliveries, affecting air quality. (Calculated as 28,750 L petrol * 0.00005 kg PM2.5/L).
   8. └─ Sulfur dioxide
      Amount: 0.0575 kg
      Rationale: Direct emissions from the combustion of petrol fuel in motorbikes for last-mile deliveries. (Calculated as 28,750 L petrol * 0.000002 kg SO2/L).

   └─ Flows to next stage

STAGE 7: USE PHASE: PROVISION AND CONSUMPTION OF DISPOSABLE PLASTIC CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Disposable plastic cutlery set (PP), used
      Amount: 1610 kg
      Rationale: The main output of the use phase is the cutlery after it has served its function, now considered waste ready for end-of-life processing. This quantity represents the total weight of cutlery provided and used.

INPUT (2):
   1. └─ Disposable plastic cutlery set (PP)
      Amount: 1610 kg
      Rationale: The primary material input is the cutlery set itself, arriving from the previous lifecycle stage (e.g., packaging and distribution) ready for use by the consumer. This represents 230,000 sets at 7g each.
   2. └─ Petrol, unleaded
      Amount: 36225 kg
      Rationale: Fuel consumed for the last-mile delivery of the cutlery sets to the end-consumer. For 230,000 orders, assuming an average delivery distance of 7 km per order (round trip for a rider) and a scooter fuel efficiency of 3 L/100km, this equates to 48,300 L of petrol (approx. 36,225 kg assuming 0.75 kg/L density). This transport is directly associated with providing the cutlery for use, and its impact is avoided if cutlery is opted out.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 114108.75 kg
      Rationale: Direct emissions from the combustion of 36,225 kg of unleaded petrol used for last-mile delivery. Using an emission factor of 3.15 kg CO2 per kg petrol.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 28.98 kg
      Rationale: Emissions from incomplete combustion of 36,225 kg of unleaded petrol during last-mile delivery. Using an emission factor of 0.0008 kg CH4 per kg petrol.

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 1.08675 kg
      Rationale: Emissions from the high-temperature combustion of 36,225 kg of unleaded petrol during last-mile delivery. Using an emission factor of 0.00003 kg N2O per kg petrol.

   └─ Flows to next stage

STAGE 8: WASTE COLLECTION AND TRANSPORT OF PLASTIC WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer, at disposal facility
      Amount: 1610 kg
      Rationale: The main output of this stage, representing the total amount of avoided plastic waste transported to a disposal facility, as per project assumptions.

INPUT (1):
   1. └─ Diesel, ultra low sulfur
      Amount: 2.366 kg
      Rationale: Fuel consumed by the 16-ton waste collection and transport truck. Calculated based on: 40 km transport distance * average fuel consumption rate (0.35 L/km for a heavy-duty truck) = 14 L diesel. This total diesel is then allocated to the 1,610 kg of plastic waste assuming it constitutes a fraction of an average truck payload (e.g., 8,000 kg for mixed waste). Allocation: (1,610 kg / 8,000 kg) * 14 L * 0.84 kg/L = 2.366 kg.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 7.453 kg
      Rationale: Emissions from the combustion of 2.366 kg of diesel fuel. Calculated using a typical emission factor of 3.15 kg CO2 per kg diesel: 2.366 kg * 3.15 kg CO2/kg = 7.453 kg CO2.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.000473 kg
      Rationale: Incomplete combustion emissions from 2.366 kg of diesel fuel. Calculated using a typical emission factor of 0.0002 kg CH4 per kg diesel: 2.366 kg * 0.0002 kg CH4/kg = 0.000473 kg CH4.

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 0.000237 kg
      Rationale: High-temperature combustion emissions from 2.366 kg of diesel fuel. Calculated using a typical emission factor of 0.0001 kg N2O per kg diesel: 2.366 kg * 0.0001 kg N2O/kg = 0.000237 kg N2O.

   └─ Flows to next stage

STAGE 9: END-OF-LIFE TREATMENT: INCINERATION OF POLYPROPYLENE (PP) WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Waste, plastic, to incineration
      Amount: 1610 kg
      Rationale: As explicitly stated in the prompt, this flow represents the specific quantity of plastic waste (polypropylene) that is designated for incineration. In the context of the overall project goal to calculate avoided impacts, this flow identifies the waste stream that would have undergone this end-of-life treatment. While typically an input to an incineration process, for this specific request, it is defined as the functional output related to the avoided waste stream.

INPUT (7):
   1. └─ Transport, freight, lorry, 16-32 metric ton gross weight, EURO6
      Amount: 64400 t*km
      Rationale: Transportation of 1,610 kg of plastic waste over 40 km (1.61 t * 40 km = 64.4 t*km) from collection points to the incineration plant. Using 16-32t truck as 16t is specified, and typical for waste transport. Converted to t*km for standard LCA inventory.
   2. └─ Electricity, high voltage
      Amount: 161 kWh
      Rationale: Electricity consumed by the incineration plant for operational processes such as waste handling, furnace fans, pumps, and flue gas cleaning. A typical consumption factor of 100 kWh per tonne of waste is used (1.61 tonnes * 100 kWh/tonne).
   3. └─ Natural gas, high pressure
      Amount: 8.05 kg
      Rationale: Auxiliary fuel (natural gas) used for initial startup, flame stabilization, or maintaining optimal combustion temperatures. A factor of 5 kg of natural gas per tonne of waste is assumed (1.61 tonnes * 5 kg/tonne).
   4. └─ Water, deionised
      Amount: 322 kg
      Rationale: Water used for cooling, ash quenching, and flue gas treatment processes within the incineration plant. A factor of 200 kg of water per tonne of waste is assumed (1.61 tonnes * 200 kg/tonne).
   5. └─ Calcium hydroxide
      Amount: 48.3 kg
      Rationale: Lime (calcium hydroxide) is a common reagent used in flue gas treatment systems (e.g., dry or semi-dry scrubbers) to neutralize acid gases (e.g., HCl, SOx). A factor of 30 kg per tonne of waste is used (1.61 tonnes * 30 kg/tonne).
   6. └─ Activated carbon, powdered
      Amount: 3.22 kg
      Rationale: Activated carbon is injected into the flue gas stream to adsorb heavy metals, dioxins, and furans. A factor of 2 kg per tonne of waste is used (1.61 tonnes * 2 kg/tonne).
   7. └─ Urea
      Amount: 11.27 kg
      Rationale: Urea is used in Selective Non-Catalytic Reduction (SNCR) or Selective Catalytic Reduction (SCR) systems to reduce nitrogen oxides (NOx) emissions from the combustion process. A factor of 7 kg per tonne of waste is used (1.61 tonnes * 7 kg/tonne).

CO2 EMISSION 🔥 (3):
   1. └─ Carbon dioxide, fossil
      Amount: 5060 kg
      Rationale: Primary emission from the complete combustion of 1,610 kg of polypropylene (PP), a fossil-derived plastic. PP contains approximately 85.7% carbon by mass. (1610 kg PP * 0.857 C * (44 kg CO2 / 12 kg C) = 5060 kg CO2).
   2. └─ Carbon dioxide, fossil
      Amount: 22.14 kg
      Rationale: Emissions from the combustion of 8.05 kg of auxiliary natural gas (primarily methane). (8.05 kg CH4 * (44 kg CO2 / 16 kg CH4) = 22.14 kg CO2).
   3. └─ Carbon dioxide, fossil
      Amount: 72.45 kg
      Rationale: Indirect emissions associated with the generation of 161 kWh of grid electricity in Singapore, assuming an average emission factor of 0.45 kg CO2/kWh for the Singapore grid. (161 kWh * 0.45 kg CO2/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.008 kg
      Rationale: Minor fugitive emissions from incomplete combustion of natural gas used as auxiliary fuel. A factor of 0.001 kg CH4 per kg of natural gas is assumed (8.05 kg * 0.001).

OTHER EMISSION (12):
   1. └─ Nitrous oxide
      Amount: 0.0008 kg
      Rationale: Minor emissions of nitrous oxide from high-temperature combustion of natural gas. A factor of 0.0001 kg N2O per kg of natural gas is assumed (8.05 kg * 0.0001).
   2. └─ Nitrogen oxides
      Amount: 4.83 kg
      Rationale: Emissions of NOx formed during high-temperature combustion from nitrogen in the air and waste, even after abatement. A factor of 3 kg NOx per tonne of waste is used (1.61 tonnes * 3 kg/tonne).
   3. └─ Sulfur dioxide
      Amount: 0.161 kg
      Rationale: Emissions from the combustion of trace sulfur content in the waste, even after flue gas treatment. A low factor of 0.1 kg SO2 per tonne of waste is used (1.61 tonnes * 0.1 kg/tonne).
   4. └─ Hydrogen chloride
      Amount: 0.08 kg
      Rationale: Minor emissions of HCl from trace chlorine impurities in the plastic or other waste, after acid gas scrubbing. A low factor of 0.05 kg HCl per tonne of waste is used (1.61 tonnes * 0.05 kg/tonne).
   5. └─ Particulates, < 2.5 um
      Amount: 0.322 kg
      Rationale: Fine particulate matter emissions from combustion, after filtration by pollution control equipment. A factor of 0.2 kg PM2.5 per tonne of waste is used (1.61 tonnes * 0.2 kg/tonne).
   6. └─ Particulates, < 10 um
      Amount: 1.127 kg
      Rationale: Particulate matter emissions from combustion, after filtration by pollution control equipment. A factor of 0.7 kg PM10 per tonne of waste is used (1.61 tonnes * 0.7 kg/tonne).
   7. └─ Lead
      Amount: 0.000161 kg
      Rationale: Trace emissions of heavy metals like lead to air, after advanced flue gas treatment. A factor of 0.0001 kg Lead per tonne of waste is used (1.61 tonnes * 0.0001 kg/tonne).
   8. └─ Cadmium
      Amount: 0.000161 kg
      Rationale: Trace emissions of heavy metals like cadmium to air, after advanced flue gas treatment. A factor of 0.0001 kg Cadmium per tonne of waste is used (1.61 tonnes * 0.0001 kg/tonne).
   9. └─ Mercury
      Amount: 0.000161 kg
      Rationale: Trace emissions of heavy metals like mercury to air, after advanced flue gas treatment. A factor of 0.0001 kg Mercury per tonne of waste is used (1.61 tonnes * 0.0001 kg/tonne).
   10. └─ Dioxins, expressed as 2,3,7,8-TCDD equivalents
      Amount: 1.61e-09 kg
      Rationale: Trace emissions of highly toxic dioxins and furans to air, even with advanced pollution control. A factor of 1 microgram TEQ per tonne of waste is used (1.61 tonnes * 1e-9 kg/tonne).
   11. └─ Chemical oxygen demand
      Amount: 3.22 kg
      Rationale: Chemical oxygen demand in wastewater discharges, from ash quenching or scrubber water treatment, after effluent treatment. A factor of 2 kg COD per tonne of waste is used (1.61 tonnes * 2 kg/tonne).
   12. └─ Lead
      Amount: 1.61e-05 kg
      Rationale: Trace emissions of heavy metals like lead to water, from treated wastewater discharges. A factor of 0.00001 kg Lead per tonne of waste is used (1.61 tonnes * 0.00001 kg/tonne).

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 9 stages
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

Enter your choice (1-6):   Stopping...
  Stopping...
