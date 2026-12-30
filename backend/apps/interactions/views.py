from django.db import transaction
from django.utils import timezone
from django.views.decorators.cache import never_cache
from rest_framework.decorators import api_view
from rest_framework.exceptions import PermissionDenied
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response

from apps.posts.models import Post
from apps.posts.serializers import ContentSerializer
from config.pagination import page

from .models import Comment, Like
from .serializers import CommentSerializer


def get_post(pk, *, lock):
    posts = Post.objects.filter(author__is_active=True)
    if lock:
        # Serialize child creation with cascade deletion of the parent.
        posts = posts.select_for_update(of=("self",))
    return get_object_or_404(posts, pk=pk)


@never_cache
@api_view(["PUT", "DELETE"])
@transaction.atomic
def like(request, pk):
    post = get_post(pk, lock=True)
    if request.method == "PUT":
        Like.objects.get_or_create(user=request.user, post=post)
    else:
        Like.objects.filter(user=request.user, post=post).delete()
    return Response(status=204)


@never_cache
@api_view(["GET", "POST"])
def comments(request, pk):
    if request.method == "POST":
        data = ContentSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        with transaction.atomic():
            post = get_post(pk, lock=True)
            comment = Comment.objects.create(
                post=post, author=request.user, **data.validated_data
            )
        return Response(CommentSerializer(comment).data, status=201)
    post = get_post(pk, lock=False)
    return page(
        request,
        post.comments.select_related("author"),
        lambda rows: CommentSerializer(rows, many=True).data,
        newest_first=False,
    )


@never_cache
@api_view(["PATCH", "DELETE"])
@transaction.atomic
def comment_detail(request, pk):
    comment = get_object_or_404(
        Comment.objects.select_related("author", "post").select_for_update(
            of=("self",)
        ),
        pk=pk,
        post__author__is_active=True,
    )
    own = comment.author_id == request.user.pk
    if request.method == "DELETE":
        if not (
            own
            or comment.post.author_id == request.user.pk
            or request.user.has_perm("interactions.delete_comment")
        ):
            raise PermissionDenied()
        comment.delete()
        return Response(status=204)
    if not own:
        raise PermissionDenied()
    data = ContentSerializer(data=request.data)
    data.is_valid(raise_exception=True)
    comment.content = data.validated_data["content"]
    comment.edited_at = timezone.now()
    comment.save(update_fields=["content", "edited_at"])
    return Response(CommentSerializer(comment).data)
