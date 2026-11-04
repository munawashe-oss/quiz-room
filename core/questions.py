# This file describes what a quiz question is.


class Question:
    # A class is a blueprint. Every quiz question we create
    # will be built from this blueprint.

    def __init__(self, text, options, correct_index):
        # __init__ runs automatically when a new question is created.
        # It stores the information that belongs to this question.
        self.text = text                    # the question, e.g. "2 + 2 = ?"
        self.options = options              # the list of possible answers
        self.correct_index = correct_index  # position of the right answer (counting starts at 0)

    def check(self, answer_index):
        # Compares the student's choice with the correct answer.
        # Returns True if they match, and False if they don't.
        return answer_index == self.correct_index


class TrueFalseQuestion(Question):
    # (Question) means this class INHERITS from Question:
    # it gets text, options, correct_index and check() for free.

    def __init__(self, text, correct_answer):
        # correct_answer is True or False.
        # super().__init__ calls the parent class's __init__ for us.
        # The options are always "True" and "False" (positions 0 and 1).
        # If the answer is True the correct position is 0, otherwise 1.
        super().__init__(text, ["True", "False"], 0 if correct_answer else 1)