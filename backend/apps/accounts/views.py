from django.db import transaction
from django.views.decorators.cache import never_cache
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, parser_classes, permission_classes
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import User
from .serializers import (
    AvatarSerializer,
    ChangePasswordSerializer,
    LoginSerializer,
    ProfileSerializer,
    RegisterSerializer,
    UserSerializer,
)


@never_cache
@api_view(["POST"])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)


@never_cache
@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    serializer = LoginSerializer(data=request.data, context={"request": request})
    with transaction.atomic():
        serializer.is_valid(raise_exception=True)
        token, _ = Token.objects.get_or_create(user=serializer.validated_data["user"])
    return Response({"token": token.key})


@never_cache
@api_view(["POST"])
def logout(request):
    request.auth.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


def locked_owner(request):
    user = (
        User.objects.select_for_update()
        .filter(pk=request.user.pk, is_active=True)
        .first()
    )
    if (
        user is None
        or not Token.objects.select_for_update()
        .filter(pk=request.auth.pk, user=user)
        .exists()
    ):
        raise AuthenticationFailed("Token inválido.")
    return user


@never_cache
@api_view(["GET", "PATCH"])
def me(request):
    if request.method == "GET":
        return Response(UserSerializer(request.user).data)
    data = request.data
    with transaction.atomic():
        user = locked_owner(request)
        serializer = ProfileSerializer(user, data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
    return Response(UserSerializer(user).data)


@never_cache
@api_view(["PATCH", "DELETE"])
@parser_classes([MultiPartParser])
def avatar(request):
    upload = None
    if request.method == "PATCH":
        serializer = AvatarSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        upload = serializer.validated_data["avatar"]

    new_file = None
    try:
        with transaction.atomic():
            user = locked_owner(request)
            previous = user.avatar
            user.avatar = upload
            if upload:
                new_file = user.avatar
            user.save(update_fields=["avatar"])
            if previous:
                transaction.on_commit(
                    lambda: previous.storage.delete(previous.name), robust=True
                )
    except Exception:
        # Storage writes are not rolled back by PostgreSQL.
        if new_file and new_file._committed:
            new_file.storage.delete(new_file.name)
        raise

    if not upload:
        return Response(status=status.HTTP_204_NO_CONTENT)
    return Response(UserSerializer(user).data)


@never_cache
@api_view(["POST"])
def change_password(request):
    data = request.data
    with transaction.atomic():
        user = locked_owner(request)
        serializer = ChangePasswordSerializer(user, data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        request.auth.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
