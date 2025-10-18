# Virtual Environment Management System

A microservices-based virtual environment management system with support for multiple RPC frameworks.

## Overview

This project implements a virtual environment management system that allows users to create and manage different types of virtual environments:
- Docker containers
- Account environments
- Email service environments

The system is designed as a learning project to explore different RPC frameworks:
1. **JSON-RPC**: Simple, human-readable protocol for initial development
2. **gRPC**: High-performance binary protocol for production use
3. **Cap'n Proto**: Ultra-high-performance zero-copy protocol for maximum efficiency

## Architecture

The system consists of two microservices:
- **User Service (Python)**: Handles user authentication, registration, and tenant management
- **Environment Service (Go)**: Manages virtual environments (Docker, accounts, email)

Both services use JSON-RPC for communication, with clear migration paths to gRPC and Cap'n Proto.

## Features

- User registration and authentication
- Tenant management (admin-only)
- CRUD operations for virtual environments
- Environment lifecycle management (start/stop/restart)
- Multi-language client support (Python, Go, Rust, C++)
- Comprehensive performance comparison

## Getting Started

### Prerequisites
- Python 3.8+
- Go 1.19+
- Docker (optional, for containerized deployment)
- SQLite3

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd virtual-env-management

# Set up the development environment
make setup

# Build the services
make build

# Run the services
make run-user-service
make run-env-service
```

### Testing

```bash
# Run unit tests
make test
```

## Project Structure

```
virtual-env-management/
├── README.md
├── Makefile
├── .gitignore
├── .env.example
├── docs/
├── scripts/
├── shared/
├── user-service/              # Python User Service
├── environment-service/       # Go Environment Service
├── clients/                   # Client applications
├── grpc-protos/               # Protocol Buffer definitions
├── capnp-schemas/             # Cap'n Proto schemas
├── tests/                     # Integration and end-to-end tests
└── deployment/                # Deployment configurations
```

## Migration Strategy

1. **Phase 1**: Implement JSON-RPC services (current state)
2. **Phase 2**: Migrate to gRPC for better performance
3. **Phase 3**: Explore Cap'n Proto for maximum performance

## Learning Objectives

- Understand differences between RPC frameworks
- Experience with multi-language microservices development
- Learn performance optimization techniques
- Master system migration strategies

## License

MIT License