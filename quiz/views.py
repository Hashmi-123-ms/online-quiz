from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count, Max
from django.shortcuts import get_object_or_404, redirect, render

from .forms import RegisterForm
from .models import Answer, Choice, Quiz, Result


def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f"Welcome, {user.username}! Your account is ready.")
        return redirect("home")
    return render(request, "registration/register.html", {"form": form})


@login_required
def home(request):
    quizzes = Quiz.objects.filter(is_published=True).annotate(num_q=Count("questions"))
    best = {
        r["quiz"]: r["best"]
        for r in request.user.results.values("quiz").annotate(best=Max("score"))
    }
    for q in quizzes:
        q.best_score = best.get(q.id)
    stats = request.user.results.aggregate(attempts=Count("id"), avg=Avg("score"))
    return render(request, "quiz/home.html", {"quizzes": quizzes, "stats": stats})


@login_required
def take_quiz(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk, is_published=True)
    questions = quiz.questions.prefetch_related("choices")
    if not questions.exists():
        messages.info(request, "This quiz has no questions yet.")
        return redirect("home")

    if request.method == "POST":
        result = Result.objects.create(user=request.user, quiz=quiz, total=questions.count())
        score = 0
        for question in questions:
            choice_id = request.POST.get(f"q{question.id}")
            selected = None
            if choice_id:
                selected = Choice.objects.filter(pk=choice_id, question=question).first()
            Answer.objects.create(result=result, question=question, selected=selected)
            if selected and selected.is_correct:
                score += 1
        result.score = score
        result.save()
        return redirect("result", pk=result.pk)

    return render(request, "quiz/take_quiz.html", {"quiz": quiz, "questions": questions})


@login_required
def result_detail(request, pk):
    result = get_object_or_404(Result, pk=pk, user=request.user)
    answers = result.answers.select_related("question", "selected").prefetch_related(
        "question__choices"
    )
    return render(request, "quiz/result.html", {"result": result, "answers": answers})


@login_required
def history(request):
    results = request.user.results.select_related("quiz")
    return render(request, "quiz/history.html", {"results": results})
