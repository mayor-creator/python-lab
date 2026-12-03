players = ["eto", "henry", "yaya", "essien", "gyan", "neymar", "messi", "xavi"]


def first_n(items: list[str], n: int) -> list[str]:
    """Return the first n items from a list.

    Args:
        items: The list to take items from.
        n: How many items to return from the start.

    Returns:
        A new list containing the first n items. If n is larger than
        the list, the whole list is returned.

    Example:
        >>> first_n(["eto", "henry", "yaya", "essien"], 2)
        ['eto', 'henry']
    """
    return items[:n]


print(first_n(players))


def middle_items(items: list[str]) -> None:
    for item in items[3:-3]:
        print(item)


# middle_items(players)


def last_three_items(items: list[str]) -> None:
    for item in items[-3:]:
        print(item)


def get_slice(items: list[str], start: int, stop: int | None = None) -> list[str]:
    """Return the items from a list.

    Args:
        items: The list to take items from.
        start: The index of the first element to include. Negative values
                count from the end of the list
        stop:  The index to stop before (not included) if None, the slice
                runs to the end of the list.

    Returns:
        A new list with the items from start up to, but not including,
        stop. The original list is not modified.

    Example:
        >>> get_slice(["eto", "henry", "yaya", "essien"], 0, 2)
        ['eto', 'henry']
    """
    return items[start:stop]


print(get_slice(players, 0, 3))
print(get_slice(players, 3, -3))
print(get_slice(players, -3))
