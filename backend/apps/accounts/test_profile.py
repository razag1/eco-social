from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings
from PIL import Image
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import User


def photo(fmt="PNG", mime=None, suffix=None):
    buffer = BytesIO()
    Image.new("RGB", (600, 300), "green").save(buffer, format=fmt)
    return SimpleUploadedFile(
        "original." + (suffix or fmt.lower()),
        buffer.getvalue(),
        content_type=mime or Image.MIME[fmt],
    )


class ProfileTests(APITestCase):
    me = "/api/v1/users/me/"
    avatar = me + "avatar/"

    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user(
            username="dona",
            display_name="Ana",
            email="ana@example.com",
            bio="Olá",
            password="Vento!12_Rio",
        )
        cls.other = User.objects.create_user(
            username="outra", display_name="Bia", email="bia@example.com"
        )
        cls.key = Token.objects.create(user=cls.owner).key

    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.enterContext(
            override_settings(
                MEDIA_ROOT=directory.name,
                MEDIA_URL="/media/",
                STORAGES={
                    "default": {
                        "BACKEND": "django.core.files.storage.FileSystemStorage"
                    }
                },
            )
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.key}")

    def edit(self, **data):
        return self.client.patch(self.me, data, format="json")

    def upload(self, file, **extra):
        with self.captureOnCommitCallbacks(execute=True):
            return self.client.patch(
                self.avatar, {"avatar": file, **extra}, format="multipart"
            )

    def state(self):
        return User.objects.values().get(pk=self.owner.pk)

    def test_independent_name_and_bio(self):
        self.assertEqual(self.upload(photo()).status_code, 200)
        state = self.state()
        for field, value in (
            ("display_name", "N" * 50),
            ("bio", "B" * 160),
            ("bio", ""),
        ):
            response = self.edit(**{field: value})
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()[field], value)
            state[field] = value
            self.assertEqual(self.state(), state)
            self.assertEqual(self.client.get(self.me).json(), response.json())
            self.assertTrue((self.root / state["avatar"]).exists())

    def test_invalid_profile_or_other_fields_are_rejected_atomically(self):
        before = self.state()
        for data in (
            {},
            {"display_name": "  "},
            {"display_name": "x" * 51},
            {"bio": "x" * 161, "display_name": "Outro"},
            {"bio": None},
            {"bio": 42},
            {"display_name": "X", "id": self.other.pk},
            {"bio": "X", "email": "x@example.com"},
            {"password": "abc"},
            {"avatar": ""},
            {"is_staff": True},
        ):
            self.assertEqual(self.edit(**data).status_code, 400)
            self.assertEqual(self.state(), before)

    def test_avatar_upload_replace_remove(self):
        before = self.state()
        old = None
        for fmt in ("JPEG", "PNG", "WEBP"):
            response = self.upload(photo(fmt))
            self.assertEqual(response.status_code, 200)
            self.owner.refresh_from_db()
            current = Path(self.owner.avatar.path)
            self.assertEqual(
                response.json()["avatar"], "/media/" + self.owner.avatar.name
            )
            self.assertNotIn("original", current.name)
            self.assertEqual(self.client.get(self.me).json(), response.json())
            with Image.open(current) as image:
                self.assertEqual(image.format, fmt)
                self.assertEqual(image.size, (512, 256))
            if old:
                self.assertFalse(old.exists())
            old = current
            self.assertEqual(self.state(), before | {"avatar": self.owner.avatar.name})
        for _ in range(2):
            with self.captureOnCommitCallbacks(execute=True):
                self.assertEqual(self.client.delete(self.avatar).status_code, 204)
            self.assertFalse(old.exists())
            self.assertIsNone(self.client.get(self.me).json()["avatar"])
            self.assertEqual(self.state(), before)

    def test_invalid_file_preserves_previous_photo(self):
        self.assertEqual(self.upload(photo()).status_code, 200)
        before = self.state()
        path = self.root / before["avatar"]
        original = path.read_bytes()
        for file in (
            photo("GIF", mime="image/gif"),
            photo(suffix="jpg"),
            photo(mime="image/jpeg"),
            SimpleUploadedFile("a.png", b"invalid", "image/png"),
            SimpleUploadedFile("a.png", b"x" * (2 * 1024 * 1024 + 1), "image/png"),
            [photo(), photo()],
        ):
            self.assertEqual(self.upload(file).status_code, 400)
            self.assertEqual(self.state(), before)
            self.assertEqual(path.read_bytes(), original)
        self.assertEqual(
            self.client.patch(self.avatar, {}, format="multipart").status_code, 400
        )
        self.assertEqual(
            self.client.patch(
                self.avatar, {"avatar": "url"}, format="json"
            ).status_code,
            415,
        )

    def test_avatar_size_boundary_with_decodable_png(self):
        image = photo().read()
        for size, expected in ((2 * 1024 * 1024, 200), (2 * 1024 * 1024 + 1, 400)):
            upload = SimpleUploadedFile(
                "test.png", image.ljust(size, b"\0"), "image/png"
            )
            response = self.upload(upload)
            self.assertEqual(response.status_code, expected)
            if expected == 400:
                self.assertIn("2 MB", str(response.data["avatar"]))

    def test_only_authenticated_owner_can_write(self):
        self.assertEqual(self.upload(photo()).status_code, 200)
        before = self.state()
        for header in ("", "Token invalid"):
            self.client.credentials(HTTP_AUTHORIZATION=header)
            self.assertEqual(self.edit(bio="X").status_code, 401)
            self.assertEqual(self.upload(photo()).status_code, 401)
            self.assertEqual(self.client.delete(self.avatar).status_code, 401)
        other_key = Token.objects.create(user=self.other).key
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {other_key}")
        self.assertEqual(self.upload(photo(), user_id=self.owner.pk).status_code, 400)
        self.assertEqual(self.edit(bio="Outra").status_code, 200)
        self.assertEqual(self.upload(photo()).status_code, 200)
        self.assertEqual(
            self.client.delete(self.avatar + "?id=" + str(self.owner.pk)).status_code,
            204,
        )
        self.assertEqual(self.state(), before)

    def test_failed_database_write_cleans_new_file(self):
        self.assertEqual(self.upload(photo()).status_code, 200)
        before = self.state()
        save = User.save

        def fail(user, **kwargs):
            save(user, **kwargs)
            raise RuntimeError("rollback")

        with patch.object(User, "save", fail), self.assertLogs(level="ERROR"):
            self.assertEqual(self.upload(photo("JPEG")).status_code, 500)
        self.assertEqual(self.state(), before)
        self.assertEqual(
            list((self.root / "avatars").iterdir()), [self.root / before["avatar"]]
        )
