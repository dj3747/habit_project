import json

from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt

from .utils import send_telegram_message


@method_decorator(csrf_exempt, name="dispatch")
class TelegramMessageView(View):
    def post(self, request):
        try:
            data = json.loads(request.body)
            chat_id = data.get("chat_id")
            message = data.get("message")
        except json.JSONDecodeError:
            chat_id = request.POST.get("chat_id")
            message = request.POST.get("message")

        if chat_id and message:
            send_telegram_message(chat_id, message)
            return JsonResponse({"status": "success"})

        return JsonResponse({"status": "error", "message": "Missing parameters"})
