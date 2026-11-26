from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Quiz, Result


class QuizFlowTests(TestCase):
    def setUp(self):
        call_command("load_sample_quiz", verbosity=0)
        self.quiz = Quiz.objects.get(title="Python Basics")
        self.user = User.objects.create_user("student", password="pass12345!")

    def test_login_required(self):
        r = self.client.get(reverse("home"))
        self.assertEqual(r.status_code, 302)

    def test_register(self):
        r = self.client.post(reverse("register"), {
            "username": "newbie", "email": "n@example.com",
            "password1": "Str0ngPass!word", "password2": "Str0ngPass!word",
        })
        self.assertRedirects(r, reverse("home"))

    def test_take_quiz_all_correct(self):
        self.client.login(username="student", password="pass12345!")
        self.assertContains(self.client.get(reverse("take_quiz", args=[self.quiz.pk])), "Question 10")
        data = {f"q{q.id}": q.correct_choice.id for q in self.quiz.questions.all()}
        r = self.client.post(reverse("take_quiz", args=[self.quiz.pk]), data)
        result = Result.objects.get()
        self.assertRedirects(r, reverse("result", args=[result.pk]))
        self.assertEqual((result.score, result.total), (10, 10))
        self.assertContains(self.client.get(reverse("result", args=[result.pk])), "100%")

    def test_partial_and_wrong_answers(self):
        self.client.login(username="student", password="pass12345!")
        qs = list(self.quiz.questions.all())
        wrong = qs[1].choices.filter(is_correct=False).first()
        data = {f"q{qs[0].id}": qs[0].correct_choice.id, f"q{qs[1].id}": wrong.id}
        self.client.post(reverse("take_quiz", args=[self.quiz.pk]), data)
        self.assertEqual(Result.objects.get().score, 1)
        self.assertContains(self.client.get(reverse("history")), "1 / 10")

    def test_cannot_view_other_users_result(self):
        other = User.objects.create_user("other", password="pass12345!")
        res = Result.objects.create(user=other, quiz=self.quiz, score=1, total=10)
        self.client.login(username="student", password="pass12345!")
        self.assertEqual(self.client.get(reverse("result", args=[res.pk])).status_code, 404)
