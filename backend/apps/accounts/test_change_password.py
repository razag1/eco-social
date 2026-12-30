from unittest.mock import patch

from django.contrib.auth.hashers import PBKDF2PasswordHasher, identify_hasher
from django.test import override_settings
from django.urls import reverse
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import User


class ChangePasswordTests(APITestCase):
    url = "/api/v1/auth/change-password/"
    current = " Rio_64!Nuvens "
    new = " Horizonte!74-Lago "

    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user(
            username="viajante_eco",
            email="viajante@example.com",
            display_name="Alex",
            bio="Viagens",
            avatar="avatars/perfil.png",
            password=cls.current,
        )
        cls.token = Token.objects.create(user=cls.owner)

    def setUp(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
        self.data = {
            "current_password": self.current,
            "new_password": self.new,
            "new_password_confirm": self.new,
        }

    def change(self, **changes):
        return self.client.post(self.url, self.data | changes, format="json")

    def assert_unchanged(self):
        old_hash = self.owner.password
        self.owner.refresh_from_db()
        self.assertEqual(self.owner.password, old_hash)
        self.assertTrue(
            Token.objects.filter(user=self.owner, key=self.token.key).exists()
        )

    def assert_rejected(self, field, **changes):
        response = self.change(**changes)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(set(response.json()), {field})
        self.assert_unchanged()
        self.assertEqual(self.client.get(reverse("accounts:me")).status_code, 200)

    def test_missing_or_invalid_token(self):
        for header in ("", "Token invalid"):
            self.client.credentials(HTTP_AUTHORIZATION=header)
            self.assertEqual(self.change().status_code, 401)
            self.assert_unchanged()

    def test_all_three_fields_required(self):
        for field in self.data:
            data = self.data.copy()
            del data[field]
            response = self.client.post(self.url, data, format="json")
            self.assertEqual(response.status_code, 400)
            self.assertIn(field, response.json())
            self.assert_unchanged()

    def test_wrong_current_password(self):
        self.assert_rejected("current_password", current_password=self.current.strip())

    def test_mismatched_confirmation(self):
        self.assert_rejected(
            "new_password_confirm", new_password_confirm=self.new.strip()
        )

    def test_weak_password(self):
        self.assert_rejected(
            "new_password", new_password="short", new_password_confirm="short"
        )

    def test_password_similar_to_username(self):
        name = self.owner.username
        self.assert_rejected(
            "new_password", new_password=name, new_password_confirm=name
        )

    def test_reusing_current_password(self):
        self.assert_rejected(
            "new_password", new_password=self.current, new_password_confirm=self.current
        )

    def test_success_changes_only_password(self):
        before = User.objects.values().get(pk=self.owner.pk)
        response = self.change()
        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.content, b"")
        self.assertIn("no-store", response["Cache-Control"])
        after = User.objects.values().get(pk=self.owner.pk)
        self.assertNotEqual(before.pop("password"), after.pop("password"))
        self.assertEqual(before, after)
        self.owner.refresh_from_db()
        self.assertNotEqual(self.owner.password, self.new)
        self.assertTrue(self.owner.check_password(self.new))

    def test_token_revoked_and_login_requires_new_password(self):
        self.assertEqual(self.change().status_code, 204)
        self.assertFalse(Token.objects.filter(user=self.owner).exists())
        self.assertEqual(self.client.get(reverse("accounts:me")).status_code, 401)
        self.assertEqual(self.change().status_code, 401)
        self.client.credentials()
        login = reverse("accounts:login")
        data = {"identifier": self.owner.email, "password": self.current}
        self.assertEqual(self.client.post(login, data, format="json").status_code, 401)
        data["password"] = self.new
        response = self.client.post(login, data, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertNotEqual(response.data["token"], self.token.key)

    def test_body_cannot_select_another_account_or_edit_profile(self):
        other = User.objects.create_user(
            username="outra",
            email="outra@example.com",
            display_name="Outra",
            password=self.current,
        )
        other_token = Token.objects.create(user=other)
        response = self.change(
            user_id=other.pk, id=other.pk, email=other.email, display_name="Mudou"
        )
        self.assertEqual(response.status_code, 204)
        self.owner.refresh_from_db()
        self.assertTrue(self.owner.check_password(self.new))
        self.assertEqual(self.owner.display_name, "Alex")
        self.assertEqual(self.owner.email, "viajante@example.com")
        other.refresh_from_db()
        self.assertTrue(other.check_password(self.current))
        self.assertTrue(Token.objects.filter(user=other, key=other_token.key).exists())

    def test_error_does_not_echo_secrets(self):
        response = self.change(current_password="wrong-current-input")
        self.assertEqual(response.status_code, 400)
        for value in (
            "wrong-current-input",
            self.current,
            self.new,
            self.owner.password,
            self.token.key,
        ):
            self.assertNotIn(value, response.content.decode())

    @override_settings(DEBUG=True)
    def test_revocation_failure_rolls_back_password(self):
        with (
            patch.object(Token, "delete", side_effect=RuntimeError(self.new)),
            self.assertLogs(level="ERROR") as logs,
        ):
            response = self.change()
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json(), {"detail": "Erro interno."})
        self.assertIn("no-store", response["Cache-Control"])
        for secret in (self.current, self.new, self.owner.password, self.token.key):
            self.assertNotIn(secret, response.content.decode())
            self.assertNotIn(secret, str(logs.output))
        self.assert_unchanged()

    def test_legacy_hash_is_upgraded_after_row_lock(self):
        from django.db import connection
        from django.test.utils import CaptureQueriesContext

        hasher = PBKDF2PasswordHasher()
        old = hasher.encode(
            self.current, hasher.salt(), iterations=hasher.iterations - 1
        )
        User.objects.filter(pk=self.owner.pk).update(password=old)
        with CaptureQueriesContext(connection) as queries:
            response = self.client.post(
                reverse("accounts:login"),
                {"identifier": self.owner.email, "password": self.current},
                format="json",
            )
        self.assertEqual(response.status_code, 200)
        sql = [q["sql"] for q in queries if "accounts_user" in q["sql"]]
        lock = next(i for i, q in enumerate(sql) if "FOR UPDATE" in q)
        update = next(i for i, q in enumerate(sql) if q.startswith("UPDATE"))
        self.assertLess(lock, update)
        self.owner.refresh_from_db()
        self.assertFalse(
            identify_hasher(self.owner.password).must_update(self.owner.password)
        )
        self.assertTrue(self.owner.check_password(self.current))

    def test_stale_login_cannot_issue_token_after_change(self):
        stale = User.objects.get(pk=self.owner.pk)
        self.assertEqual(self.change().status_code, 204)
        with patch("apps.accounts.serializers.authenticate", return_value=stale):
            response = self.client.post(
                reverse("accounts:login"),
                {"identifier": stale.username, "password": self.current},
                format="json",
            )
        self.assertEqual(response.status_code, 401)
        self.assertFalse(Token.objects.filter(user=self.owner).exists())
