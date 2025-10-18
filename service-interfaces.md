# Service Interface Specifications

## JSON-RPC 2.0 Standard

All services will follow JSON-RPC 2.0 specification:
- Request format: `{"jsonrpc": "2.0", "method": "method.name", "params": {...}, "id": 1}`
- Response format: `{"jsonrpc": "2.0", "result": {...}, "id": 1}`
- Error format: `{"jsonrpc": "2.0", "error": {"code": -32601, "message": "Method not found"}, "id": 1}`

## User Service Interface (Port 5001)

### Authentication Methods

#### user.register
**Description**: Register a new user
**Parameters**:
```json
{
  "username": "string (3-50 chars)",
  "email": "string (valid email)",
  "password": "string (8+ chars)",
  "tenant_id": "string (UUID, optional for self-registration)"
}
```
**Success Response**:
```json
{
  "user_id": "string (UUID)",
  "username": "string",
  "email": "string",
  "tenant_id": "string (UUID)",
  "role": "user",
  "created_at": "string (ISO 8601)"
}
```
**Errors**:
- -32602: Invalid params (validation failed)
- -32001: Username already exists
- -32002: Email already exists
- -32003: Tenant not found

#### user.login
**Description**: Authenticate user and create session
**Parameters**:
```json
{
  "username": "string",
  "password": "string"
}
```
**Success Response**:
```json
{
  "session_id": "string (UUID)",
  "token": "string (JWT)",
  "user_id": "string (UUID)",
  "username": "string",
  "role": "string",
  "tenant_id": "string (UUID)",
  "expires_at": "string (ISO 8601)"
}
```
**Errors**:
- -32602: Invalid params
- -32004: Invalid credentials
- -32005: Account disabled

