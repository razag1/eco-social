from io import BytesIO

from django.contrib.auth import authenticate, get_user_model
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError, transaction
from django.test import SimpleTestCase, TestCase
from PIL import Image

from .models import User


def user_data(**changes):
    return {
        "username": "Eco_01",
        "email": "Pessoa@Example.COM",
        "display_name": "Pessoa",
        **changes,
    }


def image_bytes(format_name):
    buffer = BytesIO()
    Image.new("RGB", (2, 2)).save(buffer, format=format_name)
    return buffer.getvalue()


class UserValidationTests(SimpleTestCase):
    def test_configured_user_and_required_fields(self):
        self.assertIs(get_user_model(), User)
        self.assertEqual(User.REQUIRED_FIELDS, ["email", "display_name"])

    def test_valid_boundaries_and_normalization(self):
        for username, expected in (
            ("Ａb1", "ab1"),
            (" Árvore_2 ", "árvore_2"),
            ("a" * 30, "a" * 30),
        ):
            with self.subTest(username=username):
                user = User(
                    **user_data(username=username, display_name="a" * 50, bio="b" * 160)
                )
                user.set_unusable_password()
                user.full_clean(validate_unique=False, validate_constraints=False)
                self.assertEqual(user.username, expected)
                self.assertEqual(user.email, "pessoa@example.com")
                self.assertFalse(user.avatar)

    def test_invalid_fields(self):
        invalid = {
            "username": ["", "  ", "ab", "a" * 31, "ab c", "a.b", "a-b", "a@b", "a+b"],
            "email": ["", None, "   ", "invalido"],
            "display_name": ["", " \t ", None, "a" * 51],
            "bio": ["b" * 161],
        }
        for field, values in invalid.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    user = User(**user_data(**{field: value}))
                    user.set_unusable_password()
                    with self.assertRaises(ValidationError) as error:
                        user.clean_fields()
                    self.assertIn(field, error.exception.message_dict)

    def test_valid_avatar_formats(self):
        for ext, fmt in (("jpg", "JPEG"), ("png", "PNG"), ("webp", "WEBP")):
            with self.subTest(fmt=fmt):
                avatar = SimpleUploadedFile(f"photo.{ext}", image_bytes(fmt))
                user = User(**user_data(avatar=avatar))
                user.set_unusable_password()
                user.clean_fields()
                self.assertEqual(avatar.tell(), 0)

    def test_avatar_content_extension_and_size(self):
        for filename, content in (
            ("photo.png", b"not an image"),
            ("photo.jpg", image_bytes("PNG")),
            ("photo.jpg", image_bytes("JPEG")[:-5]),
            ("photo.gif", image_bytes("GIF")),
            ("photo.png", image_bytes("PNG") + bytes(2 * 1024 * 1024)),
        ):
            with self.subTest(filename=filename, size=len(content)):
                avatar = SimpleUploadedFile(
                    filename, content, content_type="image/png"
                )
                user = User(**user_data(avatar=avatar))
                user.set_unusable_password()
                with self.assertRaises(ValidationError) as error:
                    user.clean_fields()
                self.assertIn("avatar", error.exception.message_dict)


class UserPersistenceTests(TestCase):
    def test_create_user_and_authenticate(self):
        password = "Rios!e-Nuvens_82"
        user = User.objects.create_user(**user_data(), password=password)
        user.refresh_from_db()
        self.assertEqual(user.username, "eco_01")
        self.assertEqual(user.email, "pessoa@example.com")
        self.assertEqual(user.bio, "")
        self.assertFalse(user.avatar)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertNotEqual(user.password, password)
        self.assertTrue(user.check_password(password))
        self.assertEqual(authenticate(username="ECO_01", password=password), user)
        self.assertIsNone(authenticate(username="eco_01", password="incorrect"))

    def test_create_superuser(self):
        user = User.objects.create_superuser(**user_data(), password="Nuvens!e-Rios_74")
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)
        self.assertEqual(user.username, "eco_01")

    def test_manager_rejects_missing_fields_and_invalid_values(self):
        for create in (User.objects.create_user, User.objects.create_superuser):
            for field in ("email", "display_name"):
                with self.subTest(manager=create.__name__, field=field):
                    data = user_data()
                    del data[field]
                    with self.assertRaises(ValidationError) as error:
                        create(**data)
                    self.assertIn(field, error.exception.message_dict)
        with self.assertRaises(ValidationError):
            User.objects.create_user(**user_data(username="x"))
        with self.assertRaises(ValidationError):
            User.objects.create_user(**user_data(password="short"))
        self.assertFalse(User.objects.exists())

    def test_full_clean_detects_duplicate_email(self):
        User.objects.create_user(**user_data())
        user = User(**user_data(username="outro", email="PESSOA@example.com"))
        user.set_unusable_password()
        with self.assertRaises(ValidationError):
            user.full_clean()

    def test_username_and_email_duplicates(self):
        User.objects.create_user(**user_data())
        for changes in (
            {"username": "ECO_01", "email": "outro@example.com"},
            {"username": "outro", "email": "PESSOA@example.com"},
        ):
            with self.subTest(changes=changes):
                with self.assertRaises(IntegrityError), transaction.atomic():
                    User.objects.create_user(**user_data(**changes))

    def test_constraints_even_when_bypassing_save(self):
        User.objects.create_user(**user_data())
        other = User.objects.create_user(
            **user_data(username="outro", email="outro@example.com")
        )
        for changes in (
            {"username": "ECO_01"},
            {"username": "x"},
            {"username": "abc.123"},
            {"email": "PESSOA@EXAMPLE.COM"},
            {"email": ""},
            {"display_name": "  "},
        ):
            with self.subTest(changes=changes):
                with self.assertRaises(IntegrityError), transaction.atomic():
                    User.objects.filter(pk=other.pk).update(**changes)

    def test_partial_save_and_unusable_password(self):
        user = User.objects.create_user(**user_data())
        self.assertFalse(user.has_usable_password())
        user.display_name = "  Outro nome  "
        user.email = ""
        user.save(update_fields=["display_name"])
        user.refresh_from_db()
        self.assertEqual(user.display_name, "Outro nome")
        self.assertEqual(user.email, "pessoa@example.com")
