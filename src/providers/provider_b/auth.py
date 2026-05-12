from src.contracts.authentication import Authentication


class ProviderBAuthentication(Authentication):
    """Аутентификация для ПровайдераБ."""

    def __init__(self, secret: str):
        self.secret = secret
        self.token = None

    def authenticate(self) -> bool:
        """Выполнить аутентификацию в ПровайдереБ."""
        # ПровайдерБ использует секретный ключ
        if self.secret:
            self.token = f"hmac_{hash(self.secret) % 10000}"
            return True
        return False

    def get_auth_token(self) -> str:
        """Получить токен аутентификации."""
        if not self.token:
            self.authenticate()
        return self.token or ""
