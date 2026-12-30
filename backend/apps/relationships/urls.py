from django.urls import path

from . import views

app_name = "relationships"
urlpatterns = [
    path("users/<int:pk>/follow/", views.follow, name="follow"),
    path(
        "users/<int:pk>/followers/",
        views.connections,
        {"followers": True},
        name="followers",
    ),
    path(
        "users/<int:pk>/following/",
        views.connections,
        {"followers": False},
        name="following",
    ),
]
