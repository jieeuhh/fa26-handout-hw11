from hw11_q3 import flatten, flatten_non_recursive


def test_empty_list():
    assert flatten_non_recursive([]) == []


def test_already_flat():
    assert flatten_non_recursive([1, 2, 3]) == [1, 2, 3]


def test_one_level_of_nesting():
    assert flatten_non_recursive([1, [2, 3], 4]) == [1, 2, 3, 4]


def test_deep_nesting():
    assert flatten_non_recursive([1, [2, [3, [4, [5]]]]]) == [1, 2, 3, 4, 5]


def test_nested_at_start():
    assert flatten_non_recursive([[[1], 2], 3]) == [1, 2, 3]


def test_empty_inner_lists():
    assert flatten_non_recursive([[], [[]], 1, [], [2, []]]) == [1, 2]


def test_only_empty_lists():
    assert flatten_non_recursive([[], [[], [[]]]]) == []


def test_keeps_order_and_duplicates():
    assert flatten_non_recursive([3, [1, 3], [[2, 1]], 3]) == [3, 1, 3, 2, 1, 3]


def test_negative_numbers_and_zero():
    assert flatten_non_recursive([0, [-1, [-2]], 5]) == [0, -1, -2, 5]


def test_does_not_change_input():
    original = [1, [2, [3]], 4]
    flatten_non_recursive(original)
    assert original == [1, [2, [3]], 4]


def test_matches_recursive_version():
    test_cases = [
        [],
        [1],
        [[1]],
        [1, [2, 3], [4, [5, 6]], 7],
        [[[[[]]]], 8, [9, [10]]],
        [[1, 2], [3, [4, [5, [6, [7]]]]], 8],
    ]
    for case in test_cases:
        assert flatten_non_recursive(case) == flatten(case)