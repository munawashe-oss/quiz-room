# This test checks that the logger really writes messages into logs/app.log.

from core.logger import get_logger


def test_logger_writes_to_file():
    log = get_logger()
    log.info("test message from pytest")

    # Handlers may hold the message in memory, so flush() forces it onto the disk.
    for handler in log.handlers:
        handler.flush()

    # Read the log file and check that our message is inside it.
    with open("logs/app.log", encoding="utf-8") as f:
        assert "test message from pytest" in f.read()
