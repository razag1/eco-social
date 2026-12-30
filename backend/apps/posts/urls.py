from django.urls import path

from . import views

app_name = "posts"
urlpatterns = [
    path("posts/", views.create_post, name="create"),
    path("posts/<int:pk>/", views.detail, name="detail"),
    path("users/<int:pk>/posts/", views.profile_posts, name="profile"),
]
