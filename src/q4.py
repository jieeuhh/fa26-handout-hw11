"""HW11 Question 4: Writing a recursive function

Your task is to write a recursive function called `word_break()` that takes a sentence and a set
of valid words in the dictionary, and returns a list of all possible segmentations of the sentence
using the words in the set.

Example usage:
    word_break('catsanddog', {'cat','cats','and','sand','dog'})
            ['cat sand dog', 'cats and dog']
    word_break('pineapplepenapple', {'apple','pen','applepen','pine','pineapple'})
            ['pine apple pen apple', 'pineapple pen apple', 'pine applepen apple']

Make sure to write tests in the tests directory.
The order of elements in the returned list does not matter, and your tests should account for that.
An empty list should be returned if there are no possible segmentations (or if the input sentence
is empty). String matching should be case-sensitive; "i" and "I" are considered different words.
"""


def word_break(sentence: str, words: set[str]) -> list[str]:
    """Return every way to split the sentence into words from the set.

    Args:
        sentence: The string to split, with no spaces.
        words: The set of valid words.

    Returns:
        A list of segmentations, each a string with words separated by single spaces.
        Returns an empty list if the sentence is empty or cannot be segmented.
    """
    results: list[str] = []

    for end in range(1, len(sentence) + 1):
        first_word = sentence[0:end]

        if first_word in words:
            rest = sentence[end:]

            if rest == '':
            else:
                rest_segmentations = word_break(rest, words)
                for segmentation in rest_segmentations:
                    results.append(first_word + ' ' + segmentation)

    return results