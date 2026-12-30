from django.urls import path

from . import views

app_name = "accounts"
urlpatterns = [
    path("auth/register/", views.register, name="register"),
    path("auth/login/", views.login, name="login"),
    path("auth/change-password/", views.change_password, name="change-password"),
    path("auth/logout/", views.logout, name="logout"),
    path("users/me/avatar/", views.avatar, name="avatar"),
    path("users/me/", views.me, name="me"),
]
