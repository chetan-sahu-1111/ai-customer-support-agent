from typing import TypedDict, Annotated
from operator import add


class SupportState(TypedDict):
    messages: Annotated[list[str], add]
    activities: Annotated[list[str], add]
    status: str