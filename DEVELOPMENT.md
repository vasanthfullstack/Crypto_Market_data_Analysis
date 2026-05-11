# Development Guide

## Getting Started with Development

### First-Time Setup

1. Clone the repository
2. Follow the setup instructions in README.md
3. Create a `.env` file from `.env.example`
4. Run `start.bat` (Windows) or `start.sh` (Mac/Linux)

## Project Workflow

### Adding a New API Endpoint

1. **Define the route** in `/backend/app/api/[module].py`:
```python
@router.get("/new-endpoint")
async def new_endpoint(db: Session = Depends(get_db)):
    try:
        result = SomeService.do_something(db)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

2. **Define response model** in `/backend/app/models/response.py`:
```python
class NewResponse(BaseModel):
    field1: str
    field2: float
```

3. **Test the endpoint** via FastAPI docs at `http://localhost:8000/docs`

### Adding a New Strategy

1. **Implement strategy class** in `/backend/app/strategies/strategy.py`:
```python
class NewStrategy:
    def __init__(self):
        self.name = "New Strategy"
    
    async def analyze(self, db: Session, symbol: str, current_price: float) -> Optional[StrategySignal]:
        # Implementation
        return StrategySignal(...)
```

2. **Register in StrategyExecutor**:
```python
def __init__(self):
    self.strategies = {
        "new_strategy": NewStrategy(),
        # ... existing strategies
    }
```

3. **Test via API**:
```bash
curl -X POST "http://localhost:8000/strategy/run?symbol=BTC"
```

### Adding a Frontend Component

1. **Create component** in `/frontend/src/components/NewComponent.jsx`:
```jsx
import React, { useState, useEffect } from 'react'
import { cryptoAPI } from '../api/client'
import '../styles/NewComponent.css'

export default function NewComponent() {
    // Component logic
}
```

2. **Add styles** in `/frontend/src/styles/NewComponent.css`

3. **Import in App.jsx** and add to navigation

## Common Development Tasks

### Viewing API Documentation
- Interactive: http://localhost:8000/docs
- Alternative: http://localhost:8000/redoc

### Database Debugging

```python
# In Python shell
from app.database.db import SessionLocal
from app.models.schemas import CryptoMarket
from sqlmodel import select

db = SessionLocal()
markets = db.exec(select(CryptoMarket)).all()
for m in markets:
    print(f"{m.symbol}: ${m.price}")
```

### Resetting Database

```bash
# Simply delete the database file
rm backend/crypto_market.db  # Linux/Mac
del backend\crypto_market.db  # Windows
# App will recreate it on next run
```

### Frontend Development Tips

- Use React DevTools browser extension for debugging
- Check Network tab for API calls
- Use `console.log()` or debugger for breakpoints
- Hot module reloading automatically refreshes on file save

### Backend Development Tips

- Use FastAPI's automatic documentation at `/docs`
- Run with `--reload` flag for auto-restart on changes
- Use Python debugger: `import pdb; pdb.set_trace()`
- Check logs for error messages

## Testing

### Run Backend Tests
```bash
cd backend
source venv/bin/activate  # venv\Scripts\activate on Windows
pytest
pytest -v  # Verbose output
pytest --cov  # With coverage
```

### Run Frontend Tests
```bash
cd frontend
npm test
```

## Debugging

### Backend
1. Add breakpoint: `import pdb; pdb.set_trace()`
2. Inspect variables at breakpoint
3. Use `print()` for quick debugging

### Frontend
1. Open DevTools: F12
2. Set breakpoints in Sources tab
3. Use Network tab to inspect API calls
4. Check Console for JavaScript errors

## Code Style

### Python
- Follow PEP 8 guidelines
- Use type hints for function parameters
- Document complex functions with docstrings

### JavaScript/JSX
- Use camelCase for variables
- Arrow functions for simple callbacks
- Descriptive component names (PascalCase)
- Comment complex logic

## Performance Profiling

### Backend
```python
import cProfile
cProfile.run('function_to_profile()')
```

### Frontend
- Use Lighthouse in DevTools
- Check Performance tab for rendering issues
- Monitor Network tab for API performance

## Common Issues & Solutions

### Backend won't start
```
Error: Port 8000 already in use
Solution: Change port with --port 8001 or kill process
```

### Frontend can't reach backend
```
Error: CORS error or 404
Solution: Check backend is running on http://localhost:8000
         Check API_URL in frontend/src/api/client.js
```

### Database locked error
```
Error: database is locked
Solution: Restart backend server or check for concurrent access
```

### No market data showing
```
Reason: API hasn't fetched data yet
Solution: Wait 1-2 minutes or manually trigger via POST /strategy/run
```

## Best Practices

1. **Commit frequently**: Small, meaningful commits
2. **Write tests**: Especially for new features
3. **Update documentation**: Keep README and comments current
4. **Code review**: Have someone review changes
5. **Use branches**: Feature branches for new work
6. **Test before committing**: Run tests locally first

## Performance Optimization Tips

1. **Database**: Add indexes for frequently queried columns
2. **API**: Implement caching for expensive operations
3. **Frontend**: Lazy load components and images
4. **Backend**: Use async/await for I/O operations

## Resources

- FastAPI Docs: https://fastapi.tiangolo.com/
- React Docs: https://react.dev/
- SQLAlchemy: https://docs.sqlalchemy.org/
- CoinGecko API: https://www.coingecko.com/en/api

---

**Version**: 1.0
**Last Updated**: May 2026
