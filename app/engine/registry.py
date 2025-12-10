from typing import Callable, Dict, Any

NodeCallable = Callable[[dict], dict]

NODE_REGISTRY: Dict[str, NodeCallable] = {}
TOOL_REGISTRY: Dict[str, Callable[..., Any]] = {}


def register_node(name: str, func: NodeCallable):
    NODE_REGISTRY[name] = func


def get_node(name: str) -> NodeCallable:
    return NODE_REGISTRY[name]


def register_tool(name: str, func: Callable[..., Any]):
    TOOL_REGISTRY[name] = func


def get_tool(name: str) -> Callable[..., Any]:
    return TOOL_REGISTRY[name]
