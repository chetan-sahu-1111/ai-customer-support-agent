from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from app.graphs.hitl_state import RefundState
from app.graphs.hitl_nodes import (
    finance_approval_node,
    manager_approval_node,
    process_refund_node,
    reject_refund_node,
)


def route_after_approval(state: RefundState):
    if state["approval_status"] == "approved":
        return "approved"

    return "rejected"


def build_hitl_graph():

    builder = StateGraph(RefundState)


    builder.add_node("manager_approval", manager_approval_node)
    builder.add_node("finance_approval", finance_approval_node)
    builder.add_node("process_refund", process_refund_node)
    builder.add_node("reject_refund", reject_refund_node)

    builder.add_edge(START, "manager_approval")
    builder.add_edge("process_refund", END)
    builder.add_edge("reject_refund", END)
 

    # Compile with checkpointer
    return builder.compile(checkpointer=InMemorySaver())