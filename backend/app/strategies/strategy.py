import logging
import json
from sqlmodel import Session, select
from datetime import datetime, timedelta
from app.models.schemas import PriceHistory, StrategyResult
from app.models.response import StrategySignal
from typing import Optional, List
import numpy as np

logger = logging.getLogger(__name__)


class MovingAverageCrossoverStrategy:
    """Simple Moving Average Crossover strategy"""
    
    def __init__(self, short_window: int = 5, long_window: int = 20):
        self.short_window = short_window
        self.long_window = long_window
        self.name = "Moving Average Crossover"
    
    async def analyze(self, db: Session, symbol: str, current_price: float) -> Optional[StrategySignal]:
        """
        Analyze a symbol using MA crossover strategy
        
        Logic:
        - If short MA > long MA -> BUY signal
        - If short MA < long MA -> SELL signal
        - Otherwise -> HOLD
        """
        try:
            # Get last N prices
            cutoff_time = datetime.utcnow() - timedelta(days=30)
            prices = db.exec(
                select(PriceHistory)
                .where(PriceHistory.symbol == symbol)
                .where(PriceHistory.timestamp >= cutoff_time)
                .order_by(PriceHistory.timestamp)
            ).all()
            
            if len(prices) < self.long_window:
                return StrategySignal(
                    symbol=symbol,
                    signal="HOLD",
                    price=current_price,
                    confidence=0.0,
                    details={"reason": "Insufficient historical data"}
                )
            
            price_list = [p.price for p in prices[-self.long_window:]]
            
            # Calculate MAs
            short_ma = np.mean(price_list[-self.short_window:])
            long_ma = np.mean(price_list)
            
            # Determine signal
            if short_ma > long_ma * 1.01:  # 1% threshold to avoid noise
                signal = "BUY"
                confidence = min(0.95, ((short_ma - long_ma) / long_ma) * 10)
            elif short_ma < long_ma * 0.99:
                signal = "SELL"
                confidence = min(0.95, ((long_ma - short_ma) / long_ma) * 10)
            else:
                signal = "HOLD"
                confidence = 0.5
            
            details = {
                "short_ma": round(short_ma, 2),
                "long_ma": round(long_ma, 2),
                "short_window": self.short_window,
                "long_window": self.long_window,
                "ma_ratio": round(short_ma / long_ma, 4)
            }
            
            return StrategySignal(
                symbol=symbol,
                signal=signal,
                price=current_price,
                confidence=round(confidence, 2),
                details=details
            )
        except Exception as e:
            logger.error(f"Error analyzing {symbol} with MA strategy: {e}")
            return None


class MomentumStrategy:
    """Simple Momentum strategy based on price change"""
    
    def __init__(self, window_days: int = 7, threshold: float = 5.0):
        self.window_days = window_days
        self.threshold = threshold
        self.name = "Momentum"
    
    async def analyze(self, db: Session, symbol: str, current_price: float) -> Optional[StrategySignal]:
        """
        Analyze using momentum
        
        Logic:
        - If price change > threshold -> BUY
        - If price change < -threshold -> SELL
        - Otherwise -> HOLD
        """
        try:
            cutoff_time = datetime.utcnow() - timedelta(days=self.window_days)
            old_price = db.exec(
                select(PriceHistory)
                .where(PriceHistory.symbol == symbol)
                .where(PriceHistory.timestamp >= cutoff_time)
                .order_by(PriceHistory.timestamp)
            ).first()
            
            if not old_price:
                return StrategySignal(
                    symbol=symbol,
                    signal="HOLD",
                    price=current_price,
                    confidence=0.0,
                    details={"reason": "Insufficient historical data"}
                )
            
            price_change = ((current_price - old_price.price) / old_price.price) * 100
            
            if price_change > self.threshold:
                signal = "BUY"
                confidence = min(0.95, price_change / 10)
            elif price_change < -self.threshold:
                signal = "SELL"
                confidence = min(0.95, abs(price_change) / 10)
            else:
                signal = "HOLD"
                confidence = 0.5
            
            return StrategySignal(
                symbol=symbol,
                signal=signal,
                price=current_price,
                confidence=round(confidence, 2),
                details={
                    "window_days": self.window_days,
                    "threshold": self.threshold,
                    "price_change_percent": round(price_change, 2)
                }
            )
        except Exception as e:
            logger.error(f"Error analyzing {symbol} with momentum strategy: {e}")
            return None


class StrategyExecutor:
    """Execute strategies and store results"""
    
    def __init__(self):
        self.strategies = {
            "ma_crossover": MovingAverageCrossoverStrategy(),
            "momentum": MomentumStrategy()
        }
    
    async def run_all_strategies(self, db: Session, symbol: str, current_price: float) -> List[StrategySignal]:
        """Run all strategies for a symbol"""
        signals = []
        
        for strategy in self.strategies.values():
            signal = await strategy.analyze(db, symbol, current_price)
            if signal:
                signals.append(signal)
        
        return signals
    
    async def save_results(self, db: Session, symbol: str, signals: List[StrategySignal]) -> None:
        """Save strategy results to database"""
        try:
            for signal in signals:
                result = StrategyResult(
                    symbol=symbol,
                    signal=signal.signal,
                    price=signal.price,
                    confidence=signal.confidence,
                    strategy_name=self._get_strategy_name(signal),
                    details=json.dumps(signal.details) if signal.details else None,
                    timestamp=datetime.utcnow()
                )
                db.add(result)
            
            db.commit()
            logger.info(f"Saved {len(signals)} strategy results for {symbol}")
        except Exception as e:
            logger.error(f"Error saving strategy results: {e}")
            db.rollback()
    
    @staticmethod
    def _get_strategy_name(signal: StrategySignal) -> str:
        """Determine strategy name from signal details"""
        if signal.details and "short_ma" in signal.details:
            return "Moving Average Crossover"
        return "Momentum"
