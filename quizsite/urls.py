from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "QuizUp Admin"
admin.site.site_title = "QuizUp Admin"
admin.site.index_title = "Manage quizzes, questions and results"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("quiz.urls")),
]
