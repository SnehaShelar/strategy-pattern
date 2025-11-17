from app.strategy_interface import StrategyProviderInterface


class StrategyContext:
    """
    Context for executing the strategy of the game.

    This class holds a reference to a concrete implementation of
    `StrategyProviderInterface` and delegates calls to it. The behavior
    of `play()` will depend on which provider strategy is injected.
    """

    def __init__(self, strategy: StrategyProviderInterface):
        """
        Initialize the context with a specific strategy.

        Args:
            strategy (StrategyProviderInterface): The concrete strategy implementation to use.
        """
        self._strategy = strategy

    def set_strategy(self, strategy: StrategyProviderInterface):
        """
        Replace the current strategy with a different one.

        This allows changing the provider behavior at runtime.

        Args:
            strategy (StrategyProviderInterface): A new strategy instance to delegate to.
        """
        self._strategy = strategy

    def play(self) -> str:
        """
        Execute the current strategy's selection logic.

        Calls `selection()` on the injected strategy and returns its result.
        Useful for triggering provider-specific behavior.

        Returns:
            dict: The result of the strategy’s `selection()` method.
        """
        result = self._strategy.selection()
        print("Selected choice:", result)
        return result
