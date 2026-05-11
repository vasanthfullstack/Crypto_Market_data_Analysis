import httpx
import logging
from typing import List, Optional
from sqlmodel import Session, select
from app.models.schemas import CryptoMarket, PriceHistory
from datetime import datetime

logger = logging.getLogger(__name__)

COINGECKO_API_URL = "https://api.coingecko.com/api/v3"


class CoinGeckoService:
    """Service to fetch data from CoinGecko API"""
    
    @staticmethod
    async def fetch_market_data() -> List[dict]:
        """Fetch top 10 crypto market data from CoinGecko"""
        try:
            url = f"{COINGECKO_API_URL}/coins/markets"
            params = {
                "vs_currency": "usd",
                "order": "market_cap_desc",
                "per_page": 10,
                "page": 1,
                "sparkline": False,
                "locale": "en"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params, timeout=10.0)
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error fetching market data: {e}")
            return []
    
    @staticmethod
    async def fetch_historical_data(coin_id: str, days: int = 30) -> List[List[float]]:
        """Fetch historical price data for a coin"""
        try:
            url = f"{COINGECKO_API_URL}/coins/{coin_id}/market_chart"
            params = {
                "vs_currency": "usd",
                "days": days,
                "interval": "daily"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params, timeout=10.0)
                response.raise_for_status()
                data = response.json()
                return data.get("prices", [])
        except Exception as e:
            logger.error(f"Error fetching historical data for {coin_id}: {e}")
            return []


class DataIngestionService:
    """Service to manage data ingestion into database"""
    
    @staticmethod
    async def ingest_market_data(db: Session) -> None:
        """Fetch and store market data"""
        try:
            market_data = await CoinGeckoService.fetch_market_data()
            
            for coin in market_data:
                crypto = CryptoMarket(
                    symbol=coin["symbol"].upper(),
                    name=coin["name"],
                    price=coin["current_price"],
                    volume=coin["total_volume"] or 0,
                    market_cap=coin["market_cap"],
                    price_change_24h=coin["price_change_percentage_24h"],
                    volume_change_24h=coin.get("volume_change_percentage_24h"),
                    timestamp=datetime.utcnow()
                )
                
                # Check if record exists and update or create
                existing = db.exec(
                    select(CryptoMarket).where(CryptoMarket.symbol == crypto.symbol)
                ).first()
                
                if existing:
                    existing.price = crypto.price
                    existing.volume = crypto.volume
                    existing.market_cap = crypto.market_cap
                    existing.price_change_24h = crypto.price_change_24h
                    existing.volume_change_24h = crypto.volume_change_24h
                    existing.timestamp = crypto.timestamp
                    db.add(existing)
                else:
                    db.add(crypto)
            
            db.commit()
            logger.info(f"Ingested {len(market_data)} crypto market records")
        except Exception as e:
            logger.error(f"Error in market data ingestion: {e}")
            db.rollback()
    
    @staticmethod
    async def ingest_historical_data(db: Session, coin_ids: List[str]) -> None:
        """Fetch and store historical price data"""
        try:
            for coin_id in coin_ids:
                prices = await CoinGeckoService.fetch_historical_data(coin_id)
                
                if not prices:
                    continue
                
                # Get current market data to find volume
                market = db.exec(
                    select(CryptoMarket).where(
                        CryptoMarket.name.ilike(f"%{coin_id}%")
                    )
                ).first()
                
                symbol = market.symbol if market else coin_id.upper()
                
                for price_data in prices[-30:]:  # Last 30 days
                    timestamp_ms, price = price_data[0], price_data[1]
                    timestamp = datetime.fromtimestamp(timestamp_ms / 1000)
                    
                    history = PriceHistory(
                        symbol=symbol,
                        price=price,
                        volume=0,  # CoinGecko doesn't provide volume in this endpoint
                        timestamp=timestamp
                    )
                    db.add(history)
                
                db.commit()
                logger.info(f"Ingested historical data for {coin_id}")
        except Exception as e:
            logger.error(f"Error in historical data ingestion: {e}")
            db.rollback()
