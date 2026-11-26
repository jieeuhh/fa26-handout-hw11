from datetime import datetime

from hw11_q1 import SearchResult


def test_relevance_counts_matches():
    result = SearchResult("Python tips for Python beginners", "https://a.com",
                          datetime(2024, 1, 1), "python")
    assert result.relevance() == 2


def test_relevance_ignores_case():
    result = SearchResult("PYTHON python PyThOn", "https://a.com",
                          datetime(2024, 1, 1), "Python")
    assert result.relevance() == 3


def test_relevance_zero_when_no_match():
    result = SearchResult("Learn Java today", "https://a.com",
                          datetime(2024, 1, 1), "python")
    assert result.relevance() == 0


def test_more_relevant_is_greater():
    low = SearchResult("Python basics", "https://a.com", datetime(2025, 1, 1), "python")
    high = SearchResult("Python vs Python", "https://b.com", datetime(2020, 1, 1), "python")
    assert low < high
    assert high > low
    assert not (high < low)


def test_same_relevance_more_recent_is_greater():
    older = SearchResult("Python basics", "https://a.com", datetime(2020, 1, 1), "python")
    newer = SearchResult("Python guide", "https://b.com", datetime(2024, 6, 1), "python")
    assert older < newer
    assert newer > older


def test_equal_when_same_relevance_and_date():
    first = SearchResult("Python basics", "https://a.com", datetime(2024, 1, 1), "python")
    second = SearchResult("python guide", "https://b.com", datetime(2024, 1, 1), "python")
    assert first == second
    assert not (first < second)
    assert not (second < first)


def test_not_equal_when_dates_differ():
    first = SearchResult("Python basics", "https://a.com", datetime(2024, 1, 1), "python")
    second = SearchResult("Python guide", "https://b.com", datetime(2024, 1, 2), "python")
    assert first != second


def test_not_equal_when_relevance_differs():
    first = SearchResult("Python basics", "https://a.com", datetime(2024, 1, 1), "python")
    second = SearchResult("Python and Python", "https://b.com", datetime(2024, 1, 1), "python")
    assert first != second


def test_sorting():
    a = SearchResult("Python", "https://a.com", datetime(2020, 1, 1), "python")
    b = SearchResult("Python Python", "https://b.com", datetime(2019, 1, 1), "python")
    c = SearchResult("Python", "https://c.com", datetime(2023, 1, 1), "python")
    d = SearchResult("Nothing here", "https://d.com", datetime(2025, 1, 1), "python")
    results = sorted([a, b, c, d])
    assert results == [d, a, c, b]
    assert [r.url for r in results] == ["https://d.com", "https://a.com",
                                        "https://c.com", "https://b.com"]