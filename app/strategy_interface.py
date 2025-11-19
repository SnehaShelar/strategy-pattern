from abc import ABC, abstractmethod


class StrategyProviderInterface(ABC):
    """
    Interface for choice provider strategies.

    Concrete implementations of this abstract class should define how to
    perform provider-specific operations such as token generation, enrollment,
    report upload, and webhook handling.
    """

    @abstractmethod
    def select_choice(self) -> str:
        pass
