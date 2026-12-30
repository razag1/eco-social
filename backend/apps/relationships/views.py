from django.views.decorators.cache import never_cache
from rest_framework.decorators import api_view
from rest_framework.exceptions import ValidationError
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response

from apps.accounts.models import User
from apps.accounts.serializers import PublicUserSerializer
from config.pagination import page

from .models import Follow


@never_cache
@api_view(["PUT", "DELETE"])
def follow(request, pk):
    target = get_object_or_404(User, pk=pk, is_active=True)
    if target == request.user:
        raise ValidationError({"detail": "Não é possível seguir a própria conta."})
    if request.method == "PUT":
        Follow.objects.get_or_create(follower=request.user, following=target)
    else:
        Follow.objects.filter(follower=request.user, following=target).delete()
    return Response(status=204)


@never_cache
@api_view(["GET"])
def connections(request, pk, followers):
    user = get_object_or_404(User, pk=pk, is_active=True)
    if followers:
        edges = user.incoming_follows.filter(follower__is_active=True)
        field = "follower"
    else:
        edges = user.outgoing_follows.filter(following__is_active=True)
        field = "following"

    def serialize(rows):
        return PublicUserSerializer(
            [getattr(row, field) for row in rows], many=True
        ).data

    return page(request, edges.select_related(field), serialize)
