from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from habit.models import Habit
from users.models import CustomUser


class HabitViewsTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = CustomUser.objects.create_user(
            email="test@example.com",
            password="testpass123"
        )

    def test_list_habits_unauthenticated(self):
        response = self.client.get(reverse('habit-list'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_habits_authenticated(self):
        # Аутентифицируем клиента
        self.client.force_authenticate(user=self.user)

        # Создаем тестовые привычки
        Habit.objects.create(
            user=self.user,
            name="Test Habit 1",
            description="Test Description",
            frequency="daily"
        )
        Habit.objects.create(
            user=self.user,
            name="Test Habit 2",
            description="Test Description",
            frequency="weekly"
        )

        response = self.client.get(reverse('habit-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_create_habit(self):
        self.client.force_authenticate(user=self.user)

        data = {
            "name": "New Habit",
            "description": "New Description",
            "frequency": "daily"
        }

        response = self.client.post(reverse('habit-list'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Habit.objects.count(), 1)
        self.assertEqual(Habit.objects.first().name, "New Habit")