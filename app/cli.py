# This file gives the installed program its start command: quiz-room

import uvicorn


def main():
    # Starts the web server. Data and logs are created in the folder where the command is run.
    print("Quiz Room is starting. Open http://127.0.0.1:8000 in your browser.")
    print("Press Ctrl+C to stop.")
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000)