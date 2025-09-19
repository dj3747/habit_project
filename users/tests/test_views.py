from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


class RegisterViewTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = '/api/users/register/'

    def test_register_success(self):
        """Тест успешной регистрации"""
        data = {
            'email': 'test@example.com',
            'password': 'testpass123',
            'password2': 'testpass123'
        }

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
        self.assertEqual(User.objects.count(), 1)

    def test_register_passwords_not_match(self):
        """Тест регистрации с несовпадающими паролями"""
        data = {
            'email': 'test@example.com',
            'password': 'testpass123',
            'password2': 'differentpass'
        }

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('Пароли не совпадают', str(response.data))


class MyTokenObtainPairViewTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = '/api/users/token/'
        self.user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )

    def test_token_obtain_success(self):
        """Тест успешного получения токена"""
        data = {
            'email': 'test@example.com',
            'password': 'testpass123'
        }

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_token_obtain_invalid_credentials(self):
        """Тест получения токена с неверными учетными данными"""
        data = {
            'email': 'test@example.com',
            'password': 'wrongpassword'
        }

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)