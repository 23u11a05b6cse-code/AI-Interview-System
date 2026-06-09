from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/job-descriptions/', views.job_descriptions, name='job_descriptions'),
    path('dashboard/matches/', views.matches, name='matches'),
    path('dashboard/apply/<int:match_id>/', views.apply_job, name='apply_job'),
    path('dashboard/resumes/', views.resumes, name='resumes'),
    path('dashboard/interviews/', views.interviews, name='interviews'),
    path('dashboard/settings/', views.settings, name='settings'),
    path('logout/', views.logout_view, name='logout'),
    path('admin-login/', views.admin_login_view, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
