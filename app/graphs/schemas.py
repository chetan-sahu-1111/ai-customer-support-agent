from typing import Literal

from pydantic import BaseModel, Field


class QueryClassification(BaseModel):

    category: Literal[
        "billing",
        "orders",
        "technical",
        "general",
    ] = Field(
        description="The category of the customer query"
    )

    reason: str = Field(
        description="Short explanation for the classification"
    )