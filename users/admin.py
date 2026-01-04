from django.contrib import admin
from .models import Profile, QuizResult

# Мы НЕ регистрируем здесь Course и Lesson, 
# потому что они уже зарегистрированы в приложении courses/admin.py.
# Если мы сделаем это здесь, Django выдаст ошибку "AlreadyRegistered".

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'level', 'mentor', 'display_progress', 'gender')
    search_fields = ('user__username', 'user__email')
    list_filter = ('level', 'gender')

    def display_progress(self, obj):
        # Метод get_progress_percentage() берется из модели Profile
        return f"{obj.get_progress_percentage()}%"
    display_progress.short_description = 'Dynamic Progress'

@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz_name', 'score', 'date_completed')
    list_filter = ('quiz_name', 'date_completed')
    search_fields = ('user__username', 'quiz_name')