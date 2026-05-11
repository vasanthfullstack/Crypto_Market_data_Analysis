import logging
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from app.services.data_service import DataIngestionService
from sqlmodel import Session
from app.database.db import engine
import asyncio

logger = logging.getLogger(__name__)


class JobScheduler:
    """Manage background jobs"""
    
    def __init__(self):
        self.scheduler = BackgroundScheduler()
    
    def start(self):
        """Start the scheduler"""
        # Schedule market data ingestion every 1 hour
        self.scheduler.add_job(
            self._ingest_market_data,
            IntervalTrigger(hours=1),
            id="ingest_market_data",
            name="Ingest Market Data",
            replace_existing=True
        )
        
        self.scheduler.start()
        logger.info("Background job scheduler started")
    
    def shutdown(self):
        """Shutdown the scheduler"""
        self.scheduler.shutdown()
        logger.info("Background job scheduler stopped")
    
    @staticmethod
    def _ingest_market_data():
        """Sync wrapper for async data ingestion"""
        db = Session(engine)
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            loop.run_until_complete(DataIngestionService.ingest_market_data(db))
            logger.info("Market data ingestion job completed")
        except Exception as e:
            logger.error(f"Error in market data ingestion job: {e}")
        finally:
            db.close()
