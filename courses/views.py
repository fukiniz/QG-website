from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Avg
from .models import Course, Review
from django.contrib.auth.decorators import login_required 
from django.contrib import messages

# 1. Главная страница
def index(request):
    return render(request, 'courses/index.html')

# 2. Страница "О нас"
def about(request):
    return render(request, 'courses/about.html') 

# 3. Каталог курсов
def catalog(request):
    courses = Course.objects.all()
    return render(request, 'courses/catalog.html', {'courses': courses})

# 4. ОБРАТНАЯ СВЯЗЬ (Общая страница со всех курсов)
def feedback(request):
    # Собираем все отзывы (и общие, и привязанные к курсам)
    all_reviews = Review.objects.all().order_by('-created_at')
    total_reviews = all_reviews.count()

    # Считаем средний балл по всей платформе
    average_rating = all_reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    average_rating = round(float(average_rating), 1)

    # Считаем количество отзывов по каждой звезде для прогресс-баров (от 1 до 5)
    distribution = {i: all_reviews.filter(rating=i).count() for i in range(1, 6)}

    # Если пользователь отправляет отзыв прямо со страницы Feedback
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, "Please log in to leave a review.")
            return redirect('login')
            
        rating = request.POST.get('rating')
        review_content = request.POST.get('review')

        if review_content:
            Review.objects.create(
                user=request.user,
                course=None,  # Это общий отзыв о платформе
                rating=rating if rating else 5,
                review_text=review_content
            )
            messages.success(request, "Thank you for your feedback!")
            return redirect('feedback')

    return render(request, 'courses/feedback.html', {
        'reviews': all_reviews,
        'total_reviews': total_reviews,
        'average_rating': average_rating,
        'dist': distribution,  # Передаем словарь с количеством звезд
    })

# 5. ДЕТАЛИ КУРСА (Отзывы только по конкретному курсу)
@login_required 
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    # Если пришел POST-запрос (отправка отзыва к курсу)
    if request.method == 'POST':
        rating = request.POST.get('rating')
        review_content = request.POST.get('review') 

        if review_content:
            Review.objects.create(
                course=course,
                user=request.user,
                rating=rating if rating else 5,
                review_text=review_content
            )
            messages.success(request, "Your review has been posted!")
            return redirect('course_detail', course_id=course.id)

    # Получаем отзывы только для этого курса
    reviews = course.reviews.all().order_by('-created_at')
    total_reviews = reviews.count()

    # Считаем средний балл курса
    average_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    average_rating = round(float(average_rating), 1)

    # Распределение звезд в процентах для прогресс-баров курса
    distribution = {5: 0, 4: 0, 3: 0, 2: 0, 1: 0}
    if total_reviews > 0:
        for star in range(1, 6):
            count = reviews.filter(rating=star).count()
            distribution[star] = (count / total_reviews) * 100

    return render(request, 'courses/materials.html', {
        'course': course, 
        'reviews': reviews,
        'total_reviews': total_reviews,
        'average_rating': average_rating,
        'dist': distribution,
    })

# 6. Оплата
def payment_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'courses/payment.html', {'course': course})