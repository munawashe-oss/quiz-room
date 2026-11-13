# These tests check that quizzes and results survive saving and loading.

from core.questions import Question
from core.quiz import Quiz
from core.storage import save_quiz, load_quiz, save_results, load_results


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


def test_results_round_trip(tmp_path):
    # Save a list of results, load it back, and check nothing changed.
    path = tmp_path / "results.json"
    data = [{"name": "Anna", "quiz": "Math", "score": 1, "total": 2}]
    save_results(data, path)
    assert load_results(path) == data


def test_load_results_missing_file(tmp_path):
    # A file that does not exist should give an empty list, not an error.
    assert load_results(tmp_path / "nothing.json") == []