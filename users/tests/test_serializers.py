from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.exceptions import ValidationError
from users.serializers import RegisterSerializer, MyTokenObtainPairSerializer

User = get_user_model()


class RegisterSerializerTest(TestCase):
    def test_validate_passwords_match(self):
        """Тест валидации совпадения паролей"""
        data = {'email': 'test@example.com', 'password': 'pass123', 'password2': 'pass123'}
        serializer = RegisterSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_validate_passwords_not_match(self):
        """Тест валидации несовпадения паролей"""
        data = {'email': 'test@example.com', 'password': 'pass123', 'password2': 'different'}
        serializer = RegisterSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('Пароли не совпадают', str(serializer.errors))

    def test_create_user(self):
        """Тест создания пользователя"""
        data = {'email': 'test@example.com', 'password': 'pass123', 'password2': 'pass123'}
        serializer = RegisterSerializer(data=data)
        serializer.is_valid()
        user = serializer.save()

        self.assertEqual(user.email, 'test@example.com')
        self.assertTrue(user.check_password('pass123'))


class MyTokenObtainPairSerializerTest(TestCase):
    def test_get_token_includes_email(self):
        """Тест добавления email в токен"""
        user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )

        serializer = MyTokenObtainPairSerializer()
        token = serializer.get_token(user)

        self.assertEqual(token['email'], 'test@example.com')