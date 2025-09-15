import json
from typing import List, Optional

import streamlit as st
import pandas as pd

import llm_interface
from lca_agent import LCAAgent


# -------------- Helpers (no hard-coded options) --------------
def load_options(path: str) -> List[str]:
    try:
        with open(path, "r") as f:
            data = json.load(f)
        if isinstance(data, list):
            return [x for x in data if isinstance(x, str)]
        return []
    except Exception:
        return []


def select_value(label: str, options: List[str], placeholder: str) -> str:
    selected: Optional[str] = None
    if options:
        selected = st.selectbox(label, options=options, index=None, placeholder=placeholder)
    else:
        st.caption(f"No predefined options found for {label}.")
    return (selected or "").strip()

def pick_value(label: str, options: List[str], placeholder: str) -> str:
    # For units or optional fields where free text is allowed
    cols = st.columns(2)
    with cols[0]:
        selected: Optional[str] = None
        if options:
            selected = st.selectbox(label, options=options, index=None, placeholder=placeholder)
        else:
            st.caption(f"No predefined options found for {label}.")
    with cols[1]:
        typed = st.text_input(label if label.lower() == "product" else f"Or type {label.lower()}", value="")
    return typed.strip() or (selected or "").strip()


def build_context(industry: str, country: str, user_query: str, product: str = "", productivity: str = "", unit: str = "", notes: str = "") -> (str, dict):
    project_name = ", ".join([x for x in [industry, country, product] if x]) or "LCA Project"
    assumptions = [x.strip() for x in notes.splitlines() if x.strip()]
    functional_unit = " ".join([x for x in [productivity, unit, f"of {product}" if product else ""] if x]).strip()
    context = {
        "goal": user_query or f"LCA for {project_name}",
        "scope": "",
        "functional_unit": functional_unit or product or project_name,
        "assumptions": assumptions,
        "metadata": {"industry": industry, "country": country},
    }
    return project_name, context


def render_process_flowchart(recipe: dict):
    processes = recipe.get("processes", [])
    if not processes:
        st.info("No processes to visualize.")
        return
    def esc(s: str) -> str:
        return (s or "").replace("\\", "\\\\").replace("\n", "\\n").replace("\"", "\\\"")
    lines = [
        "digraph process_map {",
        "rankdir=LR",
        "splines=spline",
        "nodesep=1.0",
        "ranksep=1.4",
        "margin=0.2",
        "fontname=Helvetica",
        "node [shape=box, fontname=Helvetica, width=2]",
        "edge [fontname=Helvetica]",
    ]
    for idx, p in enumerate(processes):
        name = p.get("name", f"Process {idx+1}")
        out = p.get("output", {})
        out_flow = out.get("flow_name", "output")
        label = f"{esc(name)}\\n→ {esc(out_flow)}"
        lines.append(f"{idx} [shape=box, label=\"{label}\"]")
    for i in range(len(processes) - 1):
        src_out = processes[i].get("output", {}).get("flow_name", "")
        lines.append(f"{i} -> {i+1} [label=\"{esc(src_out)}\"]")
    lines.append("}")
    dot_source = "\n".join(lines)
    st.graphviz_chart(dot_source, use_container_width=True)


def _is_suspicious_emission(name: str) -> bool:
    if not isinstance(name, str):
        return True
    n = name.strip().lower()
    if not n:
        return True
    bad_keywords = {
        "electricity", "heat", "steam", "diesel", "gasoline", "natural gas",
        "transport", "truck", "rail", "ship", "water", "waste", "plastic waste",
        "product", "intermediate", "material"
    }
    # elementary examples are often precise chemical names
    good_examples = {"carbon dioxide", "methane", "nitrous oxide", "sulfur dioxide", "nox", "pm"}
    if any(k in n for k in bad_keywords) and not any(g in n for g in good_examples):
        return True
    return False


def validate_recipe(recipe: dict) -> List[str]:
    warnings: List[str] = []
    processes = (recipe or {}).get("processes", [])
    for i, p in enumerate(processes):
        pname = p.get("name", f"Process {i+1}")
        out = p.get("output", {})
        amt = out.get("amount", 0)
        try:
            if float(amt) <= 0:
                warnings.append(f"Output amount for '{pname}' is non-positive ({amt}).")
        except Exception:
            warnings.append(f"Output amount for '{pname}' is invalid ({amt}).")
        # emissions names check
        for em in p.get("emissions", []) or []:
            nm = em.get("flow_name", "")
            if _is_suspicious_emission(nm):
                warnings.append(f"Emission name may not be elementary in '{pname}': '{nm}'.")
            # ensure emission amounts are positive
            try:
                if float(em.get("amount", 0)) < 0:
                    warnings.append(f"Negative emission amount in '{pname}' for '{nm}' was detected; it will be set positive.")
            except Exception:
                warnings.append(f"Emission amount invalid in '{pname}' for '{nm}'.")
    return warnings


