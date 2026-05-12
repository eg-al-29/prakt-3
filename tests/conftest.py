import pytest


@pytest.fixture
def provider_a_factory():
    from src.providers.factory import ProviderAFactory
    return ProviderAFactory(api_key="test_api_key")


@pytest.fixture
def provider_b_factory():
    from src.providers.factory import ProviderBFactory
    return ProviderBFactory(secret="test_secret")
