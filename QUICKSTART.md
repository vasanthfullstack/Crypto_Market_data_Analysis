# Quick Start Guide

Get the Crypto Market Analytics Application running in 5 minutes!

## Prerequisites

- Python 3.10+
- Node.js 16+
- Internet connection

## Installation & Launch

### Windows Users

1. **Download and Extract**
   - Unzip the project folder

2. **Run the Startup Script**
   ```bash
   start.bat
   ```
   This will:
   - Create virtual environment
   - Install Python dependencies
   - Install Node packages
   - Start both backend and frontend

3. **Open in Browser**
   - Frontend: http://localhost:5173
   - Backend Docs: http://localhost:8000/docs

### Mac/Linux Users

1. **Download and Extract**
   - Unzip the project folder

2. **Make Script Executable**
   ```bash
   chmod +x start.sh
   ```

3. **Run the Startup Script**
   ```bash
   ./start.sh
   ```

4. **Open in Browser**
   - Frontend: http://localhost:5173
   - Backend Docs: http://localhost:8000/docs

## Manual Setup (Alternative)

### Terminal 1 - Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Terminal 2 - Frontend

```bash
cd frontend
npm install
npm run dev
```

## First Steps

1. **Visit the Frontend**
   - Open http://localhost:5173 in your browser

2. **View Market Data**
   - Click "Market Data" tab
   - See current prices for top 10 cryptos
   - Data auto-refreshes every minute

3. **Check Price Charts**
   - Click "Price Charts" tab
   - Select a cryptocurrency from dropdown
   - View 30-day price history

4. **Explore Analytics**
   - Click "Analytics" tab
   - See rankings by price or volume change

5. **Run Trading Strategy**
   - Click "Trading Strategy" tab
   - Click "Run Strategy" button
   - View generated BUY/SELL/HOLD signals

6. **View API Documentation**
   - Open http://localhost:8000/docs
   - Try endpoints interactively

## Common Tasks

### Add New Cryptocurrency to Display

1. Edit `/frontend/src/components/Strategy.jsx`
2. Add to the cryptocurrency list:
   ```jsx
   <option value="NEW_SYMBOL">Name (SYMBOL)</option>
   ```

### Customize Data Refresh Rate

1. Edit `/backend/app/scheduler.py`
2. Change interval hours:
   ```python
   IntervalTrigger(hours=1)  # Change to hours=2, etc.
   ```

### Export Data

1. Use API endpoint: `GET /markets/history?symbol=BTC`
2. Format as CSV/Excel using spreadsheet tools

## Troubleshooting

### Port Already in Use

**Problem**: "Address already in use"

**Solution**:
```bash
# Kill process on port 8000 (Backend)
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:8000 | xargs kill -9

# Or use different port
uvicorn app.main:app --reload --port 8001
```

### No Market Data Showing

**Problem**: Frontend shows "Loading..." forever

**Solution**:
1. Check backend is running: http://localhost:8000/health
2. Wait 1-2 minutes for initial data fetch
3. Check browser console for errors (F12)
4. Manually trigger data fetch: `POST /strategy/run`

### CORS Error

**Problem**: "Access to XMLHttpRequest blocked by CORS"

**Solution**:
1. Ensure backend is running on http://localhost:8000
2. Check frontend API_URL in `/frontend/src/api/client.js`
3. Restart both frontend and backend

### Database Error

**Problem**: "database is locked"

**Solution**:
1. Restart backend server
2. Delete `crypto_market.db` file to reset
3. App will create new database on startup

## Next Steps

- Read [README.md](README.md) for detailed documentation
- Review [ARCHITECTURE.md](ARCHITECTURE.md) for design details
- Check [API_REFERENCE.md](API_REFERENCE.md) for all endpoints
- See [DEVELOPMENT.md](DEVELOPMENT.md) for development tips

## Getting Help

1. **API Issues**: Check http://localhost:8000/docs
2. **Frontend Issues**: Open browser DevTools (F12)
3. **Backend Issues**: Check console output
4. **Data Issues**: Verify CoinGecko API is accessible

## Performance Tips

- Market data updates every hour automatically
- All calculations done server-side for better performance
- Charts render efficiently with Chart.js
- Database queries optimized with indexes

---

**Version**: 1.0
**Created**: May 2026
**Status**: Ready to Use ✅
