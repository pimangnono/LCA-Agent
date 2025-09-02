--- [HUMAN-IN-THE-LOOP LCA TEST] ---

Initializing agents...
Initializing Semantic Search Engine for LCA Agent...
Semantic Search Engine initialized successfully (PGVector).
Agent 'openLCA_Process_Engineer_Agent' initialized and successfully connected to openLCA.

--- [TEST JOB DEFINITION] ---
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
---------------------------

🚀 Starting LCA calculation with human-in-the-loop review...

>> openLCA_Process_Engineer_Agent received calculation request for: 'Avoided Lifecycle of Disposable Plastic Cutlery'
   - Step 1a: Brainstorming key lifecycle stages...
   - Step 1b: Analysing each lifecycle stage...
   - Analysing 9 lifecycle stages...

--- [LLM-Generated Lifecycle Model] ---
{
  "processes": [
    {
      "name": "Raw Material Extraction (Crude Oil)",
      "output": {
        "flow_name": "Crude oil, conventional, onshore",
        "amount": 40250,
        "unit": "kg",
        "rationale": "Calculated as the required feedstock to produce 1,610 kg of Polypropylene, assuming a conservative overall yield of approximately 4% from crude oil to finished polymer."
      },
      "inputs": [
        {
          "flow_name": "Natural gas, combusted in industrial equipment",
          "amount": 3220,
          "unit": "m3",
          "rationale": "Primary fuel for on-site power generation, compressors, and heaters during the extraction and separation process. Associated gas is prioritized for this use."
        },
        {
          "flow_name": "Diesel, combusted in industrial machinery",
          "amount": 402.5,
          "unit": "kg",
          "rationale": "Fuel for mobile equipment, drilling rigs, and transportation on the extraction site where direct gas or electric power is not feasible."
        },
        {
          "flow_name": "Electricity, medium voltage, from grid",
          "amount": 1610,
          "unit": "kWh",
          "rationale": "Power for stationary equipment such as pumps, control systems, and processing units, sourced from the local grid to supplement on-site generation."
        },
        {
          "flow_name": "Water, process",
          "amount": 40250,
          "unit": "kg",
          "rationale": "Represents water used for drilling, separation processes (e.g., desalting), and potentially for secondary recovery via water injection to maintain reservoir pressure."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 8794.6,
          "unit": "kg",
          "rationale": "Combined direct emissions from the combustion of natural gas and diesel for on-site energy needs, and from the flaring of excess associated gas."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 150.7,
          "unit": "kg",
          "rationale": "Combined fugitive emissions from equipment leaks (valves, seals), venting from storage tanks, and incomplete combustion during flaring and on-site fuel use."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.64,
          "unit": "kg",
          "rationale": "By-product of high-temperature combustion of fossil fuels (natural gas, diesel, flared gas) in engines, turbines, and flares on-site."
        },
        {
          "flow_name": "Hydrocarbons, unspecified, to water",
          "amount": 4.0,
          "unit": "kg",
          "rationale": "Represents routine operational discharges and minor spills of hydrocarbons into water from separation processes and the handling of 'produced water'."
        },
        {
          "flow_name": "Dissolved solids, to water",
          "amount": 201.3,
          "unit": "kg",
          "rationale": "Represents the discharge of treated 'produced water', which is co-extracted with oil and typically has a high salinity and mineral content."
        }
      ]
    },
    {
      "name": "Crude Oil Refining Process",
      "output": {
        "flow_name": "Naphtha, for cracking",
        "amount": 9384,
        "unit": "kg",
        "rationale": "Primary chemical feedstock required for the steam cracking process to produce propylene, the monomer for the 1,610 kg of polypropylene in the overall project scope. Calculated based on a 17.5% propylene yield from naphtha and a 98% polymerization efficiency."
      },
      "inputs": [
        {
          "flow_name": "Crude oil",
          "amount": 46920,
          "unit": "kg",
          "rationale": "Primary raw material feedstock for the refinery. Assumes a typical refinery yield of 20% naphtha from the crude oil input."
        },
        {
          "flow_name": "Natural gas",
          "amount": 2393,
          "unit": "kg",
          "rationale": "Fuel for process heaters and steam generation, providing the thermal energy required for distillation. Based on an average refinery energy intensity of 3 GJ/tonne of crude, with 85% supplied as thermal energy."
        },
        {
          "flow_name": "Electricity, grid mix",
          "amount": 5865,
          "unit": "kWh",
          "rationale": "Energy for pumps, compressors, and other electrified equipment. Based on an average refinery energy intensity of 3 GJ/tonne of crude, with 15% supplied as electricity."
        },
        {
          "flow_name": "Water, process",
          "amount": 55200,
          "unit": "kg",
          "rationale": "Required for cooling towers, steam production, and various processing steps. Consumption is estimated at 1 cubic meter of water per cubic meter of crude oil processed."
        },
        {
          "flow_name": "Chemicals, for refinery operations",
          "amount": 47,
          "unit": "kg",
          "rationale": "Represents a variety of process chemicals, including catalysts, solvents, and additives necessary for desulfurization and other treatment processes, estimated as 0.1% of crude throughput."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 6581,
          "unit": "kg",
          "rationale": "Direct emission from the combustion of natural gas in process heaters. Calculated using a standard emission factor of 2.75 kg CO2 per kg of natural gas."
        },
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2346,
          "unit": "kg",
          "rationale": "Indirect emission from the generation of consumed electricity. Calculated using Singapore's grid emission factor (approx. 0.40 kg CO2/kWh), which is predominantly natural gas-based."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 2.4,
          "unit": "kg",
          "rationale": "Emission from incomplete combustion of natural gas in heaters and boilers."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 9.4,
          "unit": "kg",
          "rationale": "Fugitive emissions from equipment leaks, valves, flanges, and storage tanks throughout the refinery."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.24,
          "unit": "kg",
          "rationale": "Emission from high-temperature combustion of natural gas in process heaters."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 23.5,
          "unit": "kg",
          "rationale": "Process emissions originating from the sulfur content of the raw crude oil, released during combustion and flaring."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 14.1,
          "unit": "kg",
          "rationale": "Emissions formed during high-temperature combustion in refinery furnaces and boilers."
        },
        {
          "flow_name": "Volatile Organic Compounds, non-methane",
          "amount": 11.7,
          "unit": "kg",
          "rationale": "Fugitive emissions from the handling, storage, and processing of crude oil and its fractions."
        },
        {
          "flow_name": "Oil, in water",
          "amount": 0.11,
          "unit": "kg",
          "rationale": "Represents residual hydrocarbons in treated wastewater discharged from the refinery."
        },
        {
          "flow_name": "Waste, hazardous",
          "amount": 46.9,
          "unit": "kg",
          "rationale": "Solid and semi-solid waste generated, including spent catalysts and oily sludge, which require specialized disposal."
        }
      ]
    },
    {
      "name": "Steam Cracking of Naphtha",
      "output": {
        "flow_name": "Propylene, monomer",
        "amount": 1000,
        "unit": "kg",
        "rationale": "Main chemical intermediate product for polypropylene production, normalized to a 1-tonne basis. This is a primary olefin yielded from the cracking process."
      },
      "inputs": [
        {
          "flow_name": "Naphtha, petroleum-based",
          "amount": 3200,
          "unit": "kg",
          "rationale": "Primary hydrocarbon feedstock, which is thermally cracked to produce lighter olefins. The amount reflects an allocated input based on typical propylene yields from a naphtha cracker (approx. 16%) and co-product allocation."
        },
        {
          "flow_name": "Natural gas",
          "amount": 380,
          "unit": "kg",
          "rationale": "Primary fuel source for the high-temperature (800-900\u00b0C) cracking furnaces. This is a major energy input for the endothermic cracking reactions."
        },
        {
          "flow_name": "Electricity, grid mix",
          "amount": 400,
          "unit": "kWh",
          "rationale": "Energy required for powering equipment, primarily the cracked gas compressors, refrigeration systems for separation, and various pumps throughout the plant."
        },
        {
          "flow_name": "Water, deionised",
          "amount": 1600,
          "unit": "kg",
          "rationale": "Feedwater for generating high-pressure steam, which is mixed with the naphtha feedstock to reduce hydrocarbon partial pressure, minimizing coke formation in the furnace tubes."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 1100,
          "unit": "kg",
          "rationale": "Generated primarily from the combustion of natural gas and byproduct fuel gases in the cracking furnaces. Also includes CO2 from periodic 'decoking' operations where accumulated carbon is burned off the furnace tubes."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.9,
          "unit": "kg",
          "rationale": "Results from both incomplete combustion of fuel in the furnaces and fugitive emissions (leaks) from process equipment such as valves, flanges, and compressor seals."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.02,
          "unit": "kg",
          "rationale": "A minor but potent greenhouse gas formed as a byproduct during high-temperature combustion of fuel in the cracking furnace."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.9,
          "unit": "kg",
          "rationale": "Air emission (primarily NO and NO2) formed from the reaction of nitrogen and oxygen at the high temperatures present in the combustion furnaces."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.1,
          "unit": "kg",
          "rationale": "Generated from the combustion of sulfur compounds present in the fuel gas or liquid fuels used in the furnace."
        },
        {
          "flow_name": "Hydrocarbons, NMVOC, unspecified",
          "amount": 1.5,
          "unit": "kg",
          "rationale": "Non-methane volatile organic compounds released as fugitive emissions from process equipment leaks throughout the plant, contributing to ground-level ozone formation."
        },
        {
          "flow_name": "Chemical oxygen demand (COD)",
          "amount": 0.2,
          "unit": "kg",
          "rationale": "Represents the organic pollutant load in the treated process wastewater discharged to a water body. Originates from the steam quench and separation stages."
        },
        {
          "flow_name": "Waste, hazardous",
          "amount": 1.0,
          "unit": "kg",
          "rationale": "Solid and liquid waste requiring special treatment, such as spent catalysts, purification agents, and sludges from equipment cleaning and wastewater treatment."
        }
      ]
    },
    {
      "name": "Polymerization (Propylene to PP)",
      "output": {
        "flow_name": "Polypropylene (PP) granulate, virgin",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Main product of the polymerization process, scaled to the total avoided weight of 230,000 cutlery sets (7g each)."
      },
      "inputs": [
        {
          "flow_name": "Propylene",
          "amount": 1626,
          "unit": "kg",
          "rationale": "Main monomer feedstock. Amount accounts for a typical polymerization conversion efficiency of ~99%, with the remainder lost as waste or fugitive emissions."
        },
        {
          "flow_name": "Electricity",
          "amount": 895,
          "unit": "kWh",
          "rationale": "Energy for process equipment such as pumps, compressors, extruders, and pelletizers. Based on an industry average energy intensity of ~2.0 MJ/kg of PP."
        },
        {
          "flow_name": "Natural gas",
          "amount": 134.2,
          "unit": "kg",
          "rationale": "Fuel for generating process heat and steam required to maintain reactor temperature and pressure. Based on a thermal energy demand of ~4.0 MJ/kg of PP."
        },
        {
          "flow_name": "Process water",
          "amount": 32200,
          "unit": "kg",
          "rationale": "Used primarily for non-contact cooling in heat exchangers and for steam generation. Water consumption is a significant factor in large-scale chemical plants."
        },
        {
          "flow_name": "Ziegler-Natta catalyst",
          "amount": 0.032,
          "unit": "kg",
          "rationale": "Titanium-based catalyst essential for the polymerization reaction. It is used in very small quantities (ppm range) but is critical to the process."
        },
        {
          "flow_name": "Hydrogen",
          "amount": 0.64,
          "unit": "kg",
          "rationale": "Used as a chain transfer agent to control the molecular weight and melt flow index (MFI) of the final polypropylene."
        },
        {
          "flow_name": "Nitrogen",
          "amount": 11.3,
          "unit": "kg",
          "rationale": "Inert gas used for purging reactors, storage tanks, and transfer lines to prevent contamination and potential explosive atmospheres."
        },
        {
          "flow_name": "Stabilizer additive package",
          "amount": 3.22,
          "unit": "kg",
          "rationale": "Chemical additives (e.g., antioxidants, processing aids) blended into the polymer melt to ensure stability, durability, and performance. Assumed at 0.2% by weight of the final product."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 369.1,
          "unit": "kg",
          "rationale": "Direct emission from the on-site combustion of natural gas for process heat, based on standard emission factors."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.13,
          "unit": "kg",
          "rationale": "Emission from incomplete combustion of natural gas and minor fugitive leaks from the gas supply infrastructure."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.013,
          "unit": "kg",
          "rationale": "Byproduct of high-temperature natural gas combustion in boilers and heaters."
        },
        {
          "flow_name": "Hydrocarbons, non-methane volatile organic compounds",
          "amount": 8.0,
          "unit": "kg",
          "rationale": "Fugitive emissions of unreacted propylene monomer and other light hydrocarbons from process vents, equipment leaks, and storage."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.16,
          "unit": "kg",
          "rationale": "Fine particle emissions primarily from the pelletizing, drying, and conveying stages of the finished polymer granulate."
        },
        {
          "flow_name": "Heat, waste",
          "amount": 4025,
          "unit": "MJ",
          "rationale": "Thermal pollution released to the environment (typically a water body) via cooling water, as polymerization is a highly exothermic reaction."
        },
        {
          "flow_name": "Chemical oxygen demand (COD)",
          "amount": 0.32,
          "unit": "kg",
          "rationale": "Represents the organic load (e.g., residual monomers, byproducts) in the process wastewater effluent discharged to a treatment facility."
        },
        {
          "flow_name": "Polymer waste, off-spec",
          "amount": 8.0,
          "unit": "kg",
          "rationale": "Solid waste from off-specification product, process startups/shutdowns, and reactor cleanouts that cannot be sold."
        },
        {
          "flow_name": "Hazardous waste, spent catalyst",
          "amount": 0.032,
          "unit": "kg",
          "rationale": "Deactivated catalyst residue which often contains heavy metals (e.g., titanium) and must be disposed of as hazardous waste."
        }
      ]
    },
    {
      "name": "Cutlery Manufacturing (Injection Molding)",
      "output": {
        "flow_name": "Cutlery set, polypropylene, packaged",
        "amount": 1725,
        "unit": "kg",
        "rationale": "The final product of this manufacturing stage for 230,000 sets. This mass consists of 1,610 kg of polypropylene cutlery and 115 kg of low-density polyethylene (LDPE) packaging film."
      },
      "inputs": [
        {
          "flow_name": "Polypropylene pellets, virgin",
          "amount": 1660,
          "unit": "kg",
          "rationale": "Primary raw material for the cutlery sets. The amount includes a 3% process scrap rate (50 kg) common in injection molding, which is typically reground or sent for waste treatment."
        },
        {
          "flow_name": "Low-density polyethylene film",
          "amount": 119,
          "unit": "kg",
          "rationale": "Material for individually wrapping the cutlery sets. Includes a 3% process scrap rate (4 kg) from the packaging machinery."
        },
        {
          "flow_name": "Electricity, grid mix, medium voltage",
          "amount": 6230,
          "unit": "kWh",
          "rationale": "Energy for heating the polymer, operating injection and clamping motors, and running auxiliary equipment (e.g., cooling systems, lighting). Based on an average specific energy consumption of 3.5 kWh per kg of processed polymer."
        },
        {
          "flow_name": "Water, process, cooling",
          "amount": 14232,
          "unit": "kg",
          "rationale": "Make-up water for the closed-loop mold cooling system to compensate for evaporative losses. Assumes a consumption rate of 8 liters per kg of processed polymer."
        },
        {
          "flow_name": "Waste treatment, plastic scrap",
          "amount": 54,
          "unit": "kg",
          "rationale": "A purchased service representing the treatment of non-reusable plastic scrap (PP and LDPE) generated during the manufacturing process, calculated as 3% of the total polymer input."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 2367.4,
          "unit": "kg",
          "rationale": "Indirect emissions from generating 6,230 kWh of electricity. Based on a Singapore-specific grid mix heavily reliant on natural gas, with an emission factor of approximately 0.38 kg CO2/kWh."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.062,
          "unit": "kg",
          "rationale": "Indirect emissions from incomplete combustion during electricity generation from fossil fuels."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.012,
          "unit": "kg",
          "rationale": "Indirect emissions from high-temperature combustion processes during electricity generation."
        },
        {
          "flow_name": "Volatile organic compounds, non-methane",
          "amount": 0.17,
          "unit": "kg",
          "rationale": "Direct fugitive emissions from the thermal processing and slight degradation of polypropylene during the melting and injection phase."
        },
        {
          "flow_name": "Wastewater, unspecified",
          "amount": 711.6,
          "unit": "kg",
          "rationale": "Discharge (blowdown) from the closed-loop cooling tower system to control mineral and chemical concentration, assumed to be 5% of the total make-up water volume."
        }
      ]
    },
    {
      "name": "Distribution to Food Service Provider",
      "output": {
        "flow_name": "Cutlery set, polypropylene, at food service provider",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The functional output of this life cycle stage, representing the total mass of 230,000 cutlery sets (at 7g each) delivered to their point of use."
      },
      "inputs": [
        {
          "flow_name": "Cutlery set, polypropylene, packaged, at distribution center",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The main product entering this process from the upstream manufacturing and packaging stages."
        },
        {
          "flow_name": "Corrugated board box",
          "amount": 128.8,
          "unit": "kg",
          "rationale": "Secondary packaging required for B2B transport. Assumed to be 8% of the product weight for protection and handling during distribution."
        },
        {
          "flow_name": "Diesel",
          "amount": 4.58,
          "unit": "kg",
          "rationale": "Fuel consumed by a 3.5-7.5t lorry. Calculated based on transporting the total mass (1610kg product + 128.8kg packaging = 1.74 tonnes) over an average urban delivery distance of 30 km, with a fuel efficiency of 0.088 kg/tkm."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 14.43,
          "unit": "kg",
          "rationale": "Direct emission from the complete combustion of 4.58 kg of diesel fuel in the delivery truck's engine. Based on a standard emission factor of ~3.15 kg CO2 per kg of diesel."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.00025,
          "unit": "kg",
          "rationale": "Emission from the incomplete combustion of diesel fuel. Based on emission factors for a modern (EURO 5/6) medium-duty truck."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.00018,
          "unit": "kg",
          "rationale": "By-product of high-temperature combustion processes in the truck's engine, a potent greenhouse gas."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.0916,
          "unit": "kg",
          "rationale": "Key air pollutant (NOx) from diesel combustion, contributing to smog and acid rain. Based on emission factors for a EURO 5/6 truck."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.00046,
          "unit": "kg",
          "rationale": "Fine particulate matter (PM2.5) emissions from diesel combustion, a significant health concern, assuming a modern truck with a diesel particulate filter."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 9e-05,
          "unit": "kg",
          "rationale": "Emission resulting from the combustion of trace sulfur present in ultra-low-sulfur diesel fuel, which is standard in developed regions like Singapore."
        }
      ]
    },
    {
      "name": "Use Phase: Disposable PP Cutlery Consumption",
      "output": {
        "flow_name": "Cutlery set, polypropylene, used",
        "amount": 1634.15,
        "unit": "kg",
        "rationale": "The primary output of this stage, representing the 1,610 kg of cutlery now contaminated with an estimated 24.15 kg of food residue. This 'used' product is the input for the End-of-Life stage. Mass balance is maintained."
      },
      "inputs": [
        {
          "flow_name": "Cutlery set, polypropylene, new",
          "amount": 1610,
          "unit": "kg",
          "rationale": "The total mass of the 230,000 new cutlery sets entering the use phase, as defined in the project scope. This is the product being consumed."
        },
        {
          "flow_name": "Organic waste, food residue",
          "amount": 24.15,
          "unit": "kg",
          "rationale": "An estimated 1.5% of the cutlery's mass, representing food that adheres to the cutlery during use. This is a key input that transforms the product from a 'clean' to a 'used' state."
        }
      ],
      "emissions": []
    },
    {
      "name": "Waste Collection and Transport of Post-Consumer Plastic",
      "output": {
        "flow_name": "Plastic waste, post-consumer, at treatment facility",
        "amount": 1610,
        "unit": "kg",
        "rationale": "The total mass of 230,000 avoided plastic cutlery sets (7g each) transported to a waste treatment facility, as defined in the project scope."
      },
      "inputs": [
        {
          "flow_name": "Diesel",
          "amount": 9.52,
          "unit": "kg",
          "rationale": "Fuel consumed by a 16-ton truck to transport the waste 40 km. Calculation based on an average fuel consumption of 28 L/100km and a diesel density of 0.85 kg/L [(40 km / 100 km) * 28 L * 0.85 kg/L]."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 30.0,
          "unit": "kg",
          "rationale": "Primary greenhouse gas from the complete combustion of 9.52 kg of diesel fuel. Based on a standard emission factor of ~3.15 kg CO2 per kg of diesel for heavy-duty vehicles."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0019,
          "unit": "kg",
          "rationale": "Product of incomplete combustion of diesel fuel in the truck's engine. Emission factor is representative of modern (EURO 5/V) heavy-duty vehicle technology."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.0024,
          "unit": "kg",
          "rationale": "Potent greenhouse gas formed during high-temperature combustion in the truck's engine. Emission factor is based on modern (EURO 5/V) heavy-duty vehicle technology."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.333,
          "unit": "kg",
          "rationale": "Air pollutants (NOx) formed during high-temperature combustion. A key emission from diesel engines contributing to smog and acid rain."
        },
        {
          "flow_name": "Sulphur dioxide",
          "amount": 0.0001,
          "unit": "kg",
          "rationale": "Emission from the combustion of trace sulfur present in diesel fuel. The amount is very low due to regulations requiring ultra-low-sulfur diesel."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.0014,
          "unit": "kg",
          "rationale": "Fine particulate matter (PM2.5) resulting from diesel combustion. This is a significant air pollutant, and the amount reflects emissions from a EURO 5 compliant engine with a particle filter."
        }
      ]
    },
    {
      "name": "End-of-Life Treatment (Incineration of PP Plastic Waste)",
      "output": {
        "flow_name": "Waste, plastic, incinerated",
        "amount": 1610,
        "unit": "kg",
        "rationale": "Represents the total mass of polypropylene (PP) cutlery waste (1,610 kg) that is functionally treated via a modern Waste-to-Energy (WtE) incineration plant."
      },
      "inputs": [
        {
          "flow_name": "Transport, truck 16t",
          "amount": 64.4,
          "unit": "t*km",
          "rationale": "Transport of the collected plastic waste (1.61 tonnes) to the incineration facility over a distance of 40 km. Amount is 1.61 t * 40 km."
        },
        {
          "flow_name": "Lime, hydrated",
          "amount": 16.1,
          "unit": "kg",
          "rationale": "Alkaline agent used for acid gas scrubbing (e.g., SOx) in the flue gas treatment system. Based on a typical dosage of 10 kg per tonne of waste."
        },
        {
          "flow_name": "Activated carbon",
          "amount": 0.483,
          "unit": "kg",
          "rationale": "Adsorbent used in flue gas treatment to capture heavy metals (like mercury) and organic pollutants (dioxins/furans). Based on a dosage of 0.3 kg per tonne of waste."
        },
        {
          "flow_name": "Electricity, grid mix",
          "amount": -4808,
          "unit": "kWh",
          "rationale": "Avoided burden from energy recovery. The negative value represents the net electricity generated and exported to the grid, displacing the need for conventional power generation. Calculated from PP's lower heating value (~43 MJ/kg) at a net electrical efficiency of 25%."
        }
      ],
      "emissions": [
        {
          "flow_name": "Carbon dioxide, fossil",
          "amount": 5049,
          "unit": "kg",
          "rationale": "Direct emission from the complete combustion of fossil-based carbon in the polypropylene (C3H6)n. Calculated based on the carbon content of PP (~85.6%)."
        },
        {
          "flow_name": "Water",
          "amount": 2068,
          "unit": "kg",
          "rationale": "Direct emission (as vapor) from the combustion of hydrogen in the polypropylene. Calculated stoichiometrically."
        },
        {
          "flow_name": "Nitrogen oxides",
          "amount": 0.483,
          "unit": "kg",
          "rationale": "Formed during high-temperature combustion of waste in the presence of nitrogen from the air. Based on typical post-treatment emission factors for modern WtE plants (~300 g/tonne)."
        },
        {
          "flow_name": "Nitrous oxide",
          "amount": 0.048,
          "unit": "kg",
          "rationale": "A potent greenhouse gas formed during high-temperature combustion processes. Based on a typical emission factor of ~30 g/tonne of waste."
        },
        {
          "flow_name": "Methane, fossil",
          "amount": 0.0016,
          "unit": "kg",
          "rationale": "Result of incomplete combustion of the plastic. Emissions are very low in efficient, modern WtE plants. Based on an emission factor of ~1 g/tonne."
        },
        {
          "flow_name": "Sulfur dioxide",
          "amount": 0.032,
          "unit": "kg",
          "rationale": "Emission from the combustion of sulfur-containing compounds. PP has very low sulfur content, resulting in minimal emissions after flue gas scrubbing. Based on ~20 g/tonne."
        },
        {
          "flow_name": "Particulates, < 2.5 um",
          "amount": 0.008,
          "unit": "kg",
          "rationale": "Fine particulate matter remaining in flue gas after passing through advanced filtration systems (e.g., baghouse filters). Based on an emission factor of ~5 g/tonne."
        },
        {
          "flow_name": "Waste, inert, to landfill",
          "amount": 24.15,
          "unit": "kg",
          "rationale": "Represents the disposal of non-hazardous bottom ash, the inert residue from combustion. Assumes an ash content of 1.5% of the input waste mass."
        },
        {
          "flow_name": "Waste, hazardous, to controlled landfill",
          "amount": 48.3,
          "unit": "kg",
          "rationale": "Represents the disposal of hazardous Air Pollution Control (APC) residue (fly ash, spent lime, activated carbon) which is landfilled in a specialized facility. Assumes a generation rate of 3% of the input waste mass."
        }
      ]
    }
  ],
  "final_process_name": "End-of-Life Treatment (Incineration of PP Plastic Waste)"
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
Final Product: End-of-Life Treatment (Incineration of PP Plastic Waste)
====================================================================================================

