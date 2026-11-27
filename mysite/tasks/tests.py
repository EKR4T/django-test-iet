from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('amina', password='a-Strong-pass-123')
        self.other = User.objects.create_user('brian', password='a-Strong-pass-123')

    def test_task_list_requires_login(self):
        response = self.client.get(reverse('task_list'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('task_list')}")

    def test_create_toggle_delete(self):
        self.client.force_login(self.user)
        self.client.post(reverse('task_list'), {'title': 'Deploy to Vercel'})
        task = Task.objects.get()
        self.assertEqual(task.owner, self.user)

        self.client.post(reverse('task_toggle', args=[task.pk]))
        task.refresh_from_db()
        self.assertTrue(task.done)

        self.client.post(reverse('task_delete', args=[task.pk]))
        self.assertFalse(Task.objects.exists())

    def test_users_cannot_touch_each_others_tasks(self):
        task = Task.objects.create(owner=self.other, title='Not yours')
        self.client.force_login(self.user)
        self.assertNotContains(self.client.get(reverse('task_list')), 'Not yours')
        response = self.client.post(reverse('task_delete', args=[task.pk]))
        self.assertEqual(response.status_code, 404)
        self.assertTrue(Task.objects.filter(pk=task.pk).exists())
