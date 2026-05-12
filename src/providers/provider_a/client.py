import json
from src.contracts.messenger_client import MessengerClient


class ProviderAClient(MessengerClient):
    """Клиент мессенджера для ПровайдераА."""

    def __init__(self, api_endpoint: str):
        self.api_endpoint = api_endpoint

    def send_message(self, user_id: str, message: str) -> bool:
        """Отправить сообщение через API ПровайдераА."""
        # В реальности здесь был бы HTTP запрос
        # Для тестирования просто логируем
        print(f"ProviderA: Sending to {user_id} via {self.api_endpoint}")
        print(f"ProviderA message: {message}")
        return True
