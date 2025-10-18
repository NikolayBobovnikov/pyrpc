# Virtual Environment Management System - Architecture Design

## System Overview

A microservices-based virtual environment management system that allows users to create and manage different types of virtual environments (Docker containers, accounts, email setups).

## Architecture Diagram

```mermaid
graph TB
    Client[Client Applications] --> User_Service[User Service<br/>Python + JSON-RPC]
    Client --> Env_Service[Environment Service<br/>Go + JSON-RPC]
    
    User_Service --> DB1[(SQLite<br/>users.db)]
    Env_Service --> DB2[(SQLite<br/>environments.db)]
    
    User_Service -.-> Env_Service
    Env_Service -.-> User_Service
    
    subgraph "Future Migration Path"
        User_Service --> |JSON-RPC → gRPC| User_gRPC[User Service<br/>gRPC]
        Env_Service --> |JSON-RPC → gRPC| Env_gRPC[Environment Service<br/>gRPC]
        
        User_gRPC --> |gRPC → Cap'n Proto| User_Capnp[User Service<br/>Cap'n Proto]
        Env_gRPC --> |gRPC → Cap'n Proto| Env_Capnp[Environment Service<br/>Cap'n Proto]
    end
```

## Service Architecture

### 1. User Service (Python)
**Port**: 5001
**Protocol**: JSON-RPC 2.0 over HTTP
**Responsibilities**:
- User registration and authentication
- Tenant management (CRUD operations)
- User profile management
- Session management

### 2. Environment Service (Go)
**Port**: 5002
**Protocol**: JSON-RPC 2.0 over HTTP
**Responsibilities**:
- Virtual environment CRUD operations
- Environment type management (Docker, accounts, email)
- Environment lifecycle management
- Resource tracking

## Data Models

### User Service Data Models

```python
# User Model
{
    "id": "string (UUID)",
    "username": "string",
    "email": "string",
    "password_hash": "string",
    "tenant_id": "string (UUID)",
    "role": "enum [admin, user]",
    "created_at": "timestamp",
    "updated_at": "timestamp",
    "is_active": "boolean"
}

# Tenant Model
{
    "id": "string (UUID)",
    "name": "string",
    "description": "string",
    "created_by": "string (UUID)",
    "created_at": "timestamp",
    "updated_at": "timestamp",
    "is_active": "boolean"
}

# Session Model
{
    "id": "string (UUID)",
    "user_id": "string (UUID)",
    "token": "string",
    "expires_at": "timestamp",
    "created_at": "timestamp"
}
```

### Environment Service Data Models

```go
// Environment Model
{
    "id": "string (UUID)",
    "name": "string",
    "type": "enum [docker, account, email]",
    "config": "object (type-specific configuration)",
    "owner_id": "string (UUID)",
    "tenant_id": "string (UUID)",
    "status": "enum [creating, running, stopped, error, deleted]",
    "created_at": "timestamp",
    "updated_at": "timestamp",
    "last_accessed": "timestamp"
}

// Environment Type Configurations
DockerConfig: {
    "image": "string",
    "port_mappings": "array",
    "environment_vars": "object",
    "resource_limits": "object"
}

AccountConfig: {
    "account_type": "string",
    "permissions": "array",
    "quota": "object"
}

EmailConfig: {
    "domain": "string",
    "mailbox_size": "number",
    "forwarding": "array"
}
```

## JSON-RPC API Design

### User Service Methods

```json
// Authentication methods
"user.register" - Register new user
"user.login" - Authenticate user and create session
"user.logout" - Invalidate session
"user.validate_session" - Validate session token

// User management (admin only)
"user.create" - Create new user (admin)
"user.get" - Get user by ID
"user.update" - Update user information
"user.delete" - Delete user
"user.list" - List users with pagination

// Tenant management (admin only)
"tenant.create" - Create new tenant
"tenant.get" - Get tenant by ID
"tenant.update" - Update tenant information
"tenant.delete" - Delete tenant
"tenant.list" - List tenants with pagination
```

### Environment Service Methods