STAGE 1: RAW MATERIAL EXTRACTION (CRUDE OIL)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Crude oil, conventional, onshore
      Amount: 40250 kg
      Rationale: Calculated as the required feedstock to produce 1,610 kg of Polypropylene, assuming a conservative overall yield of approximately 4% from crude oil to finished polymer.

INPUT (4):
   1. └─ Natural gas, combusted in industrial equipment
      Amount: 3220 m3
      Rationale: Primary fuel for on-site power generation, compressors, and heaters during the extraction and separation process. Associated gas is prioritized for this use.
   2. └─ Diesel, combusted in industrial machinery
      Amount: 402.5 kg
      Rationale: Fuel for mobile equipment, drilling rigs, and transportation on the extraction site where direct gas or electric power is not feasible.
   3. └─ Electricity, medium voltage, from grid
      Amount: 1610 kWh
      Rationale: Power for stationary equipment such as pumps, control systems, and processing units, sourced from the local grid to supplement on-site generation.
   4. └─ Water, process
      Amount: 40250 kg
      Rationale: Represents water used for drilling, separation processes (e.g., desalting), and potentially for secondary recovery via water injection to maintain reservoir pressure.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 8794.6 kg
      Rationale: Combined direct emissions from the combustion of natural gas and diesel for on-site energy needs, and from the flaring of excess associated gas.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 150.7 kg
      Rationale: Combined fugitive emissions from equipment leaks (valves, seals), venting from storage tanks, and incomplete combustion during flaring and on-site fuel use.

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 0.64 kg
      Rationale: By-product of high-temperature combustion of fossil fuels (natural gas, diesel, flared gas) in engines, turbines, and flares on-site.

