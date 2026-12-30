from unittest.mock import patch

from django.test import override_settings
from django.urls import reverse
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import User


class AccountAPITests(APITestCase):
    register_url = reverse("accounts:register")
    login_url = reverse("accounts:login")
    logout_url = reverse("accounts:logout")
    me_url = reverse("accounts:me")
    data = {
        "username": "Eco_01",
        "email": "Pessoa@Example.COM",
        "display_name": "Pessoa",
        "password": " Rio_64!Nuvens ",
    }
    profile_fields = {"id", "username", "email", "display_name", "bio", "avatar"}

    def register(self, **changes):
        return self.client.post(self.register_url, self.data | changes, format="json")

    def login(self, identifier="eco_01", password=None):
        credentials = {
            "identifier": identifier,
            "password": self.data["password"] if password is None else password,
        }
        return self.client.post(self.login_url, credentials, format="json")

    def test_registration_hashes_password_and_limits_response(self):
        response = self.register(is_staff=True, is_superuser=True)
        self.assertEqual(response.status_code, 201)
        user = User.objects.get()
        self.assertFalse(user.is_staff or user.is_superuser)
        self.assertTrue(user.check_password(self.data["password"]))
        self.assertNotEqual(user.password, self.data["password"])
        self.assertEqual(set(response.json()), self.profile_fields)
        self.assertEqual(response.data["username"], "eco_01")
        self.assertEqual(response.data["email"], "pessoa@example.com")
        self.assertFalse(Token.objects.exists())

    def test_duplicate_username_and_email(self):
        User.objects.create_user(**self.data)
        for changes in (
            {"username": "ECO_01", "email": "other@example.com"},
            {"username": "other", "email": "PESSOA@example.com"},
        ):
            with self.subTest(changes=changes):
                response = self.register(**changes)
                self.assertEqual(response.status_code, 400)
                self.assertEqual(set(response.json()), {"detail"})
        self.assertEqual(User.objects.count(), 1)

    def test_invalid_registration(self):
        for field, value in (
            ("username", "xy"),
            ("username", "nome.invalido"),
            ("email", "invalid"),
            ("display_name", "   "),
            ("display_name", "x" * 51),
            ("password", "short"),
            ("password", "123456789012"),
        ):
            with self.subTest(field=field):
                response = self.register(**{field: value})
                self.assertEqual(response.status_code, 400)
                self.assertIn(field, response.json())
                self.assertNotIn(self.data["password"], response.content.decode())
        self.assertFalse(User.objects.exists())

    def test_missing_fields(self):
        for url in (self.register_url, self.login_url):
            self.assertEqual(self.client.post(url, {}, format="json").status_code, 400)

    def test_login_by_username_and_email_reuses_token(self):
        user = User.objects.create_user(**self.data)
        first = self.login("ECO_01")
        second = self.login("PESSOA@EXAMPLE.COM")
        for response in (first, second):
            self.assertEqual(response.status_code, 200)
            self.assertEqual(set(response.json()), {"token"})
            self.assertIn("no-store", response["Cache-Control"])
            self.assertTrue(
                Token.objects.filter(user=user, key=response.data["token"]).exists()
            )
        self.assertEqual(Token.objects.count(), 1)

    def test_invalid_credentials_are_indistinguishable(self):
        user = User.objects.create_user(**self.data)
        for identifier in ("Eco_01", "unknown", user.email, "missing@example.com"):
            response = self.login(identifier, self.data["password"].strip())
            self.assertEqual(response.status_code, 401)
            self.assertEqual(response.json(), {"detail": "Credenciais inválidas."})
        user.is_active = False
        user.save(update_fields=["is_active"])
        self.assertEqual(self.login().json(), response.json())
        self.assertFalse(Token.objects.exists())

    def test_only_token_authentication_is_accepted(self):
        user = User.objects.create_user(**self.data)
        self.client.force_login(user)
        for header in ("", "Token invalid", "Bearer invalid", "Token"):
            self.client.credentials(HTTP_AUTHORIZATION=header)
            for response in (
                self.client.get(self.me_url),
                self.client.post(self.logout_url),
            ):
                self.assertEqual(response.status_code, 401)
                self.assertEqual(response["WWW-Authenticate"], "Token")
                self.assertEqual(set(response.json()), {"detail"})

    def test_token_identifies_only_its_owner(self):
        self.register()
        self.register(username="other", email="other@example.com")
        token = self.login("other").data["token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        response = self.client.get(self.me_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["username"], "other")
        self.assertEqual(set(response.json()), self.profile_fields)
        self.assertIn("no-store", response["Cache-Control"])
        self.assertNotIn(token, response.content.decode())

    def test_logout_revokes_token_and_next_login_issues_new_key(self):
        self.register()
        key = self.login().data["token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {key}")
        response = self.client.post(self.logout_url)
        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.content, b"")
        self.assertFalse(Token.objects.exists())
        self.assertEqual(self.client.get(self.me_url).status_code, 401)
        self.assertEqual(self.client.post(self.logout_url).status_code, 401)
        self.client.credentials()
        self.assertNotEqual(self.login().data["token"], key)

    def test_inactive_user_cannot_access_profile(self):
        user = User.objects.create_user(**self.data)
        key = self.login().data["token"]
        user.is_active = False
        user.save(update_fields=["is_active"])
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {key}")
        self.assertEqual(self.client.get(self.me_url).status_code, 401)

    def test_request_logs_omit_credentials(self):
        with self.assertLogs("django.request", level="WARNING") as logs:
            self.register()
            key = self.login().data["token"]
            self.login(password="incorrect-secret")
            self.client.credentials(HTTP_AUTHORIZATION=f"Token {key}")
            self.client.post(self.logout_url)
            self.client.get(self.me_url)
        output = "\n".join(logs.output)
        for secret in (key, self.data["password"], "incorrect-secret"):
            self.assertNotIn(secret, output)

    def test_profile_rejects_put_and_logout_requires_post(self):
        self.register()
        key = self.login().data["token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {key}")
        self.assertEqual(self.client.get(self.logout_url).status_code, 405)
        self.assertEqual(
            self.client.put(self.me_url, {}, format="json").status_code, 405
        )
        self.assertEqual(self.client.get(self.me_url).status_code, 200)

    @override_settings(DEBUG=True)
    def test_auth_internal_errors_hide_credentials(self):
        secret = self.data["password"]
        with self.assertLogs(level="ERROR") as logs:
            with patch.object(
                User.objects, "create_user", side_effect=RuntimeError(secret)
            ):
                register = self.register()
            user = User.objects.create_user(**self.data)
            with patch(
                "apps.accounts.serializers.authenticate",
                side_effect=RuntimeError(secret),
            ):
                login = self.login()
        for response in (register, login):
            self.assertEqual(response.status_code, 500)
            self.assertEqual(response.json(), {"detail": "Erro interno."})
            for value in (secret, user.email, user.password):
                self.assertNotIn(value, response.content.decode())
                self.assertNotIn(value, str(logs.output))
        self.assertFalse(Token.objects.exists())
