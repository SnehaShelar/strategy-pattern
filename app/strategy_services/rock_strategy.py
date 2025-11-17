from app.strategy_interface import StrategyProviderInterface


class RockStrategy(StrategyProviderInterface):
    def selection(self) -> str:
        return "Rock"