WATER EMISSION (2):
   1. └─ Hydrocarbons, unspecified, to water
      Amount: 4.0 kg
      Rationale: Represents routine operational discharges and minor spills of hydrocarbons into water from separation processes and the handling of 'produced water'.
   2. └─ Dissolved solids, to water
      Amount: 201.3 kg
      Rationale: Represents the discharge of treated 'produced water', which is co-extracted with oil and typically has a high salinity and mineral content.

   └─ Flows to next stage

STAGE 2: CRUDE OIL REFINING PROCESS
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Naphtha, for cracking
      Amount: 9384 kg
      Rationale: Primary chemical feedstock required for the steam cracking process to produce propylene, the monomer for the 1,610 kg of polypropylene in the overall project scope. Calculated based on a 17.5% propylene yield from naphtha and a 98% polymerization efficiency.

INPUT (5):
   1. └─ Crude oil
      Amount: 46920 kg
      Rationale: Primary raw material feedstock for the refinery. Assumes a typical refinery yield of 20% naphtha from the crude oil input.
   2. └─ Natural gas
      Amount: 2393 kg
      Rationale: Fuel for process heaters and steam generation, providing the thermal energy required for distillation. Based on an average refinery energy intensity of 3 GJ/tonne of crude, with 85% supplied as thermal energy.
   3. └─ Electricity, grid mix
      Amount: 5865 kWh
      Rationale: Energy for pumps, compressors, and other electrified equipment. Based on an average refinery energy intensity of 3 GJ/tonne of crude, with 15% supplied as electricity.
   4. └─ Water, process
      Amount: 55200 kg
      Rationale: Required for cooling towers, steam production, and various processing steps. Consumption is estimated at 1 cubic meter of water per cubic meter of crude oil processed.
   5. └─ Chemicals, for refinery operations
      Amount: 47 kg
      Rationale: Represents a variety of process chemicals, including catalysts, solvents, and additives necessary for desulfurization and other treatment processes, estimated as 0.1% of crude throughput.

