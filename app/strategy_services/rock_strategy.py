from app.strategy_interface import StrategyProviderInterface


class RockStrategy(StrategyProviderInterface):

    def select_choice(self) -> str:
        return "Rock"
