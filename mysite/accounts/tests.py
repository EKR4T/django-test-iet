from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountsViewsTest(TestCase):
    def test_landing_page_loads(self):
        response = self.client.get(reverse('landing'))
        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_signup_page_loads(self):
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.status_code, 200)

    def test_signup_creates_user_and_logs_in(self):
        response = self.client.post(reverse('signup'), {
            'username': 'amina',
            'email': 'amina@example.com',
            'password1': 'a-Strong-pass-123',
            'password2': 'a-Strong-pass-123',
        })
        self.assertRedirects(response, reverse('task_list'))
        self.assertTrue(User.objects.filter(username='amina').exists())

    def test_login_and_logout(self):
        User.objects.create_user('brian', password='a-Strong-pass-123')
        response = self.client.post(reverse('login'), {
            'username': 'brian',
            'password': 'a-Strong-pass-123',
        })
        self.assertRedirects(response, reverse('task_list'))
        response = self.client.post(reverse('logout'))
        self.assertRedirects(response, reverse('landing'))
