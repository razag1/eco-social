from django.urls import path

from . import views

app_name = "interactions"
urlpatterns = [
    path("posts/<int:pk>/like/", views.like, name="like"),
    path("posts/<int:pk>/comments/", views.comments, name="comments"),
    path("comments/<int:pk>/", views.comment_detail, name="comment"),
]
