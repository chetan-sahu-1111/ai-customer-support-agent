from langchain_core.messages import HumanMessage

from app.graphs.tool_workflow import tool_support_graph


def main():

    question = input("\nEnter your customer query: ")

    initial_state = {
        "messages": [
            HumanMessage(content=question)
        ]
    }

    result = tool_support_graph.invoke(
        initial_state,
        config={
            "recursion_limit": 10
        }
    )

    print("\n========== EXECUTION HISTORY ==========")

    for message in result["messages"]:

        print(f"\nMessage Type: {message.type}")

        if message.type == "ai" and message.tool_calls:
            print("Tool Calls:", message.tool_calls)

        elif message.type == "tool":
            print("Tool Result:", message.content)

        else:
            print("Content:", message.content)

    print("\n========== FINAL ANSWER ==========")

    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()