# This is the web server. It connects the browser to our quiz code.

import os
from datetime import datetime

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from core.importer import parse_text
from core.logger import get_logger
from core.questions import Question
from core.quiz import Quiz
from core.storage import load_quiz, save_quiz, load_results, save_results

app = FastAPI(title="Quiz Room")
log = get_logger()

DATA_DIR = "data"          # quizzes and results are saved here as JSON files
os.makedirs(DATA_DIR, exist_ok=True)

RESULTS_FILE = os.path.join(DATA_DIR, "results.json")

quizzes = {}                           # quiz id -> Quiz object
results = load_results(RESULTS_FILE)   # student results, loaded from the file


def quiz_path(quiz_id):
    return os.path.join(DATA_DIR, str(quiz_id) + ".json")


def load_all():
    # When the server starts, load every saved quiz from the data folder.
    # Quiz files have a number as a name (1.json, 2.json), so we skip results.json.
    for name in os.listdir(DATA_DIR):
        if name.endswith(".json") and name[:-5].isdigit():
            quizzes[int(name[:-5])] = load_quiz(os.path.join(DATA_DIR, name))


load_all()


# These classes describe the data the server expects from the browser.
class QuestionIn(BaseModel):
    text: str
    options: list[str]
    correct_index: int


class QuizIn(BaseModel):
    title: str
    questions: list[QuestionIn]


class ImportIn(BaseModel):
    title: str
    text: str


class AttemptIn(BaseModel):
    name: str
    answers: list[int]


def add_quiz(quiz):
    # Give the quiz a new id, store it, and save it to disk.
    quiz_id = max(quizzes, default=0) + 1
    quizzes[quiz_id] = quiz
    save_quiz(quiz, quiz_path(quiz_id))
    return quiz_id


def get_quiz_or_404(quiz_id):
    if quiz_id not in quizzes:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quizzes[quiz_id]


@app.get("/api/quizzes")
def list_quizzes():
    # The list of all quizzes (id, title, number of questions).
    return [
        {"id": qid, "title": q.title, "count": len(q.questions)}
        for qid, q in quizzes.items()
    ]


@app.get("/api/quizzes/{quiz_id}")
def get_quiz(quiz_id: int):
    # A quiz for a student: questions and options, but NOT the correct answers.
    quiz = get_quiz_or_404(quiz_id)
    return {
        "id": quiz_id,
        "title": quiz.title,
        "questions": [{"text": q.text, "options": q.options} for q in quiz.questions],
    }


@app.post("/api/quizzes")
def create_quiz(data: QuizIn):
    # A teacher creates a quiz.
    quiz = Quiz(data.title)
    for item in data.questions:
        if not 0 <= item.correct_index < len(item.options):
            raise HTTPException(status_code=400, detail="correct_index is out of range")
        quiz.add_question(Question(item.text, item.options, item.correct_index))
    quiz_id = add_quiz(quiz)
    log.info("Quiz %s created: %s", quiz_id, quiz.title)
    return {"id": quiz_id}


@app.post("/api/quizzes/import")
def import_quiz(data: ImportIn):
    # A teacher pastes text and the regex importer builds the questions.
    try:
        questions = parse_text(data.text)
    except ValueError as error:
        log.error("Import failed: %s", error)
        raise HTTPException(status_code=400, detail=str(error))
    quiz = Quiz(data.title)
    for question in questions:
        quiz.add_question(question)
    quiz_id = add_quiz(quiz)
    log.info("Quiz %s imported with %s questions", quiz_id, len(questions))
    return {"id": quiz_id, "count": len(questions)}


@app.post("/api/quizzes/{quiz_id}/attempts")
def submit_attempt(quiz_id: int, data: AttemptIn):
    # A student sends answers and receives the score.
    quiz = get_quiz_or_404(quiz_id)
    score = quiz.score(data.answers)
    total = len(quiz.questions)
    results.append({
        "name": data.name,
        "quiz": quiz.title,
        "score": score,
        "total": total,
        # The date is stored in a neutral format (ISO). The web page
        # shows it in the format of the chosen language.
        "date": datetime.now().isoformat(timespec="seconds"),
    })
    save_results(results, RESULTS_FILE)   # write the results to the file
    log.info("%s scored %s/%s on '%s'", data.name, score, total, quiz.title)
    return {"score": score, "total": total}


@app.get("/api/results")
def list_results():
    # The teacher can see all student results.
    return results


# This must stay at the very END of the file.
# Any address that is not /api/... shows the files in the web folder.
from pathlib import Path

WEB_DIR = Path(__file__).resolve().parent.parent / "web"   # the web folder, wherever the app is installed
app.mount("/", StaticFiles(directory=str(WEB_DIR), html=True), name="web")