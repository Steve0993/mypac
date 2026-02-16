def top_n(items, n):
    """Returns top n item in an array, in descending order.
    Args:
        items(array): lists or array-like obbjects.
        n(int): number of items to return.
    Returns:
        array: top n items in descending order.
    Egs:
        >>> top_n([1, 2, 3, 4, 5], 3)
        [5, 4, 3]
        
    """
    if n <= 0:
        return []
    sorted_items = sorted(items, reverse=True)
    return sorted_items[:n]
