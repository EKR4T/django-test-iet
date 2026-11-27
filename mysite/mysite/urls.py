"""
URL configuration for mysite project.

https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from accounts import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('signup/', views.signup_page, name='signup'),
    path('login/', auth_views.LoginView.as_view(
        template_name='accounts/login.html', redirect_authenticated_user=True,
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('tasks/', include('tasks.urls')),
    path('admin/', admin.site.urls),
]