CO2 EMISSION 🔥 (2):
   1. └─ Carbon dioxide, fossil
      Amount: 6581 kg
      Rationale: Direct emission from the combustion of natural gas in process heaters. Calculated using a standard emission factor of 2.75 kg CO2 per kg of natural gas.
   2. └─ Carbon dioxide, fossil
      Amount: 2346 kg
      Rationale: Indirect emission from the generation of consumed electricity. Calculated using Singapore's grid emission factor (approx. 0.40 kg CO2/kWh), which is predominantly natural gas-based.

METHANE EMISSION (3):
   1. └─ Methane, fossil
      Amount: 2.4 kg
      Rationale: Emission from incomplete combustion of natural gas in heaters and boilers.
   2. └─ Methane, fossil
      Amount: 9.4 kg
      Rationale: Fugitive emissions from equipment leaks, valves, flanges, and storage tanks throughout the refinery.
   3. └─ Volatile Organic Compounds, non-methane
      Amount: 11.7 kg
      Rationale: Fugitive emissions from the handling, storage, and processing of crude oil and its fractions.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.24 kg
      Rationale: Emission from high-temperature combustion of natural gas in process heaters.
   2. └─ Sulfur dioxide
      Amount: 23.5 kg
      Rationale: Process emissions originating from the sulfur content of the raw crude oil, released during combustion and flaring.
   3. └─ Nitrogen oxides
      Amount: 14.1 kg
      Rationale: Emissions formed during high-temperature combustion in refinery furnaces and boilers.

WATER EMISSION (1):
   1. └─ Oil, in water
      Amount: 0.11 kg
      Rationale: Represents residual hydrocarbons in treated wastewater discharged from the refinery.

