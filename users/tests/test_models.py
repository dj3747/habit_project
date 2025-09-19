from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()


class CustomUserTest(TestCase):
    def test_create_user(self):
        """Тест создания обычного пользователя"""
        user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )
        self.assertEqual(user.email, 'test@example.com')
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_create_superuser(self):
        """Тест создания суперпользователя"""
        admin_user = User.objects.create_superuser(
            email='admin@example.com',
            password='adminpass123'
        )
        self.assertEqual(admin_user.email, 'admin@example.com')
        self.assertTrue(admin_user.is_active)
        self.assertTrue(admin_user.is_staff)
        self.assertTrue(admin_user.is_superuser)

    def test_email_required(self):
        """Тест обязательности email"""
        with self.assertRaises(ValueError):
            User.objects.create_user(email='', password='testpass123')

    def test_password_required_for_superuser(self):
        """Тест обязательности пароля для суперпользователя"""
        with self.assertRaises(ValueError):
            User.objects.create_superuser(email='admin@example.com', password='')

    def test_telegram_chat_id_field(self):
        """Тест поля telegram_chat_id"""
        user = User.objects.create_user(
            email='user@example.com',
            password='testpass123',
            telegram_chat_id='123456'
        )
        self.assertEqual(user.telegram_chat_id, '123456')

    def test_user_str_representation(self):
        """Тест строкового представления пользователя"""
        user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )
        self.assertEqual(str(user), 'test@example.com')