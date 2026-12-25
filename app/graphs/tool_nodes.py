from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage

from app.core.config import settings
from app.graphs.tool_state import ToolSupportState
from app.tools.support_tools import support_tools


# Initialize Groq
llm = ChatOpenAI(
    model=settings.GROQ_MODEL,
    api_key=settings.GROQ_API_KEY,
    base_url=settings.GROQ_BASE_URL,
    temperature=0,
    max_retries=2,
    timeout=30,
)


# Bind tools to the LLM
llm_with_tools = llm.bind_tools(support_tools)


SYSTEM_PROMPT = """
You are an AI customer support agent.

You can use the following tools:

1. get_order_details
2. get_payment_details
3. check_refund_eligibility

Rules:

- Use tools whenever actual order or payment information
  is required.
- Never invent order information.
- Never invent payment information.
- If an order ID is missing, ask the customer for it.
- Explain the results returned by the tools.
- If a tool returns an error, explain that the information
  could not be retrieved.
- Never claim an operation was performed if it was not.
- You cannot execute refunds in this version.
"""


def assistant_node(state: ToolSupportState):

    messages = [
        SystemMessage(content=SYSTEM_PROMPT)
    ] + state["messages"]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response]
    }