from app.graphs.parallel_workflow import build_parallel_graph


graph = build_parallel_graph()

initial_state = {
    "messages": ["Customer contacted support."],
    "activities": ["Ticket opened"],
    "status": "pending",
}

result = graph.invoke(initial_state)

print("\nFinal Messages:")
for message in result["messages"]:
    print("-", message)

print("\nFinal Activities:")
for activity in result["activities"]:
    print("-", activity)