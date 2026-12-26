from typing import TypedDict


class SupportState(TypedDict):
    customer_query: str

    order_status: str
    payment_status: str
    shipping_status: str

    final_status: str
    messages: list[str]