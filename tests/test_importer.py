# These tests check that the regex importer reads text correctly.

import pytest

from core.importer import parse_line, parse_text


def test_parse_line():
    q = parse_line("Q: Capital of France? | A) Paris; B) Rome; C) Oslo | ans=A")
    assert q.text == "Capital of France?"
    assert q.options == ["Paris", "Rome", "Oslo"]
    assert q.correct_index == 0


def test_parse_text_two_lines():
    text = (
        "Q: 2 + 2 = ? | A) 3; B) 4 | ans=B\n"
        "Q: 3 + 3 = ? | A) 6; B) 7 | ans=A\n"
    )
    questions = parse_text(text)
    assert len(questions) == 2
    assert questions[1].correct_index == 0


def test_bad_line_raises_error():
    # A line in the wrong format must raise a ValueError.
    with pytest.raises(ValueError):
        parse_line("this is not a question")
        