from app.strategy_interface import StrategyProviderInterface


class ScissorsStrategy(StrategyProviderInterface):

    def select_choice(self) -> str:
        return "Scissors"
