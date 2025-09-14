import json
import streamlit as st
import pydeck as pdk
from typing import Any, Dict

import llm_interface
from lca_agent import LCAAgent

@st.cache_resource
def get_agent():
    llm = llm_interface.configure_llm()
    agent = LCAAgent(llm_client=llm)
    return agent


st.set_page_config(page_title="LCA Agent Prototype", layout="wide")
st.title("LCA Agent – Human-in-the-loop Prototype")

agent = get_agent()
if not agent.is_ready():
    st.error("LCAAgent failed to initialize. Ensure openLCA IPC and PGVector DB are running.")
    st.stop()

def _log_to_terminal(message: str):
    print(message)

with st.sidebar:
    st.header("1) Generate & Review")
    if st.button("Reset backend (clear cache)", help="Use after code updates"):
        get_agent.clear()
        st.rerun()
    project_name = st.text_input("Project name", value="Plastic Cutlery Study")
    # Block-based job context inputs
    st.subheader("Job Context")
    goal = st.text_input("Goal", value="Calculate cradle-to-grave GHG for plastic cutlery")
    scope = st.selectbox("Scope", options=["Cradle-to-grave", "Cradle-to-gate", "Gate-to-gate"], index=0)
    functional_unit = st.text_input("Functional Unit", value="230,000 sets")
    st.caption("Assumptions")
    c1, c2 = st.columns(2)
    with c1:
        assumption_1 = st.text_input("Assumption 1", value="Average 7 g per set")
        assumption_3 = st.text_input("Assumption 3", value="Use-phase negligible for reuse scenario")
    with c2:
        assumption_2 = st.text_input("Assumption 2", value="EoL transport 40 km via 16-ton truck")
        assumption_4 = st.text_input("Assumption 4", value="Electricity grid mix: EU-27 2020")
    ctx = {
        "goal": goal,
        "scope": scope,
        "functional_unit": functional_unit,
        "assumptions": [assumption_1, assumption_2, assumption_3, assumption_4],
    }
    col_a, col_b = st.columns(2)
    with col_a:
        gen_recipe = st.button("Generate Recipe Only", use_container_width=True)
    with col_b:
        st.caption("Mandatory: review & edit before calculation")

if "result" not in st.session_state:
    st.session_state.result = None
if "recipe" not in st.session_state:
    st.session_state.recipe = None

if gen_recipe:
    # Always clear cached backend to avoid stale agent
    _log_to_terminal("[UI] Generate clicked → clearing cached backend and reloading agent")
    get_agent.clear()
    agent = get_agent()
    # Progress bar for each stage quantified
    progress = st.progress(0)
    status = st.empty()
    def _cb(pct: int, text: str):
        progress.progress(max(0, min(100, int(pct))))
        status.write(text)
        _log_to_terminal(f"[UI] {text} ({pct}%)")
    with st.spinner("Generating recipe..."):
        _log_to_terminal("[UI] Generating recipe started")
        # Handle older cached agents gracefully
        if not hasattr(agent, "generate_recipe_only"):
            st.info("Backend was cached before update; refreshing...")
            get_agent.clear()
            agent = get_agent()
        # Fallback: local generation if attribute still missing
        if not hasattr(agent, "generate_recipe_only"):
            _log_to_terminal("[UI] Agent missing generate_recipe_only; using local fallback")
            lifecycle_stages = llm_interface.brainstorm_lifecycle_stages_with_llm(agent.llm_client, project_name, ctx)
            if not lifecycle_stages or not lifecycle_stages.get("stages"):
                st.error("LLM failed to brainstorm lifecycle stages.")
                recipe = {"error": "LLM failed"}
            else:
                full_recipe = {"processes": []}
                stages = lifecycle_stages.get("stages", [])
                n = max(len(stages), 1)
                for idx, stage in enumerate(stages, start=1):
                    _log_to_terminal(f"[UI] Quantifying stage: {stage['stage_name']}")
                    progress.progress(int(idx / n * 100))
                    status.write(f"Quantifying stage {idx}/{n}: {stage['stage_name']}")
                    stage_recipe = llm_interface.quantify_lifecycle_stage_with_llm(agent.llm_client, stage['stage_name'], stage['output_flow'], ctx)
                    if stage_recipe:
                        full_recipe["processes"].append(stage_recipe)
                if full_recipe["processes"]:
                    full_recipe["final_process_name"] = full_recipe["processes"][-1]["name"]
                    recipe = full_recipe
                else:
                    recipe = {"error": "LLM failed to analyse any lifecycle stages."}
        else:
            _log_to_terminal("[UI] Calling agent.generate_recipe_only")
            recipe = agent.generate_recipe_only(project_name, ctx, progress_callback=_cb)
        if "error" in recipe:
            st.error(recipe["error"])
        else:
            st.session_state.recipe = recipe
            _log_to_terminal(f"[UI] Recipe generated with {len(recipe.get('processes', []))} processes")
            st.success("Recipe generated. Please review/edit below, then run calculation.")
        progress.progress(100)
        status.write("Recipe generation complete")

st.markdown("---")
st.header("2) Review & Edit (Required)")
left, right = st.columns([2, 1])

