from abc import ABC, abstractmethod


class Authentication(ABC):
    """Контракт для аутентификации в сервисе провайдера."""

    @abstractmethod
    def authenticate(self) -> bool:
        """
        Выполнить аутентификацию.

        Returns:
            True если аутентификация успешна, иначе False
        """
        pass

    @abstractmethod
    def get_auth_token(self) -> str:
        """
        Получить токен аутентификации.

        Returns:
            Строка с токеном для использования в запросах
        """
        pass
