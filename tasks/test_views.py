from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Task, Category


class HomeViewTests(TestCase):
    def setUp(self):
        self.url = reverse("home")
        self.category = Category.objects.create(name="Work")

    def test_get_returns_200(self):
        resp = self.client.get(self.url)
        self.assertEqual(resp.status_code, 200)

    def test_uses_correct_template(self):
        resp = self.client.get(self.url)
        self.assertTemplateUsed(resp, "tasks/index.html")

    def test_context_has_expected_keys(self):
        resp = self.client.get(self.url)
        self.assertIn("to_do_tasks", resp.context)
        self.assertIn("done_tasks", resp.context)
        self.assertIn("form", resp.context)

    def test_tasks_partitioned_by_completed(self):
        t_todo = Task.objects.create(
            title="Do thing",
            due_date=date.today(),
            completed=False,
            category=self.category,
        )
        t_done = Task.objects.create(
            title="Done thing",
            due_date=date.today(),
            completed=True,
            category=self.category,
        )

        resp = self.client.get(self.url)
        to_do = list(resp.context["to_do_tasks"])
        done = list(resp.context["done_tasks"])

        self.assertIn(t_todo, to_do)
        self.assertNotIn(t_todo, done)
        self.assertIn(t_done, done)
        self.assertNotIn(t_done, to_do)

    def test_post_valid_creates_task_and_redirects(self):
        payload = {
            "title": "New Task",
            "due_date": date.today().isoformat(),  # YYYY-MM-DD
            "category": self.category.id,
        }
        resp = self.client.post(self.url, data=payload)

        self.assertEqual(Task.objects.count(), 1)
        self.assertRedirects(resp, self.url)

    def test_post_invalid_shows_errors_and_stays_on_page(self):
        payload = {
            "title": "",           # required
            "due_date": "",        # required
            "category": "",        # required
        }
        resp = self.client.post(self.url, data=payload)

        self.assertEqual(resp.status_code, 200)  # re-render form
        self.assertIn("form", resp.context)
        self.assertTrue(resp.context["form"].errors)