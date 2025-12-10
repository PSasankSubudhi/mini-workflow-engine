from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field
from uuid import UUID, uuid4


class GraphDefinition(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    nodes: List[str]
    edges: Dict[str, str]  # current_node -> next_node
    start_node: str


class RunState(BaseModel):
    run_id: UUID = Field(default_factory=uuid4)
    graph_id: UUID
    state: Dict[str, Any] = Field(default_factory=dict)
    current_node: Optional[str] = None
    finished: bool = False
    log: List[str] = Field(default_factory=list)
