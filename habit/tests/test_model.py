from django.test import TestCase
from django.core.exceptions import ValidationError
from habit.models import Habit
from users.models import CustomUser


class HabitModelTest(TestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            email="test@example.com",
            password="testpass123"
        )

    def test_create_habit(self):
        habit = Habit.objects.create(
            user=self.user,
            name="Test Habit",
            description="Test Description",
            frequency="daily"
        )
        self.assertEqual(habit.name, "Test Habit")
        self.assertEqual(str(habit), "Test Habit")

    def test_habit_validation(self):
        habit = Habit(
            user=self.user,
            name="Test Habit",
            description="Test Description",
            frequency="invalid_frequency"  # Неверное значение
        )

        with self.assertRaises(ValidationError):
            habit.full_clean()