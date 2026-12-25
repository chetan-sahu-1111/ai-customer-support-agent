from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from langgraph.prebuilt import (
    ToolNode,
    tools_condition,
)

from app.graphs.tool_state import ToolSupportState
from app.graphs.tool_nodes import assistant_node
from app.tools.support_tools import support_tools


def build_tool_support_graph(checkpointer=None):

    builder = StateGraph(ToolSupportState)

    builder.add_node(
        "assistant",
        assistant_node
    )

    builder.add_node(
        "tools",
        ToolNode(support_tools)
    )

    builder.add_edge(
        START,
        "assistant"
    )

    builder.add_conditional_edges(
        "assistant",
        tools_condition,
        {
            "tools": "tools",
            "__end__": END,
        }
    )

    builder.add_edge(
        "tools",
        "assistant"
    )

    graph = builder.compile(
        checkpointer=checkpointer
    )

    return graph