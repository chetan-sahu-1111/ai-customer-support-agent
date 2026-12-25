from langgraph.graph import StateGraph, START, END

from app.graphs.state import SupportState

from app.graphs.nodes import (
    classify_query,
    billing_agent,
    order_agent,
    technical_agent,
    general_agent,
)


# Routing function
def route_query(state: SupportState):

    category = state["category"]

    print(f"\n[ROUTER] Routing to: {category}")

    return category


def build_support_graph():

    # 1. Create graph
    builder = StateGraph(SupportState)

    # 2. Register nodes
    builder.add_node("classify_query", classify_query)

    builder.add_node("billing_agent", billing_agent)
    builder.add_node("order_agent", order_agent)
    builder.add_node("technical_agent", technical_agent)
    builder.add_node("general_agent", general_agent)

    # 3. Connect START to classifier
    builder.add_edge(
        START,
        "classify_query"
    )

    # 4. Add conditional routing
    builder.add_conditional_edges(
        "classify_query",
        route_query,
        {
            "billing": "billing_agent",
            "orders": "order_agent",
            "technical": "technical_agent",
            "general": "general_agent",
        }
    )

    # 5. Connect all agents to END
    builder.add_edge("billing_agent", END)
    builder.add_edge("order_agent", END)
    builder.add_edge("technical_agent", END)
    builder.add_edge("general_agent", END)

    # 6. Compile
    graph = builder.compile()

    return graph


support_graph = build_support_graph()