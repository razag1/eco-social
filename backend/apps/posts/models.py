from django.conf import settings
from django.db import models


class Post(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
        db_index=False,
    )
    content = models.CharField(max_length=280)
    created_at = models.DateTimeField(auto_now_add=True)
    edited_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(content__regex=r"\S"), name="post_has_text"
            ),
        ]
        indexes = [
            models.Index(
                fields=["author", "-created_at", "-id"], name="post_author_recent"
            ),
        ]

    def __str__(self):
        return f"Post {self.pk}"
