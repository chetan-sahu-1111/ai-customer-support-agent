from app.graphs.aggregation_workflow import build_aggregation_graph


graph = build_aggregation_graph()

initial_state = {
    "customer_query": "Check my order and payment status."
}

result = graph.invoke(initial_state)

print("\nFinal Result:")

print("Order Status:", result["order_status"])
print("Payment Status:", result["payment_status"])
print("Shipping Status:", result["shipping_status"])
print("Final Status:", result["final_status"])

print("\nMessages:")

for message in result["messages"]:
    print("-", message)