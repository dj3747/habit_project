from django.urls import path

from .views import TelegramMessageView

urlpatterns = [
    path("send-message/", TelegramMessageView.as_view(), name="send_message"),
]
