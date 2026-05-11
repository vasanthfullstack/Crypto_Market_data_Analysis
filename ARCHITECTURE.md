# Architecture & Design Decisions

## System Overview

This document explains the architectural decisions and design patterns used in the Crypto Market Analytics application.

## Clean Architecture Principles

### Separation of Concerns

```
Presentation Layer (FastAPI Routes)
        ↓
Application Layer (Services)
        ↓
Domain Layer (Models & Business Logic)
        ↓
Data Access Layer (Database)
```

### Directory Structure Rationale

**`/api`** - Route handlers
- RESTful endpoints mapped to HTTP methods
- Input validation and error handling
- Thin layer that delegates to services

**`/services`** - Business logic
- `data_service.py`: External API integration and data fetching
- `analytics_service.py`: Data analysis calculations
- Stateless, easily testable functions
- Can be called from different contexts

**`/models`** - Data definitions
- `schemas.py`: SQLModel database models
- `response.py`: Pydantic response schemas
- Type safety and validation

**`/strategies`** - Trading algorithms
- Independent strategy implementations
- Easy to extend with new strategies
- Each strategy isolated from others

**`/database`** - Data persistence
- Database connection management
- Session lifecycle
- Query utilities

## Design Patterns Used

### 1. Service Locator Pattern
Services are instantiated and managed centrally. New features can be added without modifying existing code.

```python
class StrategyExecutor:
    def __init__(self):
        self.strategies = {
            "ma_crossover": MovingAverageCrossoverStrategy(),
            "momentum": MomentumStrategy()
        }
```

### 2. Repository Pattern (via SQLAlchemy)
Database access abstracted behind service layer. Easy to switch between SQLite and PostgreSQL.

### 3. Dependency Injection
FastAPI's Depends system injects database session:
```python
@app.get("/markets")
async def get_markets(db: Session = Depends(get_db)):
    ...
```

### 4. Async/Await Pattern
AsyncIO for non-blocking I/O operations, better resource utilization.

### 5. Strategy Pattern
Different strategies implement common interface for easy swapping.

## Database Design

### Schema Normalization

**CryptoMarket** - Current snapshot
- Denormalized for quick access to latest prices
- Updated hourly via background job

**PriceHistory** - Time-series data
- Normalized structure for efficient querying by time range
- Indexed on (symbol, timestamp) for range queries

**StrategyResult** - Audit trail
- Immutable records of strategy execution
- Maintains historical context for backtesting

### Indexing Strategy

```sql
CREATE INDEX idx_crypto_symbol ON crypto_market(symbol);
CREATE INDEX idx_history_symbol_time ON price_history(symbol, timestamp);
CREATE INDEX idx_strategy_symbol ON strategy_result(symbol);
```

## API Design

### RESTful Endpoints

Follows REST conventions:
- `/markets` - Collection resource
- `/markets/prices?symbol=BTC` - Filtered resource
- `/analytics/{symbol}` - Specific resource
- `POST /strategy/run` - Action endpoint

### Error Handling

```python
try:
    # Business logic
except SpecificException as e:
    raise HTTPException(status_code=400, detail=str(e))
except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))
```

### Response Standardization

All responses use Pydantic models for type safety and automatic validation.

## Frontend Architecture

### Component Hierarchy

```
App
├── MarketData (Grid of price cards)
├── PriceChart (Historical data visualization)
├── Analytics (Ranked table view)
└── Strategy (Strategy results)
```

### State Management

Simple component-level state using React hooks:
- No Redux needed for this application scope
- Each component manages its own data fetching

### API Abstraction

Centralized API client in `/api/client.js`:
- Single point for backend URL configuration
- Consistent error handling
- Easy to mock for testing

## Performance Optimizations

### Backend
1. **Database Indexes**: Fast lookups on frequently queried columns
2. **Async Operations**: Non-blocking I/O for API calls
3. **Connection Pooling**: Reuse database connections
4. **Lazy Loading**: Only load data when requested

### Frontend
1. **Code Splitting**: Separate chunks for each route (potential)
2. **Lazy Component Loading**: Load components on demand
3. **Memoization**: Prevent unnecessary re-renders
4. **Debouncing**: Reduce API calls on user input

## Security Considerations

### Current Implementation
- No authentication (public API)
- No rate limiting implemented
- No input sanitization (assumed Pydantic handles it)

### Production Improvements Needed
- API authentication (JWT or OAuth2)
- Rate limiting per endpoint
- CORS configuration
- Input validation hardening
- SQL injection prevention (SQLAlchemy handles it)
- XSS prevention (React escapes by default)

## Scalability Considerations

### Horizontal Scaling

**Backend**:
- Stateless design allows multiple instances
- Background jobs can be distributed (Redis + Celery)
- Database as single source of truth

**Frontend**:
- Static builds can be served from CDN
- No server-side rendering needed

### Vertical Scaling

**Database**:
- Current SQLite limited to single connection
- Easy migration to PostgreSQL for concurrency
- Add read replicas for heavy read workloads

**Backend**:
- Can add caching layer (Redis)
- Implement message queues for long operations

## Testing Strategy

### Unit Tests
- Mock external dependencies (API calls, database)
- Test individual functions in isolation
- Fast execution, high coverage

### Integration Tests
- Test services with real database
- Use in-memory SQLite for tests
- Verify API endpoints work correctly

### Manual Testing
- Postman collection for API testing
- Browser dev tools for frontend debugging
- Network inspection for API interactions

## Deployment Considerations

### Backend
```bash
# Production deployment
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
```

### Frontend
```bash
# Build and serve static files
npm run build
# Serve dist/ folder via web server
```

### Database Migration
- Use SQLAlchemy migrations if switching databases
- Keep seed data in version control
- Backup before schema changes

## Future Architectural Changes

1. **Event-Driven Architecture**: Use message broker for data updates
2. **Microservices**: Separate strategies into independent services
3. **Machine Learning Pipeline**: Add data science infrastructure
4. **Real-time Updates**: WebSocket support for live data
5. **Distributed Cache**: Redis for frequent queries
6. **GraphQL API**: Alternative to REST for more flexible queries

---

**Document Version**: 1.0
**Last Updated**: May 2026
