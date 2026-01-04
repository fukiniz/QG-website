from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import Avg

# МЫ УБРАЛИ прямой импорт Course, чтобы избежать ошибок циклической зависимости.
# Мы будем использовать строку 'courses.Course' ниже в ManyToManyField.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    dob = models.DateField(null=True, blank=True)
    level = models.CharField(max_length=50, default="Beginner/A1")
    progress = models.IntegerField(default=0) 
    mentor = models.CharField(max_length=100, default="Dana")
    
    # --- СВЯЗЬ С КУРСАМИ ---
    # Используем строку 'courses.Course' вместо прямого импорта модели.
    enrolled_courses = models.ManyToManyField('courses.Course', blank=True, related_name='enrolled_profiles')

    def __str__(self):
        return f"Profile of {self.user.username}"

    # --- ДИНАМИЧЕСКИЙ ПРОГРЕСС ---
    def get_progress_percentage(self):
        """Считает прогресс как (завершенные уроки / всего уроков) * 100"""
        # Убедимся, что у юзера есть уроки через related_name='lessons' в модели Lesson
        total_lessons = self.user.lessons.count()
        if total_lessons == 0:
            return 0
        completed_lessons = self.user.lessons.filter(is_completed=True).count()
        return round((completed_lessons / total_lessons) * 100)

    def get_average_score(self):
        avg = self.user.quizzes.aggregate(Avg('score'))['score__avg']
        return round(avg) if avg else 0

class QuizResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quizzes')
    quiz_name = models.CharField(max_length=100)
    score = models.IntegerField()
    date_completed = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_completed']

    def __str__(self):
        return f"{self.quiz_name}: {self.score}% ({self.user.username})"

# --- СИГНАЛЫ (Автоматическое создание профиля) ---

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    # Если создан новый пользователь, создаем ему пустой профиль
    if created:
        Profile.objects.get_or_create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    # При каждом сохранении пользователя сохраняем и его профиль
    if hasattr(instance, 'profile'):
        instance.profile.save()