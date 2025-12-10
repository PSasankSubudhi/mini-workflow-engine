from typing import Any, Dict, List
from uuid import UUID

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.engine.models import GraphDefinition, RunState
from app.engine.runner import run_graph_once
from app.storage import GRAPHS, RUNS
from app.workflows.code_review import register_code_review_nodes

app = FastAPI(title="Mini Agent Workflow Engine")


@app.on_event("startup")
async def startup_event():
    # register workflow nodes when app starts
    register_code_review_nodes()


@app.get("/health")
async def health_check():
    return {"status": "ok"}


# --------- API Schemas --------- #

class GraphCreateRequest(BaseModel):
    nodes: List[str]
    edges: Dict[str, str]
    start_node: str


class GraphCreateResponse(BaseModel):
    graph_id: UUID


class GraphRunRequest(BaseModel):
    graph_id: UUID
    initial_state: Dict[str, Any] = {}
    quality_threshold: int = 80
    max_steps: int = 20


class GraphRunResponse(BaseModel):
    run_id: UUID
    final_state: Dict[str, Any]
    log: List[str]
    finished: bool


class RunStateResponse(BaseModel):
    run_id: UUID
    graph_id: UUID
    current_node: str | None
    state: Dict[str, Any]
    log: List[str]
    finished: bool


# --------- Endpoints --------- #

@app.post("/graph/create", response_model=GraphCreateResponse)
async def create_graph(req: GraphCreateRequest):
    graph = GraphDefinition(
        nodes=req.nodes,
        edges=req.edges,
        start_node=req.start_node,
    )
    GRAPHS[graph.id] = graph
    return GraphCreateResponse(graph_id=graph.id)


@app.post("/graph/run", response_model=GraphRunResponse)
async def run_graph(req: GraphRunRequest):
    graph = GRAPHS.get(req.graph_id)
    if graph is None:
        raise HTTPException(status_code=404, detail="Graph not found")

    run_state = RunState(
        graph_id=graph.id,
        state=req.initial_state,
        current_node=graph.start_node,
    )
    RUNS[run_state.run_id] = run_state

    steps = 0
    while not run_state.finished and steps < req.max_steps:
        run_state = await run_graph_once(
            graph,
            run_state,
            req.quality_threshold
        )
        steps += 1

    return GraphRunResponse(
        run_id=run_state.run_id,
        final_state=run_state.state,
        log=run_state.log,
        finished=run_state.finished,
    )


@app.get("/graph/state/{run_id}", response_model=RunStateResponse)
async def get_run_state(run_id: UUID):
    run_state = RUNS.get(run_id)
    if run_state is None:
        raise HTTPException(status_code=404, detail="Run not found")

    return RunStateResponse(
        run_id=run_state.run_id,
        graph_id=run_state.graph_id,
        current_node=run_state.current_node,
        state=run_state.state,
        log=run_state.log,
        finished=run_state.finished,
    )
