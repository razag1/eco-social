from io import BytesIO
from pathlib import Path
from uuid import uuid4

from django.contrib.auth import authenticate
from django.contrib.auth.hashers import check_password
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.core.files.base import ContentFile
from django.db import IntegrityError, transaction
from django.db.models.functions import Lower
from PIL import Image, ImageOps
from rest_framework import serializers
from rest_framework.exceptions import AuthenticationFailed

from .models import User
from .validators import AVATAR_FORMATS, validate_avatar


class PublicUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "display_name", "avatar")
        read_only_fields = fields


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "email", "display_name", "bio", "avatar")
        read_only_fields = fields


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=30)
    email = serializers.EmailField(max_length=254)
    display_name = serializers.CharField(max_length=50)
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    def create(self, validated_data):
        try:
            with transaction.atomic():
                return User.objects.create_user(**validated_data)
        except DjangoValidationError as exc:
            errors = getattr(exc, "message_dict", None) or {"password": exc.messages}
            raise serializers.ValidationError(errors) from exc
        except IntegrityError as exc:
            # The database also handles concurrent registrations.
            constraint = getattr(
                getattr(exc.__cause__, "diag", None), "constraint_name", None
            )
            if constraint not in {
                "accounts_user_username_key",
                "accounts_email_ci_unique",
            }:
                raise
            raise serializers.ValidationError(
                {"detail": "Nome de usuário ou e-mail já cadastrado."}
            ) from exc


class LoginSerializer(serializers.Serializer):
    identifier = serializers.CharField(max_length=254)
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate(self, attrs):
        identifier = attrs["identifier"]
        # ModelBackend can save an upgraded hash while authenticating.
        users = User.objects.select_for_update()
        if "@" in identifier:
            users = users.alias(email_lower=Lower("email")).filter(
                email_lower=identifier.lower()
            )
        else:
            users = users.filter(username=User.normalize_username(identifier))
        locked = users.first()
        if locked is None:
            # Match Django's password hashing cost for unknown accounts.
            User().set_password(attrs["password"])
            raise AuthenticationFailed("Credenciais inválidas.")
        user = authenticate(
            request=self.context["request"],
            username=locked.username,
            password=attrs["password"],
        )
        if (
            user is None
            or user.pk != locked.pk
            or User.objects.filter(pk=locked.pk, is_active=True)
            .values_list("password", flat=True)
            .first()
            != user.password
        ):
            raise AuthenticationFailed("Credenciais inválidas.")
        return {"user": user}


class ChangePasswordSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True, trim_whitespace=False)
    new_password = serializers.CharField(write_only=True, trim_whitespace=False)
    new_password_confirm = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate(self, attrs):
        current = attrs["current_password"]
        new = attrs["new_password"]
        # Check without a hash upgrade until all validation has passed.
        if not check_password(current, self.instance.password):
            raise serializers.ValidationError(
                {"current_password": "Senha atual incorreta."}
            )
        if new != attrs["new_password_confirm"]:
            raise serializers.ValidationError(
                {"new_password_confirm": "As senhas não coincidem."}
            )
        if new == current:
            raise serializers.ValidationError(
                {"new_password": "Escolha uma senha diferente da atual."}
            )
        try:
            validate_password(new, user=self.instance)
        except DjangoValidationError as exc:
            raise serializers.ValidationError({"new_password": exc.messages}) from exc
        return attrs

    def update(self, instance, validated_data):
        instance.set_password(validated_data["new_password"])
        instance.save(update_fields=["password"])
        return instance


class ProfileSerializer(serializers.Serializer):
    display_name = serializers.CharField(max_length=50, required=False)
    bio = serializers.CharField(max_length=160, allow_blank=True, required=False)

    def validate(self, attrs):
        if not attrs or set(self.initial_data) - self.fields.keys():
            raise serializers.ValidationError("Envie somente display_name e/ou bio.")
        if any(not isinstance(value, str) for value in self.initial_data.values()):
            raise serializers.ValidationError("Os campos do perfil devem ser texto.")
        return attrs

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save(update_fields=list(validated_data))
        return instance


class AvatarSerializer(serializers.Serializer):
    avatar = serializers.FileField(validators=[validate_avatar])

    def validate(self, attrs):
        if (
            set(self.initial_data) != {"avatar"}
            or len(self.initial_data.getlist("avatar")) != 1
        ):
            raise serializers.ValidationError("Envie uma única foto.")
        return attrs

    def validate_avatar(self, value):
        suffix = Path(value.name).suffix.lower()
        fmt = AVATAR_FORMATS[suffix]
        if value.content_type != Image.MIME[fmt]:
            raise serializers.ValidationError(
                "O tipo informado não corresponde à imagem."
            )
        # Re-encode pixels to discard metadata, trailing bytes and the original filename.
        output = BytesIO()
        with Image.open(value, formats=[fmt]) as image:
            image.thumbnail((512, 512))
            photo = ImageOps.exif_transpose(image).convert(
                "RGB" if fmt == "JPEG" else "RGBA"
            )
            photo.info.clear()
            photo.save(output, format=fmt)
        return ContentFile(output.getvalue(), name=f"{uuid4().hex}{suffix}")
