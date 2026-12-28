from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as DjangoUserManager
from django.contrib.auth.password_validation import validate_password
from django.core.validators import RegexValidator
from django.db import models
from django.db.models.functions import Lower

from .validators import validate_avatar

USERNAME_PATTERN = r"\A\w{3,30}\Z"


class UserManager(DjangoUserManager):
    # Django 5.2 shares this step across regular, superuser and async creation.
    def _create_user_object(self, username, email, password, **extra_fields):
        user = super()._create_user_object(username, email, password, **extra_fields)
        if password is not None:
            validate_password(password, user)
        return user

    def get_by_natural_key(self, username):
        return super().get_by_natural_key(self.model.normalize_username(username))

    async def aget_by_natural_key(self, username):
        return await super().aget_by_natural_key(
            self.model.normalize_username(username)
        )


class User(AbstractUser):
    username = models.CharField(
        max_length=30,
        unique=True,
        validators=[
            RegexValidator(
                USERNAME_PATTERN,
                "Use de 3 a 30 caracteres entre letras, números e _.",
            )
        ],
    )
    email = models.EmailField()
    display_name = models.CharField(max_length=50)
    bio = models.CharField(max_length=160, blank=True)
    avatar = models.ImageField(
        upload_to="avatars/", blank=True, validators=[validate_avatar]
    )

    objects = UserManager()
    REQUIRED_FIELDS = ["email", "display_name"]

    class Meta(AbstractUser.Meta):
        constraints = [
            models.CheckConstraint(
                condition=models.Q(
                    username=Lower("username"), username__regex=USERNAME_PATTERN
                ),
                name="accounts_username_valid",
            ),
            models.UniqueConstraint(Lower("email"), name="accounts_email_ci_unique"),
            models.CheckConstraint(
                condition=models.Q(email__regex=r"\S"), name="accounts_email_required"
            ),
            models.CheckConstraint(
                condition=models.Q(display_name__regex=r"\S"),
                name="accounts_display_name_required",
            ),
        ]

    @classmethod
    def normalize_username(cls, username):
        username = super().normalize_username(username)
        return username.strip().lower() if isinstance(username, str) else username

    def clean_fields(self, exclude=None):
        exclude = set(exclude or ())
        if "username" not in exclude:
            self.username = self.normalize_username(self.username)
        if "email" not in exclude and isinstance(self.email, str):
            self.email = self.email.strip().lower()
        if "display_name" not in exclude and isinstance(self.display_name, str):
            self.display_name = self.display_name.strip()
        super().clean_fields(exclude=exclude)

    def save(self, *args, **kwargs):
        # Validate manager and direct saves without querying the DB for uniqueness.
        exclude = self.get_deferred_fields()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None:
            exclude.update(
                f.name for f in self._meta.fields if f.name not in update_fields
            )
        self.clean_fields(exclude=exclude)
        super().save(*args, **kwargs)
