# Test Rework Plan for Pytest Migration

## Issues Identified

1. **Incorrect Test Client**: The tests are using FastAPI's TestClient but the application is using a JSON-RPC server with SimpleJSONRPCServer
2. **Database Setup Mismatch**: The tests are using SQLAlchemy models (Base.metadata) but the actual application is using plain SQLite connections
3. **Missing Dependencies**: The tests need additional dependencies to properly test the JSON-RPC server
4. **Fixture Issues**: The test fixtures are not properly set up for the JSON-RPC server architecture

## Proposed Solution

### 1. Create pytest configuration file
- Create `pytest.ini` in the user-service directory with appropriate configuration
- Configure test discovery and reporting options

### 2. Update requirements-dev.txt
- Add `jsonrpclib-pelix` for testing JSON-RPC servers
- Add any other missing dependencies

### 3. Create a proper test client for JSON-RPC
- Create a custom test client that can communicate with the JSON-RPC server
- Use `jsonrpclib-pelix` or similar library for JSON-RPC communication

### 4. Fix database setup
- Replace SQLAlchemy-based database setup with proper SQLite setup
- Create fixtures that properly initialize and clean up the test database
- Ensure database isolation between tests

### 5. Update test fixtures
- Create a fixture to properly start and stop the JSON-RPC server for testing
- Create fixtures for database setup and teardown
- Ensure proper isolation between tests

### 6. Fix test imports and dependencies
- Remove FastAPI TestClient imports
- Add proper imports for JSON-RPC testing
- Fix any other import issues

### 7. Update test methods
- Fix test methods to work with the JSON-RPC server
- Ensure proper error handling and response validation
- Update assertions to match the actual response format

## Implementation Steps

1. Create pytest.ini configuration file
2. Update requirements-dev.txt with missing dependencies
3. Create a custom JSON-RPC test client
4. Rewrite test fixtures for proper setup and teardown
5. Fix database setup and teardown
6. Update test methods to work with the new setup
7. Run tests and fix any remaining issues
8. Verify all tests pass

## Files to Modify

1. `user-service/pytest.ini` (new file)
2. `user-service/requirements-dev.txt` (update)
3. `user-service/tests/test_user_service.py` (major rewrite)
4. `user-service/tests/conftest.py` (new file for fixtures)
5. `user-service/tests/test_client.py` (new file for custom test client)

## Test Structure After Migration

```
user-service/tests/
├── __init__.py
├── conftest.py          # Pytest fixtures
├── test_client.py       # Custom JSON-RPC test client
├── test_user_service.py # Updated tests
└── test_integration.py  # Additional integration tests (if needed)
```

## Expected Benefits

1. Proper test isolation and reliability
2. Correct testing of JSON-RPC endpoints
3. Better database management in tests
4. Improved test performance
5. Easier maintenance and debugging