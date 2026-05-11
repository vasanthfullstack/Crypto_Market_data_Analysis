from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database.db import get_db
from app.models.schemas import CryptoMarket
from app.models.response import CryptoMarketResponse
from typing import List
from datetime import datetime

router = APIRouter(prefix="/markets", tags=["markets"])


@router.get("", response_model=List[CryptoMarketResponse])
async def get_markets(db: Session = Depends(get_db)):
    """Get all market data"""
    try:
        markets = db.exec(select(CryptoMarket)).all()
        return [
            CryptoMarketResponse(
                symbol=m.symbol,
                name=m.name,
                price=m.price,
                volume=m.volume,
                market_cap=m.market_cap,
                price_change_24h=m.price_change_24h,
                timestamp=m.timestamp
            )
            for m in markets
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/prices", response_model=CryptoMarketResponse)
async def get_price(symbol: str, db: Session = Depends(get_db)):
    """Get price for a specific symbol"""
    try:
        market = db.exec(
            select(CryptoMarket).where(CryptoMarket.symbol == symbol.upper())
        ).first()
        
        if not market:
            raise HTTPException(status_code=404, detail=f"Symbol {symbol} not found")
        
        return CryptoMarketResponse(
            symbol=market.symbol,
            name=market.name,
            price=market.price,
            volume=market.volume,
            market_cap=market.market_cap,
            price_change_24h=market.price_change_24h,
            timestamp=market.timestamp
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history")
async def get_history(symbol: str, limit: int = 30, db: Session = Depends(get_db)):
    """Get price history for a symbol"""
    try:
        from app.models.schemas import PriceHistory
        
        if limit > 365:
            limit = 365
        
        history = db.exec(
            select(PriceHistory)
            .where(PriceHistory.symbol == symbol.upper())
            .order_by(PriceHistory.timestamp.desc())
            .limit(limit)
        ).all()
        
        if not history:
            raise HTTPException(status_code=404, detail=f"No history found for {symbol}")
        
        return {
            "symbol": symbol.upper(),
            "data": [
                {
                    "timestamp": h.timestamp,
                    "price": h.price,
                    "volume": h.volume
                }
                for h in reversed(history)
            ]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
