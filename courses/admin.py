from django.contrib import admin
from .models import Course, Lesson, Review

# Позволяет добавлять/редактировать уроки прямо на странице курса
class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1

# Позволяет видеть отзывы прямо на странице курса
class ReviewInline(admin.TabularInline):
    model = Review
    extra = 0 # Чтобы не создавались пустые поля для отзывов автоматически
    readonly_fields = ('user', 'rating', 'review_text', 'created_at') # Только для чтения внутри курса
    can_delete = True

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'level', 'color_class', 'price') 
    list_filter = ('level', 'color_class')
    search_fields = ('title',)
    inlines = [LessonInline, ReviewInline]

# Отдельный раздел для управления отзывами
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'rating', 'created_at')
    list_filter = ('rating', 'course', 'created_at')
    search_fields = ('user__username', 'review_text')
    # Чтобы в админке нельзя было подделать автора отзыва вручную (опционально)
    readonly_fields = ('created_at',)