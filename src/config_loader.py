import yaml
from src.providers.factory import IntegrationFactory, ProviderAFactory, ProviderBFactory


class ConfigLoader:
    """Загрузчик конфигурации с выбором провайдера."""

    @staticmethod
    def load_config(config_path: str = "config/config.yaml") -> dict:
        """Загрузить конфигурацию из YAML файла."""
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                return yaml.safe_load(f) or {}
        except FileNotFoundError:
            return {"provider": "provider_a"}

    @staticmethod
    def create_factory(config: dict = None) -> IntegrationFactory:
        """Создать фабрику на основе конфигурации."""
        if config is None:
            config = ConfigLoader.load_config()

        provider = config.get("provider", "provider_a")

        if provider == "provider_a":
            return ProviderAFactory(api_key=config.get("api_key", "default_api_key"))
        elif provider == "provider_b":
            return ProviderBFactory(secret=config.get("secret", "default_secret"))
        else:
            raise ValueError(f"Unknown provider: {provider}")
