from django.contrib.auth.models import Permission
from django.db import IntegrityError, transaction

from apps.posts.models import Post
from apps.social_test_case import SocialTestCase

from .models import Comment, Like


class InteractionTests(SocialTestCase):
    def setUp(self):
        super().setUp()
        self.post = Post.objects.create(author=self.alice, content="post")
        self.detail = f"posts/{self.post.pk}/"
        self.like = self.detail + "like/"
        self.comments = self.detail + "comments/"

    def test_like_idempotent_including_own_posts_and_counts(self):
        for _ in range(2):
            self.send("put", self.like, 204)
        self.assertEqual(Like.objects.count(), 1)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Like.objects.create(post=self.post, user=self.alice)
        self.login_as(self.bruno)
        self.assertFalse(self.send("get", self.detail, 200)["liked_by_me"])
        self.send("put", self.like, 204)
        for text in ("a", "b", "c"):
            self.send("post", self.comments, 201, {"content": text})
        data = self.send("get", self.detail, 200)
        self.assertEqual(
            (data["like_count"], data["comment_count"], data["liked_by_me"]),
            (2, 3, True),
        )
        for _ in range(2):
            self.send("delete", self.like, 204)
        data = self.send("get", self.detail, 200)
        self.assertEqual((data["like_count"], data["liked_by_me"]), (1, False))
        self.assertEqual(Like.objects.get().user, self.alice)

    def test_comment_owner_can_edit_and_delete(self):
        self.login_as(self.bruno)
        comment = self.send("post", self.comments, 201, {"content": "a" * 280})
        self.assert_public(comment["author"], self.bruno)
        self.assertEqual(comment["post_id"], self.post.pk)
        url = f"comments/{comment['id']}/"
        edit = self.send("patch", url, 200, {"content": "B"})
        self.assertEqual(edit["created_at"], comment["created_at"])
        self.assertIsNotNone(edit["edited_at"])
        self.assertEqual(edit["content"], "B")
        self.assertEqual(self.results(self.comments), [edit])
        self.send("delete", url, 204)
        self.assertEqual(self.results(self.comments), [])

    def test_invalid_nested_or_forged_comment(self):
        c = Comment.objects.create(author=self.alice, post=self.post, content="ok")
        for data in (
            {"content": ""},
            {"content": " \n\t"},
            {"content": "x" * 281},
            {"content": "x", "parent_id": c.pk},
            {"content": "x", "author_id": self.bruno.pk},
            {"content": "x", "post_id": 0},
        ):
            self.send("post", self.comments, 400, data)
            self.send("patch", f"comments/{c.pk}/", 400, data)
        self.assertEqual(Comment.objects.get().content, "ok")
        with self.assertRaises(IntegrityError), transaction.atomic():
            Comment.objects.filter(pk=c.pk).update(content=" ")

    def test_post_owner_may_delete_but_never_edit_another_comment(self):
        c = Comment.objects.create(
            author=self.bruno, post=self.post, content="original"
        )
        url = f"comments/{c.pk}/"
        self.login_as(self.carol)
        self.send("patch", url, 403, {"content": "outro"})
        self.send("delete", url, 403)
        self.login_as(self.alice)
        self.send("patch", url, 403, {"content": "outro"})
        self.assertEqual(self.results(self.comments)[0]["content"], "original")
        self.assertEqual(self.send("get", self.detail, 200)["comment_count"], 1)
        self.send("delete", url, 204)
        self.assertEqual(self.send("get", self.detail, 200)["comment_count"], 0)

    def test_moderator_requires_specific_permission(self):
        c = Comment.objects.create(
            author=self.bruno, post=self.post, content="original"
        )
        url = f"comments/{c.pk}/"
        self.login_as(self.carol)
        self.carol.user_permissions.add(Permission.objects.get(codename="delete_post"))
        self.send("delete", url, 403)
        self.carol.user_permissions.add(
            Permission.objects.get(codename="delete_comment")
        )
        self.send("patch", url, 403, {"content": "outro"})
        self.send("delete", url, 204)
        self.send("delete", url, 404)

    def test_unknown_post(self):
        self.send("put", "posts/0/like/", 404)
        self.send("get", "posts/0/comments/", 404)
        self.send("post", "posts/0/comments/", 404, {"content": "oi"})

    def test_chronological_comments_no_n_plus_one(self):
        comments = Comment.objects.bulk_create(
            [
                Comment(author=self.bruno, post=self.post, content=str(i))
                for i in range(21)
            ]
        )
        Comment.objects.update(created_at=comments[0].created_at)
        with self.assertNumQueries(3):
            first = self.send("get", self.comments, 200)
        self.assertEqual(
            [r["id"] for r in first["results"]], [c.pk for c in comments[:20]]
        )
        self.assertEqual(self.results(first["next"])[0]["id"], comments[-1].pk)
