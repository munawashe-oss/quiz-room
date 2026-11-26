"""Question classes for the quiz.

A Question stores the text, the answer options and the position of the correct option.
TrueFalseQuestion inherits from Question.
"""


class Question:
    """A multiple-choice question.

    Args:
        text: the question, for example "2 + 2 = ?"
        options: the list of possible answers
        correct_index: the position of the right answer (counting starts at 0)
    """

    def __init__(self, text, options, correct_index):
        # __init__ runs automatically when a new question is created.
        # It stores the information that belongs to this question.
        self.text = text
        self.options = options
        self.correct_index = correct_index

    def check(self, answer_index):
        """Return True if answer_index is the correct option, otherwise False."""
        return answer_index == self.correct_index


class TrueFalseQuestion(Question):
    """A True/False question. It inherits everything from Question.

    The options are always "True" (position 0) and "False" (position 1).
    """

    def __init__(self, text, correct_answer):
        # correct_answer is True or False.
        # super().__init__ calls the parent class's __init__ for us.
        super().__init__(text, ["True", "False"], 0 if correct_answer else 1)