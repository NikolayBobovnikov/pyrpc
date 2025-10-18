import os
import tempfile
import pytest
import subprocess
import time
import requests
from app.database.connection import DatabaseConnection
from app.config.settings import settings

# Set test database path
from app.config.settings import settings

TEST_DATABASE = "test.db"
TEST_PORT = settings.SERVER_PORT
# Use localhost for testing to ensure connectivity
TEST_URL = f"http://127.0.0.1:{TEST_PORT}"

@pytest.fixture(scope="session")
def test_db():
    """Create a temporary test database"""
    # Use a temporary file for the test database
    with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp:
        test_db_path = tmp.name
    
    # Update settings for test
    settings.DATABASE_URL = f"sqlite:///{test_db_path}"
    
    # Create database connection and ensure file exists
    db = DatabaseConnection()
    db._create_database_if_not_exists()
    
    yield test_db_path
    
    # Cleanup
    if os.path.exists(test_db_path):
        os.unlink(test_db_path)

@pytest.fixture(scope="session")
def test_server(test_db):
    """Start the test server directly in the test process"""
    # Update settings for test
    from app.config.settings import settings
    settings.DATABASE_URL = f"sqlite:///{test_db}"
    settings.SERVER_PORT = TEST_PORT
    settings.SERVER_HOST = "127.0.0.1"
    
    # Debug: Print settings
    print(f"Test server settings: HOST={settings.SERVER_HOST}, PORT={settings.SERVER_PORT}")
    print(f"Test database: {settings.DATABASE_URL}")
    
    # Import and create server
    from app.server import create_server
    server = create_server()
    
    # Debug: Check if server is created
    print(f"Server created: {server}")
    print(f"Server address: {server.server.server_address}")
    
    # Start the server
    server.start()
    
    # Debug: Check if server is running
    print(f"Server is_running: {server.is_running}")
    
    # Wait for server to start
    max_wait = 10
    wait_interval = 0.5
    for i in range(int(max_wait / wait_interval)):
        time.sleep(wait_interval)
        
        # Debug: Check server status
        print(f"Attempt {i+1}: Server is_running: {server.is_running}")
        
        # Try to connect to the server
        try:
            response = requests.post(
                TEST_URL,
                json={
                    "jsonrpc": "2.0",
                    "method": "system.listMethods",
                    "params": [],
                    "id": "1"
                },
                timeout=1
            )
            if response.status_code == 200:
                print(f"Server started successfully after {i * wait_interval} seconds")
                break
        except requests.exceptions.ConnectionError as e:
            print(f"Connection error on attempt {i+1}: {e}")
            if i == int(max_wait / wait_interval) - 1:
                # Last attempt failed
                raise Exception("Server failed to start after maximum wait time")
            continue
    else:
        # Timeout reached
        raise Exception("Server failed to start after maximum wait time")
    
    yield server
    
    # Stop the server
    server.stop()

@pytest.fixture(scope="session")
def test_client(test_server):
    """Create a JSON-RPC client for testing"""
    # Wait for server to be ready
    max_retries = 10
    for i in range(max_retries):
        try:
            # Test connection
            response = requests.post(
                TEST_URL,
                json={
                    "jsonrpc": "2.0",
                    "method": "system.listMethods",
                    "params": [],
                    "id": "1"
                },
                timeout=1
            )
            if response.status_code == 200:
                # Return the client instance, not the response
                from tests.test_client import JSONRPCClient
                return JSONRPCClient(TEST_URL)
        except Exception:
            if i == max_retries - 1:
                raise
            time.sleep(0.5)
    
    raise Exception("Failed to connect to test server")

@pytest.fixture(autouse=True)
def clear_database(test_db):
    """Clear database before and after each test"""
    # Clear database before test
    db = DatabaseConnection()
    db._clear_database()
    
    yield
    
    # Clear database after test
    db = DatabaseConnection()
    db._clear_database()