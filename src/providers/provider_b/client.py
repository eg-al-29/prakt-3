from src.contracts.messenger_client import MessengerClient


class ProviderBClient(MessengerClient):
    """Клиент мессенджера для ПровайдераБ."""

    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def send_message(self, user_id: str, message: str) -> bool:
        """Отправить сообщение через webhook ПровайдераБ."""
        # ПровайдерБ использует webhook вместо API
        print(f"ProviderB: Posting to webhook {self.webhook_url}")
        print(f"ProviderB message: {message}")
        return True
