from src.contracts.error_handler import ErrorHandler


class ProviderBErrorHandler(ErrorHandler):
    """Обработчик ошибок для ПровайдераБ."""

    def handle_error(self, error_code: str, error_message: str) -> str:
        """Обработать ошибку ПровайдераБ."""
        # ПровайдерБ имеет свою схему кодов ошибок
        error_map = {
            "UNAUTHORIZED": "Ошибка авторизации: проверьте секретный ключ",
            "QUOTA_EXCEEDED": "Квота ПровайдераБ исчерпана",
            "INVALID_WEBHOOK": "Неверный webhook URL для ПровайдераБ",
        }
        return error_map.get(error_code, f"ProviderB Error: {error_message}")
