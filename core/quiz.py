# This file describes a quiz: a collection of questions with scoring.


class Quiz:
    def __init__(self, title):
        # Every quiz has a title and starts with an empty list of questions.
        self.title = title
        self.questions = []

    def add_question(self, question):
        # Adds one Question object to this quiz's list.
        self.questions.append(question)

    def score(self, answers):
        # 'answers' is the list of the student's choices, one per question,
        # for example [1, 0, 2].
        total = 0
        # zip() pairs each question with the matching answer.
        for question, answer in zip(self.questions, answers):
            if question.check(answer):  # reuse the check() method from Question
                total += 1
        return total