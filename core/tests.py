from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):

    def test_homepage_status_code(self):
        response = self.client.get(
            reverse("core:home")
        )
        self.assertEqual(response.status_code, 200)

    def test_homepage_template(self):
        response = self.client.get(
            reverse("core:home")
        )
        self.assertTemplateUsed(
            response, "core/home.html"
        )

    def test_homepage_content(self):
        response = self.client.get(
            reverse("core:home")
        )
        self.assertContains(response, "AgentCorp")

    def test_homepage_context(self):
        response = self.client.get(
            reverse("core:home")
        )
        self.assertEqual(
            response.context["version"], "0.1.0"
        )

    def test_homepage_features(self):
        response = self.client.get(
            reverse("core:home")
        )
        self.assertContains(response, "AI Employees")
        self.assertContains(response, "Agile Projects")
        self.assertContains(response, "Collaboration")