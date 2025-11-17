from fastapi import FastAPI, Request, Depends, APIRouter
from fastapi.middleware.cors import CORSMiddleware

from app.strategy_context import StrategyContext
from app.strategy_factory import get_strategy_provider
from app.strategy_interface import StrategyProviderInterface

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_strategy(dep: StrategyProviderInterface = Depends(get_strategy_provider)) -> StrategyContext:
    """
    Return a StrategyContext initialized with the resolved provider.

    The dependency injection system calls `get_strategy_provider` to obtain
    the appropriate strategy implementation (e.g., different strategy providers),
    then wraps it into a `StrategyContext` that exposes higher-level behavior.

    Args:
        dep (StrategyProviderInterface): The concrete provider implementation.

    Returns:
        StrategyContext: A context object that uses the injected strategy.
    """
    return StrategyContext(dep)


@app.get("/choice")
def get_choice(provider: StrategyContext = Depends(get_strategy)) -> str:
    """
    Selects a provider strategy and plays the “choice” logic.

    This endpoint resolves the strategy context via dependency injection, then
    calls its `play` method, which encapsulates the provider-specific logic.

    Args:
        provider (StrategyContext): The strategy context resolved by DI.

    Returns:
        str: The result of the `play` method, for example a token or choice outcome.
    """
    return provider.play()
