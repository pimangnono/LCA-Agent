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
        "amount": 1000,
        "unit": "kg",
        "rationale": "Primary raw material extracted from geological reservoirs, serving as the fundamental feedstock for all petroleum-based products, including the naphtha used in polypropylene production."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 50,
          "unit": "kg",
          "rationale": "Fuel consumed by heavy machinery such as drilling rigs, pumps, generators, and on-site transport vehicles essential for the extraction operations."
        },
        {
          "flow_name": "Electricity, grid mix, low voltage",
          "amount": 150,
          "unit": "kWh",
          "rationale": "Electrical energy used for various purposes including powering downhole pumps, operating separation and processing equipment, lighting, instrumentation, and initial pipeline pumping from the wellhead."
        },
        {
          "flow_name": "Water, process",
          "amount": 500,
          "unit": "kg",
          "rationale": "Fresh or treated water required for drilling fluids (muds), well completion, and potentially for enhanced oil recovery techniques like water flooding or steam injection."
        },
        {
          "flow_name": "Drilling mud",
          "amount": 8,
          "unit": "kg",
          "rationale": "A complex mixture of water, clays (e.g., bentonite), barite (for density), and various chemical additives. It lubricates the drill bit, maintains wellbore pressure, and carries rock cuttings to the surface."
        },
        {
          "flow_name": "Oilfield chemicals, unspecified",
          "amount": 1,
          "unit": "kg",
          "rationale": "A range of specialty chemicals such as demulsifiers (to separate oil from water), corrosion inhibitors, scale inhibitors, and biocides, used in small quantities to optimize crude oil processing and maintain equipment integrity."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 157.5,
          "unit": "kg",
          "rationale": "Direct emissions resulting from the complete combustion of diesel fuel in engines and generators used during extraction (calculated as 50 kg diesel * 3.15 kg CO2/kg diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1.5,
          "unit": "kg",
          "rationale": "Fugitive emissions of methane from leaks in pipelines, valves, storage tanks, and incomplete combustion or intentional venting/flaring of associated natural gas from the reservoir."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Emissions generated during high-temperature combustion processes in diesel engines and power generators."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Emissions from the combustion of sulfur-containing diesel fuel used in the extraction process."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.5,
          "unit": "kg",
          "rationale": "Emissions resulting from the reaction of nitrogen and oxygen at high temperatures during the combustion of diesel fuel in internal combustion engines."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Fine particulate matter emitted from the incomplete combustion of diesel fuel in machinery engines."
        },
        {
          "flow_name": "Non-methane volatile organic compounds, fossil",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Fugitive emissions of hydrocarbons (other than methane) from crude oil storage tanks, processing equipment, and general handling operations at the well site."
        },
        {
          "flow_name": "Wastewater, industrial, unspecified",
          "amount": 3000,
          "unit": "kg",
          "rationale": "Large volumes of produced water (naturally occurring water from the reservoir) that are extracted along with crude oil and require treatment or disposal, often discharged to surface water or reinjected."
        },
        {
          "flow_name": "Hydrocarbons, aliphatic, unspecified",
          "amount": 0.3,
          "unit": "kg",
          "rationale": "Residual dissolved or dispersed hydrocarbons present in the discharged or treated produced water."
        },
        {
          "flow_name": "Dissolved solids, unspecified",
          "amount": 100,
          "unit": "kg",
          "rationale": "High concentrations of various salts (e.g., sodium chloride), minerals, and other inorganic compounds characteristic of produced water."
        },
        {
          "flow_name": "Land occupation, industrial, unspecified",
          "amount": 0.03,
          "unit": "m2*year",
          "rationale": "The direct land area occupied by drilling pads, access roads, pipelines, and processing facilities, amortized over the lifetime production of crude oil."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 75,
          "unit": "kg",
          "rationale": "Indirect emissions associated with the generation of 150 kWh of grid electricity consumed in the extraction process (based on an assumed average grid mix carbon intensity of 0.5 kg CO2/kWh)."
        }
      ]
    },
    {
      "name": "Naphtha Production (Refinery Distillation)",
      "output": {
        "flow_name": "Naphtha, for cracking",
        "amount": 3400,
        "unit": "kg",
        "rationale": "Main product of this stage, an intermediate feedstock for petrochemicals, specifically for the production of polypropylene. The amount is calculated based on an estimated requirement of 2.1 kg of naphtha per kg of polypropylene, for a total of 1610 kg of avoided PP in the overall project context."
      },
      "inputs": [
        {
          "flow_name": "Crude oil",
          "amount": 17000,
          "unit": "kg",
          "rationale": "Primary raw material for the fractional distillation process. Assumes an average naphtha yield of 20% by mass from crude oil (3400 kg naphtha / 0.20 = 17000 kg crude oil)."
        },
        {
          "flow_name": "Natural gas",
          "amount": 375,
          "unit": "kg",
          "rationale": "Direct fuel source for furnaces and reboilers in the crude distillation unit, providing thermal energy. Assumes approximately 15 GJ of thermal energy required for processing 17 tonnes of crude oil, with 1 GJ of natural gas being roughly 25 kg."
        },
        {
          "flow_name": "Electricity",
          "amount": 1275,
          "unit": "kWh",
          "rationale": "Electrical energy used for operating pumps, compressors, instrumentation, control systems, and lighting within the refinery unit. Assumes approximately 75 kWh per tonne of crude oil processed."
        },
        {
          "flow_name": "Water",
          "amount": 2550,
          "unit": "kg",
          "rationale": "Used extensively for cooling in heat exchangers, steam generation for reboilers and stripping, and general utility purposes within the refinery. Assumes approximately 150 kg of water per tonne of crude oil processed."
        },
        {
          "flow_name": "Refinery chemicals",
          "amount": 1.7,
          "unit": "kg",
          "rationale": "Various chemical additives such as corrosion inhibitors, anti-fouling agents, demulsifiers, and water treatment chemicals used for process optimization and maintenance. Assumes approximately 0.1 kg per tonne of crude oil processed."
        },
        {
          "flow_name": "Transport, crude oil by tanker (ocean)",
          "amount": 51000000,
          "unit": "kg*km",
          "rationale": "Represents the transportation of 17,000 kg of crude oil from the extraction point (e.g., offshore platform or major port) to the refinery. Assumes an average transport distance of 3,000 km by ocean tanker for international crude oil supply."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1438,
          "unit": "kg",
          "rationale": "Comprises direct emissions from the combustion of 375 kg natural gas (approx. 928 kg CO2, assuming 90% methane content, 1 kg CH4 yields 2.75 kg CO2) and indirect emissions from the generation of 1275 kWh of consumed electricity (approx. 510 kg CO2, based on a Singapore grid emission factor of 0.4 kg CO2/kWh)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 34.38,
          "unit": "kg",
          "rationale": "Includes fugitive emissions from leaks in refinery equipment (valves, flanges, pumps, storage tanks) representing about 0.2% of crude oil throughput (34 kg), plus minor incomplete combustion emissions from natural gas (0.1% of natural gas mass, or 0.38 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.019,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of natural gas in furnaces and boilers, typical for industrial combustion processes. Assumes approximately 0.005% of the natural gas mass."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 85,
          "unit": "kg",
          "rationale": "Fugitive emissions of various non-methane hydrocarbons from equipment leaks, storage tanks, and wastewater treatment systems within the refinery. Assumes approximately 0.5% of the crude oil throughput."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 5,
          "unit": "kg",
          "rationale": "Emissions primarily from the combustion of refinery fuel gas/oil (which can contain residual sulfur) and other process emissions, even after desulfurization steps. Assumes approximately 0.03% of the crude oil throughput."
        },
        {
          "flow_name": "Chemical oxygen demand (COD) to water",
          "amount": 3.4,
          "unit": "kg",
          "rationale": "Represents the organic pollution load in treated wastewater discharged from the refinery. Assumes approximately 0.2 kg of COD per tonne of crude oil processed."
        },
        {
          "flow_name": "Oil and grease to water",
          "amount": 1.36,
          "unit": "kg",
          "rationale": "Hydrocarbon contaminants and emulsified oils discharged with treated wastewater from various refinery operations. Assumes approximately 0.08 kg of oil and grease per tonne of crude oil processed."
        },
        {
          "flow_name": "Waste, hazardous, to final disposal",
          "amount": 0.51,
          "unit": "kg",
          "rationale": "Solid and semi-solid waste streams, such as tank bottoms, sludges from wastewater treatment, and potentially spent absorbents, which require specialized hazardous waste disposal. Assumes approximately 0.03 kg per tonne of crude oil processed."
        }
      ]
    },
    {
      "name": "Polypropylene Granulate Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1,
        "unit": "kg",
        "rationale": "The main product of this lifecycle stage, a primary plastic resin, ready for further processing into products like cutlery. The recipe is scaled for 1 kg of output, which can be multiplied for the total avoided quantity (1,610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Propylene, liquid",
          "amount": 1.05,
          "unit": "kg",
          "rationale": "The primary monomer, typically produced from naphtha cracking or propane dehydrogenation, which is polymerized to form polypropylene. An amount slightly greater than 1 kg accounts for polymerization efficiency and minor process losses."
        },
        {
          "flow_name": "Catalyst, Ziegler-Natta type",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "A common type of catalyst (e.g., based on titanium and magnesium chlorides) essential for the stereospecific polymerization of propylene. Used in very small quantities relative to the polymer mass."
        },
        {
          "flow_name": "Co-catalyst, aluminum alkyl",
          "amount": 0.0002,
          "unit": "kg",
          "rationale": "Used in conjunction with Ziegler-Natta catalysts to activate them, improve polymerization efficiency, and control polymer properties (e.g., triethylaluminum)."
        },
        {
          "flow_name": "Stabilizer, polymer",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Additives such as antioxidants and heat stabilizers are incorporated during compounding to prevent degradation of the polymer due to heat, oxygen, and UV radiation during processing and end-use."
        },
        {
          "flow_name": "Electricity, medium voltage, production mix",
          "amount": 0.8,
          "unit": "kWh",
          "rationale": "Electrical energy is required for operating various machinery including pumps, compressors, agitators, extruders, cooling systems, and control systems in the polymerization and granulation plants. This amount is typical for 1 kg of PP granulate production."
        },
        {
          "flow_name": "Heat, industrial, from natural gas",
          "amount": 10,
          "unit": "MJ",
          "rationale": "Provides essential process heat, typically as steam, for maintaining reaction temperatures, drying the polymer slurry/powder, and other thermal applications within the plant. Natural gas is a common fuel source for industrial heat."
        },
        {
          "flow_name": "Water, process, industrial use",
          "amount": 8,
          "unit": "kg",
          "rationale": "Used primarily for cooling reactors and equipment, generating steam, washing the polymer, and minor cleaning processes throughout the facility."
        },
        {
          "flow_name": "Nitrogen, liquid, from air separation",
          "amount": 0.05,
          "unit": "kg",
          "rationale": "Used as an inert gas to purge reactors, provide an oxygen-free atmosphere during polymerization, prevent unwanted side reactions, and ensure safety."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.48,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission resulting from the combustion of fossil fuels for electricity generation. Calculated based on 0.8 kWh electricity and an assumed average emission factor of 0.6 kg CO2/kWh for a typical industrial electricity mix."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "A potent greenhouse gas, emitted from fugitive sources and incomplete combustion during upstream electricity generation, particularly from natural gas-fired power plants."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 5e-05,
          "unit": "kg",
          "rationale": "Another greenhouse gas, released in small quantities from high-temperature combustion processes during electricity generation."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.001,
          "unit": "kg",
          "rationale": "Air pollutant primarily from the combustion of sulfur-containing fossil fuels (e.g., coal, heavy fuel oil) often present in an industrial electricity production mix."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Air pollutants formed during high-temperature combustion processes in power generation for electricity, contributing to smog and acid rain."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.56,
          "unit": "kg",
          "rationale": "Emission from the direct combustion of natural gas to produce industrial heat. Calculated based on 10 MJ heat and an assumed emission factor of 0.056 kg CO2/MJ for natural gas combustion."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1e-05,
          "unit": "kg",
          "rationale": "Trace emission from incomplete combustion of natural gas for industrial heat, and potential fugitive releases from the natural gas supply chain."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 1e-06,
          "unit": "kg",
          "rationale": "Trace emission from high-temperature combustion of natural gas for industrial heat."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.0005,
          "unit": "kg",
          "rationale": "Air pollutants from the high-temperature combustion of natural gas for industrial heat."
        },
        {
          "flow_name": "Propene",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Unreacted propylene monomer (propene) released as a volatile organic compound (VOC) to the air during polymerization, degassing, and downstream processing steps."
        },
        {
          "flow_name": "Non-methane volatile organic compounds",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "General category for various VOCs, potentially from additives, minor side reactions, or processing aids, released to the air."
        },
        {
          "flow_name": "Dust, inorganic",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Particulate emissions, including catalyst fines or polymer dust, released to air during material handling, drying, and extrusion processes."
        },
        {
          "flow_name": "Chemical oxygen demand (COD)",
          "amount": 0.005,
          "unit": "kg",
          "rationale": "Indicator of organic pollution in discharged wastewater, originating from trace monomers, oligomers, or processing aids that require oxygen for microbial degradation."
        },
        {
          "flow_name": "Total organic carbon (TOC)",
          "amount": 0.002,
          "unit": "kg",
          "rationale": "Measure of the total amount of carbon in organic compounds present in wastewater, reflecting unreacted organics or byproducts discharged."
        },
        {
          "flow_name": "Titanium (ion)",
          "amount": 5e-06,
          "unit": "kg",
          "rationale": "Trace heavy metal emission to water, primarily from residues of titanium-containing Ziegler-Natta catalysts used in the polymerization process, discharged with treated wastewater."
        }
      ]
    },
    {
      "name": "Plastic Cutlery Injection Molding and Packaging",
      "output": {
        "flow_name": "Cutlery set, polypropylene, disposable",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total weight of polypropylene cutlery sets produced, based on the project's functional unit (230,000 sets at 7g each)."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene, granules",
          "amount": 1610,
          "unit": "kg",
          "rationale": "Primary raw material for the plastic cutlery. Assumed to be the net amount required for the product, with process losses either recycled or accounted for in upstream production."
        },
        {
          "flow_name": "Electricity, grid, industrial",
          "amount": 4025,
          "unit": "kWh",
          "rationale": "Energy required for injection molding machines (heating, injection, cooling), auxiliary equipment (e.g., chillers, conveyors), lighting, and general factory operations. (Estimate: 2.5 kWh/kg of plastic product)."
        },
        {
          "flow_name": "Low-density polyethylene, granulate",
          "amount": 345,
          "unit": "kg",
          "rationale": "Material for individual plastic bags or film wrapping for the cutlery sets. (Estimate: 1.5g per 7g set, for 230,000 sets)."
        },
        {
          "flow_name": "Corrugated board, unbleached",
          "amount": 161,
          "unit": "kg",
          "rationale": "Material for cardboard boxes used to transport bulk packaged cutlery sets. (Estimate: 350g per box, with 500 sets per box = 460 boxes)."
        },
        {
          "flow_name": "Water, tap, industrial",
          "amount": 1288,
          "unit": "kg",
          "rationale": "Water used for cooling systems of injection molding machines, humidification (if applicable), and general facility operations. (Estimate: 0.8 L/kg of plastic product)."
        },
        {
          "flow_name": "Transport, freight, lorry, >16 tonne, Euro6",
          "amount": 322000,
          "unit": "kg*km",
          "rationale": "Transportation of polypropylene granules from a supplier/port to the manufacturing facility. (Estimate: 1610 kg * 200 km)."
        },
        {
          "flow_name": "Transport, freight, lorry, 3.5-7.5 tonne, Euro6",
          "amount": 50600,
          "unit": "kg*km",
          "rationale": "Transportation of packaging materials (LDPE film and corrugated board) to the manufacturing facility. (Estimate: 506 kg * 100 km)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2050.77,
          "unit": "kg",
          "rationale": "Combined emissions from electricity generation (approx. 0.5 kg CO2/kWh for 4025 kWh) and diesel combustion for raw material and packaging transport (approx. 0.1 kg CO2/tonne-km for 322 tonne-km and 0.12 kg CO2/tonne-km for 50.6 tonne-km)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 20.32,
          "unit": "kg",
          "rationale": "Combined fugitive and incomplete combustion emissions from fossil fuel power generation for electricity (approx. 0.005 kg CH4/kWh for 4025 kWh) and diesel transport (approx. 0.0005-0.0006 kg CH4/tonne-km)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.42,
          "unit": "kg",
          "rationale": "Combined high-temperature combustion emissions from fossil fuel power generation for electricity (approx. 0.0001 kg N2O/kWh for 4025 kWh) and diesel transport (approx. 0.00005-0.00006 kg N2O/tonne-km)."
        }
      ]
    },
    {
      "name": "Distribution to Delivery Services for PP Cutlery",
      "output": {
        "flow_name": "Cutlery set, polypropylene, disposable, at delivery service hub",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total mass of disposable polypropylene cutlery sets successfully delivered to various delivery service hubs in Singapore, making the product available for integration into food delivery orders. This represents the functional output of this lifecycle stage."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 21.896,
          "unit": "kg",
          "rationale": "Fuel consumed for the transportation of the cutlery sets. This includes diesel for international sea freight (estimated 12.88 kg for 1610 kg over 2000 km, e.g., from a regional manufacturing hub) and local road freight (estimated 9.016 kg for 1610 kg over 70 km, from port/warehouse to delivery service hubs within Singapore)."
        },
        {
          "flow_name": "Electricity, grid mix, Singapore",
          "amount": 16.1,
          "unit": "kWh",
          "rationale": "Energy consumption for warehousing and handling operations, including lighting, minor equipment, and potentially electric forklifts, associated with the storage and preparation of the cutlery sets for local distribution. Estimated at 0.01 kWh per kg of product handled (1610 kg * 0.01 kWh/kg)."
        },
        {
          "flow_name": "Plastic film, LLDPE",
          "amount": 1,
          "unit": "kg",
          "rationale": "Secondary packaging material (specifically stretch wrap) used to secure cutlery boxes on pallets during storage and transport within the distribution network. This protects the product and facilitates efficient handling. Estimated 0.5 kg per pallet for two pallets (1.61 tons)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 68.97,
          "unit": "kg",
          "rationale": "Direct emissions from the combustion of 21.896 kg of diesel fuel (for both sea and road transport). Based on an average emission factor of 3.15 kg CO2 per kg diesel (21.896 kg * 3.15 kg/kg)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0044,
          "unit": "kg",
          "rationale": "Emissions of methane due to incomplete combustion of 21.896 kg of diesel fuel during transport activities. Based on an average emission factor of 0.0002 kg CH4 per kg diesel (21.896 kg * 0.0002 kg/kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0013,
          "unit": "kg",
          "rationale": "Emissions of nitrous oxide, a potent greenhouse gas, from high-temperature combustion processes in diesel engines during transport (21.896 kg diesel). Based on an average emission factor of 0.00006 kg N2O per kg diesel (21.896 kg * 0.00006 kg/kg)."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 6.44,
          "unit": "kg",
          "rationale": "Indirect emissions from the generation of 16.1 kWh of electricity consumed for warehousing in Singapore. Based on Singapore's electricity grid mix (predominantly natural gas-fired power plants) with an approximate average emission factor of 0.4 kg CO2e per kWh (16.1 kWh * 0.4 kg/kWh)."
        }
      ]
    },
    {
      "name": "Use Phase (Provision for Food Delivery) of PP Cutlery",
      "output": {
        "flow_name": "Cutlery set, polypropylene, disposable, after use",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The primary output of the 'use phase' for a disposable item is the product in its post-consumption state, ready for transition to the end-of-life stage. This amount represents the total mass of 230,000 used polypropylene cutlery sets (230,000 sets * 7 grams/set = 1,610 kg)."
      },
      "inputs": [
        {
          "flow_name": "Gasoline, unleaded",
          "amount": 41400,
          "unit": "kg",
          "rationale": "Fuel consumed by delivery motorcycles for the last-mile transport of 230,000 food orders, each containing a plastic cutlery set. This is calculated based on: 230,000 orders * 8 km/order (average delivery distance) * (3 L gasoline / 100 km) (typical motorcycle fuel efficiency) * 0.75 kg/L (average density of unleaded gasoline)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 126960,
          "unit": "kg",
          "rationale": "Direct emissions from the complete combustion of 41,400 kg (55,200 L) of unleaded gasoline in delivery motorcycles. An approximate emission factor of 2.3 kg CO2 per liter of gasoline is used."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 276,
          "unit": "kg",
          "rationale": "Emissions from the incomplete combustion of unleaded gasoline in delivery motorcycles. An approximate emission factor of 0.005 kg CH4 per liter of gasoline is used."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 16.56,
          "unit": "kg",
          "rationale": "Emissions from high-temperature combustion of unleaded gasoline in delivery motorcycles. An approximate emission factor of 0.0003 kg N2O per liter of gasoline is used."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 386.4,
          "unit": "kg",
          "rationale": "Emissions of various nitrogen oxides (NOx) resulting from high-temperature combustion of gasoline in delivery motorcycles. An approximate emission factor of 0.007 kg NOx per liter of gasoline is used."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 5.52,
          "unit": "kg",
          "rationale": "Emissions from the combustion of residual sulfur content in unleaded gasoline in delivery motorcycles. An approximate emission factor of 0.0001 kg SO2 per liter of gasoline is used for low-sulfur fuels."
        },
        {
          "flow_name": "Particulate matter, < 2.5 um",
          "amount": 27.6,
          "unit": "kg",
          "rationale": "Emissions of fine particulate matter (PM2.5) from gasoline combustion in delivery motorcycles, which contribute to air pollution. An approximate emission factor of 0.0005 kg PM2.5 per liter of gasoline is used."
        },
        {
          "flow_name": "Carbon monoxide, fossil",
          "amount": 2760,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of gasoline in delivery motorcycles, a common pollutant. An approximate emission factor of 0.05 kg CO per liter of gasoline is used."
        },
        {
          "flow_name": "Non-methane volatile organic compounds",
          "amount": 1104,
          "unit": "kg",
          "rationale": "Emissions of unburnt hydrocarbons and other organic compounds (NMVOCs) from gasoline combustion in delivery motorcycles. An approximate emission factor of 0.02 kg NMVOC per liter of gasoline is used."
        }
      ]
    },
    {
      "name": "Waste Collection and Transport of Plastic Waste",
      "output": {
        "flow_name": "Plastic waste, mixed, collected and transported",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main service output of this stage, representing the collected and transported amount of plastic waste (1,610 kg), as derived from the project context's 'total weight of avoided PP waste'."
      },
      "inputs": [
        {
          "flow_name": "Diesel, low-sulfur",
          "amount": 42.75,
          "unit": "L",
          "rationale": "Fuel required for both the collection activities and the subsequent transport of the 1,610 kg of plastic waste. This is calculated as: \n  1.  Collection: An estimated 0.015 kg diesel per kg of collected waste, which for 1,610 kg of waste equals 24.15 kg diesel (~28.75 L, using a diesel density of 0.84 kg/L). This accounts for stop-and-go driving and compaction. \n  2.  End-of-life Transport: 14 L for the 40 km transport to an end-of-life facility using a 16-ton heavy-duty truck (at an estimated consumption rate of 0.35 L/km for heavy trucks). \nTotal diesel = 28.75 L + 14 L = 42.75 L."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 114.18,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission from the complete combustion of 42.75 L of diesel fuel (using an average emission factor of 2.67 kg CO2 per liter of diesel)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1.28,
          "unit": "kg",
          "rationale": "Emissions of various nitrogen oxides (NOx) resulting from high-temperature combustion of diesel fuel in the truck engine (using an average emission factor of 0.03 kg NOx per liter of diesel)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0064,
          "unit": "kg",
          "rationale": "Minor greenhouse gas emission from incomplete combustion of diesel fuel in the truck engine (using an average emission factor of 0.00015 kg CH4 per liter of diesel)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0171,
          "unit": "kg",
          "rationale": "Greenhouse gas emission from high-temperature combustion of diesel fuel, often formed through nitrogen-containing compounds (using an average emission factor of 0.0004 kg N2O per liter of diesel)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0299,
          "unit": "kg",
          "rationale": "Fine particulate matter emissions from diesel engine combustion, contributing to air quality issues (using an average emission factor of 0.0007 kg PM2.5 per liter of diesel)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.0043,
          "unit": "kg",
          "rationale": "Emissions resulting from the combustion of trace sulfur content present in low-sulfur diesel fuel (using an average emission factor of 0.0001 kg SO2 per liter of diesel)."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment (Incineration in Singapore) - Plastic Waste",
      "output": {
        "flow_name": "Waste, plastic, to incineration",
        "amount": 1610,
        "unit": "kg",
        "rationale": "This represents the 1,610 kg of polypropylene plastic waste (from 230,000 avoided cutlery sets) that is directed to and undergoes the incineration process at a Waste-to-Energy plant in Singapore."
      },
      "inputs": [
        {
          "flow_name": "Transport, freight, lorry >16 metric ton, EURO5, RER",
          "amount": 64.4,
          "unit": "t*km",
          "rationale": "Transport of 1,610 kg (1.61 tonnes) of collected plastic waste from collection points to the Waste-to-Energy (WTE) plant over an assumed distance of 40 km (1.61 t * 40 km = 64.4 t*km)."
        },
        {
          "flow_name": "Electricity, from grid, SG",
          "amount": 161,
          "unit": "kWh",
          "rationale": "Auxiliary electricity consumed by the WTE plant for operational needs such as waste handling, pumps, fans, and powering the flue gas treatment systems. Estimated at 100 kWh per tonne of waste."
        },
        {
          "flow_name": "Calcium hydroxide",
          "amount": 32.2,
          "unit": "kg",
          "rationale": "Lime (calcium hydroxide) used in the flue gas treatment system to neutralize acid gases (e.g., HCl, SOx) generated during the combustion process. Estimated at 20 kg per tonne of waste."
        },
        {
          "flow_name": "Activated carbon",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Activated carbon used in the flue gas treatment system for the adsorption of heavy metals, dioxins, and furans to ensure compliance with air emission standards. Estimated at 2 kg per tonne of waste."
        },
        {
          "flow_name": "Water, tap",
          "amount": 1207.5,
          "unit": "kg",
          "rationale": "Water used for cooling purposes, quenching of bottom ash, and in wet scrubbers if present in the flue gas treatment train. Estimated at 0.75 m\u00b3 (or kg) per tonne of waste."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5082.2,
          "unit": "kg",
          "rationale": "Primary emission from the complete combustion of 1,610 kg of fossil-derived polypropylene (approx. 5017.8 kg) combined with indirect emissions from the generation of 161 kWh of auxiliary grid electricity (approx. 64.4 kg, based on Singapore's gas-heavy grid mix)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.813,
          "unit": "kg",
          "rationale": "Emissions from incomplete combustion of fossil-derived polypropylene (estimated at 0.5 kg/tonne, so 0.805 kg) combined with trace emissions from auxiliary electricity generation (approx. 0.008 kg)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.08211,
          "unit": "kg",
          "rationale": "Formed at high temperatures during the combustion process from atmospheric nitrogen (estimated at 0.05 kg/tonne, so 0.0805 kg) and trace emissions from auxiliary electricity generation (approx. 0.0016 kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 4.83,
          "unit": "kg",
          "rationale": "Formed from atmospheric nitrogen at high temperatures in the combustion chamber during incineration of plastic waste (estimated at 3 kg/tonne of waste)."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "Minor emission resulting from trace sulphur impurities present in the plastic waste or auxiliary fuels used in the incineration process (estimated at 0.1 kg/tonne of waste)."
        },
        {
          "flow_name": "Hydrogen chloride",
          "amount": 0.0161,
          "unit": "kg",
          "rationale": "Minor emission assuming very small amounts of chlorinated impurities or trace PVC contamination in the plastic waste stream (estimated at 0.01 kg/tonne of waste)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "Fine particulate matter that can escape even advanced flue gas treatment systems during the incineration process (estimated at 0.1 kg/tonne of waste)."
        },
        {
          "flow_name": "Mercury",
          "amount": 0.000161,
          "unit": "kg",
          "rationale": "Trace heavy metal emission, primarily from impurities in the plastic or collected dust, partially captured by flue gas treatment (estimated at 0.0001 kg/tonne of waste)."
        },
        {
          "flow_name": "Lead",
          "amount": 0.00161,
          "unit": "kg",
          "rationale": "Trace heavy metal emission, often from pigments or impurities in plastic, partially captured by flue gas treatment (estimated at 0.001 kg/tonne of waste)."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment (Incineration in Singapore) - Plastic Waste"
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
Final Product: End-of-Life Treatment (Incineration in Singapore) - Plastic Waste
====================================================================================================

STAGE 1: RAW MATERIAL EXTRACTION (CRUDE OIL)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil
      Amount: 1000 kg
      Rationale: Primary raw material extracted from geological reservoirs, serving as the fundamental feedstock for all petroleum-based products, including the naphtha used in polypropylene production.

INPUT (5):
   1. └─ Diesel
      Amount: 50 kg
      Rationale: Fuel consumed by heavy machinery such as drilling rigs, pumps, generators, and on-site transport vehicles essential for the extraction operations.
   2. └─ Electricity, grid mix, low voltage
      Amount: 150 kWh
      Rationale: Electrical energy used for various purposes including powering downhole pumps, operating separation and processing equipment, lighting, instrumentation, and initial pipeline pumping from the wellhead.
   3. └─ Water, process
      Amount: 500 kg
      Rationale: Fresh or treated water required for drilling fluids (muds), well completion, and potentially for enhanced oil recovery techniques like water flooding or steam injection.
   4. └─ Drilling mud
      Amount: 8 kg
      Rationale: A complex mixture of water, clays (e.g., bentonite), barite (for density), and various chemical additives. It lubricates the drill bit, maintains wellbore pressure, and carries rock cuttings to the surface.
   5. └─ Oilfield chemicals, unspecified
      Amount: 1 kg
      Rationale: A range of specialty chemicals such as demulsifiers (to separate oil from water), corrosion inhibitors, scale inhibitors, and biocides, used in small quantities to optimize crude oil processing and maintain equipment integrity.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 157.5 kg
      Rationale: Direct emissions resulting from the complete combustion of diesel fuel in engines and generators used during extraction (calculated as 50 kg diesel * 3.15 kg CO2/kg diesel).
   2. └─ Carbon dioxide, fossil
      Amount: 75 kg
      Rationale: Indirect emissions associated with the generation of 150 kWh of grid electricity consumed in the extraction process (based on an assumed average grid mix carbon intensity of 0.5 kg CO2/kWh).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 1.5 kg
      Rationale: Fugitive emissions of methane from leaks in pipelines, valves, storage tanks, and incomplete combustion or intentional venting/flaring of associated natural gas from the reservoir.
   2. └─ Non-methane volatile organic compounds, fossil
      Amount: 0.2 kg
      Rationale: Fugitive emissions of hydrocarbons (other than methane) from crude oil storage tanks, processing equipment, and general handling operations at the well site.

OTHER EMISSION (7):
   1. └─ Nitrous oxide
      Amount: 0.005 kg
      Rationale: Emissions generated during high-temperature combustion processes in diesel engines and power generators.
   2. └─ Sulphur dioxide
      Amount: 0.05 kg
      Rationale: Emissions from the combustion of sulfur-containing diesel fuel used in the extraction process.
   3. └─ Nitrogen oxides
      Amount: 0.5 kg
      Rationale: Emissions resulting from the reaction of nitrogen and oxygen at high temperatures during the combustion of diesel fuel in internal combustion engines.
   4. └─ Particulates, < 2.5 um
      Amount: 0.1 kg
      Rationale: Fine particulate matter emitted from the incomplete combustion of diesel fuel in machinery engines.
   5. └─ Hydrocarbons, aliphatic, unspecified
      Amount: 0.3 kg
      Rationale: Residual dissolved or dispersed hydrocarbons present in the discharged or treated produced water.
   6. └─ Dissolved solids, unspecified
      Amount: 100 kg
      Rationale: High concentrations of various salts (e.g., sodium chloride), minerals, and other inorganic compounds characteristic of produced water.
   7. └─ Land occupation, industrial, unspecified
      Amount: 0.03 m2*year
      Rationale: The direct land area occupied by drilling pads, access roads, pipelines, and processing facilities, amortized over the lifetime production of crude oil.

WASTE OUTPUT (1):
   1. └─ Wastewater, industrial, unspecified
      Amount: 3000 kg
      Rationale: Large volumes of produced water (naturally occurring water from the reservoir) that are extracted along with crude oil and require treatment or disposal, often discharged to surface water or reinjected.

   └─ Flows to next stage

STAGE 2: NAPHTHA PRODUCTION (REFINERY DISTILLATION)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Naphtha, for cracking
      Amount: 3400 kg
      Rationale: Main product of this stage, an intermediate feedstock for petrochemicals, specifically for the production of polypropylene. The amount is calculated based on an estimated requirement of 2.1 kg of naphtha per kg of polypropylene, for a total of 1610 kg of avoided PP in the overall project context.

INPUT (6):
   1. └─ Crude oil
      Amount: 17000 kg
      Rationale: Primary raw material for the fractional distillation process. Assumes an average naphtha yield of 20% by mass from crude oil (3400 kg naphtha / 0.20 = 17000 kg crude oil).
   2. └─ Natural gas
      Amount: 375 kg
      Rationale: Direct fuel source for furnaces and reboilers in the crude distillation unit, providing thermal energy. Assumes approximately 15 GJ of thermal energy required for processing 17 tonnes of crude oil, with 1 GJ of natural gas being roughly 25 kg.
   3. └─ Electricity
      Amount: 1275 kWh
      Rationale: Electrical energy used for operating pumps, compressors, instrumentation, control systems, and lighting within the refinery unit. Assumes approximately 75 kWh per tonne of crude oil processed.
   4. └─ Water
      Amount: 2550 kg
      Rationale: Used extensively for cooling in heat exchangers, steam generation for reboilers and stripping, and general utility purposes within the refinery. Assumes approximately 150 kg of water per tonne of crude oil processed.
   5. └─ Refinery chemicals
      Amount: 1.7 kg
      Rationale: Various chemical additives such as corrosion inhibitors, anti-fouling agents, demulsifiers, and water treatment chemicals used for process optimization and maintenance. Assumes approximately 0.1 kg per tonne of crude oil processed.
   6. └─ Transport, crude oil by tanker (ocean)
      Amount: 51000000 kg*km
      Rationale: Represents the transportation of 17,000 kg of crude oil from the extraction point (e.g., offshore platform or major port) to the refinery. Assumes an average transport distance of 3,000 km by ocean tanker for international crude oil supply.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1438 kg
      Rationale: Comprises direct emissions from the combustion of 375 kg natural gas (approx. 928 kg CO2, assuming 90% methane content, 1 kg CH4 yields 2.75 kg CO2) and indirect emissions from the generation of 1275 kWh of consumed electricity (approx. 510 kg CO2, based on a Singapore grid emission factor of 0.4 kg CO2/kWh).

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 34.38 kg
      Rationale: Includes fugitive emissions from leaks in refinery equipment (valves, flanges, pumps, storage tanks) representing about 0.2% of crude oil throughput (34 kg), plus minor incomplete combustion emissions from natural gas (0.1% of natural gas mass, or 0.38 kg).
   2. └─ Volatile organic compounds, non-methane
      Amount: 85 kg
      Rationale: Fugitive emissions of various non-methane hydrocarbons from equipment leaks, storage tanks, and wastewater treatment systems within the refinery. Assumes approximately 0.5% of the crude oil throughput.

OTHER EMISSION (2):
   1. └─ Nitrous oxide
      Amount: 0.019 kg
      Rationale: Emissions from high-temperature combustion of natural gas in furnaces and boilers, typical for industrial combustion processes. Assumes approximately 0.005% of the natural gas mass.
   2. └─ Sulfur dioxide
      Amount: 5 kg
      Rationale: Emissions primarily from the combustion of refinery fuel gas/oil (which can contain residual sulfur) and other process emissions, even after desulfurization steps. Assumes approximately 0.03% of the crude oil throughput.

WATER EMISSION (2):
   1. └─ Chemical oxygen demand (COD) to water
      Amount: 3.4 kg
      Rationale: Represents the organic pollution load in treated wastewater discharged from the refinery. Assumes approximately 0.2 kg of COD per tonne of crude oil processed.
   2. └─ Oil and grease to water
      Amount: 1.36 kg
      Rationale: Hydrocarbon contaminants and emulsified oils discharged with treated wastewater from various refinery operations. Assumes approximately 0.08 kg of oil and grease per tonne of crude oil processed.

WASTE OUTPUT (1):
   1. └─ Waste, hazardous, to final disposal
      Amount: 0.51 kg
      Rationale: Solid and semi-solid waste streams, such as tank bottoms, sludges from wastewater treatment, and potentially spent absorbents, which require specialized hazardous waste disposal. Assumes approximately 0.03 kg per tonne of crude oil processed.

   └─ Flows to next stage

STAGE 3: POLYPROPYLENE GRANULATE PRODUCTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene granulate, virgin
      Amount: 1 kg
      Rationale: The main product of this lifecycle stage, a primary plastic resin, ready for further processing into products like cutlery. The recipe is scaled for 1 kg of output, which can be multiplied for the total avoided quantity (1,610 kg).

INPUT (8):
   1. └─ Propylene, liquid
      Amount: 1.05 kg
      Rationale: The primary monomer, typically produced from naphtha cracking or propane dehydrogenation, which is polymerized to form polypropylene. An amount slightly greater than 1 kg accounts for polymerization efficiency and minor process losses.
   2. └─ Catalyst, Ziegler-Natta type
      Amount: 0.0005 kg
      Rationale: A common type of catalyst (e.g., based on titanium and magnesium chlorides) essential for the stereospecific polymerization of propylene. Used in very small quantities relative to the polymer mass.
   3. └─ Co-catalyst, aluminum alkyl
      Amount: 0.0002 kg
      Rationale: Used in conjunction with Ziegler-Natta catalysts to activate them, improve polymerization efficiency, and control polymer properties (e.g., triethylaluminum).
   4. └─ Stabilizer, polymer
      Amount: 0.001 kg
      Rationale: Additives such as antioxidants and heat stabilizers are incorporated during compounding to prevent degradation of the polymer due to heat, oxygen, and UV radiation during processing and end-use.
   5. └─ Electricity, medium voltage, production mix
      Amount: 0.8 kWh
      Rationale: Electrical energy is required for operating various machinery including pumps, compressors, agitators, extruders, cooling systems, and control systems in the polymerization and granulation plants. This amount is typical for 1 kg of PP granulate production.
   6. └─ Heat, industrial, from natural gas
      Amount: 10 MJ
      Rationale: Provides essential process heat, typically as steam, for maintaining reaction temperatures, drying the polymer slurry/powder, and other thermal applications within the plant. Natural gas is a common fuel source for industrial heat.
   7. └─ Water, process, industrial use
      Amount: 8 kg
      Rationale: Used primarily for cooling reactors and equipment, generating steam, washing the polymer, and minor cleaning processes throughout the facility.
   8. └─ Nitrogen, liquid, from air separation
      Amount: 0.05 kg
      Rationale: Used as an inert gas to purge reactors, provide an oxygen-free atmosphere during polymerization, prevent unwanted side reactions, and ensure safety.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 0.48 kg
      Rationale: Primary greenhouse gas emission resulting from the combustion of fossil fuels for electricity generation. Calculated based on 0.8 kWh electricity and an assumed average emission factor of 0.6 kg CO2/kWh for a typical industrial electricity mix.
   2. └─ Carbon dioxide, fossil
      Amount: 0.56 kg
      Rationale: Emission from the direct combustion of natural gas to produce industrial heat. Calculated based on 10 MJ heat and an assumed emission factor of 0.056 kg CO2/MJ for natural gas combustion.

METHANE EMISSION (3):
   1. └─ Methane, fossil
      Amount: 0.001 kg
      Rationale: A potent greenhouse gas, emitted from fugitive sources and incomplete combustion during upstream electricity generation, particularly from natural gas-fired power plants.
   2. └─ Methane, fossil
      Amount: 1e-05 kg
      Rationale: Trace emission from incomplete combustion of natural gas for industrial heat, and potential fugitive releases from the natural gas supply chain.
   3. └─ Non-methane volatile organic compounds
      Amount: 0.0001 kg
      Rationale: General category for various VOCs, potentially from additives, minor side reactions, or processing aids, released to the air.

OTHER EMISSION (10):
   1. └─ Nitrous oxide
      Amount: 5e-05 kg
      Rationale: Another greenhouse gas, released in small quantities from high-temperature combustion processes during electricity generation.
   2. └─ Sulfur dioxide
      Amount: 0.001 kg
      Rationale: Air pollutant primarily from the combustion of sulfur-containing fossil fuels (e.g., coal, heavy fuel oil) often present in an industrial electricity production mix.
   3. └─ Nitrogen oxides
      Amount: 0.002 kg
      Rationale: Air pollutants formed during high-temperature combustion processes in power generation for electricity, contributing to smog and acid rain.
   4. └─ Nitrous oxide
      Amount: 1e-06 kg
      Rationale: Trace emission from high-temperature combustion of natural gas for industrial heat.
   5. └─ Nitrogen oxides
      Amount: 0.0005 kg
      Rationale: Air pollutants from the high-temperature combustion of natural gas for industrial heat.
   6. └─ Propene
      Amount: 0.005 kg
      Rationale: Unreacted propylene monomer (propene) released as a volatile organic compound (VOC) to the air during polymerization, degassing, and downstream processing steps.
   7. └─ Dust, inorganic
      Amount: 0.0001 kg
      Rationale: Particulate emissions, including catalyst fines or polymer dust, released to air during material handling, drying, and extrusion processes.
   8. └─ Chemical oxygen demand (COD)
      Amount: 0.005 kg
      Rationale: Indicator of organic pollution in discharged wastewater, originating from trace monomers, oligomers, or processing aids that require oxygen for microbial degradation.
   9. └─ Total organic carbon (TOC)
      Amount: 0.002 kg
      Rationale: Measure of the total amount of carbon in organic compounds present in wastewater, reflecting unreacted organics or byproducts discharged.
   10. └─ Titanium (ion)
      Amount: 5e-06 kg
      Rationale: Trace heavy metal emission to water, primarily from residues of titanium-containing Ziegler-Natta catalysts used in the polymerization process, discharged with treated wastewater.

   └─ Flows to next stage

STAGE 4: PLASTIC CUTLERY INJECTION MOLDING AND PACKAGING
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, disposable
      Amount: 1610 kg
      Rationale: The total weight of polypropylene cutlery sets produced, based on the project's functional unit (230,000 sets at 7g each).

INPUT (7):
   1. └─ Polypropylene, granules
      Amount: 1610 kg
      Rationale: Primary raw material for the plastic cutlery. Assumed to be the net amount required for the product, with process losses either recycled or accounted for in upstream production.
   2. └─ Electricity, grid, industrial
      Amount: 4025 kWh
      Rationale: Energy required for injection molding machines (heating, injection, cooling), auxiliary equipment (e.g., chillers, conveyors), lighting, and general factory operations. (Estimate: 2.5 kWh/kg of plastic product).
   3. └─ Low-density polyethylene, granulate
      Amount: 345 kg
      Rationale: Material for individual plastic bags or film wrapping for the cutlery sets. (Estimate: 1.5g per 7g set, for 230,000 sets).
   4. └─ Corrugated board, unbleached
      Amount: 161 kg
      Rationale: Material for cardboard boxes used to transport bulk packaged cutlery sets. (Estimate: 350g per box, with 500 sets per box = 460 boxes).
   5. └─ Water, tap, industrial
      Amount: 1288 kg
      Rationale: Water used for cooling systems of injection molding machines, humidification (if applicable), and general facility operations. (Estimate: 0.8 L/kg of plastic product).
   6. └─ Transport, freight, lorry, >16 tonne, Euro6
      Amount: 322000 kg*km
      Rationale: Transportation of polypropylene granules from a supplier/port to the manufacturing facility. (Estimate: 1610 kg * 200 km).
   7. └─ Transport, freight, lorry, 3.5-7.5 tonne, Euro6
      Amount: 50600 kg*km
      Rationale: Transportation of packaging materials (LDPE film and corrugated board) to the manufacturing facility. (Estimate: 506 kg * 100 km).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 2050.77 kg
      Rationale: Combined emissions from electricity generation (approx. 0.5 kg CO2/kWh for 4025 kWh) and diesel combustion for raw material and packaging transport (approx. 0.1 kg CO2/tonne-km for 322 tonne-km and 0.12 kg CO2/tonne-km for 50.6 tonne-km).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 20.32 kg
      Rationale: Combined fugitive and incomplete combustion emissions from fossil fuel power generation for electricity (approx. 0.005 kg CH4/kWh for 4025 kWh) and diesel transport (approx. 0.0005-0.0006 kg CH4/tonne-km).

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 0.42 kg
      Rationale: Combined high-temperature combustion emissions from fossil fuel power generation for electricity (approx. 0.0001 kg N2O/kWh for 4025 kWh) and diesel transport (approx. 0.00005-0.00006 kg N2O/tonne-km).

   └─ Flows to next stage

STAGE 5: DISTRIBUTION TO DELIVERY SERVICES FOR PP CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, disposable, at delivery service hub
      Amount: 1610 kg
      Rationale: The total mass of disposable polypropylene cutlery sets successfully delivered to various delivery service hubs in Singapore, making the product available for integration into food delivery orders. This represents the functional output of this lifecycle stage.

INPUT (3):
   1. └─ Diesel
      Amount: 21.896 kg
      Rationale: Fuel consumed for the transportation of the cutlery sets. This includes diesel for international sea freight (estimated 12.88 kg for 1610 kg over 2000 km, e.g., from a regional manufacturing hub) and local road freight (estimated 9.016 kg for 1610 kg over 70 km, from port/warehouse to delivery service hubs within Singapore).
   2. └─ Electricity, grid mix, Singapore
      Amount: 16.1 kWh
      Rationale: Energy consumption for warehousing and handling operations, including lighting, minor equipment, and potentially electric forklifts, associated with the storage and preparation of the cutlery sets for local distribution. Estimated at 0.01 kWh per kg of product handled (1610 kg * 0.01 kWh/kg).
   3. └─ Plastic film, LLDPE
      Amount: 1 kg
      Rationale: Secondary packaging material (specifically stretch wrap) used to secure cutlery boxes on pallets during storage and transport within the distribution network. This protects the product and facilitates efficient handling. Estimated 0.5 kg per pallet for two pallets (1.61 tons).

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 68.97 kg
      Rationale: Direct emissions from the combustion of 21.896 kg of diesel fuel (for both sea and road transport). Based on an average emission factor of 3.15 kg CO2 per kg diesel (21.896 kg * 3.15 kg/kg).
   2. └─ Carbon dioxide, fossil
      Amount: 6.44 kg
      Rationale: Indirect emissions from the generation of 16.1 kWh of electricity consumed for warehousing in Singapore. Based on Singapore's electricity grid mix (predominantly natural gas-fired power plants) with an approximate average emission factor of 0.4 kg CO2e per kWh (16.1 kWh * 0.4 kg/kWh).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0044 kg
      Rationale: Emissions of methane due to incomplete combustion of 21.896 kg of diesel fuel during transport activities. Based on an average emission factor of 0.0002 kg CH4 per kg diesel (21.896 kg * 0.0002 kg/kg).

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 0.0013 kg
      Rationale: Emissions of nitrous oxide, a potent greenhouse gas, from high-temperature combustion processes in diesel engines during transport (21.896 kg diesel). Based on an average emission factor of 0.00006 kg N2O per kg diesel (21.896 kg * 0.00006 kg/kg).

   └─ Flows to next stage

STAGE 6: USE PHASE (PROVISION FOR FOOD DELIVERY) OF PP CUTLERY
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, disposable, after use
      Amount: 1610 kg
      Rationale: The primary output of the 'use phase' for a disposable item is the product in its post-consumption state, ready for transition to the end-of-life stage. This amount represents the total mass of 230,000 used polypropylene cutlery sets (230,000 sets * 7 grams/set = 1,610 kg).

INPUT (1):
   1. └─ Gasoline, unleaded
      Amount: 41400 kg
      Rationale: Fuel consumed by delivery motorcycles for the last-mile transport of 230,000 food orders, each containing a plastic cutlery set. This is calculated based on: 230,000 orders * 8 km/order (average delivery distance) * (3 L gasoline / 100 km) (typical motorcycle fuel efficiency) * 0.75 kg/L (average density of unleaded gasoline).

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 126960 kg
      Rationale: Direct emissions from the complete combustion of 41,400 kg (55,200 L) of unleaded gasoline in delivery motorcycles. An approximate emission factor of 2.3 kg CO2 per liter of gasoline is used.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 276 kg
      Rationale: Emissions from the incomplete combustion of unleaded gasoline in delivery motorcycles. An approximate emission factor of 0.005 kg CH4 per liter of gasoline is used.
   2. └─ Non-methane volatile organic compounds
      Amount: 1104 kg
      Rationale: Emissions of unburnt hydrocarbons and other organic compounds (NMVOCs) from gasoline combustion in delivery motorcycles. An approximate emission factor of 0.02 kg NMVOC per liter of gasoline is used.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 16.56 kg
      Rationale: Emissions from high-temperature combustion of unleaded gasoline in delivery motorcycles. An approximate emission factor of 0.0003 kg N2O per liter of gasoline is used.
   2. └─ Nitrogen oxides
      Amount: 386.4 kg
      Rationale: Emissions of various nitrogen oxides (NOx) resulting from high-temperature combustion of gasoline in delivery motorcycles. An approximate emission factor of 0.007 kg NOx per liter of gasoline is used.
   3. └─ Sulphur dioxide
      Amount: 5.52 kg
      Rationale: Emissions from the combustion of residual sulfur content in unleaded gasoline in delivery motorcycles. An approximate emission factor of 0.0001 kg SO2 per liter of gasoline is used for low-sulfur fuels.
   4. └─ Particulate matter, < 2.5 um
      Amount: 27.6 kg
      Rationale: Emissions of fine particulate matter (PM2.5) from gasoline combustion in delivery motorcycles, which contribute to air pollution. An approximate emission factor of 0.0005 kg PM2.5 per liter of gasoline is used.
   5. └─ Carbon monoxide, fossil
      Amount: 2760 kg
      Rationale: Emissions from incomplete combustion of gasoline in delivery motorcycles, a common pollutant. An approximate emission factor of 0.05 kg CO per liter of gasoline is used.

   └─ Flows to next stage

STAGE 7: WASTE COLLECTION AND TRANSPORT OF PLASTIC WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, mixed, collected and transported
      Amount: 1610 kg
      Rationale: The main service output of this stage, representing the collected and transported amount of plastic waste (1,610 kg), as derived from the project context's 'total weight of avoided PP waste'.

INPUT (1):
   1. └─ Diesel, low-sulfur
      Amount: 42.75 L
      Rationale: Fuel required for both the collection activities and the subsequent transport of the 1,610 kg of plastic waste. This is calculated as: 
  1.  Collection: An estimated 0.015 kg diesel per kg of collected waste, which for 1,610 kg of waste equals 24.15 kg diesel (~28.75 L, using a diesel density of 0.84 kg/L). This accounts for stop-and-go driving and compaction. 
  2.  End-of-life Transport: 14 L for the 40 km transport to an end-of-life facility using a 16-ton heavy-duty truck (at an estimated consumption rate of 0.35 L/km for heavy trucks). 
Total diesel = 28.75 L + 14 L = 42.75 L.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 114.18 kg
      Rationale: Primary greenhouse gas emission from the complete combustion of 42.75 L of diesel fuel (using an average emission factor of 2.67 kg CO2 per liter of diesel).

OTHER EMISSION (4):
   1. └─ Nitrogen oxides
      Amount: 1.28 kg
      Rationale: Emissions of various nitrogen oxides (NOx) resulting from high-temperature combustion of diesel fuel in the truck engine (using an average emission factor of 0.03 kg NOx per liter of diesel).
   2. └─ Nitrous oxide
      Amount: 0.0171 kg
      Rationale: Greenhouse gas emission from high-temperature combustion of diesel fuel, often formed through nitrogen-containing compounds (using an average emission factor of 0.0004 kg N2O per liter of diesel).
   3. └─ Particulates, < 2.5 um
      Amount: 0.0299 kg
      Rationale: Fine particulate matter emissions from diesel engine combustion, contributing to air quality issues (using an average emission factor of 0.0007 kg PM2.5 per liter of diesel).
   4. └─ Sulfur dioxide
      Amount: 0.0043 kg
      Rationale: Emissions resulting from the combustion of trace sulfur content present in low-sulfur diesel fuel (using an average emission factor of 0.0001 kg SO2 per liter of diesel).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0064 kg
      Rationale: Minor greenhouse gas emission from incomplete combustion of diesel fuel in the truck engine (using an average emission factor of 0.00015 kg CH4 per liter of diesel).

   └─ Flows to next stage

STAGE 8: END-OF-LIFE TREATMENT (INCINERATION IN SINGAPORE) - PLASTIC WASTE
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Waste, plastic, to incineration
      Amount: 1610 kg
      Rationale: This represents the 1,610 kg of polypropylene plastic waste (from 230,000 avoided cutlery sets) that is directed to and undergoes the incineration process at a Waste-to-Energy plant in Singapore.

INPUT (5):
   1. └─ Transport, freight, lorry >16 metric ton, EURO5, RER
      Amount: 64.4 t*km
      Rationale: Transport of 1,610 kg (1.61 tonnes) of collected plastic waste from collection points to the Waste-to-Energy (WTE) plant over an assumed distance of 40 km (1.61 t * 40 km = 64.4 t*km).
   2. └─ Electricity, from grid, SG
      Amount: 161 kWh
      Rationale: Auxiliary electricity consumed by the WTE plant for operational needs such as waste handling, pumps, fans, and powering the flue gas treatment systems. Estimated at 100 kWh per tonne of waste.
   3. └─ Calcium hydroxide
      Amount: 32.2 kg
      Rationale: Lime (calcium hydroxide) used in the flue gas treatment system to neutralize acid gases (e.g., HCl, SOx) generated during the combustion process. Estimated at 20 kg per tonne of waste.
   4. └─ Activated carbon
      Amount: 3.22 kg
      Rationale: Activated carbon used in the flue gas treatment system for the adsorption of heavy metals, dioxins, and furans to ensure compliance with air emission standards. Estimated at 2 kg per tonne of waste.
   5. └─ Water, tap
      Amount: 1207.5 kg
      Rationale: Water used for cooling purposes, quenching of bottom ash, and in wet scrubbers if present in the flue gas treatment train. Estimated at 0.75 m³ (or kg) per tonne of waste.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 5082.2 kg
      Rationale: Primary emission from the complete combustion of 1,610 kg of fossil-derived polypropylene (approx. 5017.8 kg) combined with indirect emissions from the generation of 161 kWh of auxiliary grid electricity (approx. 64.4 kg, based on Singapore's gas-heavy grid mix).

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.813 kg
      Rationale: Emissions from incomplete combustion of fossil-derived polypropylene (estimated at 0.5 kg/tonne, so 0.805 kg) combined with trace emissions from auxiliary electricity generation (approx. 0.008 kg).

OTHER EMISSION (7):
   1. └─ Nitrous oxide
      Amount: 0.08211 kg
      Rationale: Formed at high temperatures during the combustion process from atmospheric nitrogen (estimated at 0.05 kg/tonne, so 0.0805 kg) and trace emissions from auxiliary electricity generation (approx. 0.0016 kg).
   2. └─ Nitrogen oxides
      Amount: 4.83 kg
      Rationale: Formed from atmospheric nitrogen at high temperatures in the combustion chamber during incineration of plastic waste (estimated at 3 kg/tonne of waste).
   3. └─ Sulphur dioxide
      Amount: 0.161 kg
      Rationale: Minor emission resulting from trace sulphur impurities present in the plastic waste or auxiliary fuels used in the incineration process (estimated at 0.1 kg/tonne of waste).
   4. └─ Hydrogen chloride
      Amount: 0.0161 kg
      Rationale: Minor emission assuming very small amounts of chlorinated impurities or trace PVC contamination in the plastic waste stream (estimated at 0.01 kg/tonne of waste).
   5. └─ Particulates, < 2.5 um
      Amount: 0.161 kg
      Rationale: Fine particulate matter that can escape even advanced flue gas treatment systems during the incineration process (estimated at 0.1 kg/tonne of waste).
   6. └─ Mercury
      Amount: 0.000161 kg
      Rationale: Trace heavy metal emission, primarily from impurities in the plastic or collected dust, partially captured by flue gas treatment (estimated at 0.0001 kg/tonne of waste).
   7. └─ Lead
      Amount: 0.00161 kg
      Rationale: Trace heavy metal emission, often from pigments or impurities in plastic, partially captured by flue gas treatment (estimated at 0.001 kg/tonne of waste).

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 8 stages
   • Final product: End-of-Life Treatment (Incineration in Singapore) - Plastic Waste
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
2. Naphtha Production (Refinery Distillation)
3. Polypropylene Granulate Production
4. Plastic Cutlery Injection Molding and Packaging
5. Distribution to Delivery Services for PP Cutlery
6. Use Phase (Provision for Food Delivery) of PP Cutlery
7. Waste Collection and Transport of Plastic Waste
8. End-of-Life Treatment (Incineration in Singapore) - Plastic Waste
Select process to remove (1-8): ✅ Removed process: Raw Material Extraction (Crude Oil)

Enter your choice (1-6): 
Available processes (1-7):
1. Naphtha Production (Refinery Distillation)
2. Polypropylene Granulate Production
3. Plastic Cutlery Injection Molding and Packaging
4. Distribution to Delivery Services for PP Cutlery
5. Use Phase (Provision for Food Delivery) of PP Cutlery
6. Waste Collection and Transport of Plastic Waste
7. End-of-Life Treatment (Incineration in Singapore) - Plastic Waste
Select process to remove (1-7): ✅ Removed process: Distribution to Delivery Services for PP Cutlery

Enter your choice (1-6): 
Available processes (1-6):
1. Naphtha Production (Refinery Distillation)
2. Polypropylene Granulate Production
3. Plastic Cutlery Injection Molding and Packaging
4. Use Phase (Provision for Food Delivery) of PP Cutlery
5. Waste Collection and Transport of Plastic Waste
6. End-of-Life Treatment (Incineration in Singapore) - Plastic Waste
Select process to remove (1-6): ✅ Removed process: Use Phase (Provision for Food Delivery) of PP Cutlery

Enter your choice (1-6): 
Available processes (1-5):
1. Naphtha Production (Refinery Distillation)
2. Polypropylene Granulate Production
3. Plastic Cutlery Injection Molding and Packaging
4. Waste Collection and Transport of Plastic Waste
5. End-of-Life Treatment (Incineration in Singapore) - Plastic Waste
Select process to remove (1-5): ✅ Removed process: Waste Collection and Transport of Plastic Waste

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
   • Final product: End-of-Life Treatment (Incineration in Singapore) - Plastic Waste

PROCESSES TO BE CALCULATED:
   1. Naphtha Production (Refinery Distillation)
      └─ Output: Naphtha, for cracking (3400 kg)
   2. Polypropylene Granulate Production
      └─ Output: Polypropylene granulate, virgin (1 kg)
   3. Plastic Cutlery Injection Molding and Packaging
      └─ Output: Cutlery set, polypropylene, disposable (1610 kg)
   4. End-of-Life Treatment (Incineration in Singapore) - Plastic Waste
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

   - Mapping 50 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Calcium hydroxide': Found 'Calcium carbonate' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Catalyst, Ziegler-Natta type': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD)': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD) to water': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Co-catalyst, aluminum alkyl': Found 'aluminium' in DB
     - CONTEXT MATCH for 'Corrugated board, unbleached': Found 'CUTOFF Corrugated cardboard' in DB
     - CONTEXT MATCH for 'Crude oil': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, disposable': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Dust, inorganic': Found 'Dust, unspecified' in DB
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB
     - CONTEXT MATCH for 'Electricity, from grid, SG': Found 'Electricity, at Grid, SPP, 2008' in DB
     - CONTEXT MATCH for 'Electricity, grid, industrial': Found 'Electricity, at Grid, US, 2010' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, production mix': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Heat, industrial, from natural gas': Found 'Natural gas, combusted in industrial equipment' in DB
     - CONTEXT MATCH for 'Hydrogen chloride': Found 'Hydrogen chloride' in DB
     - CONTEXT MATCH for 'Lead': Found 'Lead' in DB
     - CONTEXT MATCH for 'Low-density polyethylene, granulate': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Mercury': Found 'Mercury compounds, unspecified' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Naphtha, for cracking': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrogen, liquid, from air separation': Found 'Nitrogen' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Non-methane volatile organic compounds': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Oil and grease to water': Found 'Lubricating oil, at plant' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene, granules': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Propene': Found 'Propene' in DB
     - CONTEXT MATCH for 'Propylene, liquid': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Refinery chemicals': Found 'Gasoline, at refinery' in DB
     - CONTEXT MATCH for 'Stabilizer, polymer': Found 'Polystyrene, general purpose, at plant, CTR' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Titanium (ion)': Found 'Titanium, ion' in DB
     - CONTEXT MATCH for 'Total organic carbon (TOC)': Found 'TOC, Total Organic Carbon' in DB
     - CONTEXT MATCH for 'Transport, crude oil by tanker (ocean)': Found 'Transport, ocean freighter, residual fuel oil powered' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry >16 metric ton, EURO5, RER': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, 3.5-7.5 tonne, Euro6': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, lorry, >16 tonne, Euro6': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, non-methane': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Waste, hazardous, to final disposal': Found 'CUTOFF Disposal, hazardous waste, to unspecified hazardous waste landfill' in DB
     - CONTEXT MATCH for 'Waste, plastic, to incineration': Found 'CUTOFF Disposal, solid waste, unspecified, to incineration with energy recovery' in DB
     - CONTEXT MATCH for 'Water': Found 'Water (fresh water)' in DB
     - CONTEXT MATCH for 'Water, process, industrial use': Found 'Water use and quality; Production mix, from surface coal mine' in DB
     - CONTEXT MATCH for 'Water, tap': Found 'Tap water, at user' in DB
     - CONTEXT MATCH for 'Water, tap, industrial': Found 'Tap water, at user' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Crude oil' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Water' found in DB.
       - [OK] Input flow 'Refinery chemicals' found in DB.
       - [OK] Input flow 'Transport, crude oil by tanker (ocean)' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, non-methane' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD) to water' found in DB.
       - [OK] Emission flow 'Oil and grease to water' found in DB.
       - [OK] Emission flow 'Waste, hazardous, to final disposal' found in DB.
   - Uploading temporary process '[Sim] Naphtha Production (Refinery Distillation)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Propylene, liquid' found in DB.
       - [OK] Input flow 'Catalyst, Ziegler-Natta type' found in DB.
       - [OK] Input flow 'Co-catalyst, aluminum alkyl' found in DB.
       - [OK] Input flow 'Stabilizer, polymer' found in DB.
       - [OK] Input flow 'Electricity, medium voltage, production mix' found in DB.
       - [OK] Input flow 'Heat, industrial, from natural gas' found in DB.
       - [OK] Input flow 'Water, process, industrial use' found in DB.
       - [OK] Input flow 'Nitrogen, liquid, from air separation' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Propene' found in DB.
       - [OK] Emission flow 'Non-methane volatile organic compounds' found in DB.
       - [OK] Emission flow 'Dust, inorganic' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD)' found in DB.
       - [OK] Emission flow 'Total organic carbon (TOC)' found in DB.
       - [OK] Emission flow 'Titanium (ion)' found in DB.
   - Uploading temporary process '[Sim] Polypropylene Granulate Production'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene, granules' found in DB.
       - [OK] Input flow 'Electricity, grid, industrial' found in DB.
       - [OK] Input flow 'Low-density polyethylene, granulate' found in DB.
       - [OK] Input flow 'Corrugated board, unbleached' found in DB.
       - [OK] Input flow 'Water, tap, industrial' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, >16 tonne, Euro6' found in DB.
       - [OK] Input flow 'Transport, freight, lorry, 3.5-7.5 tonne, Euro6' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
   - Uploading temporary process '[Sim] Plastic Cutlery Injection Molding and Packaging'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Transport, freight, lorry >16 metric ton, EURO5, RER' found in DB.
       - [OK] Input flow 'Electricity, from grid, SG' found in DB.
       - [OK] Input flow 'Calcium hydroxide' found in DB.
       - [OK] Input flow 'Activated carbon' found in DB.
       - [OK] Input flow 'Water, tap' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Hydrogen chloride' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Mercury' found in DB.
       - [OK] Emission flow 'Lead' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment (Incineration in Singapore) - Plastic Waste'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5130.8044 kg CO2-Eq
     - climate change (GTP 100a): 5086.6042 kg CO2-Eq
     - climate change (GWP 100a): 5105.4593 kg CO2-Eq
     - climate change (GWP 20a): 5152.3510 kg CO2-Eq
   -------------------------------------

   - Cleaning up 5 temporary objects from server...
