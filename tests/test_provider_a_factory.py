import pytest
from unittest.mock import Mock, patch
from src.providers.factory import ProviderAFactory
from src.contracts.messenger_client import MessengerClient
from src.contracts.authentication import Authentication
from src.contracts.serializer import MessageSerializer
from src.contracts.error_handler import ErrorHandler


def test_provider_a_factory_creates_all_components():
    """Тест: ПровайдерА фабрика создаёт все четыре компонента семейства."""
    factory = ProviderAFactory(api_key="test_key")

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


def test_provider_a_factory_creates_provider_a_specific_classes():
    """Тест: ПровайдерА фабрика создаёт именно классы ПровайдераА, не БФабрика."""
    factory = ProviderAFactory(api_key="test_key")

    from src.providers.provider_a.client import ProviderAClient
    from src.providers.provider_a.auth import ProviderAAuthentication
    from src.providers.provider_a.serializer import ProviderASerializer
    from src.providers.provider_a.error_handler import ProviderAErrorHandler

    client = factory.create_messenger_client()
    auth = factory.create_authentication()
    serializer = factory.create_serializer()
    error_handler = factory.create_error_handler()

    assert isinstance(client, ProviderAClient)
    assert isinstance(auth, ProviderAAuthentication)
    assert isinstance(serializer, ProviderASerializer)
    assert isinstance(error_handler, ProviderAErrorHandler)


def test_provider_a_factory_not_creating_provider_b_components():
    """Тест: ПровайдерА фабрика не создаёт компоненты ПровайдераБ."""
    factory = ProviderAFactory(api_key="test_key")

    from src.providers.provider_b.client import ProviderBClient
    from src.providers.provider_b.auth import ProviderBAuthentication
    from src.providers.provider_b.serializer import ProviderBSerializer
    from src.providers.provider_b.error_handler import ProviderBErrorHandler

    client = factory.create_messenger_client()
    auth = factory.create_authentication()
    serializer = factory.create_serializer()
    error_handler = factory.create_error_handler()

    # Убеждаемся, что это НЕ компоненты БПровайдераБ
    assert not isinstance(client, ProviderBClient)
    assert not isinstance(auth, ProviderBAuthentication)
    assert not isinstance(serializer, ProviderBSerializer)
    assert not isinstance(error_handler, ProviderBErrorHandler)


def test_provider_a_serializer_uses_json():
    """Тест: ПровайдерА использует JSON сериализацию."""
    factory = ProviderAFactory()
    serializer = factory.create_serializer()

    data = {"subject": "Test", "body": "Message"}
    serialized = serializer.serialize(data)

    # JSON должен содержать кавычки и двоеточие
    assert '"subject"' in serialized
    assert '"Test"' in serialized