WASTE OUTPUT (1):
   1. └─ Waste, hazardous
      Amount: 46.9 kg
      Rationale: Solid and semi-solid waste generated, including spent catalysts and oily sludge, which require specialized disposal.

   └─ Flows to next stage

STAGE 3: STEAM CRACKING OF NAPHTHA
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Propylene, monomer
      Amount: 1000 kg
      Rationale: Main chemical intermediate product for polypropylene production, normalized to a 1-tonne basis. This is a primary olefin yielded from the cracking process.

INPUT (4):
   1. └─ Naphtha, petroleum-based
      Amount: 3200 kg
      Rationale: Primary hydrocarbon feedstock, which is thermally cracked to produce lighter olefins. The amount reflects an allocated input based on typical propylene yields from a naphtha cracker (approx. 16%) and co-product allocation.
   2. └─ Natural gas
      Amount: 380 kg
      Rationale: Primary fuel source for the high-temperature (800-900°C) cracking furnaces. This is a major energy input for the endothermic cracking reactions.
   3. └─ Electricity, grid mix
      Amount: 400 kWh
      Rationale: Energy required for powering equipment, primarily the cracked gas compressors, refrigeration systems for separation, and various pumps throughout the plant.
   4. └─ Water, deionised
      Amount: 1600 kg
      Rationale: Feedwater for generating high-pressure steam, which is mixed with the naphtha feedstock to reduce hydrocarbon partial pressure, minimizing coke formation in the furnace tubes.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 1100 kg
      Rationale: Generated primarily from the combustion of natural gas and byproduct fuel gases in the cracking furnaces. Also includes CO2 from periodic 'decoking' operations where accumulated carbon is burned off the furnace tubes.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.9 kg
      Rationale: Results from both incomplete combustion of fuel in the furnaces and fugitive emissions (leaks) from process equipment such as valves, flanges, and compressor seals.

OTHER EMISSION (5):
   1. └─ Nitrous oxide
      Amount: 0.02 kg
      Rationale: A minor but potent greenhouse gas formed as a byproduct during high-temperature combustion of fuel in the cracking furnace.
   2. └─ Nitrogen oxides
      Amount: 0.9 kg
      Rationale: Air emission (primarily NO and NO2) formed from the reaction of nitrogen and oxygen at the high temperatures present in the combustion furnaces.
   3. └─ Sulfur dioxide
      Amount: 0.1 kg
      Rationale: Generated from the combustion of sulfur compounds present in the fuel gas or liquid fuels used in the furnace.
   4. └─ Hydrocarbons, NMVOC, unspecified
      Amount: 1.5 kg
      Rationale: Non-methane volatile organic compounds released as fugitive emissions from process equipment leaks throughout the plant, contributing to ground-level ozone formation.
   5. └─ Chemical oxygen demand (COD)
      Amount: 0.2 kg
      Rationale: Represents the organic pollutant load in the treated process wastewater discharged to a water body. Originates from the steam quench and separation stages.

WASTE OUTPUT (1):
   1. └─ Waste, hazardous
      Amount: 1.0 kg
      Rationale: Solid and liquid waste requiring special treatment, such as spent catalysts, purification agents, and sludges from equipment cleaning and wastewater treatment.

   └─ Flows to next stage

STAGE 4: POLYMERIZATION (PROPYLENE TO PP)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Polypropylene (PP) granulate, virgin
      Amount: 1610 kg
      Rationale: Main product of the polymerization process, scaled to the total avoided weight of 230,000 cutlery sets (7g each).

INPUT (8):
   1. └─ Propylene
      Amount: 1626 kg
      Rationale: Main monomer feedstock. Amount accounts for a typical polymerization conversion efficiency of ~99%, with the remainder lost as waste or fugitive emissions.
   2. └─ Electricity
      Amount: 895 kWh
      Rationale: Energy for process equipment such as pumps, compressors, extruders, and pelletizers. Based on an industry average energy intensity of ~2.0 MJ/kg of PP.
   3. └─ Natural gas
      Amount: 134.2 kg
      Rationale: Fuel for generating process heat and steam required to maintain reactor temperature and pressure. Based on a thermal energy demand of ~4.0 MJ/kg of PP.
   4. └─ Process water
      Amount: 32200 kg
      Rationale: Used primarily for non-contact cooling in heat exchangers and for steam generation. Water consumption is a significant factor in large-scale chemical plants.
   5. └─ Ziegler-Natta catalyst
      Amount: 0.032 kg
      Rationale: Titanium-based catalyst essential for the polymerization reaction. It is used in very small quantities (ppm range) but is critical to the process.
   6. └─ Hydrogen
      Amount: 0.64 kg
      Rationale: Used as a chain transfer agent to control the molecular weight and melt flow index (MFI) of the final polypropylene.
   7. └─ Nitrogen
      Amount: 11.3 kg
      Rationale: Inert gas used for purging reactors, storage tanks, and transfer lines to prevent contamination and potential explosive atmospheres.
   8. └─ Stabilizer additive package
      Amount: 3.22 kg
      Rationale: Chemical additives (e.g., antioxidants, processing aids) blended into the polymer melt to ensure stability, durability, and performance. Assumed at 0.2% by weight of the final product.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 369.1 kg
      Rationale: Direct emission from the on-site combustion of natural gas for process heat, based on standard emission factors.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.13 kg
      Rationale: Emission from incomplete combustion of natural gas and minor fugitive leaks from the gas supply infrastructure.
   2. └─ Hydrocarbons, non-methane volatile organic compounds
      Amount: 8.0 kg
      Rationale: Fugitive emissions of unreacted propylene monomer and other light hydrocarbons from process vents, equipment leaks, and storage.

OTHER EMISSION (3):
   1. └─ Nitrous oxide
      Amount: 0.013 kg
      Rationale: Byproduct of high-temperature natural gas combustion in boilers and heaters.
   2. └─ Particulates, < 2.5 um
      Amount: 0.16 kg
      Rationale: Fine particle emissions primarily from the pelletizing, drying, and conveying stages of the finished polymer granulate.
   3. └─ Chemical oxygen demand (COD)
      Amount: 0.32 kg
      Rationale: Represents the organic load (e.g., residual monomers, byproducts) in the process wastewater effluent discharged to a treatment facility.

WASTE OUTPUT (3):
   1. └─ Heat, waste
      Amount: 4025 MJ
      Rationale: Thermal pollution released to the environment (typically a water body) via cooling water, as polymerization is a highly exothermic reaction.
   2. └─ Polymer waste, off-spec
      Amount: 8.0 kg
      Rationale: Solid waste from off-specification product, process startups/shutdowns, and reactor cleanouts that cannot be sold.
   3. └─ Hazardous waste, spent catalyst
      Amount: 0.032 kg
      Rationale: Deactivated catalyst residue which often contains heavy metals (e.g., titanium) and must be disposed of as hazardous waste.

   └─ Flows to next stage

STAGE 5: CUTLERY MANUFACTURING (INJECTION MOLDING)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, packaged
      Amount: 1725 kg
      Rationale: The final product of this manufacturing stage for 230,000 sets. This mass consists of 1,610 kg of polypropylene cutlery and 115 kg of low-density polyethylene (LDPE) packaging film.

INPUT (5):
   1. └─ Polypropylene pellets, virgin
      Amount: 1660 kg
      Rationale: Primary raw material for the cutlery sets. The amount includes a 3% process scrap rate (50 kg) common in injection molding, which is typically reground or sent for waste treatment.
   2. └─ Low-density polyethylene film
      Amount: 119 kg
      Rationale: Material for individually wrapping the cutlery sets. Includes a 3% process scrap rate (4 kg) from the packaging machinery.
   3. └─ Electricity, grid mix, medium voltage
      Amount: 6230 kWh
      Rationale: Energy for heating the polymer, operating injection and clamping motors, and running auxiliary equipment (e.g., cooling systems, lighting). Based on an average specific energy consumption of 3.5 kWh per kg of processed polymer.
   4. └─ Water, process, cooling
      Amount: 14232 kg
      Rationale: Make-up water for the closed-loop mold cooling system to compensate for evaporative losses. Assumes a consumption rate of 8 liters per kg of processed polymer.
   5. └─ Waste treatment, plastic scrap
      Amount: 54 kg
      Rationale: A purchased service representing the treatment of non-reusable plastic scrap (PP and LDPE) generated during the manufacturing process, calculated as 3% of the total polymer input.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 2367.4 kg
      Rationale: Indirect emissions from generating 6,230 kWh of electricity. Based on a Singapore-specific grid mix heavily reliant on natural gas, with an emission factor of approximately 0.38 kg CO2/kWh.

