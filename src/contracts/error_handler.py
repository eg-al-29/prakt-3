from abc import ABC, abstractmethod


class ErrorHandler(ABC):
    """Контракт для обработки ошибок провайдера."""

    @abstractmethod
    def handle_error(self, error_code: str, error_message: str) -> str:
        """
        Обработать ошибку и вернуть диагностируемое сообщение.

        Args:
            error_code: Код ошибки от провайдера
            error_message: Сообщение об ошибке от провайдера

        Returns:
            Обработанное сообщение об ошибке
        """
        pass
