from django.db import transaction
from django.utils import timezone
from django.views.decorators.cache import never_cache
from rest_framework.decorators import api_view
from rest_framework.exceptions import PermissionDenied
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response

from apps.accounts.models import User
from config.pagination import page

from .models import Post
from .queries import visible_posts
from .serializers import ContentSerializer, PostSerializer


@never_cache
@api_view(["POST"])
@transaction.atomic
def create_post(request):
    data = ContentSerializer(data=request.data)
    data.is_valid(raise_exception=True)
    post = Post.objects.create(author=request.user, **data.validated_data)
    return Response(
        PostSerializer(visible_posts(request.user).get(pk=post.pk)).data, status=201
    )


@never_cache
@api_view(["GET", "PATCH", "DELETE"])
def detail(request, pk):
    posts = visible_posts(request.user)
    if request.method in ("GET", "HEAD"):
        return Response(PostSerializer(get_object_or_404(posts, pk=pk)).data)
    with transaction.atomic():
        post = get_object_or_404(posts.select_for_update(of=("self",)), pk=pk)
        if post.author_id != request.user.pk and not (
            request.method == "DELETE" and request.user.has_perm("posts.delete_post")
        ):
            raise PermissionDenied()
        if request.method == "DELETE":
            post.delete()
            return Response(status=204)
        data = ContentSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        post.content = data.validated_data["content"]
        post.edited_at = timezone.now()
        post.save(update_fields=["content", "edited_at"])
        return Response(PostSerializer(post).data)


@never_cache
@api_view(["GET"])
def profile_posts(request, pk):
    user = get_object_or_404(User, pk=pk, is_active=True)
    return page(
        request,
        visible_posts(request.user).filter(author=user),
        lambda rows: PostSerializer(rows, many=True).data,
    )
