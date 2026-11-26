"""HW11 Question 1: Comparable Objects

Your task is to write a class for web search results which allows sorting based on relevance and 
date.

Please write a class called SearchResult.

The constructor for the SearchResult class should take the following parameters, in this order:
- the title of the search result
- the URL of the search result
- the date of the result as a datetime object (https://docs.python.org/3/library/datetime.html)
- the search term typed in by the user to perform the search

The class should implement the __eq__ and __lt__ methods to allow comparison based on relevance.
Relevance is measured as the number of times the search term appears in the title of the result.
More relevant results are considered "greater" than less relevant results. Please ignore case 
when counting matching search terms.
If two SearchResults have the same relevance, they should be compared based on their date, with 
more recent results considered "greater."
If two SearchResults have the same relevance and date, they are considered equal.

Make sure to write tests in the tests directory.
"""

from datetime import datetime

class SearchResult:
    """A web search result that can be compared by relevance, then by date."""

    def __init__(self, title: str, url: str, date: datetime, search_term: str):
        self.title = title
        self.url = url
        self.date = date
        self.search_term = search_term

    def relevance(self) -> int:
        """Return how many times the search term appears in the title, ignoring case."""
        title_lower = self.title.lower()
        term_lower = self.search_term.lower()
        count = title_lower.count(term_lower)
        return count

    def __eq__(self, other) -> bool:
        if not isinstance(other, SearchResult):
            return NotImplemented
        if self.relevance() != other.relevance():
            return False
        if self.date != other.date:
            return False
        return True

    def __lt__(self, other) -> bool:
        if not isinstance(other, SearchResult):
            return NotImplemented
        if self.relevance() != other.relevance():
            return self.relevance() < other.relevance()
        return self.date < other.date

    def __repr__(self) -> str:
        return f"SearchResult({self.title!r}, {self.url!r}, {self.date!r}, {self.search_term!r})"