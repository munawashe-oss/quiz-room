# These tests check that the Question classes work correctly.
# pytest runs every function whose name starts with "test_".

from core.questions import Question, TrueFalseQuestion  # the classes we wrote in core/questions.py
from core.quiz import Quiz                              # the Quiz class from core/quiz.py


def test_correct_answer():
    # Create a question: the right answer is at position 1, which is "4".
    q = Question("2 + 2 = ?", ["3", "4", "5"], 1)
    # Choosing position 1 should be correct, so check() must return True.
    assert q.check(1) is True


def test_wrong_answer():
    q = Question("2 + 2 = ?", ["3", "4", "5"], 1)
    # Choosing position 0 ("3") is wrong, so check() must return False.
    assert q.check(0) is False


def test_true_false_question():
    q = TrueFalseQuestion("The sun is a star.", True)
    assert q.check(0) is True   # position 0 means "True"
    assert q.check(1) is False  # position 1 means "False"


def test_quiz_with_mixed_questions():
    # A quiz can hold both kinds of questions and score them together.
    quiz = Quiz("Mixed")
    quiz.add_question(Question("2 + 2 = ?", ["3", "4", "5"], 1))
    quiz.add_question(TrueFalseQuestion("The sun is a star.", True))
    assert quiz.score([1, 0]) == 2