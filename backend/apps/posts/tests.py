from django.contrib.auth.models import Permission
from django.db import IntegrityError, transaction

from apps.interactions.models import Comment, Like
from apps.social_test_case import SocialTestCase

from .models import Post


class PostTests(SocialTestCase):
    def test_create_detail_profile_edit_delete(self):
        text = "a\n" + "b" * 278
        post = self.send("post", "posts/", 201, {"content": text})
        self.assert_public(post["author"], self.alice)
        self.assertEqual(post["content"], text)
        self.assertIsNone(post["edited_at"])
        self.assertEqual(
            (post["like_count"], post["comment_count"], post["liked_by_me"]),
            (0, 0, False),
        )
        detail = f"posts/{post['id']}/"
        self.login_as(self.bruno)
        self.assertEqual(self.send("get", detail, 200), post)
        self.assertEqual(self.results(f"users/{self.alice.pk}/posts/"), [post])
        self.assertEqual(self.results(f"users/{self.bruno.pk}/posts/"), [])
        self.login_as(self.alice)
        changed = self.send("patch", detail, 200, {"content": "x"})
        self.assertEqual(changed["created_at"], post["created_at"])
        self.assertIsNotNone(changed["edited_at"])
        self.assertEqual(changed["content"], "x")
        self.send("delete", detail, 204)
        self.send("get", detail, 404)

    def test_reject_invalid_and_spoofed_content(self):
        post = Post.objects.create(author=self.alice, content="ok")
        for body in (
            {},
            {"content": ""},
            {"content": "  \n\t "},
            {"content": "x" * 281},
            {"content": None},
            {"content": 123},
            {"content": "x", "author_id": self.bruno.pk},
            {"content": "x", "image": "url"},
        ):
            self.send("post", "posts/", 400, body)
            self.send("patch", f"posts/{post.pk}/", 400, body)
        self.assertEqual(Post.objects.get().content, "ok")
        self.assertIsNone(Post.objects.get().edited_at)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Post.objects.filter(pk=post.pk).update(content=" \t")

    def test_only_author_edits_staff_needs_delete_permission(self):
        post = Post.objects.create(author=self.alice, content="original")
        url = f"posts/{post.pk}/"
        self.bruno.is_staff = True
        self.bruno.save(update_fields=["is_staff"])
        self.login_as(self.bruno)
        self.send("patch", url, 403, {"content": "novo"})
        self.send("delete", url, 403)
        self.bruno.user_permissions.add(
            Permission.objects.get(
                content_type__app_label="posts", codename="delete_post"
            )
        )
        self.send("patch", url, 403, {"content": "novo"})
        self.assertEqual(Post.objects.get().content, "original")
        self.send("delete", url, 204)
        self.assertFalse(Post.objects.exists())

    def test_post_deletion_cascades_only_its_children(self):
        posts = [
            Post.objects.create(author=self.alice, content="teste") for _ in range(2)
        ]
        for post in posts:
            Like.objects.create(post=post, user=self.bruno)
            Comment.objects.create(post=post, author=self.carol, content="oi")
        self.send("delete", f"posts/{posts[0].pk}/", 204)
        self.assertEqual(Like.objects.get().post, posts[1])
        self.assertEqual(Comment.objects.get().post, posts[1])

    def test_no_global_post_list_or_unknown_resource(self):
        self.send("get", "posts/", 405)
        self.send("get", "users/0/posts/", 404)
        self.send("patch", "posts/0/", 404, {"content": "novo"})
        self.send("delete", "posts/0/", 404)
