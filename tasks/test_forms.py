from datetime import date
from django.test import TestCase
from .forms import TaskForm
from .models import Category, Task

class TaskFormTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Work")

    def test_form_valid_data(self):
        form = TaskForm(data={
            "title": "Test Task",
            "due_date": date.today(),
            "category": self.category.id,
        })
        self.assertTrue(form.is_valid())

    def test_form_missing_title(self):
        form = TaskForm(data={
            "title": "",
            "due_date": date.today(),
            "category": self.category.id,
        })
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_form_missing_due_date(self):
        form = TaskForm(data={
            "title": "Test Task",
            "due_date": "",
            "category": self.category.id,
        })
        self.assertFalse(form.is_valid())
        self.assertIn("due_date", form.errors)

    def test_form_missing_category(self):
        form = TaskForm(data={
            "title": "Test Task",
            "due_date": date.today(),
            "category": "",
        })
        self.assertFalse(form.is_valid())
        self.assertIn("category", form.errors)

    def test_form_saves_task(self):
        form = TaskForm(data={
            "title": "Test Task",
            "due_date": date.today(),
            "category": self.category.id,
        })
        self.assertTrue(form.is_valid())
        task = form.save()
        self.assertIsInstance(task, Task)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.category, self.category)