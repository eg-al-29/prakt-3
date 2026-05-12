from src.contracts.error_handler import ErrorHandler


class ProviderAErrorHandler(ErrorHandler):
    """Обработчик ошибок для ПровайдераА."""

    def handle_error(self, error_code: str, error_message: str) -> str:
        """Обработать ошибку ПровайдераА."""
        # ПровайдерА имеет свою схему кодов ошибок
        error_map = {
            "AUTH_FAILED": "Ошибка аутентификации: проверьте API ключ",
            "RATE_LIMIT": "Превышен лимит запросов ПровайдераА",
            "INVALID_USER": "Пользователь не найден в ПровайдереА",
        }
        return error_map.get(error_code, f"ProviderA Error: {error_message}")
