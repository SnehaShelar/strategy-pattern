from app.strategy_interface import StrategyProviderInterface


class ScissorsStrategy(StrategyProviderInterface):
    def selection(self) -> str:
        return "Scissors"
