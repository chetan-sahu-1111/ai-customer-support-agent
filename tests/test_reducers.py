from app.graphs.reducers import unique_list_reducer


def test_unique_list_reducer():

    existing = ["Ticket created", "Order checked"]

    incoming = ["Order checked", "Payment verified"]

    result = unique_list_reducer(existing, incoming)

    assert result == [
        "Ticket created",
        "Order checked",
        "Payment verified"
    ]


def test_empty_incoming_list():

    existing = ["Ticket created"]

    result = unique_list_reducer(existing, [])

    assert result == ["Ticket created"]


def test_original_list_is_not_modified():

    existing = ["Ticket created"]
    incoming = ["Payment verified"]

    unique_list_reducer(existing, incoming)

    assert existing == ["Ticket created"]