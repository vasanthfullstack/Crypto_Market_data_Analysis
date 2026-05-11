from datetime import datetime
from sqlmodel import SQLModel, Field, Column, DateTime
from typing import Optional


class CryptoMarket(SQLModel, table=True):
    """Store market data for crypto assets"""
    id: Optional[int] = Field(default=None, primary_key=True)
    symbol: str = Field(index=True)
    name: str
    price: float
    volume: float
    market_cap: Optional[float] = None
    price_change_24h: Optional[float] = None
    volume_change_24h: Optional[float] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))


class PriceHistory(SQLModel, table=True):
    """Store historical price data"""

    id: Optional[int] = Field(default=None, primary_key=True)

    symbol: str = Field(index=True)

    price: float

    volume: float

    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column=Column(DateTime, index=True)
    )


class StrategyResult(SQLModel, table=True):
    """Store strategy execution results"""
    id: Optional[int] = Field(default=None, primary_key=True)
    symbol: str = Field(index=True)
    signal: str  # BUY, SELL, HOLD
    price: float
    confidence: float
    strategy_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))
    details: Optional[str] = None  # JSON string with strategy details
