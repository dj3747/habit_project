from django.test import TestCase
from unittest.mock import patch, Mock
from django.conf import settings
from telegram_bot.utils import send_telegram_message


class TelegramUtilsTest(TestCase):
    @patch('telegram_bot.utils.requests.post')
    def test_send_telegram_message_success(self, mock_post):
        # Мокируем успешный ответ
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response

        # Устанавливаем токен для тестов
        settings.TELEGRAM_BOT_TOKEN = 'test_token'

        # Вызываем функцию
        send_telegram_message('123456', 'Test message')

        # Проверяем, что запрос был отправлен с правильными параметрами
        mock_post.assert_called_once_with(
            'https://api.telegram.org/bottest_token/sendMessage',
            data={'chat_id': '123456', 'text': 'Test message'}
        )
