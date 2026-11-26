# QuizUp – Online Quiz Application (Python Django)

A minimal online quiz website where students log in, attend multiple-choice quizzes,
submit their answers and see their score immediately, with a full answer review.

## Features

- Student **register / login / logout**
- **Quiz list** with question count, time limit and your best score
- **Take quiz** – MCQs with a live progress bar and a countdown timer (auto-submits when time runs out)
- **Instant result** – score, percentage ring, pass/fail, and correct vs. your answer for every question
- **My Results** – history of all attempts
- **Admin panel** – add quizzes, questions and options; view every student's results
- Sample **10-question Python quiz** loaded with one command

## Tech stack

Python 3 · Django · SQLite · HTML/CSS/JavaScript (no frameworks)

## Project structure

```
online-quiz-app/
├── manage.py
├── requirements.txt
├── quizsite/            # project settings & root urls
├── quiz/                # app: models, views, urls, admin, tests
│   └── management/commands/load_sample_quiz.py
├── templates/           # base, login, register, home, take_quiz, result, history
└── static/              # css/style.css, js/quiz.js
```

## Run locally

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 2. Install Django
pip install -r requirements.txt

# 3. Create the database
python manage.py migrate

# 4. Create an admin account
python manage.py createsuperuser

# 5. (Optional) Load the sample 10-question Python quiz
python manage.py load_sample_quiz

# 6. Start the server
python manage.py runserver
```

Open http://127.0.0.1:8000 for the site and http://127.0.0.1:8000/admin for the admin panel.

### Adding your own quiz

1. Log in at `/admin` with your superuser account.
2. **Quizzes → Add quiz** – enter title, description and time limit, then save.
3. **Questions → Add question** – pick the quiz, type the question, fill in the options
   and tick **Is correct** on the right answer.

### Run tests

```bash
python manage.py test quiz
```

## Database models

| Model    | Purpose                                         |
|----------|-------------------------------------------------|
| Quiz     | Title, description, time limit, published flag  |
| Question | Belongs to a quiz                               |
| Choice   | Options for a question; one marked correct      |
| Result   | A student's attempt: score and total            |
| Answer   | The option the student picked for each question |
