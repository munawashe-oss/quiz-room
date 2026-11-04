# This test saves a quiz to a file, loads it back, and checks nothing was lost.

from core.questions import Question
from core.quiz import Quiz
from core.storage import save_quiz, load_quiz


def test_save_and_load(tmp_path):
    # tmp_path is a temporary folder that pytest creates and deletes for us.
    quiz = Quiz("Math")
    quiz.add_question(Question("2 + 2 = ?", ["3", "4", "5"], 1))

    path = tmp_path / "quiz.json"
    save_quiz(quiz, path)
    loaded = load_quiz(path)

    assert loaded.title == "Math"
    assert len(loaded.questions) == 1
    assert loaded.score([1]) == 1  # the loaded quiz still grades correctly
