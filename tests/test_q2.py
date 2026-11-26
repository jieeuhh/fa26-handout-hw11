from hw11_q2 import EmailsInString, EmailsInStringIterator


def test_example_from_main():
    emails = EmailsInString('Emails: puff@example.com fluff@example.org floof@example.net')
    result = []
    for email in emails:
        result.append(email)
    assert result == ['puff@example.com', 'fluff@example.org', 'floof@example.net']


def test_no_emails():
    emails = EmailsInString('there are no addresses in this sentence')
    assert list(emails) == []


def test_empty_string():
    emails = EmailsInString('')
    assert list(emails) == []


def test_emails_mixed_with_other_words():
    emails = EmailsInString('contact a@b.com or c@d.org for help')
    assert list(emails) == ['a@b.com', 'c@d.org']


def test_email_at_start_and_end():
    emails = EmailsInString('first@x.com middle words last@y.com')
    assert list(emails) == ['first@x.com', 'last@y.com']


def test_handles_extra_whitespace():
    emails = EmailsInString('  a@b.com \n\t  c@d.com  ')
    assert list(emails) == ['a@b.com', 'c@d.com']


def test_word_with_only_at_sign_counts():
    emails = EmailsInString('meet @ noon')
    assert list(emails) == ['@']


def test_next_raises_stop_iteration_when_done():
    iterator = EmailsInStringIterator('only@one.com')
    assert next(iterator) == 'only@one.com'
    raised = False
    try:
        next(iterator)
    except StopIteration:
        raised = True
    assert raised


def test_iterable_can_be_looped_twice():
    emails = EmailsInString('a@b.com c@d.com')
    assert list(emails) == ['a@b.com', 'c@d.com']
    assert list(emails) == ['a@b.com', 'c@d.com']


def test_iterator_is_its_own_iterator():
    iterator = iter(EmailsInString('a@b.com'))
    assert iter(iterator) is iterator