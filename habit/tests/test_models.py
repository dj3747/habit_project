from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from habit.models import Habit
from datetime import time

User = get_user_model()


class HabitModelTest(TestCase):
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

        # Создаем обычную привычку для тестов
        self.habit = Habit.objects.create(
            user=self.user,
            place='Парк',
            time=time(8, 0),
            action='Бег',
            is_pleasant=False,
            periodicity=2,
            execution_time=90
        )

    def test_create_habit(self):
        """Тест создания привычки с корректными данными"""
        habit = Habit.objects.create(
            user=self.user,
            place='Дом',
            time=time(9, 0),
            action='Чтение',
            is_pleasant=False,
            periodicity=1,
            execution_time=60,
            reward='Кофе'
        )

        self.assertEqual(habit.place, 'Дом')
        self.assertEqual(habit.action, 'Чтение')
        self.assertEqual(habit.reward, 'Кофе')
        self.assertEqual(habit.periodicity, 1)

    def test_habit_validation_reward_and_related_habit(self):
        """Тест валидации: нельзя указывать и награду, и связанную привычку"""
        habit = Habit(
            user=self.user,
            place='Дом',
            time=time(9, 0),
            action='Тест',
            is_pleasant=False,
            periodicity=1,
            execution_time=60,
            reward='Награда',
            related_habit=self.pleasant_habit
        )

        with self.assertRaises(ValidationError) as context:
            habit.full_clean()

        self.assertIn('Нельзя указывать и награду, и связанную привычку одновременно', str(context.exception))

    def test_pleasant_habit_with_reward_or_related(self):
        """Тест валидации: приятная привычка не может иметь награду или связь"""
        # Тест с наградой
        habit_with_reward = Habit(
            user=self.user,
            place='Дом',
            time=time(9, 0),
            action='Тест',
            is_pleasant=True,
            periodicity=1,
            execution_time=60,
            reward='Награда'
        )

        with self.assertRaises(ValidationError) as context:
            habit_with_reward.full_clean()

        self.assertIn('Приятная привычка не может иметь награду или связанную привычку', str(context.exception))

        # Тест со связанной привычкой
        habit_with_related = Habit(
            user=self.user,
            place='Дом',
            time=time(9, 0),
            action='Тест',
            is_pleasant=True,
            periodicity=1,
            execution_time=60,
            related_habit=self.pleasant_habit
        )

        with self.assertRaises(ValidationError) as context:
            habit_with_related.full_clean()

        self.assertIn('Приятная привычка не может иметь награду или связанную привычку', str(context.exception))

    def test_related_habit_must_be_pleasant(self):
        """Тест валидации: связана может быть только приятная привычка"""
        habit = Habit(
            user=self.user,
            place='Дом',
            time=time(9, 0),
            action='Тест',
            is_pleasant=False,
            periodicity=1,
            execution_time=60,
            related_habit=self.habit  # Обычная привычка, не приятная
        )

        with self.assertRaises(ValidationError) as context:
            habit.full_clean()

        self.assertIn('Связана может быть только приятная привычка', str(context.exception))

    def test_execution_time_validation(self):
        """Тест валидации: время выполнения ≤ 120 сек"""
        habit = Habit(
            user=self.user,
            place='Дом',
            time=time(9, 0),
            action='Тест',
            is_pleasant=False,
            periodicity=1,
            execution_time=121  # Превышает лимит
        )

        with self.assertRaises(ValidationError) as context:
            habit.full_clean()

        self.assertIn('Время выполнения не должно превышать 120 секунд', str(context.exception))

    def test_periodicity_validation(self):
        """Тест валидации: периодичность от 1 до 7 дней"""
        # Тест с периодичностью меньше 1
        habit_low = Habit(
            user=self.user,
            place='Дом',
            time=time(9, 0),
            action='Тест',
            is_pleasant=False,
            periodicity=0,
            execution_time=60
        )

        with self.assertRaises(ValidationError) as context:
            habit_low.full_clean()

        self.assertIn('Периодичность должна быть от 1 до 7 дней', str(context.exception))

        # Тест с периодичностью больше 7
        habit_high = Habit(
            user=self.user,
            place='Дом',
            time=time(9, 0),
            action='Тест',
            is_pleasant=False,
            periodicity=8,
            execution_time=60
        )

        with self.assertRaises(ValidationError) as context:
            habit_high.full_clean()

        self.assertIn('Периодичность должна быть от 1 до 7 дней', str(context.exception))
