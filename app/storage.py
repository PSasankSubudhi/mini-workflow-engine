from typing import Dict
from uuid import UUID

from app.engine.models import GraphDefinition, RunState

GRAPHS: Dict[UUID, GraphDefinition] = {}
RUNS: Dict[UUID, RunState] = {}
