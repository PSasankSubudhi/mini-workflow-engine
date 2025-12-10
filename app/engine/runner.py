from .models import GraphDefinition, RunState
from .registry import get_node


async def run_graph_once(
    graph: GraphDefinition,
    run_state: RunState,
    quality_threshold: int
) -> RunState:

    if run_state.finished:
        return run_state

    current = run_state.current_node or graph.start_node
    node_func = get_node(current)

    # run node
    run_state.state = node_func(run_state.state)
    run_state.log.append(current)

    # ✅ LOOP LOGIC
    if current == "suggest_improvements":
        score = run_state.state.get("quality_score", 0)
        if score < quality_threshold:
            run_state.current_node = "suggest_improvements"
            return run_state

    # normal next node
    next_node = graph.edges.get(current)
    if next_node is None:
        run_state.finished = True
        run_state.current_node = None
    else:
        run_state.current_node = next_node

    return run_state
