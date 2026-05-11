# Crypto Market Data & Analytics Application

A full-stack application for real-time cryptocurrency market data ingestion, analytics, and algorithmic trading signal generation. Built with Python FastAPI backend, React frontend, and SQLAlchemy ORM.

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Setup Instructions](#setup-instructions)
- [API Documentation](#api-documentation)
- [Strategy Explanation](#strategy-explanation)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Assumptions & Limitations](#assumptions--limitations)
- [Future Improvements](#future-improvements)

## 🎯 Overview

This application demonstrates:

- **Clean Backend Architecture**: RESTful APIs built with FastAPI and Pydantic validation
- **Data Ingestion Pipeline**: Automated fetching from CoinGecko public API
- **Market Analytics**: Real-time calculation of price/volume changes and asset rankings
- **Trading Strategies**: Rule-based algorithmic trading signal generation
- **Modern Frontend**: React application with interactive charts and responsive UI
- **Background Jobs**: Scheduled data updates using APScheduler

### Key Features

- ✅ Real-time market data for top 10 cryptocurrencies
- ✅ 30-day price history with visualization
- ✅ Price and volume analytics with rankings
- ✅ Two trading strategies: Moving Average Crossover & Momentum
- ✅ RESTful API endpoints for all functionality
- ✅ Responsive web interface with dark mode support
- ✅ Auto-refresh market data every hour

## 🏗️ Architecture

### System Design

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React)                         │
│  - Market Data Display                                      │
│  - Price Charts (Chart.js)                                  │
│  - Analytics Dashboard                                      │
│  - Strategy Results Viewer                                  │
└──────────────────────┬──────────────────────────────────────┘
                       │ HTTP/REST
┌──────────────────────▼──────────────────────────────────────┐
│                  FastAPI Backend                             │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              REST API Endpoints                        │ │
│  │  /markets       - Market data endpoints                │ │
│  │  /analytics     - Analytics computation                │ │
│  │  /strategy      - Strategy execution & results         │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │         Core Services                                  │ │
│  │  - DataIngestionService: CoinGecko API integration     │ │
│  │  - AnalyticsService: Price/volume calculations         │ │
│  │  - StrategyExecutor: Trading signal generation         │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │         APScheduler                                    │ │
│  │  - Hourly market data refresh                          │ │
│  │  - Background job management                           │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────────┬──────────────────────────────────────┘
                       │ SQL
┌──────────────────────▼──────────────────────────────────────┐
│              SQLite Database                                │
│  - CryptoMarket: Current market data                        │
│  - PriceHistory: 30-day historical prices                  │
│  - StrategyResult: Trading signal records                  │
└──────────────────────────────────────────────────────────────┘
```

### Data Flow

1. **Initialization**: App starts, database tables created
2. **Initial Fetch**: Background job fetches top 10 cryptos from CoinGecko
3. **Scheduled Updates**: Every hour, market data automatically refreshed
4. **User Requests**: Frontend requests analytics/strategies via REST API
5. **Strategy Execution**: Algorithms analyze historical data, generate signals
6. **Results Storage**: All signals saved to database for audit trail

## 💻 Tech Stack

### Backend
- **Framework**: FastAPI 0.104+
- **ORM**: SQLAlchemy 2.0 with SQLModel
- **Async**: AsyncIO with httpx
- **Database**: SQLite (easily swappable to PostgreSQL)
- **Scheduling**: APScheduler
- **Data Processing**: Pandas, NumPy
- **Validation**: Pydantic v2
- **Server**: Uvicorn

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **HTTP Client**: Axios
- **Charts**: Chart.js with react-chartjs-2
- **Styling**: CSS3 with responsive design

### Data Source
- **API**: CoinGecko Public API (no authentication required)
- **Update Frequency**: Hourly
- **Coverage**: Top 10 cryptocurrencies by market cap

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10+
- Node.js 16+ and npm
- Git

### Backend Setup

1. **Clone repository and navigate to backend**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   # On Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables (optional)**
   ```bash
   # Create .env file
   DATABASE_URL=sqlite:///./crypto_market.db
   ```

5. **Run the backend server**
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

   The API will be available at `http://localhost:8000`
   - API Docs: `http://localhost:8000/docs`
   - Alternative Docs: `http://localhost:8000/redoc`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Set API endpoint (optional)**
   ```bash
   # Frontend defaults to http://localhost:8000
   # To use different endpoint, set environment variable
   export REACT_APP_API_URL=http://your-api-url
   ```

4. **Run development server**
   ```bash
   npm run dev
   ```

   Frontend will be available at `http://localhost:5173`

5. **Build for production**
   ```bash
   npm run build
   ```

## 📡 API Documentation

### Base URL
```
http://localhost:8000
```

### Authentication
No authentication required for public endpoints.

### Market Data Endpoints

#### Get All Markets
```
GET /markets
```
Returns current market data for all 10 cryptos.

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

#### Get Specific Price
```
GET /markets/prices?symbol=BTC
```

#### Get Price History
```
GET /markets/history?symbol=BTC&limit=30
```
Returns historical price data for specified period.

### Analytics Endpoints

#### Get All Analytics
```
GET /analytics
```
Returns calculated analytics for all assets.

#### Get Symbol Analytics
```
GET /analytics/{symbol}
```

#### Get Rankings
```
GET /analytics/rankings/by-price-change
GET /analytics/rankings/by-volume-change
```

### Strategy Endpoints

#### Run Strategy
```
POST /strategy/run?symbol=BTC
```
Execute all strategies for specified symbol (or all if symbol omitted).

**Response:**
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
    }
  ]
}
```

#### Get Strategy Results
```
GET /strategy/results?symbol=BTC&limit=10
```
Retrieve historical strategy execution results.

## 📊 Strategy Explanation

### 1. Moving Average Crossover Strategy

**Concept**: Compares short-term and long-term moving averages to identify trends.

**Implementation**:
- Short MA: Last 5 days
- Long MA: Last 20 days
- Threshold: 1% to filter noise

**Signals**:
- **BUY**: Short MA > Long MA (bullish crossover)
- **SELL**: Short MA < Long MA (bearish crossover)  
- **HOLD**: MAs within 1% threshold

**Confidence Calculation**:
```
confidence = min(0.95, (MA_ratio - 1) * 10)
```

**Example**:
- If prices trending up: short MA rises faster
- Crossover signal indicates momentum shift
- Confidence increases with divergence magnitude

### 2. Momentum Strategy

**Concept**: Measures price acceleration over a time window.

**Implementation**:
- Time Window: 7 days
- Threshold: ±5% price change

**Signals**:
- **BUY**: Price change > +5% (strong uptrend)
- **SELL**: Price change < -5% (strong downtrend)
- **HOLD**: Between thresholds

**Confidence Calculation**:
```
confidence = min(0.95, abs(price_change) / 10)
```

### Strategy Isolation & Extensibility

**Design Principles**:
1. Each strategy is independent class
2. Strategies implement common interface
3. StrategyExecutor manages execution
4. Easy to add new strategies:
   ```python
   class RsiStrategy:
       async def analyze(self, db, symbol, price):
           # Implementation
           return StrategySignal(...)
   
   # Register in StrategyExecutor
   self.strategies["rsi"] = RsiStrategy()
   ```

## 📁 Project Structure

```
crypto-analytics/
│
├── backend/
│   ├── requirements.txt           # Python dependencies
│   └── app/
│       ├── main.py               # FastAPI application entry
│       ├── scheduler.py           # Background job configuration
│       │
│       ├── api/                   # API route handlers
│       │   ├── markets.py         # Market data endpoints
│       │   ├── analytics.py       # Analytics endpoints
│       │   └── strategy.py        # Strategy endpoints
│       │
│       ├── models/                # Data models
│       │   ├── schemas.py         # SQLModel database schemas
│       │   └── response.py        # Pydantic response models
│       │
│       ├── services/              # Business logic
│       │   ├── data_service.py    # Data ingestion & CoinGecko API
│       │   └── analytics_service.py # Analytics calculations
│       │
│       ├── strategies/            # Trading strategies
│       │   └── strategy.py        # Strategy implementations
│       │
│       └── database/              # Database configuration
│           └── db.py              # SQLAlchemy setup & session
│
├── frontend/
│   ├── package.json               # Node dependencies
│   ├── vite.config.js            # Vite configuration
│   ├── index.html                # HTML entry point
│   │
│   └── src/
│       ├── main.jsx              # React entry point
│       ├── App.jsx               # Main app component
│       │
│       ├── api/
│       │   └── client.js         # Axios API client
│       │
│       ├── components/           # React components
│       │   ├── MarketData.jsx    # Market data display
│       │   ├── PriceChart.jsx    # Price chart visualization
│       │   ├── Analytics.jsx     # Analytics dashboard
│       │   └── Strategy.jsx      # Strategy results viewer
│       │
│       ├── styles/              # Component stylesheets
│       │   ├── MarketData.css
│       │   ├── PriceChart.css
│       │   ├── Analytics.css
│       │   └── Strategy.css
│       │
│       └── index.css            # Global styles
│
└── README.md                     # This file
```

## ⚙️ Configuration

### Database Configuration

**SQLite (Default)**:
```python
DATABASE_URL = "sqlite:///./crypto_market.db"
```

**PostgreSQL**:
```python
DATABASE_URL = "postgresql://user:password@localhost/crypto_db"
pip install psycopg2-binary
```

### Environment Variables

Create `.env` file in backend:
```
DATABASE_URL=sqlite:///./crypto_market.db
LOG_LEVEL=INFO
```

### CoinGecko API

- No API key required
- Rate limit: ~50 requests/minute
- Free tier sufficient for this application
- Alternative: Combine with Binance API if needed

## 🎯 Assumptions & Limitations

### Assumptions

1. **Crypto Symbol Mapping**: Assumes CoinGecko symbol format matches symbol field
2. **Data Quality**: Assumes CoinGecko data is accurate and consistently available
3. **Network Stability**: Assumes consistent internet connectivity for API calls
4. **Single User**: Application designed for single-user environment
5. **Historical Data**: Assumes 30 days of historical data sufficient for strategies
6. **No Transaction Costs**: Strategies ignore fees/slippage

### Limitations

1. **No Real Trading**: Application generates signals only, doesn't execute trades
2. **Limited Historical Data**: Only 30 days stored (can be extended)
3. **Single Database**: Uses SQLite (good for dev, limited concurrency)
4. **No Authentication**: Public API, no user isolation
5. **Simplified Strategies**: Moving average and momentum are basic indicators
6. **UTC Only**: All timestamps in UTC
7. **Top 10 Only**: Limited to top 10 cryptos by market cap
8. **No Risk Management**: No position sizing or stop-loss logic

### Potential Issues

- **API Rate Limiting**: May occur with heavy usage
- **Data Synchronization**: Frontend caches may stale between refreshes
- **Memory Usage**: Large history could consume significant memory
- **Edge Cases**: Handling when insufficient historical data available

## 🚀 Future Improvements

### Short Term (1-2 weeks)

- [ ] Add more technical indicators (RSI, MACD, Bollinger Bands)
- [ ] Implement strategy backtesting module
- [ ] Add email/webhook notifications for signals
- [ ] Support for custom cryptocurrency selection
- [ ] Dark mode toggle in frontend
- [ ] Export analytics to CSV/PDF

### Medium Term (1 month)

- [ ] Migrate to PostgreSQL for production
- [ ] Add user authentication and dashboard personalization
- [ ] Implement portfolio tracking
- [ ] Add WebSocket support for real-time updates
- [ ] Multiple strategy ensemble voting
- [ ] Performance metrics dashboard (Sharpe ratio, Sortino ratio)

### Long Term (2+ months)

- [ ] Machine learning model for signal prediction
- [ ] Integration with real trading exchanges (with caution)
- [ ] Risk management module (position sizing, stop-loss)
- [ ] Advanced backtesting engine with optimization
- [ ] Mobile app (React Native)
- [ ] Paper trading simulation
- [ ] Multi-timeframe analysis
- [ ] Advanced risk/reward visualization

### Technical Debt

- [ ] Add comprehensive unit tests (pytest)
- [ ] Add integration tests
- [ ] API rate limiting middleware
- [ ] Input validation hardening
- [ ] Error handling improvements
- [ ] Logging enhancement
- [ ] Docker containerization
- [ ] CI/CD pipeline setup

## 📝 Development Notes

### Database Schema Diagram

```
CryptoMarket
├── id (PK)
├── symbol (INDEX)
├── name
├── price
├── volume
├── market_cap
├── price_change_24h
├── volume_change_24h
└── timestamp