METHANE EMISSION (2):
   1. └─ Methane, fossil
      Amount: 0.062 kg
      Rationale: Indirect emissions from incomplete combustion during electricity generation from fossil fuels.
   2. └─ Volatile organic compounds, non-methane
      Amount: 0.17 kg
      Rationale: Direct fugitive emissions from the thermal processing and slight degradation of polypropylene during the melting and injection phase.

OTHER EMISSION (1):
   1. └─ Nitrous oxide
      Amount: 0.012 kg
      Rationale: Indirect emissions from high-temperature combustion processes during electricity generation.

WASTE OUTPUT (1):
   1. └─ Wastewater, unspecified
      Amount: 711.6 kg
      Rationale: Discharge (blowdown) from the closed-loop cooling tower system to control mineral and chemical concentration, assumed to be 5% of the total make-up water volume.

   └─ Flows to next stage

STAGE 6: DISTRIBUTION TO FOOD SERVICE PROVIDER
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, at food service provider
      Amount: 1610 kg
      Rationale: The functional output of this life cycle stage, representing the total mass of 230,000 cutlery sets (at 7g each) delivered to their point of use.

INPUT (3):
   1. └─ Cutlery set, polypropylene, packaged, at distribution center
      Amount: 1610 kg
      Rationale: The main product entering this process from the upstream manufacturing and packaging stages.
   2. └─ Corrugated board box
      Amount: 128.8 kg
      Rationale: Secondary packaging required for B2B transport. Assumed to be 8% of the product weight for protection and handling during distribution.
   3. └─ Diesel
      Amount: 4.58 kg
      Rationale: Fuel consumed by a 3.5-7.5t lorry. Calculated based on transporting the total mass (1610kg product + 128.8kg packaging = 1.74 tonnes) over an average urban delivery distance of 30 km, with a fuel efficiency of 0.088 kg/tkm.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 14.43 kg
      Rationale: Direct emission from the complete combustion of 4.58 kg of diesel fuel in the delivery truck's engine. Based on a standard emission factor of ~3.15 kg CO2 per kg of diesel.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.00025 kg
      Rationale: Emission from the incomplete combustion of diesel fuel. Based on emission factors for a modern (EURO 5/6) medium-duty truck.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.00018 kg
      Rationale: By-product of high-temperature combustion processes in the truck's engine, a potent greenhouse gas.
   2. └─ Nitrogen oxides
      Amount: 0.0916 kg
      Rationale: Key air pollutant (NOx) from diesel combustion, contributing to smog and acid rain. Based on emission factors for a EURO 5/6 truck.
   3. └─ Particulates, < 2.5 um
      Amount: 0.00046 kg
      Rationale: Fine particulate matter (PM2.5) emissions from diesel combustion, a significant health concern, assuming a modern truck with a diesel particulate filter.
   4. └─ Sulphur dioxide
      Amount: 9e-05 kg
      Rationale: Emission resulting from the combustion of trace sulfur present in ultra-low-sulfur diesel fuel, which is standard in developed regions like Singapore.

   └─ Flows to next stage

STAGE 7: USE PHASE: DISPOSABLE PP CUTLERY CONSUMPTION
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Cutlery set, polypropylene, used
      Amount: 1634.15 kg
      Rationale: The primary output of this stage, representing the 1,610 kg of cutlery now contaminated with an estimated 24.15 kg of food residue. This 'used' product is the input for the End-of-Life stage. Mass balance is maintained.

INPUT (2):
   1. └─ Cutlery set, polypropylene, new
      Amount: 1610 kg
      Rationale: The total mass of the 230,000 new cutlery sets entering the use phase, as defined in the project scope. This is the product being consumed.
   2. └─ Organic waste, food residue
      Amount: 24.15 kg
      Rationale: An estimated 1.5% of the cutlery's mass, representing food that adheres to the cutlery during use. This is a key input that transforms the product from a 'clean' to a 'used' state.

   └─ Flows to next stage

STAGE 8: WASTE COLLECTION AND TRANSPORT OF POST-CONSUMER PLASTIC
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Plastic waste, post-consumer, at treatment facility
      Amount: 1610 kg
      Rationale: The total mass of 230,000 avoided plastic cutlery sets (7g each) transported to a waste treatment facility, as defined in the project scope.

INPUT (1):
   1. └─ Diesel
      Amount: 9.52 kg
      Rationale: Fuel consumed by a 16-ton truck to transport the waste 40 km. Calculation based on an average fuel consumption of 28 L/100km and a diesel density of 0.85 kg/L [(40 km / 100 km) * 28 L * 0.85 kg/L].

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 30.0 kg
      Rationale: Primary greenhouse gas from the complete combustion of 9.52 kg of diesel fuel. Based on a standard emission factor of ~3.15 kg CO2 per kg of diesel for heavy-duty vehicles.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0019 kg
      Rationale: Product of incomplete combustion of diesel fuel in the truck's engine. Emission factor is representative of modern (EURO 5/V) heavy-duty vehicle technology.

OTHER EMISSION (4):
   1. └─ Nitrous oxide
      Amount: 0.0024 kg
      Rationale: Potent greenhouse gas formed during high-temperature combustion in the truck's engine. Emission factor is based on modern (EURO 5/V) heavy-duty vehicle technology.
   2. └─ Nitrogen oxides
      Amount: 0.333 kg
      Rationale: Air pollutants (NOx) formed during high-temperature combustion. A key emission from diesel engines contributing to smog and acid rain.
   3. └─ Sulphur dioxide
      Amount: 0.0001 kg
      Rationale: Emission from the combustion of trace sulfur present in diesel fuel. The amount is very low due to regulations requiring ultra-low-sulfur diesel.
   4. └─ Particulates, < 2.5 um
      Amount: 0.0014 kg
      Rationale: Fine particulate matter (PM2.5) resulting from diesel combustion. This is a significant air pollutant, and the amount reflects emissions from a EURO 5 compliant engine with a particle filter.

   └─ Flows to next stage

STAGE 9: END-OF-LIFE TREATMENT (INCINERATION OF PP PLASTIC WASTE)
================================================================================

PRODUCT OUTPUT (1):
   1. └─ Waste, plastic, incinerated
      Amount: 1610 kg
      Rationale: Represents the total mass of polypropylene (PP) cutlery waste (1,610 kg) that is functionally treated via a modern Waste-to-Energy (WtE) incineration plant.

INPUT (4):
   1. └─ Transport, truck 16t
      Amount: 64.4 t*km
      Rationale: Transport of the collected plastic waste (1.61 tonnes) to the incineration facility over a distance of 40 km. Amount is 1.61 t * 40 km.
   2. └─ Lime, hydrated
      Amount: 16.1 kg
      Rationale: Alkaline agent used for acid gas scrubbing (e.g., SOx) in the flue gas treatment system. Based on a typical dosage of 10 kg per tonne of waste.
   3. └─ Activated carbon
      Amount: 0.483 kg
      Rationale: Adsorbent used in flue gas treatment to capture heavy metals (like mercury) and organic pollutants (dioxins/furans). Based on a dosage of 0.3 kg per tonne of waste.
   4. └─ Electricity, grid mix
      Amount: -4808 kWh
      Rationale: Avoided burden from energy recovery. The negative value represents the net electricity generated and exported to the grid, displacing the need for conventional power generation. Calculated from PP's lower heating value (~43 MJ/kg) at a net electrical efficiency of 25%.

