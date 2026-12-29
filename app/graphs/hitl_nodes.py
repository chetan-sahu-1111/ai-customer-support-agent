from langgraph.types import interrupt, Command


def process_refund_node(state):
    print(f"Processing refund of ₹{state['refund_amount']}")

    return {
        "refund_status": "processed"
    }


def reject_refund_node(state):
    print("Refund rejected by human reviewer.")

    return {
        "refund_status": "rejected"
    }

def manager_approval_node(state):
    decision = interrupt({
        "reviewer": "Support Manager",
        "refund_amount": state["refund_amount"]
    })

    if decision != "approved":
        return Command(
            update={"manager_approval": "rejected"},
            goto="reject_refund"
        )

    return Command(
        update={"manager_approval": "approved"},
        goto="finance_approval"
    )


def finance_approval_node(state):
    decision = interrupt({
        "reviewer": "Finance Manager",
        "refund_amount": state["refund_amount"]
    })

    if decision != "approved":
        return Command(
            update={"finance_approval": "rejected"},
            goto="reject_refund"
        )

    return Command(
        update={"finance_approval": "approved"},
        goto="process_refund"
    )