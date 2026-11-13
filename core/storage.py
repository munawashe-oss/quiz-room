# This file saves quizzes and student results to JSON files and loads them back.
# Turning objects into text for storing is called "serialization".

import json
import os

from core.logger import get_logger
from core.questions import Question
from core.quiz import Quiz

log = get_logger()


def quiz_to_dict(quiz):
    # Convert a Quiz object into a plain dictionary that JSON can store.
    return {
        "title": quiz.title,
        "questions": [
            {
                "text": q.text,
                "options": q.options,
                "correct_index": q.correct_index,
            }
            for q in quiz.questions
        ],
    }


def quiz_from_dict(data):
    # Do the reverse: build a Quiz object from a dictionary.
    quiz = Quiz(data["title"])
    for item in data["questions"]:
        quiz.add_question(Question(item["text"], item["options"], item["correct_index"]))
    return quiz


def save_quiz(quiz, path):
    # Write the quiz to a file. indent=4 makes the file easy for humans to read.
    with open(path, "w", encoding="utf-8") as f:
        json.dump(quiz_to_dict(quiz), f, indent=4, ensure_ascii=False)
    log.info("Quiz '%s' saved to %s", quiz.title, path)


def load_quiz(path):
    # Read the file and rebuild the Quiz object.
    with open(path, "r", encoding="utf-8") as f:
        quiz = quiz_from_dict(json.load(f))
    log.info("Quiz '%s' loaded from %s", quiz.title, path)
    return quiz


def save_results(results, path):
    # The results are already plain data (a list of dictionaries), so we can save them directly.
    with open(path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)


def load_results(path):
    # On the very first run the file does not exist yet, so we start with an empty list.
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)