from typing import Dict, Type

from app.configs import StrategyConstants, settings
from app.strategy_interface import StrategyProviderInterface
from app.strategy_services import RockStrategy, PaperStrategy, ScissorsStrategy


class StrategyProviderFactory:
    """
    Factory for creating strategy provider instances based on configuration.

    This factory implements the Factory Pattern to dynamically instantiate different
    strategy implementations at runtime. It maintains a registry mapping strategy
    identifiers to their concrete implementations, enabling clean separation of
    concerns and adherence to the Open/Closed Principle.

    The factory is designed to work in conjunction with the Strategy Pattern, where
    each registered strategy implements the StrategyProviderInterface, ensuring
    consistent behavior across different implementations.

    Note:
        To add a new strategy implementation:
        1. Create a class implementing StrategyProviderInterface
        2. Add a constant to StrategyConstants
        3. Register the mapping in _providers dictionary
    """
    _providers: Dict[str, Type[StrategyProviderInterface]] = {
        StrategyConstants.ROCK.value: RockStrategy,
        StrategyConstants.PAPER.value: PaperStrategy,
        StrategyConstants.SCISSORS.value: ScissorsStrategy
    }

    @classmethod
    def get_provider(cls, provider_name: str) -> StrategyProviderInterface:
        """
        Instantiate and return the requested strategy provider implementation.

        This method looks up the provider name in the internal registry and returns
        a new instance of the corresponding strategy class. It follows the factory
        method pattern to decouple object creation from business logic.

        Note:
            Each call to this method creates a new instance. If singleton behavior
            is required, consider implementing a caching mechanism.
        """
        provider_cls = cls._providers.get(provider_name)
        if not provider_cls:
            raise ValueError(f"Unsupported strategy provider: {provider_name}")
        return provider_cls()


def get_strategy_provider() -> StrategyProviderInterface:
    """
    FastAPI dependency that resolves and returns the configured strategy provider.

    This function serves as a dependency injection helper for FastAPI endpoints,
    automatically determining which strategy implementation to use based on the
    application's configuration settings. It reads the strategy name from the
    settings and delegates to the StrategyProviderFactory for instantiation.

    The function follows the Dependency Injection pattern, making it easy to:
    - Inject strategy implementations into FastAPI route handlers
    - Mock strategies during testing
    - Configure different strategies per environment
    - Switch implementations without modifying endpoint code

    Note:
        This function is stateless and can be safely used as a FastAPI dependency.
        Each call returns a new strategy instance based on current settings.
    """
    provider_name = settings.STRATEGY_NAME
    return StrategyProviderFactory.get_provider(provider_name)
