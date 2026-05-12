from src.providers.factory import IntegrationFactory


class NotificationService:
    """Сервис отправки уведомлений студентам."""

    def __init__(self, factory: IntegrationFactory):
        """
        Инициализировать сервис с фабрикой интеграции.

        Args:
            factory: Абстрактная фабрика, создающая согласованное семейство компонентов
        """
        self.factory = factory
        self.client = factory.create_messenger_client()
        self.auth = factory.create_authentication()
        self.serializer = factory.create_serializer()
        self.error_handler = factory.create_error_handler()

    def send_notification(self, user_id: str, subject: str, body: str) -> bool:
        """
        Отправить уведомление студенту.

        Args:
            user_id: ID студента в системе провайдера
            subject: Тема уведомления
            body: Текст уведомления

        Returns:
            True если отправка успешна, иначе False
        """
        # Аутентифицироваться
        if not self.auth.authenticate():
            error_msg = self.error_handler.handle_error("AUTH_FAILED", "Authentication failed")
            print(f"Error: {error_msg}")
            return False

        # Подготовить данные сообщения
        message_data = {
            "subject": subject,
            "body": body,
            "auth_token": self.auth.get_auth_token(),
        }

        # Сериализовать в формат провайдера
        serialized_message = self.serializer.serialize(message_data)

        # Отправить через клиент провайдера
        result = self.client.send_message(user_id, serialized_message)

        return result
