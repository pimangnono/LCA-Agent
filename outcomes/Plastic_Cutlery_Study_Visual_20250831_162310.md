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
      "name": "Raw Material Acquisition (Crude Oil) - Naphtha Production",
      "output": {
        "flow_name": "Naphtha, for cracking",
        "amount": 3220,
        "unit": "kg",
        "rationale": "The main useful product of this stage. This amount is calculated to produce 1,610 kg of Polypropylene (the material for the avoided cutlery), assuming an approximate yield of 2 kg naphtha required per kg of PP (accounting for cracking and polymerization efficiencies)."
      },
      "inputs": [
        {
          "flow_name": "Crude oil",
          "amount": 16100,
          "unit": "kg",
          "rationale": "Primary raw material input. Naphtha constitutes approximately 10-25% of crude oil by weight during atmospheric distillation. Assuming a 20% yield, 16,100 kg of crude oil is needed to produce 3,220 kg of naphtha."
        },
        {
          "flow_name": "Transport, freight, sea, tanker",
          "amount": 80500,
          "unit": "t*km",
          "rationale": "Transportation of the 16,100 kg (16.1 tonnes) of crude oil from the extraction site (e.g., offshore platform) to a refining facility, assuming an average sea transport distance of 5,000 km (16.1 tonnes * 5,000 km = 80,500 t*km)."
        },
        {
          "flow_name": "Electricity, medium voltage, production mix",
          "amount": 2500,
          "unit": "kWh",
          "rationale": "Energy required for crude oil extraction (pumps, drilling equipment), operational facilities, and initial refining processes like atmospheric distillation (e.g., ~150 kWh per tonne of crude oil processed for extraction and initial refining activities). (16.1 tonnes * 150 kWh/tonne = 2,415 kWh, rounded up)."
        },
        {
          "flow_name": "Natural gas, burned in industrial furnace",
          "amount": 1000,
          "unit": "m3",
          "rationale": "Heat energy required for the distillation process in the refinery to separate naphtha from crude oil, and for other auxiliary heating needs during extraction. (e.g., ~60 m3 natural gas per tonne of crude oil for distillation and other heat needs; 16.1 tonnes * 60 m3/tonne = 966 m3, rounded up)."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Produced water, for treatment",
          "amount": 16100,
          "unit": "kg",
          "rationale": "Water that is co-produced with crude oil during extraction. Volumes often equal or exceed the volume of oil extracted, requiring substantial treatment before environmental discharge or re-injection. Assuming 1 kg of produced water per kg of crude oil extracted."
        },
        {
          "flow_name": "Drilling waste, for landfill",
          "amount": 500,
          "unit": "kg",
          "rationale": "Solid wastes generated during the drilling of oil wells, including drilling muds and rock cuttings, which typically require disposal in landfills or specialized treatment facilities. This is an estimate for the scale of crude oil extracted."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 4000,
          "unit": "kg",
          "rationale": "Primary greenhouse gas emission from the combustion of natural gas for process heat, fuel used for electricity generation, and fuel consumption by sea tankers for crude oil transport. This quantity aggregates emissions from all these sources for the modeled throughput."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 70,
          "unit": "kg",
          "rationale": "Significant fugitive emissions occur during the extraction, processing, and transportation of crude oil and natural gas (e.g., from venting, flaring, and equipment leaks). Methane is a potent greenhouse gas."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 20,
          "unit": "kg",
          "rationale": "Emissions resulting from high-temperature combustion processes in engines (tankers, machinery), industrial furnaces (for distillation heat), and power generation for electricity inputs."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 10,
          "unit": "kg",
          "rationale": "Emissions from the combustion of sulfur-containing fuels (e.g., marine diesel for tankers, or heavy fuel oil sometimes used in refineries) and potentially from desulfurization processes if the crude oil is 'sour' (high sulfur content)."
        }
      ]
    },
    {
      "name": "Polypropylene Granulate Production",
      "output": {
        "flow_name": "Polypropylene granulate, virgin",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main useful product of this stage, serving as the primary raw material for subsequent shaping (e.g., injection molding into cutlery). The total amount of 1,610 kg is directly derived from the project context's 'Total weight of avoided PP waste', implying this much virgin granulate was initially produced."
      },
      "inputs": [
        {
          "flow_name": "Propylene, polymer grade",
          "amount": 1658.3,
          "unit": "kg",
          "rationale": "The primary monomer input for polypropylene polymerization. An excess of 3% (relative to the PP output) is included to account for process inefficiencies, unreacted monomer losses, and purge streams during the reaction and purification steps."
        },
        {
          "flow_name": "Chemicals, polymerization additives",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Includes various catalysts (e.g., Ziegler-Natta), co-catalysts, stabilizers, and antioxidants. These are essential for initiating and controlling the polymerization reaction and for providing desired properties (e.g., thermal stability, UV resistance) to the final granulate. This is estimated at 0.5% of the PP granulate output."
        },
        {
          "flow_name": "Electricity, high voltage",
          "amount": 563.5,
          "unit": "kWh",
          "rationale": "Required for various mechanical processes, such as monomer compression, operation of reactors, polymer extrusion into granulates, cooling systems, and general plant operations. This is estimated at 0.35 kWh per kg of PP granulate produced."
        },
        {
          "flow_name": "Natural gas, pipeline",
          "amount": 322,
          "unit": "Nm3",
          "rationale": "Used as a direct fuel for process heating, maintaining optimal reaction temperatures in polymerization reactors, and potentially for steam generation within the plant for heating or other utility needs. This is estimated at 0.2 Nm3 per kg of PP granulate produced."
        },
        {
          "flow_name": "Water, fresh, industrial use",
          "amount": 3220,
          "unit": "kg",
          "rationale": "Utilized extensively for cooling reactors, product streams, and equipment to control exothermic reactions and solidify the polymer. It may also be used for steam generation or in wash steps for catalyst removal and purification. This is estimated at 2 kg per kg of PP granulate produced."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Polypropylene scrap, contaminated, for incineration",
          "amount": 8.05,
          "unit": "kg",
          "rationale": "Off-specification or contaminated polymer material generated during process start-up, shutdown, or quality control. This material cannot be directly re-processed or economically recycled due to impurities or degradation, thus requiring thermal treatment (estimated at 0.5% of PP granulate output)."
        },
        {
          "flow_name": "Sludge, hazardous, from chemical production",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Solid waste stream containing spent catalysts, catalyst residues, and other non-recyclable chemical by-products from the polymerization process. These materials often contain heavy metals or other hazardous substances and require specialized hazardous waste treatment and disposal (estimated at 0.1% of PP granulate output)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 885.5,
          "unit": "kg",
          "rationale": "Direct emissions from the complete combustion of natural gas used for process heating. This is calculated using an emission factor of 2.75 kg CO2 per Nm3 of natural gas (322 Nm3 * 2.75 kg/Nm3)."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0338,
          "unit": "kg",
          "rationale": "Direct emissions of uncombusted methane, a potent greenhouse gas, resulting from incomplete combustion of natural gas in process heaters. This is estimated at 0.003 kg CH4 per GJ of natural gas consumed (11.27 GJ total)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 1.69,
          "unit": "kg",
          "rationale": "Direct emissions of various nitrogen oxides (NOx) formed at high temperatures during the combustion of natural gas. These are air pollutants contributing to smog and acid rain. This is estimated at 0.15 kg NOx per GJ of natural gas consumed (11.27 GJ total)."
        },
        {
          "flow_name": "Hydrocarbons, aliphatic, non-methane",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted propylene monomer and other volatile organic compounds (VOCs) that escape into the atmosphere during polymerization, monomer recovery, and material handling. Despite recovery efforts, minor releases are inevitable (estimated at 0.001 kg per kg of PP granulate output)."
        }
      ]
    },
    {
      "name": "Disposable Cutlery Manufacturing",
      "output": {
        "flow_name": "Cutlery set, disposable, polypropylene",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The main product of this stage. Calculated from 230,000 avoided sets * 7 grams/set = 1,610,000 grams = 1,610 kg, as per project assumptions."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene granulate, virgin",
          "amount": 1650,
          "unit": "kg",
          "rationale": "Primary raw material input for injection molding. An estimated 2.5% material loss during processing (1610 kg output / 0.975 efficiency \u2248 1651 kg) is accounted for to produce the final product."
        },
        {
          "flow_name": "Electricity, medium voltage, at grid, SG",
          "amount": 1610,
          "unit": "kWh",
          "rationale": "Energy required for melting, injection, cooling, and auxiliary systems in the injection molding process. Estimated at 1 kWh per kg of polypropylene processed, using Singapore's electricity grid mix as specified by the context."
        },
        {
          "flow_name": "Lubricant, mineral oil",
          "amount": 1.61,
          "unit": "kg",
          "rationale": "Essential for the operation and maintenance of injection molding machinery, consumed through wear and tear and requiring periodic replenishment. Estimated at 0.001 kg per kg of product."
        },
        {
          "flow_name": "Cooling water, from tap",
          "amount": 0.0161,
          "unit": "m3",
          "rationale": "Water is used in closed-loop systems for cooling molds and hydraulic systems. This input accounts for evaporative losses and minor leaks that require replenishment. Estimated at 0.01 m3 per 1000 kg of product."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Polypropylene scrap, non-recyclable, for incineration",
          "amount": 16.5,
          "unit": "kg",
          "rationale": "Represents process waste such as off-spec parts, contaminated material, or sweepings that cannot be internally re-granulated and reused. Assumed to be 1% of the total raw material input, requiring external waste treatment (incineration is common in Singapore)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil, to air",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Minor direct emissions from localized process heat (e.g., pilot lights, minor on-site combustion for ancillary heating) or slight material degradation, distinct from emissions associated with grid electricity generation. Estimated at 0.01 kg CO2 per kg of product."
        },
        {
          "flow_name": "Volatile organic compounds, total, to air",
          "amount": 0.805,
          "unit": "kg",
          "rationale": "Direct emissions of residual monomers, oligomers, and other volatile compounds from the polypropylene, particularly released at elevated processing temperatures. Estimated at 0.0005 kg VOC per kg of product."
        },
        {
          "flow_name": "Methane, fossil, to air",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "Small, direct fugitive emissions of methane that can result from minor thermal degradation of the polymer during high-temperature processing. Estimated at 0.0001 kg CH4 per kg of product."
        },
        {
          "flow_name": "Particulates, < 2.5 um, to air",
          "amount": 0.00161,
          "unit": "kg",
          "rationale": "Fine particulate matter directly emitted to the air from mechanical processes (e.g., friction, wear) or very slight thermal degradation of plastic during manufacturing. Estimated at 0.000001 kg PM2.5 per kg of product."
        }
      ]
    },
    {
      "name": "Distribution to Point of Use",
      "output": {
        "flow_name": "Transport service, freight, van, 1.3-3.5 tonne, EURO5",
        "amount": 48.3,
        "unit": "t*km",
        "rationale": "This represents the 'Transport service for cutlery sets' for the total avoided mass of 1,610 kg (230,000 sets * 7g/set). An average total distribution distance of 30 km within Singapore is assumed for the cutlery (e.g., 25 km from a central warehouse to local restaurants/delivery hubs, and an additional 5 km average for last-mile delivery to the customer), resulting in 1.61 t * 30 km = 48.3 t*km. A light commercial van is chosen as a representative vehicle for aggregating these distribution efforts."
      },
      "inputs": [
        {
          "flow_name": "Diesel, low-sulphur",
          "amount": 0.189,
          "unit": "kg",
          "rationale": "Fuel consumed to provide the 48.3 t*km transport service. Based on Ecoinvent data for a 'transport, freight, light commercial vehicle, EURO5' requiring approximately 0.00392 kg of diesel per t*km. Therefore, 0.00392 kg/t*km * 48.3 t*km = 0.189 kg of diesel."
        }
      ],
      "waste_outputs": [],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 0.586,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of 0.189 kg of diesel. Based on a typical emission factor of approximately 3.1 kg CO2 per kg of diesel for EURO5 light commercial vehicles. Thus, 0.189 kg diesel * 3.1 kg CO2/kg diesel = 0.586 kg CO2."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.000945,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of 0.189 kg of diesel. Based on a typical emission factor of approximately 0.005 kg NOx per kg of diesel for EURO5 light commercial vehicles. Thus, 0.189 kg diesel * 0.005 kg NOx/kg diesel = 0.000945 kg NOx."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 7.56e-06,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of 0.189 kg of diesel. Based on a typical emission factor of approximately 0.00004 kg PM2.5 per kg of diesel for EURO5 light commercial vehicles. Thus, 0.189 kg diesel * 0.00004 kg PM2.5/kg diesel = 0.00000756 kg PM2.5."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 1.89e-06,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of 0.189 kg of diesel. Based on a typical emission factor of approximately 0.00001 kg CH4 per kg of diesel for EURO5 light commercial vehicles. Thus, 0.189 kg diesel * 0.00001 kg CH4/kg diesel = 0.00000189 kg CH4."
        },
        {
          "flow_name": "Dinitrogen monoxide",
          "amount": 3.78e-06,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of 0.189 kg of diesel. Based on a typical emission factor of approximately 0.00002 kg N2O per kg of diesel for EURO5 light commercial vehicles. Thus, 0.189 kg diesel * 0.00002 kg N2O/kg diesel = 0.00000378 kg N2O."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 5.67e-07,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of 0.189 kg of low-sulphur diesel. Based on a typical emission factor of approximately 0.000003 kg SO2 per kg of diesel for EURO5 light commercial vehicles. Thus, 0.189 kg diesel * 0.000003 kg SO2/kg diesel = 0.000000567 kg SO2."
        },
        {
          "flow_name": "Carbon monoxide, fossil",
          "amount": 0.000189,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of 0.189 kg of diesel. Based on a typical emission factor of approximately 0.001 kg CO per kg of diesel for EURO5 light commercial vehicles. Thus, 0.189 kg diesel * 0.001 kg CO/kg diesel = 0.000189 kg CO."
        }
      ]
    },
    {
      "name": "End-of-Life Waste Collection & Transport of Polypropylene Cutlery",
      "output": {
        "flow_name": "Transport service, waste, polypropylene, by lorry",
        "amount": 64.4,
        "unit": "ton-kilometer",
        "rationale": "The main product of this stage is the transport service provided for the polypropylene waste. The total weight of avoided PP waste is 1,610 kg (1.61 tons), and the end-of-life transport distance is 40 km. Therefore, the service amounts to 1.61 tons * 40 km = 64.4 ton-kilometers."
      },
      "inputs": [
        {
          "flow_name": "Diesel fuel, low-sulfur",
          "amount": 11.76,
          "unit": "kg",
          "rationale": "This represents the energy input required for the transport service. For a 16-ton truck traveling 40 km, we estimate an average fuel efficiency of 0.35 L/km for a partially loaded heavy-duty vehicle. With a typical diesel density of 0.84 kg/L, the total diesel consumption is 40 km * 0.35 L/km * 0.84 kg/L = 11.76 kg."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Polypropylene waste, collected, for treatment",
          "amount": 1610,
          "unit": "kg",
          "rationale": "This flow represents the polypropylene waste that has been successfully collected and transported to the next end-of-life stage (e.g., recycling facility, incinerator, or landfill). It is an output from this stage's boundary that becomes an input to a subsequent waste treatment process."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 37.04,
          "unit": "kg",
          "rationale": "Direct carbon dioxide emissions result from the combustion of diesel fuel. Using a common emission factor of 3.15 kg CO2 per kg of diesel fuel: 11.76 kg diesel * 3.15 kg CO2/kg diesel = 37.044 kg CO2."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0035,
          "unit": "kg",
          "rationale": "Direct methane emissions arise from incomplete combustion of diesel fuel. Using an estimated emission factor of 0.0003 kg CH4 per kg of diesel fuel for heavy-duty vehicles: 11.76 kg diesel * 0.0003 kg CH4/kg diesel = 0.003528 kg CH4."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00047,
          "unit": "kg",
          "rationale": "Direct nitrous oxide emissions are also a product of diesel combustion. Using an estimated emission factor of 0.00004 kg N2O per kg of diesel fuel for heavy-duty vehicles: 11.76 kg diesel * 0.00004 kg N2O/kg diesel = 0.0004704 kg N2O."
        }
      ]
    },
    {
      "name": "End-of-Life Final Disposal (Municipal Solid Waste Incineration) of Polypropylene Waste in Singapore",
      "output": {
        "flow_name": "Disposal service, for polypropylene waste",
        "amount": 1610,
        "unit": "kg",
        "rationale": "This flow represents the service of managing and permanently disposing of the polypropylene waste via incineration in a municipal solid waste (MSW) incinerator, as is common practice in Singapore."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene waste, unsorted, for municipal solid waste incineration",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The specific material (polypropylene cutlery waste) that is delivered to the incineration facility for final disposal, as per the total avoided weight specified in the project assumptions."
        },
        {
          "flow_name": "Transport, by lorry, 16-32 metric ton, Euro VI",
          "amount": 64.4,
          "unit": "t*km",
          "rationale": "As per the project assumptions, 1,610 kg (1.61 t) of waste is transported 40 km to the end-of-life facility (1.61 t * 40 km = 64.4 t*km)."
        },
        {
          "flow_name": "Electricity, medium voltage, at grid, SG",
          "amount": 161,
          "unit": "kWh",
          "rationale": "An estimated 100 kWh of electricity is required per tonne of MSW incinerated for auxiliary processes like operating pumps, fans, and pollution control systems (100 kWh/t * 1.61 t = 161 kWh)."
        },
        {
          "flow_name": "Water, tap, industrial use, at facility",
          "amount": 1.2075,
          "unit": "m3",
          "rationale": "An estimated 0.75 m3 of water is consumed per tonne of MSW incinerated, primarily for cooling, ash quenching, and flue gas cleaning processes (0.75 m3/t * 1.61 t = 1.2075 m3)."
        },
        {
          "flow_name": "Lime, at plant",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "An estimated 10 kg of lime is used per tonne of MSW incinerated for acid gas removal (e.g., HCl, SO2) in the flue gas treatment system (10 kg/t * 1.61 t = 16.1 kg)."
        },
        {
          "flow_name": "Activated carbon, at plant",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "An estimated 0.2 kg of activated carbon is used per tonne of MSW incinerated to adsorb trace pollutants like heavy metals and persistent organic pollutants (e.g., dioxins/furans) from flue gases (0.2 kg/t * 1.61 t = 0.322 kg)."
        }
      ],
      "waste_outputs": [
        {
          "flow_name": "Ash, bottom, for landfill",
          "amount": 322,
          "unit": "kg",
          "rationale": "Assuming municipal solid waste incineration typically generates about 20% bottom ash by weight of the input waste. This residue is then sent to a landfill, as is the practice in Singapore (0.20 * 1610 kg = 322 kg)."
        },
        {
          "flow_name": "Ash, fly, for hazardous waste landfill",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Assuming municipal solid waste incineration typically generates about 3% fly ash by weight of the input waste. This fine particulate matter, often containing heavy metals, is collected from flue gas and requires hazardous waste landfilling (0.03 * 1610 kg = 48.3 kg)."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5057.4,
          "unit": "kg",
          "rationale": "Direct emission from the complete combustion of fossil-based polypropylene. Based on the stoichiometry of PP (C3H6)n, 1 kg of PP yields approximately 3.14 kg of CO2 (3.14 kg CO2/kg PP * 1610 kg PP = 5057.4 kg)."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "A typical emission factor for modern MSW incineration facilities is around 2 kg of NOx per tonne of waste. These are formed from nitrogen in the combustion air at high temperatures (2 kg/t * 1.61 t = 3.22 kg)."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.322,
          "unit": "kg",
          "rationale": "A typical emission factor for modern MSW incineration with flue gas treatment is around 0.2 kg of SO2 per tonne of waste. While PP itself has negligible sulfur, it's accounted for from the overall mixed waste stream (0.2 kg/t * 1.61 t = 0.322 kg)."
        },
        {
          "flow_name": "Hydrogen chloride",
          "amount": 0.805,
          "unit": "kg",
          "rationale": "A typical emission factor for modern MSW incineration with flue gas treatment is around 0.5 kg of HCl per tonne of waste. This originates from the combustion of chlorine-containing materials (e.g., PVC) in the mixed waste stream (0.5 kg/t * 1.61 t = 0.805 kg)."
        },
        {
          "flow_name": "Dioxins, polychlorinated dibenzo-p-",
          "amount": 32.2,
          "unit": "\u00b5g",
          "rationale": "Despite modern pollution controls, small amounts of persistent organic pollutants like dioxins are formed during incineration. A typical emission factor is 20 micrograms per tonne of MSW (20 \u00b5g/t * 1.61 t = 32.2 \u00b5g)."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.161,
          "unit": "kg",
          "rationale": "A typical emission factor for modern MSW incineration with effective flue gas cleaning is around 0.1 kg of PM2.5 per tonne of waste, representing fine particulate matter escaping the stack (0.1 kg/t * 1.61 t = 0.161 kg)."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Final Disposal (Municipal Solid Waste Incineration) of Polypropylene Waste in Singapore"
}
---------------------------------------


   - Mapping 49 unique flows to database via semantic search...
     - CONTEXT MATCH for 'Activated carbon, at plant': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Ash, bottom, for landfill': Found 'CUTOFF Disposal, fly ash, to unspecified landfill' in DB
     - CONTEXT MATCH for 'Ash, fly, for hazardous waste landfill': Found 'Fly ash' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil, to air': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Carbon monoxide, fossil': Found 'Carbon monoxide, fossil' in DB
     - CONTEXT MATCH for 'Chemicals, polymerization additives': Found 'Polyethylene, linear low density, resin, at plant, CTR' in DB
     - CONTEXT MATCH for 'Cooling water, from tap': Found 'Water, process and cooling, unspecified natural origin' in DB
     - CONTEXT MATCH for 'Crude oil': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Cutlery set, disposable, polypropylene': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Diesel fuel, low-sulfur': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Diesel, low-sulphur': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Dinitrogen monoxide': Found 'Dinitrogen monoxide' in DB
     - CONTEXT MATCH for 'Dioxins, polychlorinated dibenzo-p-': Found 'Polychlorinated dibenzo-p-dioxins (2,3,7,8 - TCDD)' in DB
     - CONTEXT MATCH for 'Disposal service, for polypropylene waste': Found 'CUTOFF Disposal, empty pails and drums, to sanitary landfill' in DB
     - CONTEXT MATCH for 'Drilling waste, for landfill': Found 'CUTOFF Disposal, cement kiln dust, in residual material landfill' in DB
     - CONTEXT MATCH for 'Electricity, high voltage': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, at grid, SG': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, production mix': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Hydrocarbons, aliphatic, non-methane': Found 'Hydrocarbons, aliphatic, alkanes, unspecified' in DB
     - CONTEXT MATCH for 'Hydrogen chloride': Found 'Hydrogen chloride' in DB
     - CONTEXT MATCH for 'Lime, at plant': Found 'lime, hydrated, packed, at plant' in DB
     - CONTEXT MATCH for 'Lubricant, mineral oil': Found 'Lubricating oil, at plant' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Methane, fossil, to air': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Naphtha, for cracking': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas, burned in industrial furnace': Found 'Natural gas, combusted in industrial boiler' in DB
     - CONTEXT MATCH for 'Natural gas, pipeline': Found 'Transport, pipeline, natural gas' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um, to air': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Polypropylene granulate, virgin': Found 'Polyethylene, LDPE, granulate, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene scrap, contaminated, for incineration': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene scrap, non-recyclable, for incineration': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene waste, collected, for treatment': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene waste, unsorted, for municipal solid waste incineration': Found 'CUTOFF Recycling, municipal solid wastes, unspecified' in DB
     - CONTEXT MATCH for 'Produced water, for treatment': Found 'CUTOFF Water treatment, at plant' in DB
     - CONTEXT MATCH for 'Propylene, polymer grade': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Sludge, hazardous, from chemical production': Found 'CUTOFF sewage sludge; at point-of-sale' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Transport service, freight, van, 1.3-3.5 tonne, EURO5': Found 'Transport, lorry 7.5-16t, EURO3' in DB
     - CONTEXT MATCH for 'Transport service, waste, polypropylene, by lorry': Found 'Transport, refuse truck, diesel powered, Southeast' in DB
     - CONTEXT MATCH for 'Transport, by lorry, 16-32 metric ton, Euro VI': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Transport, freight, sea, tanker': Found 'Transport, ocean freighter, diesel powered' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, total, to air': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Water, fresh, industrial use': Found 'Water use and quality; Production mix, from underground coal mine' in DB
     - CONTEXT MATCH for 'Water, tap, industrial use, at facility': Found 'Tap water, at user' in DB
   - Mapping complete.
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Raw Material Acquisition (Crude Oil) - Naphtha Production'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Polypropylene Granulate Production'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Disposable Cutlery Manufacturing'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Distribution to Point of Use'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] End-of-Life Waste Collection & Transport of Polypropylene Cutlery'...
     - Checking technosphere inputs...
     - Checking waste outputs...
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] End-of-Life Final Disposal (Municipal Solid Waste Incineration) of Polypropylene Waste in Singapore'...
   - Creating a product system and auto-linking processes...
 Searching for impact method 'IPCC 2013'...
   - Found Impact Method: '<class 'olca_schema.schema.Ref'>'
   - Setting up and running the calculation...
