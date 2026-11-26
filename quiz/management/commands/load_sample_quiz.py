from django.core.management.base import BaseCommand

from quiz.models import Choice, Question, Quiz

PYTHON_QUIZ = [
    ("What is the output of print(type([]))?",
     ["<class 'list'>", "<class 'tuple'>", "<class 'dict'>", "<class 'array'>"], 0),
    ("Which keyword is used to define a function in Python?",
     ["func", "def", "function", "define"], 1),
    ("What does len('Django') return?",
     ["5", "6", "7", "Error"], 1),
    ("Which of these data types is immutable?",
     ["list", "dict", "set", "tuple"], 3),
    ("What is the result of 7 // 2 in Python?",
     ["3.5", "4", "3", "2"], 2),
    ("Which symbol is used to start a comment in Python?",
     ["//", "#", "/*", "--"], 1),
    ("How do you add an item to the end of a list named items?",
     ["items.add(x)", "items.push(x)", "items.append(x)", "items.insert(x)"], 2),
    ("What is the output of bool('')?",
     ["True", "False", "None", "Error"], 1),
    ("Which keyword is used to handle exceptions?",
     ["catch", "except", "handle", "error"], 1),
    ("What does the range(1, 5) produce?",
     ["1, 2, 3, 4, 5", "0, 1, 2, 3, 4", "1, 2, 3, 4", "2, 3, 4, 5"], 2),
]


class Command(BaseCommand):
    help = "Load a sample 10-question Python quiz"

    def handle(self, *args, **options):
        quiz, created = Quiz.objects.get_or_create(
            title="Python Basics",
            defaults={
                "description": "Test your Python fundamentals — data types, operators, "
                               "functions and more. 10 questions.",
                "time_limit": 10,
            },
        )
        if not created:
            self.stdout.write(self.style.WARNING("'Python Basics' quiz already exists."))
            return
        for i, (text, options_, correct) in enumerate(PYTHON_QUIZ, start=1):
            q = Question.objects.create(quiz=quiz, text=text, order=i)
            for j, opt in enumerate(options_):
                Choice.objects.create(question=q, text=opt, is_correct=(j == correct))
        self.stdout.write(self.style.SUCCESS("Loaded 'Python Basics' quiz with 10 questions."))
