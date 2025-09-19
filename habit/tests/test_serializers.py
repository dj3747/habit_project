from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from habit.models import Habit
from habit.serializers import HabitSerializer, HabitPublicSerializer
from datetime import time

User = get_user_model()


class HabitSerializerTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )

        # Создаем приятную привычку для тестов связи
        self.pleasant_habit = Habit.objects.create(
            user=self.user,
            place='Дом',
            time=time(12, 0),
            action='Слушать музыку',
            is_pleasant=True,
            periodicity=1,
            execution_time=60
        )

        self.valid_data = {
            'place': 'Парк',
            'time': '08:00:00',
            'action': 'Бег',
            'is_pleasant': False,
            'periodicity': 2,
            'execution_time': 90,
            'reward': 'Кофе'
        }

    def test_serializer_valid_data(self):
        """Тест с корректными данными"""
        serializer = HabitSerializer(data=self.valid_data, context={'request': None})
        self.assertTrue(serializer.is_valid())

    def test_serializer_reward_and_related_habit_validation(self):
        """Тест валидации: нельзя одновременно указывать вознаграждение и связанную привычку"""
        data = self.valid_data.copy()
        data['related_habit'] = self.pleasant_habit.id

        serializer = HabitSerializer(data=data, context={'request': None})
        self.assertFalse(serializer.is_valid())
        self.assertIn('Нельзя указывать и награду, и связанную привычку одновременно', str(serializer.errors))

    def test_serializer_pleasant_habit_validation(self):
        """Тест валидации: приятная привычка не может иметь награду или связанную привычку"""
        data = self.valid_data.copy()
        data['is_pleasant'] = True

        serializer = HabitSerializer(data=data, context={'request': None})
        self.assertFalse(serializer.is_valid())
        self.assertIn('Приятная привычка не может иметь награду или связанную привычку', str(serializer.errors))

    def test_serializer_execution_time_validation(self):
        """Тест валидации: время выполнения не больше 120 секунд"""
        data = self.valid_data.copy()
        data['execution_time'] = 121

        serializer = HabitSerializer(data=data, context={'request': None})
        self.assertFalse(serializer.is_valid())
        self.assertIn('Время выполнения не должно превышать 120 секунд', str(serializer.errors))

    def test_serializer_periodicity_validation(self):
        """Тест валидации: периодичность от 1 до 7 дней"""
        data = self.valid_data.copy()
        data['periodicity'] = 0

        serializer = HabitSerializer(data=data, context={'request': None})
        self.assertFalse(serializer.is_valid())
        self.assertIn('Периодичность должна быть от 1 до 7 дней', str(serializer.errors))


class HabitPublicSerializerTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )

        self.habit = Habit.objects.create(
            user=self.user,
            place='Парк',
            time=time(8, 0),
            action='Бег',
            is_pleasant=False,
            periodicity=2,
            execution_time=90
        )

    def test_public_serializer_fields(self):
        """Тест полей публичного сериализатора"""
        serializer = HabitPublicSerializer(self.habit)
        expected_fields = {'id', 'place', 'time', 'action', 'is_pleasant', 'periodicity', 'execution_time'}
        self.assertEqual(set(serializer.data.keys()), expected_fields)