#### user.logout
**Description**: Invalidate user session
**Parameters**:
```json
{
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token

#### user.validate_session
**Description**: Validate session token (used by other services)
**Parameters**:
```json
{
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "valid": true,
  "user_id": "string (UUID)",
  "username": "string",
  "role": "string",
  "tenant_id": "string (UUID)",
  "expires_at": "string (ISO 8601)"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32007: Session expired

### User Management Methods (Admin Only)

#### user.create
**Description**: Create new user (admin operation)
**Parameters**:
```json
{
  "username": "string",
  "email": "string",
  "password": "string",
  "tenant_id": "string (UUID)",
  "role": "string (admin|user)"
}
```
**Success Response**: Same as user.register
**Errors**: Same as user.register plus:
- -32008: Insufficient permissions

#### user.get
**Description**: Get user by ID
**Parameters**:
```json
{
  "user_id": "string (UUID)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "username": "string",
  "email": "string",
  "tenant_id": "string (UUID)",
  "role": "string",
  "created_at": "string (ISO 8601)",
  "updated_at": "string (ISO 8601)",
  "is_active": "boolean"
}
```
**Errors**:
- -32602: Invalid params
- -32009: User not found
- -32008: Insufficient permissions

#### user.update
**Description**: Update user information
**Parameters**:
```json
{
  "user_id": "string (UUID)",
  "updates": {
    "email": "string (optional)",
    "role": "string (optional)",
    "is_active": "boolean (optional)"
  }
}
```
**Success Response**: Same as user.get with updated values
**Errors**:
- -32602: Invalid params
- -32009: User not found
- -32008: Insufficient permissions

#### user.delete
**Description**: Delete user (soft delete)
**Parameters**:
```json
{
  "user_id": "string (UUID)"
}
```
**Success Response**:
```json
{
  "success": true,
  "message": "User deleted successfully"
}
```
**Errors**:
- -32602: Invalid params
- -32009: User not found
- -32008: Insufficient permissions

#### user.list
**Description**: List users with pagination
**Parameters**:
```json
{
  "tenant_id": "string (UUID, optional)",
  "role": "string (optional)",
  "is_active": "boolean (optional)",
  "page": "number (default: 1)",
  "limit": "number (default: 20, max: 100)"
}
```
**Success Response**:
```json
{
  "users": [
    {
      "id": "string (UUID)",
      "username": "string",
      "email": "string",
      "tenant_id": "string (UUID)",
      "role": "string",
      "created_at": "string (ISO 8601)",
      "is_active": "boolean"
    }
  ],
  "pagination": {
    "page": "number",
    "limit": "number",
    "total": "number",
    "total_pages": "number"
  }
}
```
**Errors**:
- -32602: Invalid params
- -32008: Insufficient permissions

### Tenant Management Methods (Admin Only)

#### tenant.create
**Description**: Create new tenant
**Parameters**:
```json
{
  "name": "string (1-100 chars)",
  "description": "string (optional)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "name": "string",
  "description": "string",
  "created_by": "string (UUID)",
  "created_at": "string (ISO 8601)",
  "is_active": true
}
```
**Errors**:
- -32602: Invalid params
- -32008: Insufficient permissions

#### tenant.get
**Description**: Get tenant by ID
**Parameters**:
```json
{
  "tenant_id": "string (UUID)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "name": "string",
  "description": "string",
  "created_by": "string (UUID)",
  "created_at": "string (ISO 8601)",
  "updated_at": "string (ISO 8601)",
  "is_active": "boolean"
}
```
**Errors**:
- -32602: Invalid params
- -32010: Tenant not found
- -32008: Insufficient permissions

#### tenant.update
**Description**: Update tenant information
**Parameters**:
```json
{
  "tenant_id": "string (UUID)",
  "updates": {
    "name": "string (optional)",
    "description": "string (optional)",
    "is_active": "boolean (optional)"
  }
}
```
**Success Response**: Same as tenant.get with updated values
**Errors**:
- -32602: Invalid params
- -32010: Tenant not found
- -32008: Insufficient permissions

#### tenant.delete
**Description**: Delete tenant (soft delete)
**Parameters**:
```json
{
  "tenant_id": "string (UUID)"
}
```
**Success Response**:
```json
{
  "success": true,
  "message": "Tenant deleted successfully"
}
```
**Errors**:
- -32602: Invalid params
- -32010: Tenant not found
- -32008: Insufficient permissions

#### tenant.list
**Description**: List tenants with pagination
**Parameters**:
```json
{
  "is_active": "boolean (optional)",
  "page": "number (default: 1)",
  "limit": "number (default: 20, max: 100)"
}
```
**Success Response**:
```json
{
  "tenants": [
    {
      "id": "string (UUID)",
      "name": "string",
      "description": "string",
      "created_at": "string (ISO 8601)",
      "is_active": "boolean"
    }
  ],
  "pagination": {
    "page": "number",
    "limit": "number",
    "total": "number",
    "total_pages": "number"
  }
}
```
**Errors**:
- -32602: Invalid params
- -32008: Insufficient permissions

## Environment Service Interface (Port 5002)

### Environment Management Methods

#### env.create
**Description**: Create new environment
**Parameters**:
```json
{
  "name": "string (1-100 chars)",
  "type": "string (docker|account|email)",
  "config": "object (type-specific configuration)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "name": "string",
  "type": "string",
  "config": "object",
  "owner_id": "string (UUID)",
  "tenant_id": "string (UUID)",
  "status": "creating",
  "created_at": "string (ISO 8601)"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32011: Invalid environment type
- -32012: Invalid configuration

#### env.get
**Description**: Get environment by ID
**Parameters**:
```json
{
  "env_id": "string (UUID)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "name": "string",
  "type": "string",
  "config": "object",
  "owner_id": "string (UUID)",
  "tenant_id": "string (UUID)",
  "status": "string",
  "created_at": "string (ISO 8601)",
  "updated_at": "string (ISO 8601)",
  "last_accessed": "string (ISO 8601)"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32013: Environment not found
- -32014: Access denied

#### env.update
**Description**: Update environment configuration
**Parameters**:
```json
{
  "env_id": "string (UUID)",
  "updates": {
    "name": "string (optional)",
    "config": "object (optional)"
  },
  "token": "string (session token)"
}
```
**Success Response**: Same as env.get with updated values
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32013: Environment not found
- -32014: Access denied
- -32015: Cannot update running environment

#### env.delete
**Description**: Delete environment
**Parameters**:
```json
{
  "env_id": "string (UUID)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "success": true,
  "message": "Environment deleted successfully"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32013: Environment not found
- -32014: Access denied

#### env.list
**Description**: List environments with filtering
**Parameters**:
```json
{
  "type": "string (optional)",
  "status": "string (optional)",
  "owner_id": "string (UUID, optional)",
  "page": "number (default: 1)",
  "limit": "number (default: 20, max: 100)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "environments": [
    {
      "id": "string (UUID)",
      "name": "string",
      "type": "string",
      "status": "string",
      "owner_id": "string (UUID)",
      "created_at": "string (ISO 8601)",
      "last_accessed": "string (ISO 8601)"
    }
  ],
  "pagination": {
    "page": "number",
    "limit": "number",
    "total": "number",
    "total_pages": "number"
  }
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token

### Environment Operations

#### env.start
**Description**: Start environment
**Parameters**:
```json
{
  "env_id": "string (UUID)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "status": "running",
  "message": "Environment started successfully"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32013: Environment not found
- -32014: Access denied
- -32016: Start operation failed

#### env.stop
**Description**: Stop environment
**Parameters**:
```json
{
  "env_id": "string (UUID)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "status": "stopped",
  "message": "Environment stopped successfully"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32013: Environment not found
- -32014: Access denied
- -32017: Stop operation failed

#### env.restart
**Description**: Restart environment
**Parameters**:
```json
{
  "env_id": "string (UUID)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "status": "running",
  "message": "Environment restarted successfully"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32013: Environment not found
- -32014: Access denied
- -32018: Restart operation failed

#### env.get_status
**Description**: Get current environment status
**Parameters**:
```json
{
  "env_id": "string (UUID)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "id": "string (UUID)",
  "status": "string",
  "last_updated": "string (ISO 8601)",
  "details": "object (status-specific information)"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32013: Environment not found
- -32014: Access denied

#### env.get_logs
**Description**: Get environment logs
**Parameters**:
```json
{
  "env_id": "string (UUID)",
  "lines": "number (default: 100, max: 1000)",
  "level": "string (debug|info|warn|error, optional)",
  "token": "string (session token)"
}
```
**Success Response**:
```json
{
  "logs": [
    {
      "timestamp": "string (ISO 8601)",
      "level": "string",
      "message": "string"
    }
  ],
  "total_lines": "number"
}
```
**Errors**:
- -32602: Invalid params
- -32006: Invalid session token
- -32013: Environment not found
- -32014: Access denied

### Environment Type Information

#### env.get_types
**Description**: Get supported environment types
**Parameters**: None
**Success Response**:
```json
{
  "types": [
    {
      "name": "docker",
      "description": "Docker container environments",
      "supported_operations": ["start", "stop", "restart", "logs"]
    },
    {
      "name": "account",
      "description": "Account-based environments",
      "supported_operations": ["start", "stop", "status"]
    },
    {
      "name": "email",
      "description": "Email service environments",
      "supported_operations": ["start", "stop", "restart", "logs"]
    }
  ]
}
```

#### env.get_type_config
**Description**: Get configuration schema for environment type
**Parameters**:
```json
{
  "type": "string (docker|account|email)"
}
```
**Success Response**:
```json
{
  "type": "string",
  "config_schema": {
    "type": "object",
    "properties": {
      // Type-specific configuration schema
    },
    "required": ["field1", "field2"]
  },
  "example": {
    // Example configuration
  }
}
```
**Errors**:
- -32602: Invalid params
- -32011: Invalid environment type

## Standard Error Codes

| Code | Meaning | Description |
|------|---------|-------------|
| -32700 | Parse error | Invalid JSON was received |
| -32600 | Invalid Request | The JSON sent is not a valid Request object |
| -32601 | Method not found | The method does not exist |
| -32602 | Invalid params | Invalid method parameters |
| -32603 | Internal error | Internal JSON-RPC error |
| -32001 | Username exists | Username already registered |
| -32002 | Email exists | Email already registered |
| -32003 | Tenant not found | Tenant ID does not exist |
| -32004 | Invalid credentials | Username/password mismatch |
| -32005 | Account disabled | User account is disabled |
| -32006 | Invalid session | Session token is invalid or expired |
| -32007 | Session expired | Session token has expired |
| -32008 | Insufficient permissions | User lacks required permissions |
| -32009 | User not found | User ID does not exist |
| -32010 | Tenant not found | Tenant ID does not exist |
| -32011 | Invalid environment type | Environment type not supported |
| -32012 | Invalid configuration | Environment configuration is invalid |
| -32013 | Environment not found | Environment ID does not exist |
| -32014 | Access denied | User cannot access this environment |
| -32015 | Cannot update | Cannot update environment in current state |
| -32016 | Start failed | Environment start operation failed |
| -32017 | Stop failed | Environment stop operation failed |
| -32018 | Restart failed | Environment restart operation failed |

## Authentication Pattern

All methods (except authentication methods) require a session token in the parameters. The service will:

1. Extract the token from the request
2. Call `user.validate_session` on the User Service
3. Check if the user has permission for the requested operation
4. Proceed with the operation if authorized

This pattern ensures centralized authentication and authorization while keeping services loosely coupled.