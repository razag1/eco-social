from rest_framework import serializers

from apps.accounts.serializers import PublicUserSerializer

from .models import Post


class ContentSerializer(serializers.Serializer):
    content = serializers.CharField(max_length=280, trim_whitespace=False)

    def validate_content(self, value):
        if not isinstance(self.initial_data["content"], str) or not value.strip():
            raise serializers.ValidationError(
                "Informe texto com pelo menos um caractere visível."
            )
        return value

    def validate(self, attrs):
        if set(self.initial_data) != {"content"}:
            raise serializers.ValidationError("Envie somente content.")
        return attrs


class PostSerializer(serializers.ModelSerializer):
    author = PublicUserSerializer(read_only=True)
    like_count = serializers.IntegerField(read_only=True)
    comment_count = serializers.IntegerField(read_only=True)
    liked_by_me = serializers.BooleanField(read_only=True)

    class Meta:
        model = Post
        fields = (
            "id",
            "author",
            "content",
            "created_at",
            "edited_at",
            "like_count",
            "comment_count",
            "liked_by_me",
        )
