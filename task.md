# Technical Task Python Full-Stack Developer

```
Crypto Market Data & Analytics Application
```
## 1. Objective

Build a small crypto market data and analytics application that demonstrates your ability
to:

```
 Design clean backend APIs in Python
 Ingest and store market data
 Perform basic analytical computations
 Implement a simple strategy / algo module
 Deliver a usable web or cross-platform frontend
```
This task is intended to evaluate architecture, code quality, and reasoning, not
production readiness.

## 2. Data Source & API Access (Important)

You may use **any ONE** of the following public data sources:

**Option A – CoinGecko API (Recommended)**

```
 Website: https://www.coingecko.com/en/api
 Free tier
 No API key required
```
Example endpoints:

https://api.coingecko.com/api/v3/coins/markets

https://api.coingecko.com/api/v3/coins/{id}/market_chart

**Option B – Binance Public API**

```
 Website: https://binance-docs.github.io/apidocs/spot/en/
 No API key required for market data
```
Example endpoints:


GET /api/v3/klines

GET /api/v3/ticker/24hr

Note : you can combine both coingecko + binance public API’s (or) other public API’s

## 3. Functional Requirements

**Market Data Ingestion**

```
 Fetch price and volume data for at least top 10 crypto assets
 Store the following fields:
o Symbol
o Price
o Volume
o Timestamp
 Data may be fetched:
o On application startup
o Via a scheduled background job
o Or manually via an API endpoint
```
```
3.2 Backend API
```
```
Implement REST APIs similar to:
```
```
Market Data
```
```
GET /markets
```
```
GET /prices?symbol=BTC
```
```
GET /history?symbol=BTC&limit=
```
```
Analytics
```
```
GET /analytics
```
```
Analytics may include:
```
```
 Price percentage change
```

 Volume percentage change
 Simple ranking of assets

```
Strategy / Algo
```
```
POST /strategy/run
```
```
GET /strategy/results
```
```
The strategy module should:
```
 Use stored historical data
 Apply a basic rule-based strategy
 Output BUY / SELL / HOLD signals

## 4. Analytics & Strategy Logic

```
Analytics
```
```
Implement basic analytics such as:
```
 Price change over a configurable window
 Volume change over a configurable window
 Simple momentum or trend indicator

```
Strategy
```
 Use historical price data
 Apply one simple strategy (e.g., moving average crossover, momentum threshold)
 Strategy logic should be:
o Isolated
o Extensible
o Easy to test

## 5. Frontend Application

Build a minimal frontend that:

 Lists crypto assets

 Displays price and volume charts


```
 Shows analytics output
 Displays strategy signals
 Allows triggering the strategy execution
Design expectations:
 Functional and clean
 Responsive (desktop/mobile)
 No heavy styling required
```
**6. Technical Stack Requirements**

Backend (Required)

```
 Python 3.10+
 FastAPI
 Pydantic
 SQLAlchemy / SQLModel (if FastAPI used)
 PostgreSQL or SQLite
 Async API endpoints
```
Data & Analytics

```
 Pandas
 NumPy
```
Frontend (Choose One)

```
 React or Next.js
 React Native or
 Flutter
```
Background Jobs (Preferred)

```
 Celery / RQ / APScheduler
```
**8. Time Expectation**


⏱ **120 – 160 hours**

**9. Documentation Requirements**

Include a README with:

```
 Setup instructions
 Data source used
 Architecture overview
 Strategy explanation
 Assumptions and limitations
 Possible improvements
```
**Important Note for Candidates**

This assignment is intended to reflect **real-world engineering scenarios** and the type
of work involved in building data-driven applications. It is **not** expected to be perfect or
production-ready.

Our evaluation will focus primarily on **system structure, clarity of thought, and
technical tradeoffs** , rather than feature completeness or visual refinement.

We also recognize and **respect the time and effort** required to complete this
assignment. For that reason, the scope is intentionally limited and the review will be
conducted thoughtfully and fairly.

In addition, this assignment offers an opportunity to gain practical exposure to how real-
world projects are structured and how cryptocurrency market data is typically processed
and analyzed within modern software systems.

We value thoughtful design decisions, clean implementation, and clear communication
throughout the process



