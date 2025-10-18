# Project Structure Setup Guide

## Overview

This document outlines the complete project structure for the virtual environment management system with multi-language microservices using JSON-RPC, with clear migration paths to gRPC and Cap'n Proto.

## Root Directory Structure

```
virtual-env-management/
├── README.md                           # Project overview and setup instructions
├── docker-compose.yml                  # Container orchestration for development
├── Makefile                           # Common commands and shortcuts
├── .gitignore                         # Git ignore patterns
├── .env.example                       # Environment variables template
├── docs/                              # Documentation
│   ├── api/                           # API documentation
│   ├── deployment/                    # Deployment guides
│   └── architecture/                  # Architecture diagrams and notes
├── scripts/                           # Utility scripts
│   ├── setup.sh                       # Initial setup script
│   ├── test.sh                        # Testing script
│   └── migrate.sh                     # Migration helpers
├── shared/                            # Shared resources across services
│   ├── schemas/                       # Data schemas and models
│   ├── api-definitions/               # API specifications
│   └── certificates/                  # SSL certificates for services
├── user-service/                      # Python User Service
├── environment-service/               # Go Environment Service
├── clients/                           # Client applications
│   ├── python-client/                 # Python client library
│   ├── go-client/                     # Go client library
│   ├── rust-client/                   # Rust client library
│   └── cpp-client/                    # C++ client library
├── grpc-protos/                       # Protocol Buffer definitions (for migration)
├── capnp-schemas/                     # Cap'n Proto schemas (for migration)
├── tests/                             # Integration and end-to-end tests
│   ├── integration/                   # Cross-service tests
│   ├── performance/                   # Performance benchmarks
│   └── load/                          # Load testing scenarios
└── deployment/                        # Deployment configurations
    ├── docker/                        # Dockerfiles
    ├── kubernetes/                    # K8s manifests
    └── terraform/                     # Infrastructure as code
```

## User Service Structure (Python)

```
user-service/
├── README.md
├── requirements.txt                   # Python dependencies
├── requirements-dev.txt               # Development dependencies
├── setup.py                          # Package setup
├── Dockerfile                        # Docker configuration
├── .env.example                      # Environment variables
├── config/
│   ├── __init__.py
│   ├── settings.py                   # Configuration management
│   └── logging.py                    # Logging configuration
├── app/
│   ├── __init__.py
│   ├── main.py                       # Application entry point
│   ├── server.py                     # JSON-RPC server setup
│   ├── models/                       # Data models
│   │   ├── __init__.py
│   │   ├── user.py                   # User model
│   │   ├── tenant.py                 # Tenant model
│   │   └── session.py                # Session model
│   ├── handlers/                     # JSON-RPC method handlers
│   │   ├── __init__.py
│   │   ├── auth.py                   # Authentication handlers
│   │   ├── user.py                   # User management handlers
│   │   └── tenant.py                 # Tenant management handlers
│   ├── database/                     # Database layer
│   │   ├── __init__.py
│   │   ├── connection.py             # Database connection
│   │   ├── migrations/               # Database migrations
│   │   └── repositories/             # Data access layer
│   │       ├── __init__.py
│   │       ├── user_repository.py
│   │       ├── tenant_repository.py
│   │       └── session_repository.py
│   ├── auth/                         # Authentication logic
│   │   ├── __init__.py
│   │   ├── password.py               # Password hashing
│   │   ├── jwt.py                    # JWT token management
│   │   └── permissions.py            # Permission checking
│   ├── middleware/                   # JSON-RPC middleware
│   │   ├── __init__.py
│   │   ├── auth.py                   # Authentication middleware
│   │   ├── logging.py                # Logging middleware
│   │   └── error.py                  # Error handling middleware
│   └── utils/                        # Utility functions
│       ├── __init__.py
│       ├── validation.py             # Input validation
│       ├── response.py               # Response formatting
│       └── errors.py                 # Custom exceptions
├── tests/                            # Unit tests
│   ├── __init__.py
│   ├── test_models/
│   ├── test_handlers/
│   ├── test_database/
│   └── test_auth/
├── migrations/                       # Database migration scripts
│   └── 001_initial_schema.sql
└── data/                             # Data files
    └── users.db                      # SQLite database file
```

## Environment Service Structure (Go)

