# This file turns pasted text into Question objects using regular expressions.
# Expected format of each line:
#   Q: Capital of France? | A) Paris; B) Rome; C) Oslo | ans=A

import re

from core.questions import Question

# A regular expression (regex) is a pattern for matching text.
# (.+?) captures a piece of text; \s* allows spaces; \| is a literal "|" character.
LINE_RE = re.compile(r"^Q:\s*(.+?)\s*\|\s*(.+?)\s*\|\s*ans=([A-D])\s*$", re.IGNORECASE)
# Matches one option such as "A) Paris".
OPTION_RE = re.compile(r"^([A-D])\)\s*(.+)$", re.IGNORECASE)


def parse_line(line):
    # Turn one line of text into one Question, or raise an error if the format is wrong.
    match = LINE_RE.match(line.strip())
    if not match:
        raise ValueError("Wrong format: " + line)

    text, options_part, answer_letter = match.groups()

    options = []
    for part in options_part.split(";"):
        option_match = OPTION_RE.match(part.strip())
        if not option_match:
            raise ValueError("Wrong option format: " + part)
        options.append(option_match.group(2).strip())

    # "ABCD".index("A") is 0, "B" is 1, and so on.
    correct_index = "ABCD".index(answer_letter.upper())
    if correct_index >= len(options):
        raise ValueError("The correct answer letter does not match any option")

    return Question(text, options, correct_index)


def parse_text(block):
    # Parse many lines at once. Empty lines are skipped.
    questions = []
    for line in block.splitlines():
        if line.strip():
            questions.append(parse_line(line))
    return questions
