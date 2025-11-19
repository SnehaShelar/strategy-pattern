from app.strategy_interface import StrategyProviderInterface


class PaperStrategy(StrategyProviderInterface):

    def select_choice(self) -> str:
        return "Paper"