PriceHistory
├── id (PK)
├── symbol (INDEX)
├── price
├── volume
├── timestamp (INDEX)

StrategyResult
├── id (PK)
├── symbol (INDEX)
├── signal (BUY/SELL/HOLD)
├── price
├── confidence
├── strategy_name
├── details (JSON)
└── timestamp
```

### Key Design Decisions

1. **SQLAlchemy ORM**: Chose for clean data access layer and migration support
2. **SQLModel**: Combines Pydantic validation with SQLAlchemy for type safety
3. **Async FastAPI**: Better performance and scalability for I/O operations
4. **APScheduler**: Flexible background job management
5. **React + Vite**: Modern frontend stack with excellent DX
6. **Chart.js**: Lightweight, responsive charting library

### Performance Considerations

- Database queries indexed on frequently searched columns
- API responses cached where appropriate
- Frontend implements debouncing for user inputs
- Batch operations for bulk inserts/updates
- Lazy loading of chart data

## 🤝 Contributing

This is an evaluation project. For improvements:

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Submit pull request with clear description

## 📄 License

This project is for educational purposes.

## 👨‍💼 Contact & Support

For issues or questions:
1. Check existing documentation
2. Review error logs in backend console
3. Inspect network requests in browser dev tools
4. Check database file integrity

---

**Last Updated**: May 2026
**Version**: 1.0.0
**Status**: Fully Functional ✅
