from django.urls import path
from . import views

app_name = 'users' 

urlpatterns = [
    path('signup/', views.sign_up, name='signup'),
    path('login/', views.login_view, name='login'),
    path('ui/', views.ui_elements, name='ui'),
    path('profile/update/', views.update_profile, name='update_profile'),
    path('logout/', views.logout_view, name='logout'),
    path('courses/', views.courses_view, name='courses'), 
    path('payment/<int:course_id>/', views.payment_page, name='payment_page'),
    path('confirm-buy/<int:course_id>/', views.buy_course, name='buy_course'),
    
    # НОВЫЙ ПУТЬ ДЛЯ КНОПКИ PLAY
    path('course/<int:course_id>/material/', views.course_material_view, name='course_material'),

    # ДОПОЛНЯЕМ: ПУТЬ ДЛЯ УДАЛЕНИЯ КУРСА (UNENROLL)
    path('course/<int:course_id>/unenroll/', views.unenroll_course, name='unenroll_course'),
]