# Quiz Room

Web application for student-teacher quizzes with automatic grading.
Course project, Belarusian National Technical University.

## Features
- Teachers create quizzes by pasting text (regular expressions turn each line into a question)
- Students choose a quiz, answer the questions and see their score immediately
- Teachers see all student results (score, percent, date)
- English and Russian interface, with dates and numbers formatted for the chosen language
- Quizzes and results are saved in JSON files
- Events and errors are written to a log file

## Technologies
Python 3.13, FastAPI, Uvicorn, JSON, HTML/CSS/JavaScript, pytest, Docker.

## Project structure
- `core/` - the quiz logic: questions, quiz, storage, importer, logger
- `app/` - the web server (FastAPI) and the start command
- `web/` - the web pages, scripts and language files
- `tests/` - unit tests
- `docs/` - generated documentation

## Run with Python
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000 (teacher page: http://127.0.0.1:8000/teacher.html).

## Run with Docker
```
docker compose up --build
```

## Install as a package
```
pip install quiz_room-1.0.0-py3-none-any.whl
quiz-room
```

## Quiz text format
```
Q: Capital of France? | A) Paris; B) Rome; C) Oslo | ans=A
```

## Run the tests
```
python -m pytest
```