```
environment-service/
├── README.md
├── go.mod                            # Go module definition
├── go.sum                            # Go module checksums
├── Dockerfile                        # Docker configuration
├── .env.example                      # Environment variables
├── config/
│   ├── config.go                     # Configuration management
│   └── logging.go                    # Logging configuration
├── cmd/
│   └── server/
│       └── main.go                   # Application entry point
├── internal/
│   ├── server/                       # JSON-RPC server setup
│   │   ├── server.go
│   │   └── handlers.go
│   ├── models/                       # Data models
│   │   ├── environment.go
│   │   ├── environment_config.go
│   │   └── environment_log.go
│   ├── handlers/                     # JSON-RPC method handlers
│   │   ├── environment.go
│   │   ├── operations.go
│   │   └── types.go
│   ├── database/                     # Database layer
│   │   ├── connection.go
│   │   ├── migrations/
│   │   └── repositories/
│   │       ├── environment_repository.go
│   │       └── log_repository.go
│   ├── envmgr/                       # Environment management logic
│   │   ├── docker.go                 # Docker environment management
│   │   ├── account.go                # Account environment management
│   │   ├── email.go                  # Email environment management
│   │   └── interface.go              # Common interface
│   ├── middleware/                   # JSON-RPC middleware
│   │   ├── auth.go                   # Authentication middleware
│   │   ├── logging.go                # Logging middleware
│   │   └── error.go                  # Error handling middleware
│   └── utils/                        # Utility functions
│       ├── validation.go             # Input validation
│       ├── response.go               # Response formatting
│       └── errors.go                 # Custom errors
├── pkg/                              # Public library code
│   └── client/                       # Client library
│       └── client.go
├── tests/                            # Unit tests
│   ├── models/
│   ├── handlers/
│   ├── database/
│   └── envmgr/
├── migrations/                       # Database migration scripts
│   └── 001_initial_schema.sql
└── data/                             # Data files
    └── environments.db               # SQLite database file
```

## Client Libraries Structure

### Python Client

```
clients/python-client/
├── README.md
├── setup.py
├── requirements.txt
├── venv_client/
│   ├── __init__.py
│   ├── user_service.py               # User service client
│   ├── environment_service.py        # Environment service client
│   ├── auth.py                       # Authentication helpers
│   ├── exceptions.py                 # Custom exceptions
│   └── models.py                     # Data models
├── examples/                         # Usage examples
│   ├── basic_usage.py
│   ├── environment_management.py
│   └── admin_operations.py
└── tests/                            # Client tests
    ├── test_user_service.py
    └── test_environment_service.py
```

### Go Client

```
clients/go-client/
├── README.md
├── go.mod
├── go.sum
├── pkg/
│   └── client/
│       ├── user_service.go           # User service client
│       ├── environment_service.go    # Environment service client
│       ├── auth.go                   # Authentication helpers
│       ├── errors.go                 # Custom errors
│       └── models.go                 # Data models
├── examples/                         # Usage examples
│   ├── basic_usage.go
│   ├── environment_management.go
│   └── admin_operations.go
└── tests/                            # Client tests
    ├── user_service_test.go
    └── environment_service_test.go
```

### Rust Client

```
clients/rust-client/
├── README.md
├── Cargo.toml
├── src/
│   ├── lib.rs                        # Library entry point
│   ├── user_service.rs               # User service client
│   ├── environment_service.rs        # Environment service client
│   ├── auth.rs                       # Authentication module
│   ├── models.rs                     # Data models
│   └── error.rs                      # Error handling
├── examples/                         # Usage examples
│   ├── basic_usage.rs
│   ├── environment_management.rs
│   └── admin_operations.rs
└── tests/                            # Integration tests
    ├── integration_tests.rs
    └── user_service_tests.rs
```

### C++ Client

```
clients/cpp-client/
├── README.md
├── CMakeLists.txt                    # Build configuration
├── include/
│   └── venv_client/
│       ├── user_service.hpp          # User service client
│       ├── environment_service.hpp   # Environment service client
│       ├── auth.hpp                  # Authentication helpers
│       ├── models.hpp                # Data models
│       └── error.hpp                 # Error handling
├── src/
│   ├── user_service.cpp
│   ├── environment_service.cpp
│   ├── auth.cpp
│   └── error.cpp
├── examples/                         # Usage examples
│   ├── basic_usage.cpp
│   ├── environment_management.cpp
│   └── admin_operations.cpp
├── tests/                            # Tests
│   ├── test_user_service.cpp
│   └── test_environment_service.cpp
└── third_party/                      # Third-party dependencies
```

## Migration Structure

### gRPC Migration

```
grpc-protos/
├── README.md
├── user_service.proto                # User service definitions
├── environment_service.proto         # Environment service definitions
├── common/
│   ├── types.proto                   # Common types
│   └── errors.proto                  # Error definitions
├── generated/                        # Generated code (gitignored)
│   ├── python/
│   ├── go/
│   ├── rust/
│   └── cpp/
└── scripts/
    ├── generate.sh                   # Code generation script
    └── migrate.sh                    # Migration helpers
```

### Cap'n Proto Migration

```
capnp-schemas/
├── README.md
├── user_service.capnp                # User service definitions
├── environment_service.capnp         # Environment service definitions
├── common/
│   ├── types.capnp                   # Common types
│   └── errors.capnp                  # Error definitions
├── generated/                        # Generated code (gitignored)
│   ├── python/
│   ├── go/
│   ├── rust/
│   └── cpp/
└── scripts/
    ├── generate.sh                   # Code generation script
    └── migrate.sh                    # Migration helpers
```

