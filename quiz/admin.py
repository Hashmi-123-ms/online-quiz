from django.contrib import admin

from .models import Answer, Choice, Question, Quiz, Result


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4
    max_num = 6


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1
    show_change_link = True


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "question_count", "time_limit", "is_published", "created_at")
    list_filter = ("is_published",)
    search_fields = ("title",)
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("text", "quiz", "order")
    list_filter = ("quiz",)
    search_fields = ("text",)
    inlines = [ChoiceInline]


class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 0
    readonly_fields = ("question", "selected")
    can_delete = False


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ("user", "quiz", "score", "total", "percentage", "taken_at")
    list_filter = ("quiz",)
    search_fields = ("user__username",)
    inlines = [AnswerInline]
