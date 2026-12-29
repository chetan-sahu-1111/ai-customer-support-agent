from typing import TypedDict


class RefundState(TypedDict):
    customer_id: str
    refund_amount: float
    manager_approval: str
    finance_approval: str
    refund_status: str