from app.strategy_interface import StrategyProviderInterface


class PaperStrategy(StrategyProviderInterface):
    def selection(self) -> str:
        return "Paper"
