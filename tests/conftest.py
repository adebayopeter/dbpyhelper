"""
Pytest configuration and shared fixtures
"""
import os
import pytest
from unittest.mock import Mock, MagicMock
from sqlalchemy import create_engine, text


@pytest.fixture(scope="session")
def test_env():
    """Set up test environment variables"""
    os.environ.setdefault("OPENAI_API_KEY", "sk-test-key-mock")
    os.environ.setdefault("ANTHROPIC_API_KEY", "sk-ant-test-key-mock")
    os.environ.setdefault("GOOGLE_API_KEY", "test-key-mock")


@pytest.fixture
def mock_llm_response():
    """Mock LLM response for testing"""
    return {
        "content": '{"issues": [], "summary": {"total": 0}}',
        "model": "mock-model",
        "usage": {
            "prompt_tokens": 10,
            "completion_tokens": 20,
            "total_tokens": 30
        },
        "finish_reason": "stop"
    }


@pytest.fixture
def sqlite_engine():
    """Create a temporary SQLite database for testing"""
    engine = create_engine("sqlite:///:memory:")

    with engine.connect() as conn:
        # Create test schema
        conn.execute(text("""
            CREATE TABLE users (
                id INTEGER PRIMARY KEY,
                email TEXT NOT NULL UNIQUE,
                name TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))

        conn.execute(text("""
            CREATE TABLE orders (
                id INTEGER PRIMARY KEY,
                user_id INTEGER,
                total REAL,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """))

        # Insert test data
        conn.execute(text("""
            INSERT INTO users (id, email, name) VALUES
            (1, 'user1@example.com', 'User One'),
            (2, 'user2@example.com', 'User Two'),
            (3, 'user3@example.com', 'User Three')
        """))

        conn.execute(text("""
            INSERT INTO orders (id, user_id, total, status) VALUES
            (1, 1, 99.99, 'completed'),
            (2, 1, 149.99, 'pending'),
            (3, 2, 299.99, 'completed')
        """))

        conn.commit()

    yield engine

    engine.dispose()


@pytest.fixture
def sample_schema():
    """Sample database schema for testing"""
    return {
        "database_type": "postgresql",
        "tables": [
            {
                "name": "users",
                "columns": [
                    {"name": "id", "type": "INTEGER", "nullable": False},
                    {"name": "email", "type": "VARCHAR(255)", "nullable": False},
                    {"name": "name", "type": "VARCHAR(255)", "nullable": True},
                    {"name": "created_at", "type": "TIMESTAMP", "nullable": True},
                ],
                "indexes": [
                    {"name": "users_pkey", "columns": ["id"], "unique": True}
                ],
                "constraints": [
                    {"type": "PRIMARY KEY", "columns": ["id"]},
                    {"type": "UNIQUE", "columns": ["email"]}
                ]
            },
            {
                "name": "orders",
                "columns": [
                    {"name": "id", "type": "INTEGER", "nullable": False},
                    {"name": "user_id", "type": "INTEGER", "nullable": True},
                    {"name": "total", "type": "NUMERIC", "nullable": True},
                    {"name": "created_at", "type": "TIMESTAMP", "nullable": True},
                ],
                "indexes": [
                    {"name": "orders_pkey", "columns": ["id"], "unique": True}
                ],
                "constraints": [
                    {"type": "PRIMARY KEY", "columns": ["id"]},
                    {"type": "FOREIGN KEY", "columns": ["user_id"], "references": "users(id)"}
                ]
            }
        ],
        "indexes": [],
        "constraints": []
    }


# Markers for different test types
def pytest_configure(config):
    """Configure custom pytest markers"""
    config.addinivalue_line(
        "markers", "unit: mark test as a unit test"
    )
    config.addinivalue_line(
        "markers", "integration: mark test as an integration test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )
