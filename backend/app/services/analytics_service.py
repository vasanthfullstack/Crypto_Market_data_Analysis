import logging
from sqlmodel import Session, select
from datetime import datetime, timedelta
from app.models.schemas import CryptoMarket, PriceHistory
from app.models.response import AnalyticsResponse
from typing import List, Optional

logger = logging.getLogger(__name__)


class AnalyticsService:
    """Service for computing analytics"""
    
    @staticmethod
    def get_price_analytics(db: Session, symbol: str, window_hours: int = 24) -> Optional[AnalyticsResponse]:
        """Calculate price change percentage over a window"""
        try:
            # Get current price
            current = db.exec(
                select(CryptoMarket).where(CryptoMarket.symbol == symbol)
            ).first()
            
            if not current:
                return None
            
            # Get historical price from window ago
            cutoff_time = datetime.utcnow() - timedelta(hours=window_hours)
            historical = db.exec(
                select(PriceHistory)
                .where(PriceHistory.symbol == symbol)
                .where(PriceHistory.timestamp >= cutoff_time)
                .order_by(PriceHistory.timestamp)
            ).first()
            
            if not historical:
                return None
            
            price_change = ((current.price - historical.price) / historical.price) * 100
            
            # Calculate volume change
            volume_change = 0
            if historical.volume > 0:
                volume_change = ((current.volume - historical.volume) / historical.volume) * 100
            
            return AnalyticsResponse(
                symbol=symbol,
                price_change_percentage=price_change,
                volume_change_percentage=volume_change,
                timestamp=datetime.utcnow()
            )
        except Exception as e:
            logger.error(f"Error calculating analytics for {symbol}: {e}")
            return None
    
    @staticmethod
    def get_all_analytics(db: Session) -> List[AnalyticsResponse]:
        """Get analytics for all cryptos"""
        cryptos = db.exec(select(CryptoMarket)).all()
        analytics = []
        
        for crypto in cryptos:
            result = AnalyticsService.get_price_analytics(db, crypto.symbol)
            if result:
                analytics.append(result)
        
        return analytics
    
    @staticmethod
    def get_ranked_assets(db: Session, by: str = "price_change") -> List[dict]:
        """Rank assets by price or volume change"""
        cryptos = db.exec(select(CryptoMarket)).all()
        
        rankings = []
        for crypto in cryptos:
            analytics = AnalyticsService.get_price_analytics(db, crypto.symbol)
            if analytics:
                rankings.append({
                    "symbol": crypto.symbol,
                    "name": crypto.name,
                    "price": crypto.price,
                    "price_change": analytics.price_change_percentage,
                    "volume_change": analytics.volume_change_percentage
                })
        
        # Sort by requested metric
        if by == "price_change":
            rankings.sort(key=lambda x: x["price_change"], reverse=True)
        elif by == "volume_change":
            rankings.sort(key=lambda x: x["volume_change"], reverse=True)
        
        return rankings
