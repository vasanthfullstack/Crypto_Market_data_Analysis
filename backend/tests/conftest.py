"""
Fixtures and configuration for pytest
"""
import pytest
import os
from sqlmodel import create_engine, Session, SQLModel
from sqlmodel.pool import StaticPool

# Use in-memory SQLite for tests
@pytest.fixture
def test_db():
    """Create test database session"""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
