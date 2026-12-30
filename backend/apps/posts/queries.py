from django.db.models import Count, Exists, OuterRef
from django.db.models.functions import Coalesce

from apps.interactions.models import Comment, Like

from .models import Post


def visible_posts(user):
    # Count each relation separately to avoid multiplying likes by comments.
    likes = Like.objects.filter(post_id=OuterRef("pk"))
    comments = Comment.objects.filter(post_id=OuterRef("pk"))

    def total(rows):
        return Coalesce(rows.values("post_id").annotate(n=Count("*")).values("n"), 0)

    return (
        Post.objects.filter(author__is_active=True)
        .select_related("author")
        .annotate(
            like_count=total(likes),
            comment_count=total(comments),
            liked_by_me=Exists(likes.filter(user=user)),
        )
    )
