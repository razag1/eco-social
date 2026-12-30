from datetime import timedelta

from django.utils import timezone

from apps.interactions.models import Comment, Like
from apps.posts.models import Post
from apps.relationships.models import Follow
from apps.social_test_case import SocialTestCase


class FeedTests(SocialTestCase):
    def test_empty_follow_history_exclusive_and_unfollow(self):
        old = Post.objects.create(author=self.bruno, content="antigo")
        mine = Post.objects.create(author=self.alice, content="meu")
        Post.objects.create(author=self.carol, content="mais recente")
        self.assertEqual(
            self.send("get", "feed/", 200),
            {"results": [], "next": None, "previous": None},
        )
        path = f"users/{self.bruno.pk}/follow/"
        self.send("put", path, 204)
        self.assertEqual([r["id"] for r in self.results("feed/")], [old.pk])
        self.assertEqual(
            self.results(f"users/{self.alice.pk}/posts/")[0]["id"], mine.pk
        )
        self.send("delete", path, 204)
        self.assertEqual(self.results("feed/"), [])

    def test_time_then_id_across_authors_with_aggregates(self):
        for user in (self.bruno, self.carol):
            Follow.objects.create(follower=self.alice, following=user)
        a, b, c = Post.objects.bulk_create(
            [
                Post(author=user, content="eco")
                for user in (self.bruno, self.carol, self.bruno)
            ]
        )
        Post.objects.filter(pk=c.pk).update(
            created_at=timezone.now() - timedelta(days=1)
        )
        Like.objects.create(user=self.alice, post=b)
        Comment.objects.create(author=self.bruno, post=b, content="oi")
        self.send("patch", f"posts/{c.pk}/", 403, {"content": "C"})
        data = self.results("feed/")
        self.assertEqual([row["id"] for row in data], [b.pk, a.pk, c.pk])
        self.assertEqual(
            [(r["like_count"], r["comment_count"], r["liked_by_me"]) for r in data],
            [(1, 1, True), (0, 0, False), (0, 0, False)],
        )

    def tied_posts(self):
        Follow.objects.create(follower=self.alice, following=self.bruno)
        posts = Post.objects.bulk_create(
            [Post(author=self.bruno, content=str(i)) for i in range(45)]
        )
        Post.objects.update(created_at=posts[0].created_at)
        return list(reversed(posts))

    def test_cursor_ties_insertion_and_reverse_navigation(self):
        posts = self.tied_posts()
        with self.assertNumQueries(2):
            first = self.send("get", "feed/", 200)
        self.assertIsNone(first["previous"])
        new = Post.objects.create(author=self.bruno, content="intercalado")
        Post.objects.filter(pk=new.pk).update(created_at=posts[0].created_at)
        second = self.send("get", first["next"], 200)
        third = self.send("get", second["next"], 200)
        pages = (first, second, third)
        self.assertEqual([len(p["results"]) for p in pages], [20, 20, 5])
        self.assertEqual(
            [row["id"] for p in pages for row in p["results"]], [p.pk for p in posts]
        )
        self.assertIsNone(third["next"])
        self.assertEqual(self.results(third["previous"]), second["results"])
        self.assertEqual(self.results(second["previous"]), first["results"])
        self.assertEqual(self.results("feed/")[0]["id"], new.pk)

    def test_deleted_boundary_and_unfollow_during_paging(self):
        posts = self.tied_posts()
        url = self.send("get", "feed/", 200)["next"]
        posts[19].delete()
        self.assertEqual(
            [row["id"] for row in self.results(url)], [p.pk for p in posts[20:40]]
        )
        self.send("delete", f"users/{self.bruno.pk}/follow/", 204)
        self.assertEqual(self.results(url), [])

    def test_invalid_or_cross_account_cursor(self):
        self.tied_posts()
        url = self.send("get", "feed/", 200)["next"]
        self.send("get", "feed/?cursor=invalid", 400)
        self.send("get", url.replace("/feed/", f"/users/{self.bruno.pk}/posts/"), 400)
        self.login_as(self.carol)
        self.send("get", url, 400)

    def test_every_social_operation_requires_token(self):
        post = Post.objects.create(author=self.bruno, content="eco")
        comment = Comment.objects.create(author=self.alice, post=post, content="oi")
        user = f"users/{self.bruno.pk}/"
        detail = f"posts/{post.pk}/"
        self.client.credentials()
        for path, methods in (
            ("feed/", ["get"]),
            (user + "follow/", ["put", "delete"]),
            (user + "following/", ["get"]),
            (user + "followers/", ["get"]),
            (user + "posts/", ["get"]),
            ("posts/", ["post"]),
            (detail, ["get", "patch", "delete"]),
            (detail + "like/", ["put", "delete"]),
            (detail + "comments/", ["get", "post"]),
            (f"comments/{comment.pk}/", ["patch", "delete"]),
        ):
            for method in methods:
                with self.subTest(method=method, path=path):
                    self.send(method, path, 401)
        self.assertTrue(Comment.objects.filter(pk=comment.pk).exists())
        self.assertFalse(Follow.objects.exists())
        self.assertFalse(Like.objects.exists())

    def test_account_to_feed_journey_and_logout(self):
        self.client.credentials()
        registration = {
            "username": "leitora",
            "display_name": "Leitora",
            "email": "leitora@example.org",
            "password": "Rio-Violeta!75",
        }
        reader = self.send("post", "auth/register/", 201, registration)
        token = self.send(
            "post",
            "auth/login/",
            200,
            {"identifier": registration["email"], "password": registration["password"]},
        )["token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        self.send("put", f"users/{self.bruno.pk}/follow/", 204)
        self.login_as(self.bruno)
        post = self.send("post", "posts/", 201, {"content": "Olá"})
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        self.assertEqual(self.results("feed/"), [post])
        path = f"posts/{post['id']}/"
        self.send("put", path + "like/", 204)
        comment = self.send("post", path + "comments/", 201, {"content": "Oi!"})
        self.assertEqual(comment["author"]["id"], reader["id"])
        data = self.results("feed/")[0]
        self.assertEqual(
            (data["comment_count"], data["like_count"], data["liked_by_me"]),
            (1, 1, True),
        )
        self.send("post", "auth/logout/", 204)
        self.send("get", "feed/", 401)
        self.send("delete", path + "like/", 401)
        self.send("delete", f"comments/{comment['id']}/", 401)
        self.login_as(self.bruno)
        self.assertEqual(len(self.results(path + "comments/")), 1)
        self.assertEqual(self.send("get", path, 200)["like_count"], 1)

    def test_profile_cursor_includes_only_owner_and_preserves_order_after_edit(self):
        posts = self.tied_posts()
        Post.objects.create(author=self.alice, content="meu")
        self.login_as(self.bruno)
        self.send("patch", f"posts/{posts[-1].pk}/", 200, {"content": "alterado"})
        with self.assertNumQueries(3):
            first = self.send("get", f"users/{self.bruno.pk}/posts/", 200)
        second = self.send("get", first["next"], 200)
        rows = first["results"] + second["results"] + self.results(second["next"])
        self.assertEqual([row["id"] for row in rows], [post.pk for post in posts])
        self.assertEqual(rows[-1]["content"], "alterado")
