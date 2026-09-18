from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Post


class PostModelTests(TestCase):
    def setUp(self) -> None:
        self.user = get_user_model().objects.create_user("ada", password="test-pass")

    def test_publish_sets_published_date(self) -> None:
        post = Post.objects.create(author=self.user, title="Merhaba", text="İlk yazı")
        self.assertIsNone(post.published_date)
        post.publish()
        post.refresh_from_db()
        self.assertIsNotNone(post.published_date)

    def test_str_returns_title(self) -> None:
        post = Post.objects.create(author=self.user, title="Başlık", text="Metin")
        self.assertEqual(str(post), "Başlık")


class PostViewTests(TestCase):
    def setUp(self) -> None:
        self.user = get_user_model().objects.create_user("ada", password="test-pass")
        self.published = Post.objects.create(
            author=self.user,
            title="Yayında",
            text="Görünür yazı",
            published_date=timezone.now(),
        )
        self.draft = Post.objects.create(
            author=self.user,
            title="Taslak",
            text="Gizli yazı",
        )

    def test_list_shows_only_published_posts(self) -> None:
        response = self.client.get(reverse("post_list"))
        self.assertContains(response, "Yayında")
        self.assertNotContains(response, "Taslak")

    def test_detail_page(self) -> None:
        response = self.client.get(reverse("post_detail", args=[self.published.pk]))
        self.assertContains(response, "Görünür yazı")

    def test_new_post_requires_login(self) -> None:
        response = self.client.get(reverse("post_new"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])

    def test_logged_in_user_can_create_post(self) -> None:
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("post_new"),
            {"title": "Yeni", "text": "İçerik"},
        )
        self.assertEqual(response.status_code, 302)
        created = Post.objects.get(title="Yeni")
        self.assertEqual(created.author, self.user)
        self.assertIsNotNone(created.published_date)
