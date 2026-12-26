from langgraph.graph import StateGraph, START, END

from app.graphs.aggregation_state import SupportState


def customer_support_node(state: SupportState):
    print("Customer support node executed")

    return {}


def order_verification_node(state: SupportState):
    print("Order verification node executed")

    return {
        "order_status": "not_found"
    }


def payment_verification_node(state: SupportState):
    print("Payment verification node executed")

    return {
        "payment_status": "verified"
    }

def shipping_verification_node(state: SupportState):
    print("Shipping verification node executed")

    return {
        "shipping_status": "verified"
    }

def resolve_ticket_node(state: SupportState):
    print("Ticket resolved")

    return {
        "messages": ["Ticket successfully resolved."]
    }


def payment_escalation_node(state: SupportState):
    print("Escalating to payment team")

    return {
        "messages": ["Case escalated to payment team."]
    }


def order_escalation_node(state: SupportState):
    print("Escalating to order team")

    return {
        "messages": ["Case escalated to order team."]
    }

def aggregation_node(state: SupportState):
    print("Aggregation node executed")

    order_status = state["order_status"]
    payment_status = state["payment_status"]
    shipping_status = state["shipping_status"]

    if (
        order_status == "verified"
        and payment_status == "verified"
        and shipping_status == "verified"
    ):
        final_status = "resolved"
    else:
        final_status = "needs_review"

    return {
        "final_status": final_status,
        "messages": [
            f"Order status: {order_status}",
            f"Payment status: {payment_status}",
            f"Shipping status: {shipping_status}",
            f"Final support status: {final_status}"
        ]
    }


def route_after_aggregation(state: SupportState):

    if state["final_status"] == "resolved":
        return "resolve"

    if state["payment_status"] == "failed":
        return "payment_escalation"

    if state["order_status"] == "not_found":
        return "order_escalation"

    return "payment_escalation"



def build_aggregation_graph():

    builder = StateGraph(SupportState)

    builder.add_node("customer_support", customer_support_node)
    builder.add_node("order_verification", order_verification_node)
    builder.add_node("payment_verification", payment_verification_node)
    builder.add_node("shipping_verification", shipping_verification_node)
    builder.add_node("aggregation", aggregation_node)
    builder.add_node("resolve", resolve_ticket_node)
    builder.add_node("payment_escalation", payment_escalation_node)
    builder.add_node("order_escalation", order_escalation_node)


    builder.add_edge(START, "customer_support")

    # Start both branches after customer support.
    builder.add_edge("customer_support", "order_verification")
    builder.add_edge("customer_support", "payment_verification")
    builder.add_edge("customer_support", "shipping_verification")

    # Wait for BOTH branches before running aggregation.
    builder.add_edge(
        ["order_verification", "payment_verification","shipping_verification"],
        "aggregation"
    )

    builder.add_conditional_edges(
    "aggregation",
    route_after_aggregation,
    {
        "resolve": "resolve",
        "payment_escalation": "payment_escalation",
        "order_escalation": "order_escalation",
    }
    )

    builder.add_edge("resolve", END)
    builder.add_edge("payment_escalation", END)
    builder.add_edge("order_escalation", END)

    
    return builder.compile()