@st.cache_resource
def get_agent():
    llm = llm_interface.configure_llm()
    return LCAAgent(llm_client=llm)


# -------------- UI --------------
st.set_page_config(page_title="LCA Agent", layout="wide")
st.title("Prototype: LCA Agent")
st.caption("Primary Data Collection -> Process Mapping by LLM -> Human-in-the-Loop Editing -> LCA Calculation")

ss = st.session_state
ss.setdefault("recipe", None)
ss.setdefault("result", None)
ss.setdefault("project_name", "")
ss.setdefault("context", {})

# Start window: primary data collection
industries = load_options("ui/industries.json")
countries = load_options("ui/countries.json")
units = load_options("ui/units.json")

st.subheader("Collecting Primary Data")
col1, col2, col3 = st.columns(3)
with col1:
    industry = select_value("Industry", industries, "Search industry…")
with col2:
    product_basic = st.text_input("Product", value="")
with col3:
    country = select_value("Operating Country", countries, "Search country…")

# Intent routing via buttons
ss.setdefault("intent", "")
ss.setdefault("recipe", None)
btn_col1, btn_col2 = st.columns(2)
with btn_col1:
    view_clicked = st.button("View Supply Chain", key="btn_view_supply_chain")
with btn_col2:
    simulate_clicked = st.button("Simulate", key="btn_simulate")

if view_clicked:
    ss.intent = "map_only"
if simulate_clicked:
    ss.intent = "collect_more"

if ss.intent == "collect_more":
    st.subheader("More Primary Data")
    c1, c2 = st.columns([2, 2])
    with c1:
        productivity = st.text_input("Productivity / month", value="")
    with c2:
        unit = pick_value("Unit", units, "Search unit…")
    notes = st.text_area(
        "For higher accuracy, tell us more",
        placeholder="e.g., source of raw material, energy source, transport distances, suppliers…",
        height=120,
    )
    # Allow generating the process map with these details (shows progress bar)
    gen_sim_map = st.button("Generate Process Map", key="btn_generate_sim_map", type="primary")
    if gen_sim_map:
        llm_client = llm_interface.configure_llm()
        ss.project_name, ss.context = build_context(industry, country, "", product_basic, productivity, unit, notes)
        with st.spinner("Generating supply chain process map…"):
            lifecycle = llm_interface.brainstorm_lifecycle_stages_with_llm(llm_client, ss.project_name, ss.context)
            if not lifecycle or not lifecycle.get("stages"):
                st.error("LLM failed to brainstorm lifecycle stages.")
            else:
                processes = []
                stages = lifecycle.get("stages", [])
                total = max(len(stages), 1)
                prog = st.progress(0)
                for i, stg in enumerate(stages, start=1):
                    prog.progress(int(i / total * 100))
                    recipe = llm_interface.quantify_lifecycle_stage_with_llm(
                        llm_client, stg["stage_name"], stg["output_flow"], ss.context
                    )
                    if recipe:
                        processes.append(recipe)
                if not processes:
                    st.error("LLM failed to analyse lifecycle stages.")
                else:
                    ss.recipe = {"processes": processes, "final_process_name": processes[-1]["name"]}
                    st.success("Process map generated.")
else:
    productivity = ""
    unit = ""
    notes = ""

# Build project/context dynamically
project_name, ctx = build_context(industry, country, "", product_basic, productivity, unit, notes)

st.markdown("---")
left, right = st.columns([2, 1])
with left:
    st.subheader("Process Map")
with right:
    st.subheader("Session")
    if st.button("Reset Session"):
        for k in ["recipe", "result", "project_name", "context", "intent"]:
            ss.pop(k, None)
        st.rerun()

