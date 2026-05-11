"""
Unit tests for data ingestion service
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from app.services.data_service import CoinGeckoService, DataIngestionService


@pytest.mark.asyncio
async def test_fetch_market_data_success():
    """Test successful market data fetching"""
    with patch('httpx.AsyncClient') as mock_client:
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {
                'symbol': 'btc',
                'name': 'Bitcoin',
                'current_price': 42500,
                'total_volume': 28500000000,
                'market_cap': 834000000000,
                'price_change_percentage_24h': 2.35
            }
        ]
        
        mock_client.return_value.__aenter__.return_value.get = AsyncMock(return_value=mock_response)
        
        result = await CoinGeckoService.fetch_market_data()
        assert len(result) > 0
        assert result[0]['name'] == 'Bitcoin'


@pytest.mark.asyncio
async def test_fetch_market_data_error():
    """Test error handling in market data fetching"""
    with patch('httpx.AsyncClient') as mock_client:
        mock_client.return_value.__aenter__.return_value.get = AsyncMock(side_effect=Exception("Network error"))
        
        result = await CoinGeckoService.fetch_market_data()
        assert result == []


def test_analytics_service_ranking():
    """Test analytics ranking functionality"""
    mock_db = MagicMock()
    # Add test logic here
    pass
