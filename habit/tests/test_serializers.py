from django.test import TestCase
from habit.serializers import HabitSerializer
from users.models import CustomUser


class HabitSerializerTest(TestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            email="test@example.com",
            password="testpass123"
        )

    def test_habit_serializer_valid_data(self):
        data = {
            "user": self.user.id,
            "name": "Test Habit",
            "description": "Test Description",
            "frequency": "daily"
        }

        serializer = HabitSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['name'], "Test Habit")

    def test_habit_serializer_invalid_data(self):
        data = {
            "name": "",  # Пустое имя
            "description": "Test Description",
            "frequency": "invalid_frequency"  # Неверная частота
        }

        serializer = HabitSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)
        self.assertIn('frequency', serializer.errors)