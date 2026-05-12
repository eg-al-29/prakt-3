import pytest
from unittest.mock import Mock, MagicMock, patch
from src.notification import NotificationService
from src.providers.factory import ProviderBFactory
from src.contracts.messenger_client import MessengerClient
from src.contracts.authentication import Authentication
from src.contracts.serializer import MessageSerializer
from src.contracts.error_handler import ErrorHandler


def test_send_notification_uses_provider_b_components():
    """Тест: Сервис отправки использует компоненты ПровайдераБ при выборе ПровайдераБ."""
    # Создаём мок-объекты для каждого компонента ПровайдераБ
    mock_client = Mock(spec=MessengerClient)
    mock_client.send_message.return_value = True

    mock_auth = Mock(spec=Authentication)
    mock_auth.authenticate.return_value = True
    mock_auth.get_auth_token.return_value = "token_b"

    mock_serializer = Mock(spec=MessageSerializer)
    mock_serializer.serialize.return_value = "<message><subject>Test</subject></message>"

    mock_error_handler = Mock(spec=ErrorHandler)

    # Создаём мок-фабрику, которая возвращает наши мок-объекты
    mock_factory = Mock(spec=ProviderBFactory)
    mock_factory.create_messenger_client.return_value = mock_client
    mock_factory.create_authentication.return_value = mock_auth
    mock_factory.create_serializer.return_value = mock_serializer
    mock_factory.create_error_handler.return_value = mock_error_handler

    # Создаём сервис с мок-фабрикой
    service = NotificationService(mock_factory)

    # Отправляем уведомление
    result = service.send_notification(
        user_id="student456", subject="Status Update", body="Your request is approved"
    )

    # Проверяем, что были вызваны методы ПровайдераБ
    assert mock_auth.authenticate.called
    assert mock_serializer.serialize.called
    assert mock_client.send_message.called
    assert result is True


def test_send_notification_uses_provider_b_serialization_format():
    """Тест: Сообщение сериализуется в формате ПровайдераБ при использовании ПровайдераБ."""
    from src.providers.provider_b.client import ProviderBClient
    from src.providers.provider_b.auth import ProviderBAuthentication
    from src.providers.provider_b.serializer import ProviderBSerializer
    from src.providers.provider_b.error_handler import ProviderBErrorHandler

    # Используем реальные компоненты ПровайдераБ
    factory = ProviderBFactory(secret="test_secret")
    service = NotificationService(factory)

    # Проверяем, что сериализатор действительно из ПровайдераБ
    assert isinstance(service.serializer, ProviderBSerializer)

    # Тестируем сериализацию (XML для ПровайдераБ)
    test_data = {"subject": "Test", "body": "Message"}
    serialized = service.serializer.serialize(test_data)
    assert "<message>" in serialized  # XML должен иметь тэги
    assert "<subject>Test</subject>" in serialized


def test_send_notification_does_not_mix_providers():
    """Тест: При использовании ПровайдераБ не используются компоненты ПровайдераА."""
    from src.providers.provider_a.client import ProviderAClient
    from src.providers.provider_a.auth import ProviderAAuthentication

    # Используем реальные компоненты ПровайдераБ
    factory = ProviderBFactory(secret="test_secret")
    service = NotificationService(factory)

    # Проверяем, что компоненты НЕ из ПровайдераА
    assert not isinstance(service.client, ProviderAClient)
    assert not isinstance(service.auth, ProviderAAuthentication)
