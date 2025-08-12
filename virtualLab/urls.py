from django.contrib import admin
from django.urls import path, include
from core import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),

    # Auth using built-in LoginView but with our template
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),

    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('student/dashboard.html', views.student_dashboard, name='student-dashboard'),
    path('staff/dashboard.html', views.staff_dashboard, name='staff-dashboard'),
    path('lab/<int:room_id>/', views.lab_room, name='lab-room'),
]