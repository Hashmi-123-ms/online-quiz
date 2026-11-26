from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("quiz/<int:pk>/", views.take_quiz, name="take_quiz"),
    path("result/<int:pk>/", views.result_detail, name="result"),
    path("history/", views.history, name="history"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(redirect_authenticated_user=True), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
