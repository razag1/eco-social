from django.views.decorators.cache import never_cache
from rest_framework.decorators import api_view

from apps.posts.queries import visible_posts
from apps.posts.serializers import PostSerializer
from config.pagination import page


@never_cache
@api_view(["GET"])
def feed(request):
    authors = request.user.outgoing_follows.values("following_id")
    posts = visible_posts(request.user).filter(author_id__in=authors)
    return page(request, posts, lambda rows: PostSerializer(rows, many=True).data)
