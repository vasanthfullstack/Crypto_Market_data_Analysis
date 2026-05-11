from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database.db import get_db
from app.models.schemas import CryptoMarket, StrategyResult
from app.models.response import StrategyResultResponse, StrategySignal
from app.strategies.strategy import StrategyExecutor
from typing import List
import json

router = APIRouter(prefix="/strategy", tags=["strategy"])

strategy_executor = StrategyExecutor()


@router.post("/run")
async def run_strategy(symbol: str = None, db: Session = Depends(get_db)):
    """Run strategy on one or all symbols"""
    try:
        if symbol:
            # Run for specific symbol
            crypto = db.exec(
                select(CryptoMarket).where(CryptoMarket.symbol == symbol.upper())
            ).first()
            
            if not crypto:
                raise HTTPException(status_code=404, detail=f"Symbol {symbol} not found")
            
            signals = await strategy_executor.run_all_strategies(
                db, crypto.symbol, crypto.price
            )
            await strategy_executor.save_results(db, crypto.symbol, signals)
            
            return {
                "symbol": crypto.symbol,
                "signals": [
                    {
                        "signal": s.signal,
                        "confidence": s.confidence,
                        "details": s.details
                    }
                    for s in signals
                ]
            }
        else:
            # Run for all symbols
            cryptos = db.exec(select(CryptoMarket)).all()
            results = []
            
            for crypto in cryptos:
                signals = await strategy_executor.run_all_strategies(
                    db, crypto.symbol, crypto.price
                )
                if signals:
                    await strategy_executor.save_results(db, crypto.symbol, signals)
                    results.append({
                        "symbol": crypto.symbol,
                        "signals": [
                            {
                                "signal": s.signal,
                                "confidence": s.confidence,
                                "details": s.details
                            }
                            for s in signals
                        ]
                    })
            
            return {"results": results}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/results", response_model=List[StrategyResultResponse])
async def get_strategy_results(symbol: str = None, limit: int = 10, db: Session = Depends(get_db)):
    """Get latest strategy results"""
    try:
        query = select(StrategyResult).order_by(StrategyResult.timestamp.desc()).limit(limit)
        
        if symbol:
            query = select(StrategyResult).where(
                StrategyResult.symbol == symbol.upper()
            ).order_by(StrategyResult.timestamp.desc()).limit(limit)
        
        results = db.exec(query).all()
        
        return [
            StrategyResultResponse(
                symbol=r.symbol,
                signal=r.signal,
                price=r.price,
                confidence=r.confidence,
                timestamp=r.timestamp,
                strategy_name=r.strategy_name
            )
            for r in results
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