CO2 EMISSION 🔥 (1):
   1. └─ Carbon dioxide, fossil
      Amount: 5049 kg
      Rationale: Direct emission from the complete combustion of fossil-based carbon in the polypropylene (C3H6)n. Calculated based on the carbon content of PP (~85.6%).

WATER EMISSION (1):
   1. └─ Water
      Amount: 2068 kg
      Rationale: Direct emission (as vapor) from the combustion of hydrogen in the polypropylene. Calculated stoichiometrically.

OTHER EMISSION (4):
   1. └─ Nitrogen oxides
      Amount: 0.483 kg
      Rationale: Formed during high-temperature combustion of waste in the presence of nitrogen from the air. Based on typical post-treatment emission factors for modern WtE plants (~300 g/tonne).
   2. └─ Nitrous oxide
      Amount: 0.048 kg
      Rationale: A potent greenhouse gas formed during high-temperature combustion processes. Based on a typical emission factor of ~30 g/tonne of waste.
   3. └─ Sulfur dioxide
      Amount: 0.032 kg
      Rationale: Emission from the combustion of sulfur-containing compounds. PP has very low sulfur content, resulting in minimal emissions after flue gas scrubbing. Based on ~20 g/tonne.
   4. └─ Particulates, < 2.5 um
      Amount: 0.008 kg
      Rationale: Fine particulate matter remaining in flue gas after passing through advanced filtration systems (e.g., baghouse filters). Based on an emission factor of ~5 g/tonne.

METHANE EMISSION (1):
   1. └─ Methane, fossil
      Amount: 0.0016 kg
      Rationale: Result of incomplete combustion of the plastic. Emissions are very low in efficient, modern WtE plants. Based on an emission factor of ~1 g/tonne.

WASTE OUTPUT (2):
   1. └─ Waste, inert, to landfill
      Amount: 24.15 kg
      Rationale: Represents the disposal of non-hazardous bottom ash, the inert residue from combustion. Assumes an ash content of 1.5% of the input waste mass.
   2. └─ Waste, hazardous, to controlled landfill
      Amount: 48.3 kg
      Rationale: Represents the disposal of hazardous Air Pollution Control (APC) residue (fly ash, spent lime, activated carbon) which is landfilled in a specialized facility. Assumes a generation rate of 3% of the input waste mass.

====================================================================================================
SUMMARY:
   • Cradle-to-grave analysis with 9 stages
   • Final product: End-of-Life Treatment (Incineration of PP Plastic Waste)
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

File: /var/folders/n0/mdnxslfd579691sjy6zymgdh0000gp/T/tmpayd9xidv.json
TIP: Save the file (Ctrl+S) and close the editor when finished
WARNING: Don't change the JSON structure - only edit the values!

🔍 Validating your changes...
✅ Recipe validation successful!
📊 Your changes have been accepted.

================================================================================
FINAL CONFIRMATION - READY FOR LCA CALCULATION
================================================================================
LIFECYCLE MODEL SUMMARY:
   • Total processes: 9
   • Analysis type: Cradle-to-grave
   • Final product: End-of-Life Treatment (Incineration of PP Plastic Waste)

PROCESSES TO BE CALCULATED:
   1. Raw Material Extraction (Crude Oil)
      └─ Output: Crude oil, conventional, onshore (40250 kg)
   2. Crude Oil Refining Process
      └─ Output: Naphtha, for cracking (9384 kg)
   3. Steam Cracking of Naphtha
      └─ Output: Propylene, monomer (1000 kg)
   4. Polymerization (Propylene to PP)
      └─ Output: Polypropylene (PP) granulate, virgin (1610 kg)
   5. Cutlery Manufacturing (Injection Molding)
      └─ Output: Cutlery set, polypropylene, packaged (1725 kg)
   6. Distribution to Food Service Provider
      └─ Output: Cutlery set, polypropylene, at food service provider (1610 kg)
   7. Use Phase: Disposable PP Cutlery Consumption
      └─ Output: Cutlery set, polypropylene, used (1634.15 kg)
   8. Waste Collection and Transport of Post-Consumer Plastic
      └─ Output: Plastic waste, post-consumer, at treatment facility (1610 kg)
   9. End-of-Life Treatment (Incineration of PP Plastic Waste)
      └─ Output: Waste, plastic, incinerated (1610 kg)

CALCULATION WILL INCLUDE:
   • Process creation in openLCA
   • Flow mapping to database
   • Product system building
   • Impact assessment (IPCC 2013)
   • Carbon footprint calculation

