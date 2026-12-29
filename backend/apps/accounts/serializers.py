from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import IntegrityError, transaction
from django.db.models.functions import Lower
from rest_framework import serializers
from rest_framework.exceptions import AuthenticationFailed

from .models import User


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
        username = attrs["identifier"]
        if "@" in username:
            # An unmatched email cannot be a valid username. Still run Django's
            # password check so that a missing account is not a fast failure.
            username = (
                User.objects.alias(email_lower=Lower("email"))
                .filter(email_lower=username.lower())
                .values_list("username", flat=True)
                .first()
            ) or username
        user = authenticate(
            request=self.context["request"],
            username=username,
            password=attrs["password"],
        )
        if user is None:
            raise AuthenticationFailed("Credenciais inválidas.")
        return {"user": user}
