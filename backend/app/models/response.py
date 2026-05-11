from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class CryptoMarketResponse(BaseModel):
    symbol: str
    name: str
    price: float
    volume: float
    market_cap: Optional[float] = None
    price_change_24h: Optional[float] = None
    timestamp: datetime


class AnalyticsResponse(BaseModel):
    symbol: str
    price_change_percentage: float
    volume_change_percentage: float
    timestamp: datetime


class StrategySignal(BaseModel):
    symbol: str
    signal: str  # BUY, SELL, HOLD
    price: float
    confidence: float
    details: Optional[dict] = None


class StrategyResultResponse(BaseModel):
    symbol: str
    signal: str
    price: float
    confidence: float
    timestamp: datetime
    strategy_name: str
