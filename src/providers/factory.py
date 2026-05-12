from abc import ABC, abstractmethod
from src.contracts.messenger_client import MessengerClient
from src.contracts.authentication import Authentication
from src.contracts.serializer import MessageSerializer
from src.contracts.error_handler import ErrorHandler


class IntegrationFactory(ABC):
    """Абстрактная фабрика для создания согласованного семейства компонентов интеграции."""

    @abstractmethod
    def create_messenger_client(self) -> MessengerClient:
        """Создать клиент мессенджера."""
        pass

    @abstractmethod
    def create_authentication(self) -> Authentication:
        """Создать модуль аутентификации."""
        pass

    @abstractmethod
    def create_serializer(self) -> MessageSerializer:
        """Создать сериализатор сообщений."""
        pass

    @abstractmethod
    def create_error_handler(self) -> ErrorHandler:
        """Создать обработчик ошибок."""
        pass


class ProviderAFactory(IntegrationFactory):
    """Конкретная фабрика для создания семейства компонентов ПровайдераА."""

    def __init__(self, api_key: str = "default_api_key"):
        self.api_key = api_key

    def create_messenger_client(self) -> MessengerClient:
        from src.providers.provider_a.client import ProviderAClient
        return ProviderAClient(api_endpoint="https://api.provider-a.com")

    def create_authentication(self) -> Authentication:
        from src.providers.provider_a.auth import ProviderAAuthentication
        return ProviderAAuthentication(api_key=self.api_key)

    def create_serializer(self) -> MessageSerializer:
        from src.providers.provider_a.serializer import ProviderASerializer
        return ProviderASerializer()

    def create_error_handler(self) -> ErrorHandler:
        from src.providers.provider_a.error_handler import ProviderAErrorHandler
        return ProviderAErrorHandler()


class ProviderBFactory(IntegrationFactory):
    """Конкретная фабрика для создания семейства компонентов ПровайдераБ."""

    def __init__(self, secret: str = "default_secret"):
        self.secret = secret

    def create_messenger_client(self) -> MessengerClient:
        from src.providers.provider_b.client import ProviderBClient
        return ProviderBClient(webhook_url="https://webhook.provider-b.com")

    def create_authentication(self) -> Authentication:
        from src.providers.provider_b.auth import ProviderBAuthentication
        return ProviderBAuthentication(secret=self.secret)

    def create_serializer(self) -> MessageSerializer:
        from src.providers.provider_b.serializer import ProviderBSerializer
        return ProviderBSerializer()

    def create_error_handler(self) -> ErrorHandler:
        from src.providers.provider_b.error_handler import ProviderBErrorHandler
        return ProviderBErrorHandler()
