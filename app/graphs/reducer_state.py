from typing import TypedDict, Annotated
from operator import add

from app.graphs.reducers import unique_list_reducer


class SupportState(TypedDict):
    messages: Annotated[list[str], add]

    activities: Annotated[
        list[str],
        unique_list_reducer
    ]

    status: str