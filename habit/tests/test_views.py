from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from habit.models import Habit
from datetime import time

User = get_user_model()


class HabitViewSetTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )
        self.other_user = User.objects.create_user(
            email='other@example.com',
            password='testpass123'
        )

        # Привычка текущего пользователя
        self.habit = Habit.objects.create(
            user=self.user,
            place='Парк',
            time=time(8, 0),
            action='Бег',
            is_pleasant=False,
            periodicity=2,
            execution_time=90
        )

        # Привычка другого пользователя
        self.other_habit = Habit.objects.create(
            user=self.other_user,
            place='Дом',
            time=time(9, 0),
            action='Йога',
            is_pleasant=False,
            periodicity=1,
            execution_time=60
        )

        # Публичная привычка другого пользователя
        self.public_habit = Habit.objects.create(
            user=self.other_user,
            place='Спортзал',
            time=time(10, 0),
            action='Тренировка',
            is_pleasant=False,
            is_public=True,
            periodicity=3,
            execution_time=120
        )

    def test_list_habits_unauthenticated(self):
        """Тест получения списка привычек неаутентифицированным пользователем"""
        response = self.client.get('/api/habit/habits/')  # Исправленный URL

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_habit(self):
        """Тест создания привычки"""
        self.client.force_authenticate(user=self.user)
        data = {
            'place': 'Дом',
            'time': '12:00:00',
            'action': 'Чтение',
            'is_pleasant': False,
            'periodicity': 1,
            'execution_time': 60
        }

        response = self.client.post('/api/habit/habits/', data)  # Исправленный URL

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Habit.objects.count(), 4)  # 3 из setUp + 1 новая
        self.assertEqual(Habit.objects.last().user, self.user)

    def test_retrieve_own_habit(self):
        """Тест получения своей привычки"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get(f'/api/habit/habits/{self.habit.id}/')  # Исправленный URL

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['action'], 'Бег')

    def test_retrieve_other_user_habit(self):
        """Тест получения чужой привычки (должен вернуть 404)"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get(f'/api/habit/habits/{self.other_habit.id}/')  # Исправленный URL

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_own_habit(self):
        """Тест обновления своей привычки"""
        self.client.force_authenticate(user=self.user)
        data = {'action': 'Бег трусцой'}

        response = self.client.patch(f'/api/habit/habits/{self.habit.id}/', data)  # Исправленный URL

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.habit.refresh_from_db()
        self.assertEqual(self.habit.action, 'Бег трусцой')

    def test_delete_habit(self):
        """Тест удаления привычки"""
        self.client.force_authenticate(user=self.user)

        response = self.client.delete(f'/api/habit/habits/{self.habit.id}/')  # Исправленный URL

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Habit.objects.count(), 2)  # Остались только привычки другого пользователя