================================================================================
Proceed with LCA calculation? (y/n): Confirmed! Starting LCA calculation...
✅ Proceeding with human-reviewed recipe...

   - Mapping 62 unique recipe ingredients and emissions to database flows...
     - CONTEXT MATCH for 'Activated carbon': Found 'CUTOFF Activated carbon, at plant' in DB
     - CONTEXT MATCH for 'Carbon dioxide, fossil': Found 'Carbon dioxide, fossil' in DB
     - CONTEXT MATCH for 'Chemical oxygen demand (COD)': Found 'COD, Chemical Oxygen Demand' in DB
     - CONTEXT MATCH for 'Chemicals, for refinery operations': Found 'Refinery gas, at refinery' in DB
     - CONTEXT MATCH for 'Corrugated board box': Found 'CUTOFF Corrugated cardboard' in DB
     - CONTEXT MATCH for 'Crude oil': Found 'crude oil' in DB
     - CONTEXT MATCH for 'Crude oil, conventional, onshore': Found 'Oil, crude, in ground ' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, at food service provider': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, new': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, packaged': Found 'Corrugate packaging, from PP thermoforming, for shipping' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, packaged, at distribution center': Found 'Corrugate packaging, from PP thermoforming, for shipping' in DB
     - CONTEXT MATCH for 'Cutlery set, polypropylene, used': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Diesel': Found 'Diesel, at refinery' in DB
     - CONTEXT MATCH for 'Diesel, combusted in industrial machinery': Found 'Diesel, combusted in industrial equipment' in DB
     - CONTEXT MATCH for 'Dissolved solids, to water': Found 'Dissolved solids' in DB
     - CONTEXT MATCH for 'Electricity': Found 'electricity' in DB
     - CONTEXT MATCH for 'Electricity, grid mix': Found 'electricity, high voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, grid mix, medium voltage': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Electricity, medium voltage, from grid': Found 'Electricity, medium voltage, at grid' in DB
     - CONTEXT MATCH for 'Hazardous waste, spent catalyst': Found 'Hazardous waste (deposited)' in DB
     - CONTEXT MATCH for 'Heat, waste': Found 'Heat, waste' in DB
     - CONTEXT MATCH for 'Hydrocarbons, NMVOC, unspecified': Found 'NMVOC, non-methane volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Hydrocarbons, non-methane volatile organic compounds': Found 'VOC, volatile organic compounds, unspecified origin' in DB
     - CONTEXT MATCH for 'Hydrocarbons, unspecified, to water': Found 'Hydrocarbons, unspecified' in DB
     - CONTEXT MATCH for 'Hydrogen': Found 'Hydrogen' in DB
     - CONTEXT MATCH for 'Lime, hydrated': Found 'lime, hydrated, packed, at plant' in DB
     - CONTEXT MATCH for 'Low-density polyethylene film': Found 'CUTOFF Low Density Polyethylene Film' in DB
     - CONTEXT MATCH for 'Methane, fossil': Found 'Methane, fossil' in DB
     - CONTEXT MATCH for 'Naphtha, for cracking': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Naphtha, petroleum-based': Found 'CUTOFF Naphtha, at regional storage' in DB
     - CONTEXT MATCH for 'Natural gas': Found 'Natural gas, burned in gas motor, for storage' in DB
     - CONTEXT MATCH for 'Natural gas, combusted in industrial equipment': Found 'Natural gas, combusted in industrial equipment' in DB
     - CONTEXT MATCH for 'Nitrogen': Found 'Nitrogen solution, at regional storehouse' in DB
     - CONTEXT MATCH for 'Nitrogen oxides': Found 'Nitrogen oxides' in DB
     - CONTEXT MATCH for 'Nitrous oxide': Found 'Nitric oxide' in DB
     - CONTEXT MATCH for 'Oil, in water': Found 'Oils, unspecified' in DB
     - CONTEXT MATCH for 'Organic waste, food residue': Found 'Waste (deposited)' in DB
     - CONTEXT MATCH for 'Particulates, < 2.5 um': Found 'Particulates, > 2.5 um, and < 10um' in DB
     - CONTEXT MATCH for 'Plastic waste, post-consumer, at treatment facility': Found 'Mixed recyclables, at collection, curbside, weight basis' in DB
     - CONTEXT MATCH for 'Polymer waste, off-spec': Found 'Unsaturated polyester scrap, resin, at plant' in DB
     - CONTEXT MATCH for 'Polypropylene (PP) granulate, virgin': Found 'CUTOFF polypropylene, granulate, at plant/RER U with US electricity' in DB
     - CONTEXT MATCH for 'Polypropylene pellets, virgin': Found 'Polypropylene scrap, from PP thermoforming, at plant' in DB
     - CONTEXT MATCH for 'Process water': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Propylene': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Propylene, monomer': Found 'Propylene, at plant' in DB
     - CONTEXT MATCH for 'Stabilizer additive package': Found 'Secondary bonding application, rigid composites part, at plant' in DB
     - CONTEXT MATCH for 'Sulfur dioxide': Found 'Sulfur, at regional storehouse' in DB
     - CONTEXT MATCH for 'Sulphur dioxide': Found 'sulphuric acid, liquid, at plant' in DB
     - CONTEXT MATCH for 'Transport, truck 16t': Found 'Transport, lorry 16-32t, EURO3' in DB
     - CONTEXT MATCH for 'Volatile Organic Compounds, non-methane': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Volatile organic compounds, non-methane': Found 'VOC, volatile organic compounds' in DB
     - CONTEXT MATCH for 'Waste treatment, plastic scrap': Found 'disposal, paper prod. sludge, 0% water, to residual material landfill' in DB
     - CONTEXT MATCH for 'Waste, hazardous': Found 'Hazardous waste (deposited)' in DB
     - CONTEXT MATCH for 'Waste, hazardous, to controlled landfill': Found 'Waste in inert landfill' in DB
     - CONTEXT MATCH for 'Waste, inert, to landfill': Found 'Waste in inert landfill' in DB
     - CONTEXT MATCH for 'Waste, plastic, incinerated': Found 'Waste, industrial' in DB
     - CONTEXT MATCH for 'Wastewater, unspecified': Found 'CUTOFF Chemicals, unspecified, used for wastewater treatment' in DB
     - CONTEXT MATCH for 'Water': Found 'Water (fresh water)' in DB
     - CONTEXT MATCH for 'Water, deionised': Found 'CUTOFF Water, process, deionized' in DB
     - CONTEXT MATCH for 'Water, process': Found 'Water, process, surface' in DB
     - CONTEXT MATCH for 'Water, process, cooling': Found 'Water, cooling, surface' in DB
     - CONTEXT MATCH for 'Ziegler-Natta catalyst': Found 'Zinc oxide, at plant' in DB
   - Mapping complete.
     - Checking technosphere inputs...
       - [OK] Input flow 'Natural gas, combusted in industrial equipment' found in DB.
       - [OK] Input flow 'Diesel, combusted in industrial machinery' found in DB.
       - [OK] Input flow 'Electricity, medium voltage, from grid' found in DB.
       - [OK] Input flow 'Water, process' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Hydrocarbons, unspecified, to water' found in DB.
       - [OK] Emission flow 'Dissolved solids, to water' found in DB.
   - Uploading temporary process '[Sim] Raw Material Extraction (Crude Oil)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Crude oil' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Electricity, grid mix' found in DB.
       - [OK] Input flow 'Water, process' found in DB.
       - [OK] Input flow 'Chemicals, for refinery operations' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Volatile Organic Compounds, non-methane' found in DB.
       - [OK] Emission flow 'Oil, in water' found in DB.
       - [OK] Emission flow 'Waste, hazardous' found in DB.
   - Uploading temporary process '[Sim] Crude Oil Refining Process'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Naphtha, petroleum-based' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Electricity, grid mix' found in DB.
       - [OK] Input flow 'Water, deionised' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Hydrocarbons, NMVOC, unspecified' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD)' found in DB.
       - [OK] Emission flow 'Waste, hazardous' found in DB.
   - Uploading temporary process '[Sim] Steam Cracking of Naphtha'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Propylene' found in DB.
       - [OK] Input flow 'Electricity' found in DB.
       - [OK] Input flow 'Natural gas' found in DB.
       - [OK] Input flow 'Process water' found in DB.
       - [OK] Input flow 'Ziegler-Natta catalyst' found in DB.
       - [OK] Input flow 'Hydrogen' found in DB.
       - [OK] Input flow 'Nitrogen' found in DB.
       - [OK] Input flow 'Stabilizer additive package' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Hydrocarbons, non-methane volatile organic compounds' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Heat, waste' found in DB.
       - [OK] Emission flow 'Chemical oxygen demand (COD)' found in DB.
       - [OK] Emission flow 'Polymer waste, off-spec' found in DB.
       - [OK] Emission flow 'Hazardous waste, spent catalyst' found in DB.
   - Uploading temporary process '[Sim] Polymerization (Propylene to PP)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Polypropylene pellets, virgin' found in DB.
       - [OK] Input flow 'Low-density polyethylene film' found in DB.
       - [OK] Input flow 'Electricity, grid mix, medium voltage' found in DB.
       - [OK] Input flow 'Water, process, cooling' found in DB.
       - [OK] Input flow 'Waste treatment, plastic scrap' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Volatile organic compounds, non-methane' found in DB.
       - [OK] Emission flow 'Wastewater, unspecified' found in DB.
   - Uploading temporary process '[Sim] Cutlery Manufacturing (Injection Molding)'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Cutlery set, polypropylene, packaged, at distribution center' found in DB.
       - [OK] Input flow 'Corrugated board box' found in DB.
       - [OK] Input flow 'Diesel' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
   - Uploading temporary process '[Sim] Distribution to Food Service Provider'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Cutlery set, polypropylene, new' found in DB.
       - [OK] Input flow 'Organic waste, food residue' found in DB.
     - Checking elementary outputs (emissions)...
   - Uploading temporary process '[Sim] Use Phase: Disposable PP Cutlery Consumption'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Diesel' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Sulphur dioxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
   - Uploading temporary process '[Sim] Waste Collection and Transport of Post-Consumer Plastic'...
     - Checking technosphere inputs...
       - [OK] Input flow 'Transport, truck 16t' found in DB.
       - [OK] Input flow 'Lime, hydrated' found in DB.
       - [OK] Input flow 'Activated carbon' found in DB.
       - [OK] Input flow 'Electricity, grid mix' found in DB.
     - Checking elementary outputs (emissions)...
       - [OK] Emission flow 'Carbon dioxide, fossil' found in DB.
       - [OK] Emission flow 'Water' found in DB.
       - [OK] Emission flow 'Nitrogen oxides' found in DB.
       - [OK] Emission flow 'Nitrous oxide' found in DB.
       - [OK] Emission flow 'Methane, fossil' found in DB.
       - [OK] Emission flow 'Sulfur dioxide' found in DB.
       - [OK] Emission flow 'Particulates, < 2.5 um' found in DB.
       - [OK] Emission flow 'Waste, inert, to landfill' found in DB.
       - [OK] Emission flow 'Waste, hazardous, to controlled landfill' found in DB.
   - Uploading temporary process '[Sim] End-of-Life Treatment (Incineration of PP Plastic Waste)'...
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

   - Cleaning up 10 temporary objects from server...

--- [FINAL RESULTS] ---
Project: Avoided Lifecycle of Disposable Plastic Cutlery
Process Used: End-of-Life Treatment (Incineration of PP Plastic Waste)
Total CO2e: 0.0 kg CO2e
Data Source: openLCA/default
------------------------
