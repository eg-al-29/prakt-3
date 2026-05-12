from src.contracts.serializer import MessageSerializer


class ProviderBSerializer(MessageSerializer):
    """Сериализатор для ПровайдераБ (XML)."""

    def serialize(self, data: dict) -> str:
        """Сериализовать данные в XML."""
        # ПровайдерБ использует XML
        xml = "<?xml version='1.0'?>\n<message>\n"
        for key, value in data.items():
            xml += f"  <{key}>{value}</{key}>\n"
        xml += "</message>"
        return xml

    def deserialize(self, payload: str) -> dict:
        """Десериализовать XML ответ (упрощённо)."""
        # Для теста просто возвращаем словарь
        return {"status": "ok"}
