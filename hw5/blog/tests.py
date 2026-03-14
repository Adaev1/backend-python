from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Comment, Post


class UserApiTests(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username="user1", password="pass12345")
        self.user2 = User.objects.create_user(username="user2", password="pass12345")

    def test_users_list(self):
        response = self.client.get("/api/users/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        usernames = {item["username"] for item in response.data}
        self.assertIn("user1", usernames)
        self.assertIn("user2", usernames)

    def test_user_retrieve(self):
        response = self.client.get(f"/api/users/{self.user1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "user1")

    def test_user_write_methods_not_allowed(self):
        response = self.client.post("/api/users/", {"username": "x"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class PostApiTests(APITestCase):
    def setUp(self):
        self.initial_posts_count = Post.objects.count()
        self.user1 = User.objects.create_user(username="author", password="pass12345")
        self.user2 = User.objects.create_user(username="other", password="pass12345")
        self.post = Post.objects.create(author=self.user1, title="Post 1", text="Text 1")

    def test_posts_list(self):
        response = self.client.get("/api/posts/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_retrieve(self):
        response = self.client.get(f"/api/posts/{self.post.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.post.id)

    def test_unauthorized_post_create_forbidden(self):
        response = self.client.post("/api/posts/", {"title": "New", "text": "Body"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_authorized_post_create_sets_author(self):
        self.client.force_authenticate(user=self.user1)
        response = self.client.post("/api/posts/", {"title": "New", "text": "Body"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["author"], self.user1.id)

    def test_only_author_can_update_post(self):
        self.client.force_authenticate(user=self.user2)
        response = self.client.patch(f"/api/posts/{self.post.id}/", {"title": "Changed"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.user1)
        response = self.client.patch(f"/api/posts/{self.post.id}/", {"title": "Changed"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_only_author_can_delete_post(self):
        self.client.force_authenticate(user=self.user2)
        response = self.client.delete(f"/api/posts/{self.post.id}/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.user1)
        response = self.client.delete(f"/api/posts/{self.post.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_like_post_requires_auth(self):
        response = self.client.post(f"/api/posts/{self.post.id}/like/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.user2)
        response = self.client.post(f"/api/posts/{self.post.id}/like/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.post.refresh_from_db()
        self.assertEqual(self.post.likes_count, 1)

    def test_posts_stats(self):
        self.post.likes_count = 4
        self.post.save()
        Post.objects.create(author=self.user2, title="Post 2", text="Text 2", likes_count=2)

        response = self.client.get("/api/posts/stats/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["total_posts"], self.initial_posts_count + 2)
        self.assertIn("avg_likes", response.data)


class CommentApiTests(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username="author", password="pass12345")
        self.user2 = User.objects.create_user(username="other", password="pass12345")
        self.post1 = Post.objects.create(author=self.user1, title="Post 1", text="Text 1")
        self.post2 = Post.objects.create(author=self.user2, title="Post 2", text="Text 2")
        self.comment1 = Comment.objects.create(author=self.user1, post=self.post1, text="Comment 1")
        self.comment2 = Comment.objects.create(author=self.user2, post=self.post2, text="Comment 2")

    def test_comments_list(self):
        response = self.client.get("/api/comments/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_comment_retrieve(self):
        response = self.client.get(f"/api/comments/{self.comment1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.comment1.id)

    def test_unauthorized_comment_create_forbidden(self):
        response = self.client.post("/api/comments/", {"post": self.post1.id, "text": "New"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_authorized_comment_create_sets_author(self):
        self.client.force_authenticate(user=self.user2)
        response = self.client.post("/api/comments/", {"post": self.post1.id, "text": "New"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["author"], self.user2.id)

    def test_only_author_can_update_comment(self):
        self.client.force_authenticate(user=self.user2)
        response = self.client.patch(f"/api/comments/{self.comment1.id}/", {"text": "Changed"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.user1)
        response = self.client.patch(f"/api/comments/{self.comment1.id}/", {"text": "Changed"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_only_author_can_delete_comment(self):
        self.client.force_authenticate(user=self.user2)
        response = self.client.delete(f"/api/comments/{self.comment1.id}/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.user1)
        response = self.client.delete(f"/api/comments/{self.comment1.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_like_comment_requires_auth(self):
        response = self.client.post(f"/api/comments/{self.comment1.id}/like/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.user2)
        response = self.client.post(f"/api/comments/{self.comment1.id}/like/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.comment1.refresh_from_db()
        self.assertEqual(self.comment1.likes_count, 1)

    def test_comments_filter_by_post_id(self):
        response = self.client.get(f"/api/comments/?post_id={self.post1.id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["id"], self.comment1.id)
