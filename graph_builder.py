from __future__ import annotations

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from state_and_tools import GraphState, IntentType


def build_graph(checkpointer=None):

    if checkpointer is None:
        checkpointer = MemorySaver()

    builder = StateGraph(GraphState)

    builder.add_node("intake", intake_node)

    graph = builder.compile(
        checkpointer=checkpointer,
        interrupt_before=["human_review"],   # pause before human review
    )

    return graph

_graph = None

def get_graph():
    global _graph
    if _graph is None:
        _graph = build_graph()
    return _graph