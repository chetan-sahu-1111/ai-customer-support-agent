from langchain_core.messages import HumanMessage

from langgraph.checkpoint.memory import InMemorySaver

from app.graphs.tool_workflow import build_tool_support_graph


def main():

    # 1. Create checkpointer
    checkpointer = InMemorySaver()

    # 2. Compile graph with checkpointer
    graph = build_tool_support_graph(
        checkpointer=checkpointer
    )

    # 3. Identify conversation
    config = {
        "configurable": {
            "thread_id": "customer-123"
        }
    }

    print("\nCustomer Support Agent")
    print("Type 'exit' to quit.")

    while True:

        question = input("\nCustomer: ")

        if question.lower() == "exit":
            break

        # 4. Invoke with only the new message
        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },
            config=config,
        )


        snapshot = graph.get_state(config)

        print("\nCurrent State:")
        print(snapshot.values)

        print("\nNext Nodes:")
        print(snapshot.next)

        print("\nCheckpoint Metadata:")
        print(snapshot.metadata)

        print(
            "\nAssistant:",
            result["messages"][-1].content
        )


    history = graph.get_state_history(config)

    for snapshot in history:

        print("\n--------------------")

        print("Checkpoint ID:")
        print(snapshot.config["configurable"]["checkpoint_id"])

        print("State:")
        print(snapshot.values)

        print("Next:")
        print(snapshot.next)

if __name__ == "__main__":
    main()