--- [Calculated Impact Results] ---
total_impacts: 
                     Category  Amount       Unit
0   climate change (GTP 20a)  5057.4  kg CO2-Eq
1  climate change (GTP 100a)  5057.4  kg CO2-Eq
2  climate change (GWP 100a)  5057.4  kg CO2-Eq
3   climate change (GWP 20a)  5057.4  kg CO2-Eq
envi_contributions: 
     Is input?                                               Flow                                           Category  Unit
0       False                     Sulfur, at regional storehouse  Manufacturing/Chemicals/Fertilizers/Fertiliser...    kg
1       False                                  Hydrogen chloride     Elementary flows/Emission to water/unspecified    kg
2        True               Electricity, medium voltage, at grid  Energy/Electricity/Electricity country mix/Med...    MJ
3        True                  CUTOFF Activated carbon, at plant     Manufacturing/Chemicals/Chemicals CUTOFF flows    kg
4       False                             Carbon dioxide, fossil       Elementary flows/Emission to air/unspecified    kg
5        True                                 Tap water, at user  Water supply; sewerage, waste management and r...    kg
6       False  Polychlorinated dibenzo-p-dioxins (2,3,7,8 - T...  Elementary flows/Unmapped Elementary flows/Gab...    kg
7       False  CUTOFF Disposal, fly ash, to unspecified landfill  Waste Management and Remediation Services/Wast...    kg
8        True                     Transport, lorry 16-32t, EURO3               Transportation and Warehousing/Truck  t*km
9        True  CUTOFF Recycling, municipal solid wastes, unsp...  Waste Management and Remediation Services/Wast...    kg
10       True                   lime, hydrated, packed, at plant                            Manufacturing/Chemicals    kg
11      False                 Particulates, > 2.5 um, and < 10um       Elementary flows/Emission to air/unspecified    kg
12      False                                    Nitrogen oxides       Elementary flows/Emission to air/unspecified    kg
13      False                                            Fly ash                 Elementary flows/Waste/unspecified    kg
get_total_flows: 
                                                  Flow                                           Category     Amount  Unit
0                      Sulfur, at regional storehouse  Manufacturing/Chemicals/Fertilizers/Fertiliser...     0.3220    kg
1                                   Hydrogen chloride     Elementary flows/Emission to water/unspecified     0.8050    kg
2                Electricity, medium voltage, at grid  Energy/Electricity/Electricity country mix/Med...   161.0000    MJ
3                   CUTOFF Activated carbon, at plant     Manufacturing/Chemicals/Chemicals CUTOFF flows     0.3220    kg
4                              Carbon dioxide, fossil       Elementary flows/Emission to air/unspecified  5057.4000    kg
5                                  Tap water, at user  Water supply; sewerage, waste management and r...     1.2075    kg
6   Polychlorinated dibenzo-p-dioxins (2,3,7,8 - T...  Elementary flows/Unmapped Elementary flows/Gab...    32.2000    kg
7   CUTOFF Disposal, fly ash, to unspecified landfill  Waste Management and Remediation Services/Wast...   322.0000    kg
8                      Transport, lorry 16-32t, EURO3               Transportation and Warehousing/Truck    64.4000  t*km
9   CUTOFF Recycling, municipal solid wastes, unsp...  Waste Management and Remediation Services/Wast...  1610.0000    kg
10                   lime, hydrated, packed, at plant                            Manufacturing/Chemicals    16.1000    kg
11                 Particulates, > 2.5 um, and < 10um       Elementary flows/Emission to air/unspecified     0.1610    kg
12                                    Nitrogen oxides       Elementary flows/Emission to air/unspecified     3.2200    kg
13                                            Fly ash                 Elementary flows/Waste/unspecified    48.3000    kg
get_direct_impacts_of: 

techflows: 
                                                 Name                                    Id Category
0  [Sim] End-of-Life Final Disposal (Municipal So...  d886c0f2-7369-4a5c-82da-d3d823d57cda     None
processes: 
                                         Process Name                            Process ID                     Method  Amount       Unit
0  [Sim] End-of-Life Final Disposal (Municipal So...  d886c0f2-7369-4a5c-82da-d3d823d57cda   climate change (GTP 20a)  5057.4  kg CO2-Eq
1  [Sim] End-of-Life Final Disposal (Municipal So...  d886c0f2-7369-4a5c-82da-d3d823d57cda  climate change (GTP 100a)  5057.4  kg CO2-Eq
2  [Sim] End-of-Life Final Disposal (Municipal So...  d886c0f2-7369-4a5c-82da-d3d823d57cda  climate change (GWP 100a)  5057.4  kg CO2-Eq
3  [Sim] End-of-Life Final Disposal (Municipal So...  d886c0f2-7369-4a5c-82da-d3d823d57cda   climate change (GWP 20a)  5057.4  kg CO2-Eq

   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5057.4000 kg CO2-Eq
     - climate change (GTP 100a): 5057.4000 kg CO2-Eq
     - climate change (GWP 100a): 5057.4000 kg CO2-Eq
     - climate change (GWP 20a): 5057.4000 kg CO2-Eq
   -------------------------------------


   --- [Raw openLCA Result Received] ---
   - Calculation successful. Found 4 impact categories.
     - climate change (GTP 20a): 5057.4000 kg CO2-Eq
     - climate change (GTP 100a): 5057.4000 kg CO2-Eq
     - climate change (GWP 100a): 5057.4000 kg CO2-Eq
     - climate change (GWP 20a): 5057.4000 kg CO2-Eq
   -------------------------------------

   - Analyzing contributions for key elementary flows...
An error occurred during the generative LCA calculation: 'list' object has no attribute 'impacts'
   - Cleaning up 7 temporary objects from server...


--- [FINAL VISUAL REPORT FOR: Avoided Lifecycle of Disposable Plastic Cutlery] ---
  - CALCULATION FAILED: An unexpected error occurred: 'list' object has no attribute 'impacts'
--------------------------------------------------
