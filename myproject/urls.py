from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home
    path('', views.home, name="home"),

    # Pages (HTML)
    path('login/', views.login_page, name="login_page"),
    path('register/', views.register_page, name="register_page"),

    # Form submission (IMPORTANT)
    path('do-login/', views.user_login, name="login"),
    path('do-register/', views.register, name="register"),

    # API (optional – ignore if not using JS)
    path('api/login/', views.login_api),
    path('api/register/', views.register_api),
]