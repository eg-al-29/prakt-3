from src.contracts.authentication import Authentication


class ProviderAAuthentication(Authentication):
    """Аутентификация для ПровайдераА."""

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.token = None

    def authenticate(self) -> bool:
        """Выполнить аутентификацию в ПровайдереА."""
        # В реальности здесь была бы проверка ключа
        if self.api_key:
            self.token = f"bearer_token_{self.api_key[:8]}"
            return True
        return False

    def get_auth_token(self) -> str:
        """Получить токен аутентификации."""
        if not self.token:
            self.authenticate()
        return self.token or ""
