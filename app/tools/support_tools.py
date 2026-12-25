from langchain_core.tools import tool


# Mock order database
ORDERS = {
    "ORD-1001": {
        "order_id": "ORD-1001",
        "customer": "John",
        "status": "shipped",
        "product": "Laptop",
        "amount": 75000,
        "estimated_delivery": "2026-12-28",
    },
    "ORD-1002": {
        "order_id": "ORD-1002",
        "customer": "Sarah",
        "status": "delivered",
        "product": "Headphones",
        "amount": 5000,
        "estimated_delivery": "2026-12-20",
    },
}


# Mock payment database
PAYMENTS = {
    "ORD-1001": {
        "payment_status": "paid",
        "payment_method": "UPI",
        "amount": 75000,
        "refund_eligible": False,
    },
    "ORD-1002": {
        "payment_status": "paid",
        "payment_method": "Credit Card",
        "amount": 5000,
        "refund_eligible": True,
    },
}


@tool
def get_order_details(order_id: str) -> dict:
    """
    Retrieve order information using an order ID.

    Args:
        order_id: Customer order ID, for example ORD-1001.
    """

    order = ORDERS.get(order_id)

    if not order:
        return {
            "success": False,
            "message": "Order not found",
        }

    return {
        "success": True,
        "order": order,
    }


@tool
def get_payment_details(order_id: str) -> dict:
    """
    Retrieve payment information for an order.

    Args:
        order_id: Customer order ID.
    """

    payment = PAYMENTS.get(order_id)

    if not payment:
        return {
            "success": False,
            "message": "Payment record not found",
        }

    return {
        "success": True,
        "payment": payment,
    }


@tool
def check_refund_eligibility(order_id: str) -> dict:
    """
    Check whether an order is eligible for a refund.

    Args:
        order_id: Customer order ID.
    """

    payment = PAYMENTS.get(order_id)

    if not payment:
        return {
            "success": False,
            "message": "Payment record not found",
        }

    return {
        "success": True,
        "order_id": order_id,
        "refund_eligible": payment["refund_eligible"],
        "amount": payment["amount"],
    }


# Register tools
support_tools = [
    get_order_details,
    get_payment_details,
    check_refund_eligibility,
]