if view_clicked:
    # For mapping, we only need the LLM; avoid initializing LCAAgent here
    llm_client = llm_interface.configure_llm()
    ss.project_name, ss.context = project_name, ctx
    with st.spinner("Generating supply chain process map…"):
        lifecycle = llm_interface.brainstorm_lifecycle_stages_with_llm(llm_client, ss.project_name, ss.context)
        if not lifecycle or not lifecycle.get("stages"):
            st.error("LLM failed to brainstorm lifecycle stages.")
        else:
            processes = []
            stages = lifecycle.get("stages", [])
            total = max(len(stages), 1)
            prog = st.progress(0)
            for i, stg in enumerate(stages, start=1):
                prog.progress(int(i / total * 100))
                recipe = llm_interface.quantify_lifecycle_stage_with_llm(
                    llm_client, stg["stage_name"], stg["output_flow"], ss.context
                )
                if recipe:
                    processes.append(recipe)
            if not processes:
                st.error("LLM failed to analyse lifecycle stages.")
            else:
                ss.recipe = {"processes": processes, "final_process_name": processes[-1]["name"]}
                st.success("Process map generated.")

if ss.get("recipe"):
    st.markdown("---")
    st.subheader("Human-in-the-Loop Editing")
    processes = ss["recipe"].get("processes", [])
    # Choose final process
    proc_names = [p.get("name", f"Process {i+1}") for i, p in enumerate(processes)]
    default_final = ss["recipe"].get("final_process_name") or (proc_names[-1] if proc_names else None)
    final_choice = st.selectbox(
        "Final process (reference)",
        proc_names,
        index=(proc_names.index(default_final) if default_final in proc_names else (len(proc_names) - 1 if proc_names else 0))
    ) if proc_names else None

    units_opts = load_options("ui/units.json")

    # Render editable blocks per process
    delete_index = None
    for i, p in enumerate(processes):
        with st.expander(f"{i+1}. {p.get('name', 'Process')}", expanded=False):
            hdr1, hdr2 = st.columns([12, 1])
            with hdr1:
                p_name = st.text_input("Process name", value=p.get("name", f"Process {i+1}"), key=f"proc_name_{i}")
            with hdr2:
                if st.button("❌", key=f"del_proc_btn_{i}", help="Delete this process"):
                    delete_index = i
            out = p.get("output", {})
            out = out if isinstance(out, dict) else {}
            st.markdown("OUTPUT")
            oc1, oc2, oc3, oc4 = st.columns([3, 1, 1, 3])
            with oc1:
                out_flow = st.text_input("Name", value=str(out.get("flow_name", "")), key=f"out_flow_{i}")
            with oc2:
                try:
                    out_amt_val = float(out.get("amount", 0.0) or 0.0)
                except Exception:
                    out_amt_val = 0.0
                out_amt = st.number_input("Amount", value=out_amt_val, key=f"out_amt_{i}")
            with oc3:
                out_unit = st.selectbox("Unit", options=units_opts or [str(out.get("unit", "kg"))], index=0, key=f"out_unit_{i}")
            with oc4:
                out_rat = st.text_input("Rationale", value=str(out.get("rationale", "")), key=f"out_rat_{i}")

            # Inputs table
            st.markdown("INPUTS")
            in_rows = p.get("inputs", []) or []
            in_df = pd.DataFrame(in_rows, columns=["flow_name", "amount", "unit", "rationale"]) if in_rows else pd.DataFrame(columns=["flow_name", "amount", "unit", "rationale"])
            in_edit = st.data_editor(
                in_df,
                key=f"in_tbl_{i}",
                num_rows="dynamic",
                use_container_width=True,
                column_config={
                    "flow_name": st.column_config.TextColumn("Name", width="medium"),
                    "amount": st.column_config.NumberColumn("Amount", width="small"),
                    "unit": st.column_config.SelectboxColumn("Unit", options=units_opts or ["kg", "kWh", "m3"], width="small"),
                    "rationale": st.column_config.TextColumn("Rationale", width="large"),
                },
            )

            # Emissions table
            st.markdown("EMISSIONS")
            em_rows = p.get("emissions", []) or []
            em_df = pd.DataFrame(em_rows, columns=["flow_name", "amount", "unit", "rationale"]) if em_rows else pd.DataFrame(columns=["flow_name", "amount", "unit", "rationale"])
            em_edit = st.data_editor(
                em_df,
                key=f"em_tbl_{i}",
                num_rows="dynamic",
                use_container_width=True,
                column_config={
                    "flow_name": st.column_config.TextColumn("Name", width="medium"),
                    "amount": st.column_config.NumberColumn("Amount", width="small"),
                    "unit": st.column_config.SelectboxColumn("Unit", options=units_opts or ["kg", "kWh", "m3"], width="small"),
                    "rationale": st.column_config.TextColumn("Rationale", width="large"),
                },
            )

    # If a delete was requested, remove instantly and rerun
    if delete_index is not None:
        new_list = [proc for idx, proc in enumerate(processes) if idx != delete_index]
        new_final = ss["recipe"].get("final_process_name")
        if new_final and delete_index < len(processes) and processes[delete_index].get("name") == new_final:
            new_final = new_list[-1]["name"] if new_list else None
        ss["recipe"] = {"processes": new_list, "final_process_name": new_final}
        st.rerun()

    # Apply edited values back into the recipe
    run_calc = False
    if st.button("Apply Changes", use_container_width=True):
        new_processes = []
        for i, p in enumerate(processes):
            new_p = {
                "name": st.session_state.get(f"proc_name_{i}", p.get("name", f"Process {i+1}")),
                "output": {
                    "flow_name": st.session_state.get(f"out_flow_{i}", p.get("output", {}).get("flow_name", "")),
                    "amount": abs(float(st.session_state.get(f"out_amt_{i}", p.get("output", {}).get("amount", 0.0)) or 0.0)),
                    "unit": st.session_state.get(f"out_unit_{i}", p.get("output", {}).get("unit", "kg")),
                    "rationale": st.session_state.get(f"out_rat_{i}", p.get("output", {}).get("rationale", "")),
                },
                "inputs": [],
                "emissions": [],
            }
            in_edit_df: pd.DataFrame = st.session_state.get(f"in_tbl_{i}")
            em_edit_df: pd.DataFrame = st.session_state.get(f"em_tbl_{i}")
            if isinstance(in_edit_df, pd.DataFrame):
                for _, row in in_edit_df.iterrows():
                    if str(row.get("flow_name", "")).strip() == "":
                        continue
                    new_p["inputs"].append({
                        "flow_name": str(row.get("flow_name", "")),
                        "amount": float(row.get("amount", 0.0) or 0.0),
                        "unit": str(row.get("unit", "")),
                        "rationale": str(row.get("rationale", "")),
                    })
            if isinstance(em_edit_df, pd.DataFrame):
                for _, row in em_edit_df.iterrows():
                    if str(row.get("flow_name", "")).strip() == "":
                        continue
                    amt_val = 0.0
                    try:
                        amt_val = abs(float(row.get("amount", 0.0) or 0.0))
                    except Exception:
                        amt_val = 0.0
                    new_p["emissions"].append({
                        "flow_name": str(row.get("flow_name", "")),
                        "amount": amt_val,
                        "unit": str(row.get("unit", "")),
                        "rationale": str(row.get("rationale", "")),
                    })
            new_processes.append(new_p)
        ss["recipe"] = {"processes": new_processes, "final_process_name": final_choice or (new_processes[-1]["name"] if new_processes else None)}
        st.success("Recipe updated.")
        # Show validation warnings after applying changes
        warns = validate_recipe(ss["recipe"])
        if warns:
            st.warning("\n".join([f"- {w}" for w in warns]))
        else:
            st.info("No structural warnings detected.")
    # Run calculation button
    run_calc = st.button("Run LCA Calculation", use_container_width=True, type="primary")
else:
    run_calc = False

if run_calc and ss.get("recipe"):
    agent = get_agent()
    if not agent.is_ready():
        st.error("LCAAgent failed to initialize. Ensure openLCA IPC and PGVector DB are running.")
        st.stop()
    progress = st.progress(0)
    status = st.empty()

    def _cb(pct: int, text: str):
        progress.progress(max(0, min(100, int(pct))))
        status.write(text)

    with st.spinner("Running LCA in openLCA…"):
        res = agent.calculate_from_recipe(ss.project_name, ss["recipe"], progress_callback=_cb)
        ss["result"] = res
        progress.progress(100)
        status.write("Calculation complete")

st.markdown("---")
st.subheader("Results")
res = ss.get("result")
if res:
    if "error" in res:
        st.error(res["error"]) 
    else:
        st.metric("Total CO2e (GWP100)", f"{res.get('total_kg_co2e', 0)} kg")
        per_proc = res.get("per_process") or []
        if per_proc:
            st.write("Hotspot Emissions from:")
            st.dataframe(per_proc, use_container_width=True)
        else:
            st.info("Per-process breakdown appears after a successful calculation.")
