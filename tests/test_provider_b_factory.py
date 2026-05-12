import pytest
from unittest.mock import Mock, patch
from src.providers.factory import ProviderBFactory
from src.contracts.messenger_client import MessengerClient
from src.contracts.authentication import Authentication
from src.contracts.serializer import MessageSerializer
from src.contracts.error_handler import ErrorHandler


def test_provider_b_factory_creates_all_components():
    """Тест: ПровайдерБ фабрика создаёт все четыре компонента семейства."""
    factory = ProviderBFactory(secret="test_secret")

    client = factory.create_messenger_client()
    auth = factory.create_authentication()
    serializer = factory.create_serializer()
    error_handler = factory.create_error_handler()

    # Проверяем, что все компоненты созданы
    assert client is not None
    assert auth is not None
    assert serializer is not None
    assert error_handler is not None

    # Проверяем типы
    assert isinstance(client, MessengerClient)
    assert isinstance(auth, Authentication)
    assert isinstance(serializer, MessageSerializer)
    assert isinstance(error_handler, ErrorHandler)


def test_provider_b_factory_creates_provider_b_specific_classes():
    """Тест: ПровайдерБ фабрика создаёт именно классы ПровайдераБ, не ПровайдераА."""
    factory = ProviderBFactory(secret="test_secret")

    from src.providers.provider_b.client import ProviderBClient
    from src.providers.provider_b.auth import ProviderBAuthentication
    from src.providers.provider_b.serializer import ProviderBSerializer
    from src.providers.provider_b.error_handler import ProviderBErrorHandler

    client = factory.create_messenger_client()
    auth = factory.create_authentication()
    serializer = factory.create_serializer()
    error_handler = factory.create_error_handler()

    assert isinstance(client, ProviderBClient)
    assert isinstance(auth, ProviderBAuthentication)
    assert isinstance(serializer, ProviderBSerializer)
    assert isinstance(error_handler, ProviderBErrorHandler)


def test_provider_b_factory_not_creating_provider_a_components():
    """Тест: ПровайдерБ фабрика не создаёт компоненты ПровайдераА."""
    factory = ProviderBFactory(secret="test_secret")

    from src.providers.provider_a.client import ProviderAClient
    from src.providers.provider_a.auth import ProviderAAuthentication
    from src.providers.provider_a.serializer import ProviderASerializer
    from src.providers.provider_a.error_handler import ProviderAErrorHandler

    client = factory.create_messenger_client()
    auth = factory.create_authentication()
    serializer = factory.create_serializer()
    error_handler = factory.create_error_handler()

    # Убеждаемся, что это НЕ компоненты ПровайдераА
    assert not isinstance(client, ProviderAClient)
    assert not isinstance(auth, ProviderAAuthentication)
    assert not isinstance(serializer, ProviderASerializer)
    assert not isinstance(error_handler, ProviderAErrorHandler)


def test_provider_b_serializer_uses_xml():
    """Тест: ПровайдерБ использует XML сериализацию."""
    factory = ProviderBFactory()
    serializer = factory.create_serializer()

    data = {"subject": "Test", "body": "Message"}
    serialized = serializer.serialize(data)

    # XML должен содержать тэги
    assert "<message>" in serialized
    assert "<subject>Test</subject>" in serialized
    assert "</message>" in serialized
