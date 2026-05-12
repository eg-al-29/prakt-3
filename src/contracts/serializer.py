from abc import ABC, abstractmethod
from typing import Any


class MessageSerializer(ABC):
    """Контракт для сериализации сообщения в формат провайдера."""

    @abstractmethod
    def serialize(self, data: dict) -> str:
        """
        Сериализовать данные в формат провайдера.

        Args:
            data: Словарь с данными сообщения

        Returns:
            Строка в формате провайдера
        """
        pass

    @abstractmethod
    def deserialize(self, payload: str) -> dict:
        """
        Десериализовать ответ провайдера.

        Args:
            payload: Строка в формате провайдера

        Returns:
            Словарь с распарсенными данными
        """
        pass
