import pytest
from unittest.mock import Mock, MagicMock, patch
from src.notification import NotificationService
from src.providers.factory import ProviderAFactory
from src.contracts.messenger_client import MessengerClient
from src.contracts.authentication import Authentication
from src.contracts.serializer import MessageSerializer
from src.contracts.error_handler import ErrorHandler


def test_send_notification_uses_provider_a_components():
    """Тест: Сервис отправки использует компоненты ПровайдераА при выборе ПровайдераА."""
    # Создаём мок-объекты для каждого компонента ПровайдераА
    mock_client = Mock(spec=MessengerClient)
    mock_client.send_message.return_value = True

    mock_auth = Mock(spec=Authentication)
    mock_auth.authenticate.return_value = True
    mock_auth.get_auth_token.return_value = "token_a"

    mock_serializer = Mock(spec=MessageSerializer)
    mock_serializer.serialize.return_value = '{"subject": "Test"}'

    mock_error_handler = Mock(spec=ErrorHandler)

    # Создаём мок-фабрику, которая возвращает наши мок-объекты
    mock_factory = Mock(spec=ProviderAFactory)
    mock_factory.create_messenger_client.return_value = mock_client
    mock_factory.create_authentication.return_value = mock_auth
    mock_factory.create_serializer.return_value = mock_serializer
    mock_factory.create_error_handler.return_value = mock_error_handler

    # Создаём сервис с мок-фабрикой
    service = NotificationService(mock_factory)

    # Отправляем уведомление
    result = service.send_notification(
        user_id="student123", subject="Status Update", body="Your request is approved"
    )

    # Проверяем, что были вызваны методы ПровайдераА
    assert mock_auth.authenticate.called
    assert mock_serializer.serialize.called
    assert mock_client.send_message.called
    assert result is True


def test_send_notification_uses_provider_a_serialization_format():
    """Тест: Сообщение сериализуется в формате ПровайдераА при использовании ПровайдераА."""
    from src.providers.provider_a.client import ProviderAClient
    from src.providers.provider_a.auth import ProviderAAuthentication
    from src.providers.provider_a.serializer import ProviderASerializer
    from src.providers.provider_a.error_handler import ProviderAErrorHandler

    # Используем реальные компоненты ПровайдераА
    factory = ProviderAFactory(api_key="test_key")
    service = NotificationService(factory)

    # Проверяем, что сериализатор действительно из ПровайдераА
    assert isinstance(service.serializer, ProviderASerializer)

    # Тестируем сериализацию (JSON для ПровайдераА)
    test_data = {"subject": "Test", "body": "Message"}
    serialized = service.serializer.serialize(test_data)
    assert '"subject"' in serialized  # JSON должен иметь кавычки


def test_send_notification_fails_on_auth_error():
    """Тест: Сервис возвращает False при ошибке аутентификации."""
    mock_client = Mock(spec=MessengerClient)
    mock_auth = Mock(spec=Authentication)
    mock_auth.authenticate.return_value = False  # Аутентификация не удаётся

    mock_serializer = Mock(spec=MessageSerializer)
    mock_error_handler = Mock(spec=ErrorHandler)

    mock_factory = Mock(spec=ProviderAFactory)
    mock_factory.create_messenger_client.return_value = mock_client
    mock_factory.create_authentication.return_value = mock_auth
    mock_factory.create_serializer.return_value = mock_serializer
    mock_factory.create_error_handler.return_value = mock_error_handler

    service = NotificationService(mock_factory)
    result = service.send_notification(
        user_id="student123", subject="Test", body="Test"
    )

    # Клиент не должен быть вызван при ошибке аутентификации
    assert not mock_client.send_message.called
    assert result is False
