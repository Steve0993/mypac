from mypackage import myModule

def test_top_n():
    """Test the top_n function."""
    assert myModule.top_n([1, 2, 3, 4, 5], 3) == [5, 4, 3],"incorrect"
    assert myModule.top_n([10, 20, 30], 2) == [30, 20],"incorrect"
    assert myModule.top_n([5, 5, 5], 2) == [5, 5],"incorrect"
    assert myModule.top_n([], 3) == [],"incorrect"
    assert myModule.top_n([1, 2, 3], 0) == [],"incorrect"
