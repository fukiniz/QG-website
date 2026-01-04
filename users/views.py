from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Profile, QuizResult
from courses.models import Course, Lesson  

# --- РЕГИСТРАЦИЯ И ВХОД ---
def sign_up(request):
    if request.user.is_authenticated:
        return redirect('users:ui')
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').lower().strip()
        password = request.POST.get('password', '')
        if not email or not password:
            messages.error(request, "Please fill in all required fields.")
            return render(request, 'users/registrationn.html')
        if User.objects.filter(username=email).exists():
            messages.error(request, "User with this email already exists.")
            return render(request, 'users/registrationn.html')
        try:
            user = User.objects.create_user(
                username=email, email=email, password=password,
                first_name=first_name, last_name=last_name
            )
            login(request, user)
            messages.success(request, f"Welcome, {user.first_name if user.first_name else email.split('@')[0]}!")
            return redirect('users:ui') 
        except IntegrityError:
            messages.error(request, "Registration error. Please try again.")
            return render(request, 'users/registrationn.html')
    return render(request, 'users/registrationn.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('users:ui')
    if request.method == 'POST':
        email_login = request.POST.get('username', '').lower().strip()
        password_login = request.POST.get('password', '')
        user = authenticate(request, username=email_login, password=password_login)
        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, f"Welcome back!")
                return redirect('users:ui')
        messages.error(request, "Invalid email or password.")
    return render(request, 'users/signup.html')

def logout_view(request):
    logout(request)
    messages.info(request, "You have logged out.")
    return redirect('/') 

# --- ЛИЧНЫЙ КАБИНЕТ ---
@login_required
def ui_elements(request):
    user = request.user
    user_profile, _ = Profile.objects.get_or_create(user=user)
    recent_quizzes = QuizResult.objects.filter(user=user)[:3]
    today = timezone.now().date()
    
    today_lessons = Lesson.objects.filter(user=user, lesson_date__date=today).order_by('lesson_date')
    
    test1 = QuizResult.objects.filter(user=user).first()
    context = {
        'profile': user_profile, 
        'recent_quizzes': recent_quizzes,
        'today_lessons': today_lessons, 
        'test1_score': test1.score if test1 else 0,
        'event_days': list(Lesson.objects.filter(user=user, lesson_date__month=today.month).values_list('lesson_date__day', flat=True)),
    }
    return render(request, 'users/ui.html', context)

@login_required
def update_profile(request):
    if request.method == 'POST':
        user = request.user
        profile = user.profile
        full_name = request.POST.get('name', '').strip()
        if full_name:
            parts = full_name.split(' ', 1)
            user.first_name = parts[0]
            user.last_name = parts[1] if len(parts) > 1 else ""
            user.save()
        profile.gender, profile.dob, profile.level = request.POST.get('gender'), request.POST.get('dob'), request.POST.get('level')
        if 'avatar' in request.FILES: profile.avatar = request.FILES['avatar']
        profile.save()
        messages.success(request, "Profile updated.")
    return redirect('users:ui')

# --- КУРСЫ И ОПЛАТА ---
@login_required
def courses_view(request):
    # Те курсы, где пользователь уже есть в списке студентов
    my_courses = request.user.enrolled_courses.all()
    # Все курсы, кроме тех, где пользователь уже студент
    available_courses = Course.objects.exclude(students=request.user)
    
    context = {
        'my_courses': my_courses,
        'available_courses': available_courses
    }
    return render(request, 'users/courses.html', context)

@login_required
def payment_page(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'users/payment.html', {'course': course})

@login_required
def buy_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.students.add(request.user) 
    messages.success(request, f"Success! {course.title} is now in your courses.")
    return redirect('users:courses')

# --- УДАЛЕНИЕ КУРСА (ОТПИСКА) ---
@login_required
def unenroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    # Удаляем пользователя из списка студентов курса
    course.students.remove(request.user)
    messages.info(request, f"Course '{course.title}' has been removed from your list.")
    return redirect('users:courses')

# --- СТРАНИЦА МАТЕРИАЛОВ (PLAY) ---
@login_required
def course_material_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    lessons = course.lessons.all().order_by('order')
    
    return render(request, 'users/course_material.html', {
        'course': course,
        'lessons': lessons
    })