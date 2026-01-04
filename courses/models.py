from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название курса")
    description = models.TextField(verbose_name="Описание")
    duration = models.CharField(max_length=50, verbose_name="Длительность")
    age_range = models.CharField(max_length=50, verbose_name="Возраст")
    level = models.CharField(max_length=50, verbose_name="Уровень")
    price = models.IntegerField(verbose_name="Цена (только цифры)")
    students = models.ManyToManyField(User, related_name='enrolled_courses', blank=True, verbose_name="Студенты")
    color_class = models.CharField(
        max_length=20, 
        choices=[
            ('high', 'High (Orange)'),
            ('middle', 'Middle (Blue)'),
            ('super', 'Super (Green)'),
            ('expert', 'Expert (Purple)')
        ],
        default='high',
        verbose_name="Цветовая схема"
    )

    def __str__(self):
        return self.title

class Lesson(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='lessons', null=True, blank=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=255, verbose_name="Название материала/урока")
    lesson_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата занятия")
    is_completed = models.BooleanField(default=False, verbose_name="Завершено")
    teacher = models.CharField(max_length=100, blank=True, verbose_name="Учитель")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.course.title} - {self.title}"

class Review(models.Model):
    # Разрешаем пустой курс для "общих" отзывов
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews', null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='course_reviews')
    rating = models.IntegerField(default=5)
    review_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.user.username} - {self.rating} stars"