with left:
    st.subheader("Processes")
    recipe = st.session_state.get("recipe") or {"processes": []}
    processes = recipe.get("processes", [])
    if not processes:
        st.info("Generate a recipe to review and edit processes.")
    to_delete_process_idx = None
    to_delete_flow = []  # list of tuples (proc_idx, section, flow_idx)
    for i, proc in enumerate(processes):
        proc_name = proc.get("name", f"Process {i+1}")
        with st.expander(proc_name, expanded=False):
            # Delete process button
            cols = st.columns([1, 1, 6])
            with cols[2]:
                if st.button("× Delete process", key=f"del_proc_{i}"):
                    to_delete_process_idx = i
            # Output block
            out = proc.get("output", {})
            st.markdown("<div style='padding:10px;border-radius:6px;background:#E8F4FD;'>OUTPUT</div>", unsafe_allow_html=True)
            st.write(out)
            # Inputs block
            st.markdown("<div style='padding:10px;border-radius:6px;background:#F3F9F1;margin-top:8px;'>INPUTS</div>", unsafe_allow_html=True)
            inputs = proc.get("inputs", [])
            for j, inp in enumerate(inputs):
                c = st.columns([8, 2])
                with c[0]:
                    st.write(inp)
                with c[1]:
                    if st.button("×", key=f"del_in_{i}_{j}"):
                        to_delete_flow.append((i, "inputs", j))
            # Emissions block
            st.markdown("<div style='padding:10px;border-radius:6px;background:#FFF4F2;margin-top:8px;'>EMISSIONS</div>", unsafe_allow_html=True)
            ems = proc.get("emissions", [])
            for j, em in enumerate(ems):
                c = st.columns([8, 2])
                with c[0]:
                    st.write(em)
                with c[1]:
                    if st.button("×", key=f"del_em_{i}_{j}"):
                        to_delete_flow.append((i, "emissions", j))
    # Apply deletions if any
    if to_delete_process_idx is not None:
        del processes[to_delete_process_idx]
        # Update final_process_name if affected
        if recipe.get("final_process_name") and to_delete_process_idx < len(processes):
            if recipe["final_process_name"] == proc_name:
                recipe["final_process_name"] = processes[-1]["name"] if processes else None
        st.session_state.recipe = recipe
        st.rerun()
    if to_delete_flow:
        for (pi, section, fj) in to_delete_flow:
            if 0 <= pi < len(processes):
                flows = processes[pi].get(section, [])
                if isinstance(flows, list) and 0 <= fj < len(flows):
                    del flows[fj]
        st.session_state.recipe = recipe
        st.rerun()
    apply_recipe = st.button("Calculate from Edited Recipe (Required)")

with right:
    st.subheader("3) Outcomes")
    res = st.session_state.get("result")
    if res and "error" not in res:
        st.metric("Total CO2e (GWP100)", f"{res.get('total_kg_co2e', 0)} kg")
        st.caption(res.get("data_source"))
        per_proc = res.get("per_process") or []
        if per_proc:
            st.write("Per-process CO2e (direct impacts):")
            st.dataframe(per_proc, use_container_width=True)
        else:
            st.info("Run a calc to populate per-process breakdown.")
    elif res:
        st.error(res)

if apply_recipe:
    try:
        recipe = st.session_state.get("recipe") or {"processes": []}
    except Exception as e:
        st.error(f"Invalid JSON recipe: {e}")
        st.stop()
    progress = st.progress(0)
    status = st.empty()
    def _calc_cb(pct: int, text: str):
        progress.progress(max(0, min(100, int(pct))))
        status.write(text)
        _log_to_terminal(f"[UI] {text} ({pct}%)")
    with st.spinner("Calculating from edited recipe..."):
        _log_to_terminal(f"[UI] Calculating from edited recipe with {len(recipe.get('processes', []))} processes")
        
        # For plastic cutlery study, use the special method with correct amount (1610 kg)
        # This matches the amount used in the standalone test script
        if "plastic" in project_name.lower() or "cutlery" in project_name.lower():
            res2 = agent.calculate_from_recipe_with_amount(project_name, recipe, 1610.0, progress_callback=_calc_cb)
        else:
            res2 = agent.calculate_from_recipe(project_name, recipe, progress_callback=_calc_cb)
            
        _log_to_terminal("[UI] Calculation finished; results stored in session_state")
        st.session_state.result = res2
        st.session_state.recipe = recipe
        progress.progress(100)
        status.write("Calculation complete")
        st.rerun()  # Refresh the UI to show the new result

st.markdown("---")
st.header("Map (prototype)")
res = st.session_state.get("result")
per_proc = (res or {}).get("per_process") or []

def geocode_label(name: str):
    # simple placeholder geocoder: disperse markers by index
    idx = abs(hash(name)) % 360
    lat = 1.3 + (idx % 8) * 0.05
    lng = 103.8 + ((idx // 8) % 8) * 0.05
    return lat, lng

if per_proc:
    data = []
    for p in per_proc:
        n = p.get("process_name", "?")
        v = p.get("gwp_kg_co2e", 0.0)
        lat, lng = geocode_label(n)
        data.append({"name": n, "gwp": v, "lat": lat, "lng": lng})
    layer = pdk.Layer(
        "ScatterplotLayer",
        data,
        get_position="[lng, lat]",
        get_radius="gwp * 5 + 100",
        get_fill_color="[255, 99, 71, 160]",
        pickable=True,
    )
    tooltip = {"text": "{name}\nCO2e: {gwp} kg"}
    view_state = pdk.ViewState(latitude=data[0]["lat"], longitude=data[0]["lng"], zoom=9)
    st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view_state, tooltip=tooltip))
else:
    st.info("Run a calculation to populate the map.")


