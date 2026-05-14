from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [
    path('xss-demo/', views.xss_demo_view, name='xss_demo'),
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='security_lab/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
]
