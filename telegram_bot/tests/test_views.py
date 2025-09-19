from django.test import TestCase, RequestFactory
from django.http import JsonResponse
import json
from unittest.mock import patch, MagicMock
from telegram_bot.views import TelegramMessageView


class TelegramMessageViewTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.view = TelegramMessageView()

    def test_post_with_valid_json(self):
        """Тестирование POST запроса с валидными JSON данными"""
        # Создаем запрос с JSON данными
        data = {'chat_id': '123456789', 'message': 'Test message'}
        request = self.factory.post(
            '/api/tg/send-message/',
            data=json.dumps(data),
            content_type='application/json'
        )

        # Мокируем функцию отправки сообщения
        with patch('telegram_bot.views.send_telegram_message') as mock_send:
            response = self.view.post(request)

            # Проверяем, что функция отправки была вызвана с правильными аргументами
            mock_send.assert_called_once_with('123456789', 'Test message')

            # Проверяем ответ
            self.assertIsInstance(response, JsonResponse)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(json.loads(response.content), {'status': 'success'})

    def test_post_with_form_data(self):
        """Тестирование POST запроса с form-data"""
        # Создаем запрос с form-data
        request = self.factory.post(
            '/api/tg/send-message/',
            {'chat_id': '123456789', 'message': 'Test message'}
        )

        # Мокируем функцию отправки сообщения
        with patch('telegram_bot.views.send_telegram_message') as mock_send:
            response = self.view.post(request)

            # Проверяем, что функция отправки была вызвана с правильными аргументами
            mock_send.assert_called_once_with('123456789', 'Test message')

            # Проверяем ответ
            self.assertIsInstance(response, JsonResponse)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(json.loads(response.content), {'status': 'success'})

    def test_post_with_invalid_json(self):
        """Тестирование POST запроса с невалидным JSON"""
        # Создаем запрос с невалидным JSON
        request = self.factory.post(
            '/api/tg/send-message/',
            'invalid json',
            content_type='application/json'
        )

        # Добавляем form-data в запрос
        request.POST = {'chat_id': '123456789', 'message': 'Test message'}

        # Мокируем функцию отправки сообщения
        with patch('telegram_bot.views.send_telegram_message') as mock_send:
            response = self.view.post(request)

            # Проверяем, что функция отправки была вызвана с правильными аргументами
            mock_send.assert_called_once_with('123456789', 'Test message')

            # Проверяем ответ
            self.assertIsInstance(response, JsonResponse)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(json.loads(response.content), {'status': 'success'})

    def test_post_missing_chat_id(self):
        """Тестирование POST запроса без chat_id"""
        # Создаем запрос с JSON данными (без chat_id)
        data = {'message': 'Test message'}
        request = self.factory.post(
            '/api/tg/send-message/',
            data=json.dumps(data),
            content_type='application/json'
        )

        # Мокируем функцию отправки сообщения
        with patch('telegram_bot.views.send_telegram_message') as mock_send:
            response = self.view.post(request)

            # Проверяем, что функция отправки не была вызвана
            mock_send.assert_not_called()

            # Проверяем ответ
            self.assertIsInstance(response, JsonResponse)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(json.loads(response.content), {
                'status': 'error',
                'message': 'Missing parameters'
            })

    def test_post_missing_message(self):
        """Тестирование POST запроса без message"""
        # Создаем запрос с JSON данными (без message)
        data = {'chat_id': '123456789'}
        request = self.factory.post(
            '/api/tg/send-message/',
            data=json.dumps(data),
            content_type='application/json'
        )

        # Мокируем функцию отправки сообщения
        with patch('telegram_bot.views.send_telegram_message') as mock_send:
            response = self.view.post(request)

            # Проверяем, что функция отправки не была вызвана
            mock_send.assert_not_called()

            # Проверяем ответ
            self.assertIsInstance(response, JsonResponse)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(json.loads(response.content), {
                'status': 'error',
                'message': 'Missing parameters'
            })

    def test_post_empty_parameters(self):
        """Тестирование POST запроса с пустыми параметрами"""
        # Создаем запрос с JSON данными (пустые параметры)
        data = {'chat_id': '', 'message': ''}
        request = self.factory.post(
            '/api/tg/send-message/',
            data=json.dumps(data),
            content_type='application/json'
        )

        # Мокируем функцию отправки сообщения
        with patch('telegram_bot.views.send_telegram_message') as mock_send:
            response = self.view.post(request)

            # Проверяем, что функция отправки не была вызвана
            mock_send.assert_not_called()

            # Проверяем ответ
            self.assertIsInstance(response, JsonResponse)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(json.loads(response.content), {
                'status': 'error',
                'message': 'Missing parameters'
            })

