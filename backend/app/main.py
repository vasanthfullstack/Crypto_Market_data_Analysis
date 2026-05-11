import logging
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database.db import create_db_and_tables
from app.api import markets, analytics, strategy
from app.scheduler import JobScheduler
from fastapi.middleware.cors import CORSMiddleware

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize scheduler
scheduler = JobScheduler()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle"""
    # Startup
    create_db_and_tables()
    logger.info("Database tables created")
    
    scheduler.start()
    logger.info("Application started")
    
    # Fetch initial data
    from app.services.data_service import DataIngestionService
    import asyncio
    from sqlmodel import Session
    from app.database.db import engine

    db = Session(engine)
    try:
        await DataIngestionService.ingest_market_data(db)
        await DataIngestionService.ingest_historical_data(
            db,
            [
                "bitcoin",
                "ethereum",
                "solana",
                "ripple",
                "cardano",
                "dogecoin",
                "binancecoin",
                "avalanche-2",
                "polkadot",
                "chainlink"
            ]
        )
        logger.info("Initial market data ingestion completed")
    except Exception as e:
        logger.error(f"Error during initial data ingestion: {e}")
    finally:
        db.close()
    
    yield
    
    # Shutdown
    scheduler.shutdown()
    logger.info("Application shutdown")


# Create FastAPI app
app = FastAPI(
    title="Crypto Market Analytics API",
    description="API for cryptocurrency market data and analytics",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(markets.router)
app.include_router(analytics.router)
app.include_router(strategy.router)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Crypto Market Analytics API",
        "docs": "/docs",
        "version": "1.0.0"
    }