```json
// Environment management
"env.create" - Create new environment
"env.get" - Get environment by ID
"env.update" - Update environment configuration
"env.delete" - Delete environment
"env.list" - List environments with filtering

// Environment operations
"env.start" - Start environment
"env.stop" - Stop environment
"env.restart" - Restart environment
"env.get_status" - Get current environment status
"env.get_logs" - Get environment logs

// Environment types
"env.get_types" - Get supported environment types
"env.get_type_config" - Get configuration schema for type
```

## Inter-Service Communication

### Authentication Flow
1. Client authenticates with User Service
2. User Service returns session token
3. Client includes session token in Environment Service requests
4. Environment Service validates token with User Service

### Data Consistency
- Each service manages its own database
- User ID and Tenant ID are shared identifiers
- Environment Service references User Service for validation

## Database Schema

### User Service (SQLite: users.db)

```sql
-- Tenants table
CREATE TABLE tenants (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    created_by TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT 1
);

-- Users table
CREATE TABLE users (
    id TEXT PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    tenant_id TEXT NOT NULL,
    role TEXT DEFAULT 'user',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT 1,
    FOREIGN KEY (tenant_id) REFERENCES tenants(id)
);

-- Sessions table
CREATE TABLE sessions (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    token TEXT UNIQUE NOT NULL,
    expires_at DATETIME NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### Environment Service (SQLite: environments.db)

```sql
-- Environments table
CREATE TABLE environments (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT NOT NULL,
    config TEXT NOT NULL, -- JSON string
    owner_id TEXT NOT NULL,
    tenant_id TEXT NOT NULL,
    status TEXT DEFAULT 'creating',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_accessed DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Environment logs table
CREATE TABLE environment_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    environment_id TEXT NOT NULL,
    level TEXT NOT NULL,
    message TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (environment_id) REFERENCES environments(id)
);
```

## Project Structure

```
virtual-env-management/
├── user-service/              # Python User Service
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models/           # Data models
│   │   ├── handlers/         # JSON-RPC method handlers
│   │   ├── database/         # Database operations
│   │   └── auth/             # Authentication logic
│   ├── requirements.txt
│   ├── config.py
│   └── main.py
├── environment-service/       # Go Environment Service
│   ├── internal/
│   │   ├── models/           # Data models
│   │   ├── handlers/         # JSON-RPC method handlers
│   │   ├── database/         # Database operations
│   │   └── envmgr/           # Environment management logic
│   ├── go.mod
│   ├── go.sum
│   └── main.go
├── clients/                   # Client applications
│   ├── python-client/
│   ├── go-client/
│   └── rust-client/
├── shared/                    # Shared definitions
│   ├── api-definitions/       # API specifications
│   └── schemas/              # Data schemas
├── docker/                    # Docker configurations
├── scripts/                   # Utility scripts
└── docs/                      # Documentation
```

## Migration Strategy

### Phase 1: JSON-RPC Implementation
- Implement basic services with JSON-RPC
- Focus on functionality and learning
- Establish communication patterns

### Phase 2: gRPC Migration
- Define .proto files for service interfaces
- Implement gRPC versions of services
- Compare performance and complexity
- Document migration differences

### Phase 3: Cap'n Proto Exploration
- Define Cap'n Proto schemas
- Implement Cap'n Proto versions
- Performance comparison
- Final recommendations

## Technology Choices Rationale

### JSON-RPC for Initial Implementation
- **Pros**: Simple to implement, easy debugging, language-agnostic
- **Cons**: Lower performance, verbose
- **Why**: Perfect for learning RPC concepts without complex tooling

### Python for User Service
- **Pros**: Rapid development, excellent libraries, easy to understand
- **Why**: User management logic is typically business-rule heavy rather than performance-critical

### Go for Environment Service
- **Pros**: Excellent performance, great concurrency, simple deployment
- **Why**: Environment management may involve resource-intensive operations

### SQLite for Database
- **Pros**: Zero configuration, portable, sufficient for learning
- **Why**: Focus on RPC patterns rather than database complexity

## Next Steps

1. Implement basic JSON-RPC services
2. Create simple client applications
3. Test inter-service communication
4. Document lessons learned
5. Plan gRPC migration strategy