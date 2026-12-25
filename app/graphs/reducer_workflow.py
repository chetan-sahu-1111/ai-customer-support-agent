from langgraph.graph import StateGraph, START, END

from app.graphs.reducer_state import SupportState


def customer_support_node(state: SupportState):
    
    update = {
        "messages": ["Customer query received."],
        "activities": ["Ticket created", "Customer identified"],
        "status": "processing"
    }

    print("CUSTOMER NODE UPDATE:", update)
    return update

def order_support_node(state: SupportState):
    update = {
        "messages": [
            "Order details checked."
        ],
        "activities": [
            "Order lookup completed",
            "Customer identified"
        ]
    }
    print("ORDER NODE UPDATE:",update)
    return update


def payment_support_node(state: SupportState):
    update = {
        "messages": [
            "Payment status verified."
        ],
        "activities": [
            "Payment verified",
            "Order lookup completed"
        ],
        "status": "resolved"
    }
    print("PAYMENT NODE UPDATE:",update)
    return update

def build_reducer_graph():

    builder = StateGraph(SupportState)

    builder.add_node(
        "customer_support",
        customer_support_node
    )

    builder.add_node(
        "order_support",
        order_support_node
    )

    builder.add_node(
        "payment_support",
        payment_support_node
    )

    builder.add_edge(START, "customer_support")

    builder.add_edge(
        "customer_support",
        "order_support"
    )

    builder.add_edge(
        "order_support",
        "payment_support"
    )

    builder.add_edge("payment_support", END)

    return builder.compile()