from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from apps.accounts.models import User


class SocialTestCase(APITestCase):
    @classmethod
    def setUpTestData(cls):
        for name in ("alice", "bruno", "carol"):
            user = User.objects.create_user(
                username=name, email=f"{name}@example.org", display_name=name.title()
            )
            Token.objects.create(user=user)
            setattr(cls, name, user)

    def setUp(self):
        self.login_as(self.alice)

    def login_as(self, user):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {user.auth_token.key}")

    def send(self, method, path, code, body=None):
        url = path if path.startswith("http") else "/api/v1/" + path
        response = getattr(self.client, method)(url, body, format="json")
        self.assertEqual(response.status_code, code, (method, path, response.data))
        if code == 204:
            self.assertEqual(response.content, b"")
        else:
            return response.json()

    def results(self, path):
        return self.send("get", path, 200)["results"]

    def assert_public(self, profile, owner):
        self.assertEqual(set(profile), {"id", "username", "display_name", "avatar"})
        self.assertEqual(profile["id"], owner.pk)