## Development Tools Configuration

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  user-service:
    build: ./user-service
    ports:
      - "5001:5001"
    environment:
      - DATABASE_URL=sqlite:///data/users.db
      - JWT_SECRET=your-secret-key
    volumes:
      - ./user-service/data:/app/data
    depends_on:
      - user-db

  environment-service:
    build: ./environment-service
    ports:
      - "5002:5002"
    environment:
      - DATABASE_URL=sqlite:///data/environments.db
      - USER_SERVICE_URL=http://user-service:5001
    volumes:
      - ./environment-service/data:/app/data
      - /var/run/docker.sock:/var/run/docker.sock
    depends_on:
      - env-db
      - user-service

  user-db:
    image: sqlite:latest
    volumes:
      - ./user-service/data:/data

  env-db:
    image: sqlite:latest
    volumes:
      - ./environment-service/data:/data

  # Add monitoring, logging, etc. as needed
```

### Makefile

```makefile
# Makefile
.PHONY: help build test clean setup migrate-grpc migrate-capnp

help:
	@echo "Available commands:"
	@echo "  setup         - Set up development environment"
	@echo "  build         - Build all services"
	@echo "  test          - Run all tests"
	@echo "  clean         - Clean build artifacts"
	@echo "  migrate-grpc  - Generate gRPC code"
	@echo "  migrate-capnp - Generate Cap'n Proto code"

setup:
	@echo "Setting up development environment..."
	./scripts/setup.sh

build:
	@echo "Building all services..."
	docker-compose build

test:
	@echo "Running tests..."
	./scripts/test.sh

clean:
	@echo "Cleaning up..."
	docker-compose down -v
	rm -rf */data/*.db
	rm -rf grpc-protos/generated/*
	rm -rf capnp-schemas/generated/*

migrate-grpc:
	@echo "Generating gRPC code..."
	./grpc-protos/scripts/generate.sh

migrate-capnp:
	@echo "Generating Cap'n Proto code..."
	./capnp-schemas/scripts/generate.sh
```

## Setup Script

```bash
#!/bin/bash
# scripts/setup.sh

echo "Setting up Virtual Environment Management System..."

# Create necessary directories
mkdir -p user-service/data
mkdir -p environment-service/data
mkdir -p tests/integration
mkdir -p tests/performance
mkdir -p logs

# Set up Python user service
echo "Setting up Python User Service..."
cd user-service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
cd ..

# Set up Go environment service
echo "Setting up Go Environment Service..."
cd environment-service
go mod download
cd ..

# Set up clients
echo "Setting up client libraries..."
cd clients/python-client
pip install -r requirements.txt
cd ../..

cd clients/go-client
go mod download
cd ../..

cd clients/rust-client
cargo build
cd ../..

# Initialize databases
echo "Initializing databases..."
sqlite3 user-service/data/users.db < user-service/migrations/001_initial_schema.sql
sqlite3 environment-service/data/environments.db < environment-service/migrations/001_initial_schema.sql

echo "Setup complete!"
echo "Run 'make build' to build the services"
echo "Run 'make test' to run tests"
```

## Environment Configuration

### User Service .env.example

```bash
# User Service Environment Variables
DATABASE_URL=sqlite:///data/users.db
JWT_SECRET=your-super-secret-jwt-key-here
JWT_EXPIRATION_HOURS=24
SERVER_HOST=0.0.0.0
SERVER_PORT=5001
LOG_LEVEL=INFO
ENVIRONMENT_SERVICE_URL=http://localhost:5002
```

### Environment Service .env.example

```bash
# Environment Service Environment Variables
DATABASE_URL=sqlite:///data/environments.db
SERVER_HOST=0.0.0.0
SERVER_PORT=5002
USER_SERVICE_URL=http://localhost:5001
LOG_LEVEL=INFO
DOCKER_HOST=unix:///var/run/docker.sock
ENVIRONMENT_DATA_DIR=/app/data/environments
```

## Git Configuration

### .gitignore

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
env.bak/
venv.bak/

# Go
*.exe
*.exe~
*.dll
*.so
*.dylib
*.test
*.out
go.work

# Rust
target/
Cargo.lock

# C++
build/
CMakeCache.txt
CMakeFiles/
cmake_install.cmake
Makefile

# Databases
*.db
*.sqlite
*.sqlite3

# Generated code
grpc-protos/generated/
capnp-schemas/generated/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
logs/
*.log

# Environment
.env
.env.local
.env.*.local

# Docker
.dockerignore
```

This comprehensive project structure provides a solid foundation for implementing the virtual environment management system with clear separation of concerns, easy testing, and smooth migration paths to advanced RPC frameworks.