# This file creates a "logger": a tool that writes messages to logs/app.log.
# Logs help us see what the program did and find problems later.

import logging
import os


def get_logger(name="quiz"):
    # Make the logs folder if it does not exist yet.
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(name)

    # Only set it up once, otherwise every message would be written twice.
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        handler = logging.FileHandler("logs/app.log", encoding="utf-8")
        # Each line shows: time, level (INFO/ERROR), and the message.
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        logger.addHandler(handler)

    return logger
