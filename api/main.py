from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Dict, Optional

import llm_interface
from lca_agent import LCAAgent

app = FastAPI(title="LCA Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class StartJobRequest(BaseModel):
    project_name: str
    project_details: Dict[str, Any]
    enable_human_review: Optional[bool] = False
    use_editor: Optional[bool] = False


class CalcFromRecipeRequest(BaseModel):
    project_name: str
    recipe: Dict[str, Any]


_agent: Optional[LCAAgent] = None


def get_agent() -> LCAAgent:
    global _agent
    if _agent is None:
        llm_client = llm_interface.configure_llm()
        _agent = LCAAgent(llm_client=llm_client)
        if not _agent.is_ready():
            raise RuntimeError("LCAAgent did not initialize successfully.")
    return _agent


@app.post("/api/jobs/start")
def start_job(req: StartJobRequest):
    try:
        agent = get_agent()
        result = agent.calculate_lca_for_project(
            project_name=req.project_name,
            project_details=req.project_details,
            enable_human_review=req.enable_human_review,
            use_editor=req.use_editor,
        )
        if result is None:
            raise HTTPException(status_code=500, detail="Calculation returned None")
        return {"status": "ok", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/jobs/calc-from-recipe")
def calc_from_recipe(req: CalcFromRecipeRequest):
    try:
        agent = get_agent()
        result = agent.calculate_from_recipe(req.project_name, req.recipe)
        if result is None:
            raise HTTPException(status_code=500, detail="Calculation returned None")
        return {"status": "ok", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/health")
def health():
    return {"status": "ok"}


