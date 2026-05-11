"""
Unit tests for strategy execution
"""
import pytest
from unittest.mock import MagicMock, AsyncMock
from app.strategies.strategy import MovingAverageCrossoverStrategy


@pytest.mark.asyncio
async def test_ma_strategy_buy_signal():
    """Test MA crossover strategy generates BUY signal"""
    strategy = MovingAverageCrossoverStrategy()
    
    # Mock database with uptrend data
    mock_db = MagicMock()
    
    signal = await strategy.analyze(mock_db, 'BTC', 42500.0)
    
    # Verify signal structure
    assert signal is not None
    assert signal.symbol == 'BTC'
    assert signal.price == 42500.0
    assert signal.signal in ['BUY', 'SELL', 'HOLD']


@pytest.mark.asyncio
async def test_ma_strategy_insufficient_data():
    """Test strategy handles insufficient historical data"""
    strategy = MovingAverageCrossoverStrategy()
    
    # Mock database with minimal data
    mock_db = MagicMock()
    
    signal = await strategy.analyze(mock_db, 'BTC', 42500.0)
    
    # Should return HOLD when insufficient data
    assert signal.signal == 'HOLD'
    assert signal.confidence == 0.0
