from langchain_core.messages import HumanMessage
from langgraph.checkpoint.postgres import PostgresSaver

from app.core.config import settings
from app.graphs.tool_workflow import build_tool_support_graph


def main():

    # Keep the connection and checkpointer alive
    # for the lifetime of this application.
    with PostgresSaver.from_conn_string(
        settings.POSTGRES_URI
    ) as checkpointer:

        # Create database tables/indexes on initial setup.
        checkpointer.setup()

        # Compile graph with PostgreSQL persistence.
        graph = build_tool_support_graph(
            checkpointer=checkpointer
        )

        config = {
            "configurable": {
                "thread_id": "customer-123"
            }
        }

        print("\nPostgreSQL-backed Customer Support Agent")
        print("Type 'exit' to quit.")

        while True:

            question = input("\nCustomer: ")

            if question.lower() == "exit":
                break

            result = graph.invoke(
                {
                    "messages": [
                        HumanMessage(content=question)
                    ]
                },
                config=config,
            )

            print(
                "\nAssistant:",
                result["messages"][-1].content
            )


if __name__ == "__main__":
    main()