from typing import Dict, Any
from app.engine.registry import register_node
from app.tools.code_tools import (
    count_functions,
    calculate_complexity,
    detect_issues,
)


def extract_functions(state: Dict[str, Any]) -> Dict[str, Any]:
    state["num_functions"] = count_functions(state.get("code", ""))
    return state


def check_complexity(state: Dict[str, Any]) -> Dict[str, Any]:
    state["complexity_score"] = calculate_complexity(state.get("code", ""))
    return state


def detect_basic_issues(state: Dict[str, Any]) -> Dict[str, Any]:
    state["issue_count"] = detect_issues(state.get("code", ""))
    return state


def suggest_improvements(state: Dict[str, Any]) -> Dict[str, Any]:
    existing_score = state.get("quality_score")

    if existing_score is None:
        complexity = state.get("complexity_score", 0)
        issues = state.get("issue_count", 0)
        base = max(0, 100 - complexity - issues * 10)
        state["quality_score"] = base
    else:
        # Simulate improvement over iterations
        state["quality_score"] = min(100, existing_score + 5)

    return state


def register_code_review_nodes():
    register_node("extract_functions", extract_functions)
    register_node("check_complexity", check_complexity)
    register_node("detect_basic_issues", detect_basic_issues)
    register_node("suggest_improvements", suggest_improvements)
