from langgraph.graph import StateGraph, START, END

from app.graphs.parallel_state import SupportState


def customer_support_node(state: SupportState):
    print("Customer support node executed")

    return {
        "messages": ["Customer query received."],
        "activities": ["Ticket created"],
    }


def order_support_node(state: SupportState):
    print("Order support node executed")

    return {
        "messages": ["Order details checked."],
        "activities": ["Order lookup completed"],
    }


def payment_support_node(state: SupportState):
    print("Payment support node executed")

    return {
        "messages": ["Payment verified."],
        "activities": ["Payment verification completed"],
    }


def build_parallel_graph():

    builder = StateGraph(SupportState)

    builder.add_node("customer_support", customer_support_node)
    builder.add_node("order_support", order_support_node)
    builder.add_node("payment_support", payment_support_node)

    builder.add_edge(START, "customer_support")

    # Both nodes start after customer_support.
    builder.add_edge("customer_support", "order_support")
    builder.add_edge("customer_support", "payment_support")

    builder.add_edge("order_support", END)
    builder.add_edge("payment_support", END)

    return builder.compile()