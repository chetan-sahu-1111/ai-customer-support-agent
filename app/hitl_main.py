from langgraph.types import Command

from app.graphs.hitl_workflow import build_hitl_graph


graph = build_hitl_graph()

config = {
    "configurable": {
        "thread_id": "refund-001"
    }
}

initial_state = {
    "customer_id": "CUST-101",
    "refund_amount": 15000.0,
    "approval_status": "",
    "refund_status": ""
}



result = graph.invoke(initial_state, config=config)
print(result["__interrupt__"])


result = graph.invoke(
    Command(resume="approved"),
    config=config
)
print(result)