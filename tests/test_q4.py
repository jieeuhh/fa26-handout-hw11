from hw11_q4 import word_break


def test_catsanddog_example():
    result = word_break('catsanddog', {'cat', 'cats', 'and', 'sand', 'dog'})
    expected = ['cat sand dog', 'cats and dog']
    assert sorted(result) == sorted(expected)


def test_pineapple_example():
    result = word_break('pineapplepenapple', {'apple', 'pen', 'applepen', 'pine', 'pineapple'})
    expected = ['pine apple pen apple', 'pineapple pen apple', 'pine applepen apple']
    assert sorted(result) == sorted(expected)


def test_empty_sentence():
    assert word_break('', {'a', 'b'}) == []


def test_empty_word_set():
    assert word_break('cat', set()) == []


def test_no_possible_segmentation():
    assert word_break('catsandog', {'cats', 'dog', 'sand', 'and', 'cat'}) == []


def test_single_word():
    assert word_break('hello', {'hello'}) == ['hello']


def test_leftover_letters_mean_no_segmentation():
    assert word_break('hellox', {'hello'}) == []


def test_repeated_word():
    assert word_break('abab', {'ab'}) == ['ab ab']


def test_many_segmentations():
    result = word_break('aaa', {'a', 'aa', 'aaa'})
    expected = ['a a a', 'a aa', 'aa a', 'aaa']
    assert sorted(result) == sorted(expected)


def test_case_sensitive_no_match():
    assert word_break('Cat', {'cat'}) == []


def test_case_sensitive_match():
    result = word_break('Iam', {'I', 'i', 'am'})
    assert result == ['I am']


def test_no_duplicate_results():
    result = word_break('catsanddog', {'cat', 'cats', 'and', 'sand', 'dog'})
    assert len(result) == len(set(result))