# API Reference

Complete API documentation for the Crypto Market Analytics Application.

## Base URL
```
http://localhost:8000
```

## Authentication
No authentication required for public endpoints.

## Status Codes
- `200` - Success
- `400` - Bad Request (invalid parameters)
- `404` - Not Found (resource doesn't exist)
- `500` - Internal Server Error

---

## Markets Endpoints

### Get All Markets
```
GET /markets
```
Returns current market data for all tracked cryptocurrencies.

**Response:**
```json
[
  {
    "symbol": "BTC",
    "name": "Bitcoin",
    "price": 42500.50,
    "volume": 28500000000,
    "market_cap": 834000000000,
    "price_change_24h": 2.35,
    "timestamp": "2024-05-10T12:00:00"
  }
]
```

### Get Specific Price
```
GET /markets/prices?symbol=BTC
```
Get current price and market data for a specific cryptocurrency.

**Parameters:**
- `symbol` (string, required) - Cryptocurrency symbol (e.g., BTC, ETH)

**Response:**
```json
{
  "symbol": "BTC",
  "name": "Bitcoin",
  "price": 42500.50,
  "volume": 28500000000,
  "market_cap": 834000000000,
  "price_change_24h": 2.35,
  "timestamp": "2024-05-10T12:00:00"
}
```

**Error Examples:**
```json
{
  "detail": "Symbol BTC not found"
}
```

### Get Price History
```
GET /markets/history?symbol=BTC&limit=30
```
Get historical price data for a specific cryptocurrency.

**Parameters:**
- `symbol` (string, required) - Cryptocurrency symbol
- `limit` (integer, optional, default: 30) - Number of historical records to return (max 365)

**Response:**
```json
{
  "symbol": "BTC",
  "data": [
    {
      "timestamp": "2024-04-10T12:00:00",
      "price": 42000.00,
      "volume": 28000000000
    },
    {
      "timestamp": "2024-04-11T12:00:00",
      "price": 42200.00,
      "volume": 28200000000
    }
  ]
}
```

---

## Analytics Endpoints

### Get All Analytics
```
GET /analytics
```
Get calculated analytics for all tracked cryptocurrencies.

**Response:**
```json
[
  {
    "symbol": "BTC",
    "price_change_percentage": 2.35,
    "volume_change_percentage": 5.12,
    "timestamp": "2024-05-10T12:00:00"
  }
]
```

### Get Symbol Analytics
```
GET /analytics/{symbol}
```
Get analytics for a specific cryptocurrency.

**Parameters:**
- `symbol` (string, path parameter, required) - Cryptocurrency symbol

**Response:**
```json
{
  "symbol": "BTC",
  "price_change_percentage": 2.35,
  "volume_change_percentage": 5.12,
  "timestamp": "2024-05-10T12:00:00"
}
```

### Get Rankings by Price Change
```
GET /analytics/rankings/by-price-change
```
Get all cryptocurrencies ranked by 24-hour price change.

**Response:**
```json
{
  "rankings": [
    {
      "symbol": "BTC",
      "name": "Bitcoin",
      "price": 42500.50,
      "price_change": 2.35,
      "volume_change": 5.12
    },
    {
      "symbol": "ETH",
      "name": "Ethereum",
      "price": 2250.30,
      "price_change": 1.50,
      "volume_change": 3.20
    }
  ]
}
```

### Get Rankings by Volume Change
```
GET /analytics/rankings/by-volume-change
```
Get all cryptocurrencies ranked by 24-hour volume change.

**Response:**
```json
{
  "rankings": [
    {
      "symbol": "BTC",
      "name": "Bitcoin",
      "price": 42500.50,
      "price_change": 2.35,
      "volume_change": 15.50
    }
  ]
}
```

---

## Strategy Endpoints

### Run Strategy
```
POST /strategy/run?symbol=BTC
```
Execute all trading strategies for specified cryptocurrency(ies).

**Parameters:**
- `symbol` (string, optional) - Cryptocurrency symbol. If omitted, runs strategy for all cryptocurrencies.

**Response (Single Symbol):**
```json
{
  "symbol": "BTC",
  "signals": [
    {
      "signal": "BUY",
      "confidence": 0.85,
      "details": {
        "short_ma": 42500.00,
        "long_ma": 41500.00,
        "short_window": 5,
        "long_window": 20,
        "ma_ratio": 1.0241
      }
    },
    {
      "signal": "HOLD",
      "confidence": 0.50,
      "details": {
        "window_days": 7,
        "threshold": 5.0,
        "price_change_percent": 2.35
      }
    }
  ]
}
```

**Response (All Symbols):**
```json
{
  "results": [
    {
      "symbol": "BTC",
      "signals": [...]
    },
    {
      "symbol": "ETH",
      "signals": [...]
    }
  ]
}
```

**Signal Types:**
- `BUY` - Buy signal with confidence level (0-1)
- `SELL` - Sell signal with confidence level (0-1)
- `HOLD` - Hold/neutral signal

### Get Strategy Results
```
GET /strategy/results?symbol=BTC&limit=10
```
Get historical strategy execution results.

**Parameters:**
- `symbol` (string, optional) - Filter by cryptocurrency symbol
- `limit` (integer, optional, default: 10) - Number of results to return

**Response:**
```json
[
  {
    "symbol": "BTC",
    "signal": "BUY",
    "price": 42500.50,
    "confidence": 0.85,
    "timestamp": "2024-05-10T12:00:00",
    "strategy_name": "Moving Average Crossover"
  },
  {
    "symbol": "BTC",
    "signal": "SELL",
    "price": 42300.00,
    "confidence": 0.72,
    "timestamp": "2024-05-09T15:30:00",
    "strategy_name": "Momentum"
  }
]
```

---

## Health Check

### Verify API Status
```
GET /health
```
Simple health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

---

## cURL Examples

### Get all markets
```bash
curl -X GET "http://localhost:8000/markets"
```

### Get Bitcoin price
```bash
curl -X GET "http://localhost:8000/markets/prices?symbol=BTC"
```

### Get Bitcoin price history (last 7 days)
```bash
curl -X GET "http://localhost:8000/markets/history?symbol=BTC&limit=7"
```

### Get Bitcoin analytics
```bash
curl -X GET "http://localhost:8000/analytics/BTC"
```

### Run strategy for Bitcoin
```bash
curl -X POST "http://localhost:8000/strategy/run?symbol=BTC"
```

### Get strategy results for Ethereum
```bash
curl -X GET "http://localhost:8000/strategy/results?symbol=ETH&limit=5"
```

### Get price change rankings
```bash
curl -X GET "http://localhost:8000/analytics/rankings/by-price-change"
```

---

## Rate Limiting

Currently no rate limiting is implemented. Production deployments should include:
- Rate limiting per IP: 1000 requests/hour
- Rate limiting per endpoint: Vary based on computation cost
- Implement via middleware or reverse proxy

---

## Pagination

Pagination not currently implemented. Future versions should support:
- Offset/limit pagination
- Cursor-based pagination for time-series data
- Standard pagination headers

---

## Versioning

Current API version: `v1`

Future versions may be available at:
- `/api/v2/markets`
- `/api/v2/analytics`

Backwards compatibility maintained for at least 2 major versions.

---

**API Version**: 1.0
**Last Updated**: May 2026
