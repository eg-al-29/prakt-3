import json
from src.contracts.serializer import MessageSerializer


class ProviderASerializer(MessageSerializer):
    """Сериализатор для ПровайдераА (JSON)."""

    def serialize(self, data: dict) -> str:
        """Сериализовать данные в JSON."""
        # ПровайдерА использует JSON
        return json.dumps(data, ensure_ascii=False)

    def deserialize(self, payload: str) -> dict:
        """Десериализовать JSON ответ."""
        return json.loads(payload)
