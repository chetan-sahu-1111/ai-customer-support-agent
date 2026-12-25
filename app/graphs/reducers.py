def unique_list_reducer(
    existing_value: list,
    new_value: list
) -> list:

    print("\n--- REDUCER EXECUTED ---")
    print("Existing:", existing_value)
    print("Incoming:", new_value)
    result = existing_value.copy()

    for item in new_value:
        if item not in result:
            result.append(item)

    return result