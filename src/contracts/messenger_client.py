from abc import ABC, abstractmethod


class MessengerClient(ABC):
    """Контракт для клиента мессенджера."""

    @abstractmethod
    def send_message(self, user_id: str, message: str) -> bool:
        """
        Отправить сообщение пользователю.

        Args:
            user_id: Идентификатор пользователя в системе провайдера
            message: Сообщение в формате провайдера

        Returns:
            True если отправка успешна, иначе False
        """
        pass
