# These tests check that Quiz counts the score correctly.

from core.questions import Question
from core.quiz import Quiz


def make_quiz():
    # Helper that builds a small quiz with two questions.
    quiz = Quiz("Math")
    quiz.add_question(Question("2 + 2 = ?", ["3", "4", "5"], 1))
    quiz.add_question(Question("3 + 3 = ?", ["5", "6", "7"], 1))
    return quiz


def test_all_correct():
    assert make_quiz().score([1, 1]) == 2


def test_one_correct():
    assert make_quiz().score([1, 0]) == 1


def test_none_correct():
    assert make_quiz().score([0, 0]) == 0