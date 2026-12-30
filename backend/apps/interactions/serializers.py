from rest_framework import serializers

from apps.accounts.serializers import PublicUserSerializer

from .models import Comment


class CommentSerializer(serializers.ModelSerializer):
    author = PublicUserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ("id", "post_id", "author", "content", "created_at", "edited_at")
