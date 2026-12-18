def count_in_list(lst, value):
    """
    Counts the number of occurrences of a value in a list.

    Args:
        lst (list): The list to search.
        value: The value to count.

    Returns:
        int: The number of occurrences of the value in the list.
    """
    count = 0
    for item in lst:
        if item == value:
            count += 1
    return count
