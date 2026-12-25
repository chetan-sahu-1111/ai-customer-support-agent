from app.graphs.workflow import support_graph


def main():

    question = input("\nEnter your customer query: ")

    initial_state = {
        "question": question,
        "category": "",
        "classification_reason": "",
        "answer": "",
    }

    result = support_graph.invoke(initial_state)

    print("\n========== FINAL RESULT ==========")

    print(f"\nQuestion: {result['question']}")

    print(f"\nCategory: {result['category']}")

    print(
        f"\nClassification Reason: "
        f"{result['classification_reason']}"
    )

    print(f"\nAnswer: {result['answer']}")

    print("\n==================================")


if __name__ == "__main__":
    main()