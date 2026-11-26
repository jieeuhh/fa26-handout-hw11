"""HW11 Question 2: Iterable and Iterator

Your task is to implement the EmailsInStringIterator so that an instance of EmailsInString
can be iterated over (like it is in main() below).

The _set_next_email() method and the `__next__()` method should work together to allow iterating
over email addresses. A word is an email address if it contains the '@' character

Make sure to write tests in the tests directory.
"""

from typing import Iterable, Iterator


class EmailsInString(Iterable[str]):
    """Iterable over email addresses in a string."""
    def __init__(self, content: str) -> None:
        self._content = content

    def __iter__(self) -> Iterator[str]:
        return EmailsInStringIterator(self._content)


class EmailsInStringIterator(Iterator[str]):
    """Iterator over email addresses in a string."""
    def __init__(self, content: str) -> None:
        self._contents = content.split()
        self._index = 0           
        self._next_email = None   
        self._set_next_email()

    def _set_next_email(self) -> None:
        """Move forward through the words until the next email is found.

        If an email is found, store it in self._next_email.
        If there are no more emails, set self._next_email to None.
        """
        while self._index < len(self._contents):
            word = self._contents[self._index]
            self._index += 1
            if '@' in word:
                self._next_email = word
                return
        self._next_email = None

    def __next__(self) -> str:
        if self._next_email is None:
            raise StopIteration
        email = self._next_email
        self._set_next_email()
        return email


def main() -> None:
    """Main function to demonstrate EmailsInString iterable."""
    emails = EmailsInString('Emails: puff@example.com fluff@example.org floof@example.net')
    for email in emails:
        print(email)


if __name__ == '__main__':
    main()