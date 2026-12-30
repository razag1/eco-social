from django.db import IntegrityError, transaction

from apps.accounts.models import User
from apps.social_test_case import SocialTestCase

from .models import Follow


class FollowTests(SocialTestCase):
    def test_idempotent_nonreciprocal_and_public_lists(self):
        a = f"users/{self.alice.pk}/"
        b = f"users/{self.bruno.pk}/"
        for _ in range(2):
            self.send("put", b + "follow/", 204)
        self.assertEqual(Follow.objects.count(), 1)
        self.assert_public(self.results(b + "followers/")[0], self.alice)
        self.assert_public(self.results(a + "following/")[0], self.bruno)
        self.assertEqual(self.results(a + "followers/"), [])
        self.assertEqual(self.results(b + "following/"), [])
        self.login_as(self.carol)
        self.send("delete", b + "follow/", 204)
        self.assertEqual(len(self.results(b + "followers/")), 1)
        self.login_as(self.alice)
        for _ in range(2):
            self.send("delete", b + "follow/", 204)
        self.assertEqual(self.results(b + "followers/"), [])
        self.assertFalse(Follow.objects.exists())

    def test_self_and_missing_target(self):
        self.send("put", f"users/{self.alice.pk}/follow/", 400)
        for method, path in (
            ("put", "follow"),
            ("get", "followers"),
            ("get", "following"),
        ):
            self.send(method, f"users/0/{path}/", 404)
        self.assertFalse(Follow.objects.exists())

    def test_database_rejects_self_and_duplicates(self):
        Follow.objects.create(follower=self.alice, following=self.bruno)
        for target in (self.alice, self.bruno):
            with self.assertRaises(IntegrityError), transaction.atomic():
                Follow.objects.create(follower=self.alice, following=target)

    def test_list_cursor_and_fixed_number_of_queries(self):
        users = User.objects.bulk_create(
            [
                User(
                    username=f"eco_{i}",
                    email=f"eco_{i}@example.org",
                    display_name="Eco",
                )
                for i in range(21)
            ]
        )
        follows = Follow.objects.bulk_create(
            [Follow(follower=user, following=self.alice) for user in users]
        )
        Follow.objects.update(created_at=follows[0].created_at)
        with self.assertNumQueries(3):
            first = self.send("get", f"users/{self.alice.pk}/followers/", 200)
        self.assertEqual(len(first["results"]), 20)
        rows = first["results"] + self.results(first["next"])
        self.assertEqual(
            [row["id"] for row in rows], [user.pk for user in reversed(users)]
        )
