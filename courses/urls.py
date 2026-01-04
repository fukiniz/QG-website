from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('catalog/', views.catalog, name='catalog'),
    path('feedback/', views.feedback, name='feedback'),
    path('course/<int:course_id>/', views.course_detail, name='course_detail'),
    path('payment/<int:course_id>/', views.payment_view, name='payment'),
    path('my-courses/', views.index, name='courses_list'),
]