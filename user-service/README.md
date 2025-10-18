# User Service - Python JSON-RPC Implementation

A microservice for user and tenant management using JSON-RPC over HTTP.

## Overview

This service provides authentication, user management, and tenant management functionality for the virtual environment management system. It implements the JSON-RPC 2.0 protocol as specified in the service interfaces documentation.

## Features
- User registration and authentication
- Session management with JWT tokens
- Tenant management (admin-only)
- User management (admin-only)
- Cross-service authentication validation

## Technology Stack
- Python 3.8+
- JSON-RPC 2.0 over HTTP
- SQLite database
- JWT for session management
- Flask for HTTP server

## Installation

```bash
cd user-service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Development Setup

### Quick Start (Recommended)

Run the automated setup script:

```bash
./setup.sh
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Run tests to verify the setup

### Manual Setup

Install development dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Running the Service

```bash
python app/main.py
```

The service will run on http://localhost:5001

## Testing

This project uses pytest for testing. The test suite includes comprehensive tests for all user and tenant management operations.

### Running Tests

#### Using Makefile (Recommended)

```bash
# See all available commands
make help

# Run all tests
make test

# Run with verbose output
make test-verbose

# Run with coverage report (generates HTML report in htmlcov/)
make test-coverage

# Run specific test
make test-specific TEST=test_register_user

# Clean up cache and temporary files
make clean
```

#### From Command Line

```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=term-missing

# Run specific test
pytest tests/test_user_service.py::test_register_user -v

# Run with debug output
pytest tests/test_user_service.py::test_register_user -v -s
```

#### From VS Code

The project is configured for VS Code testing integration:

1. **Install the Python extension** for VS Code if not already installed
2. **Open the Command Palette** (Ctrl+Shift+P or Cmd+Shift+P)
3. **Select "Python: Configure Tests"** and choose "pytest"
4. **Tests should now appear** in the Testing sidebar (click the beaker icon)

If tests are not discovered:
1. Open VS Code settings (Ctrl+,)
2. Search for "python testing"
3. Ensure "Python > Testing: Pytest Enabled" is checked
4. Ensure "Python > Testing: Unittest Enabled" is unchecked
5. Reload VS Code window

#### Debugging Tests

Use the VS Code debug configurations:
1. Open the Run and Debug panel (Ctrl+Shift+D)
2. Select "Debug Pytest" to run all tests with debugging
3. Select "Debug Specific Test" to run a specific test with debugging

### Test Structure

- `tests/conftest.py` - Pytest fixtures for server and database setup
- `tests/test_client.py` - Custom JSON-RPC client for testing
- `tests/test_user_service.py` - Main test suite with 13 test cases

### Test Coverage

The test suite achieves 56% code coverage, testing:
- User registration and validation
- User authentication and session management
- User CRUD operations
- Tenant CRUD operations
- Error handling scenarios

## API Documentation

See [`../service-interfaces.md`](../service-interfaces.md) for complete API specifications.