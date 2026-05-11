from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database.db import get_db
from app.services.analytics_service import AnalyticsService
from app.models.response import AnalyticsResponse
from typing import List

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("", response_model=List[AnalyticsResponse])
async def get_all_analytics(db: Session = Depends(get_db)):
    """Get analytics for all cryptos"""
    try:
        return AnalyticsService.get_all_analytics(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{symbol}", response_model=AnalyticsResponse)
async def get_symbol_analytics(symbol: str, db: Session = Depends(get_db)):
    """Get analytics for a specific symbol"""
    try:
        result = AnalyticsService.get_price_analytics(db, symbol.upper())
        
        if not result:
            raise HTTPException(status_code=404, detail=f"Analytics for {symbol} not found")
        
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/rankings/by-price-change")
async def get_rankings_by_price(db: Session = Depends(get_db)):
    """Get ranked assets by price change"""
    try:
        rankings = AnalyticsService.get_ranked_assets(db, by="price_change")
        return {"rankings": rankings}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/rankings/by-volume-change")
async def get_rankings_by_volume(db: Session = Depends(get_db)):
    """Get ranked assets by volume change"""
    try:
        rankings = AnalyticsService.get_ranked_assets(db, by="volume_change")
        return {"rankings": rankings}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
