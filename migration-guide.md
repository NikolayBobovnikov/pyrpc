# RPC Framework Migration Guide

## Overview

This guide explains how to migrate your virtual environment management system from JSON-RPC to more performant RPC frameworks (gRPC and Cap'n Proto). It provides step-by-step instructions, code examples, and best practices for each migration path.

## Migration Strategy

### Phase 1: JSON-RPC Implementation (Current)
- Simple, easy to debug
- Language-agnostic
- Good for learning and prototyping
- Performance limitations for production

### Phase 2: gRPC Migration
- Significant performance improvement
- Strong typing with Protocol Buffers
- Excellent tooling and ecosystem
- Industry standard for microservices

### Phase 3: Cap'n Proto Exploration
- Maximum performance with zero-copy
- Modern async/await support
- Advanced security features
- Smaller but growing ecosystem

## JSON-RPC to gRPC Migration

### 1. Understanding the Differences

| Aspect | JSON-RPC | gRPC |
|--------|----------|------|
| Protocol | HTTP/1.1 or HTTP/2 | HTTP/2 only |
| Serialization | JSON | Protocol Buffers |
| Code Generation | Manual | Automatic from .proto files |
| Typing | Dynamic | Strong typing |
| Performance | Lower | Higher |
| Streaming | Not supported | Full streaming support |
| Tooling | Basic | Excellent |

### 2. Migration Steps

#### Step 1: Define Protocol Buffer Schemas

Create `.proto` files that define your service interfaces:

```protobuf
// user_service.proto
syntax = "proto3";

package userservice;

import "google/protobuf/timestamp.proto";
import "google/protobuf/empty.proto";

service UserService {
  // Authentication
  rpc Register(RegisterRequest) returns (RegisterResponse);
  rpc Login(LoginRequest) returns (LoginResponse);
  rpc Logout(LogoutRequest) returns (google.protobuf.Empty);
  rpc ValidateSession(ValidateSessionRequest) returns (ValidateSessionResponse);
  
  // User Management
  rpc CreateUser(CreateUserRequest) returns (UserResponse);
  rpc GetUser(GetUserRequest) returns (UserResponse);
  rpc UpdateUser(UpdateUserRequest) returns (UserResponse);
  rpc DeleteUser(DeleteUserRequest) returns (DeleteResponse);
  rpc ListUsers(ListUsersRequest) returns (ListUsersResponse);
  
  // Tenant Management
  rpc CreateTenant(CreateTenantRequest) returns (TenantResponse);
  rpc GetTenant(GetTenantRequest) returns (TenantResponse);
  rpc UpdateTenant(UpdateTenantRequest) returns (TenantResponse);
  rpc DeleteTenant(DeleteTenantRequest) returns (DeleteResponse);
  rpc ListTenants(ListTenantsRequest) returns (ListTenantsResponse);
}

message User {
  string id = 1;
  string username = 2;
  string email = 3;
  string tenant_id = 4;
  Role role = 5;
  google.protobuf.Timestamp created_at = 6;
  google.protobuf.Timestamp updated_at = 7;
  bool is_active = 8;
}

message Tenant {
  string id = 1;
  string name = 2;
  string description = 3;
  string created_by = 4;
  google.protobuf.Timestamp created_at = 5;
  google.protobuf.Timestamp updated_at = 6;
  bool is_active = 7;
}

enum Role {
  ROLE_UNSPECIFIED = 0;
  ROLE_USER = 1;
  ROLE_ADMIN = 2;
}

// Request/Response messages would follow...
```

```protobuf
// environment_service.proto
syntax = "proto3";

package envservice;

import "google/protobuf/timestamp.proto";
import "google/protobuf/empty.proto";

service EnvironmentService {
  // Environment Management
  rpc CreateEnvironment(CreateEnvironmentRequest) returns (EnvironmentResponse);
  rpc GetEnvironment(GetEnvironmentRequest) returns (EnvironmentResponse);
  rpc UpdateEnvironment(UpdateEnvironmentRequest) returns (EnvironmentResponse);
  rpc DeleteEnvironment(DeleteEnvironmentRequest) returns (DeleteResponse);
  rpc ListEnvironments(ListEnvironmentsRequest) returns (ListEnvironmentsResponse);
  
  // Environment Operations
  rpc StartEnvironment(StartEnvironmentRequest) returns (EnvironmentStatusResponse);
  rpc StopEnvironment(StopEnvironmentRequest) returns (EnvironmentStatusResponse);
  rpc RestartEnvironment(RestartEnvironmentRequest) returns (EnvironmentStatusResponse);
  rpc GetEnvironmentStatus(GetEnvironmentStatusRequest) returns (EnvironmentStatusResponse);
  rpc GetEnvironmentLogs(GetEnvironmentLogsRequest) returns (GetEnvironmentLogsResponse);
  
  // Type Information
  rpc GetEnvironmentTypes(google.protobuf.Empty) returns (GetEnvironmentTypesResponse);
  rpc GetEnvironmentTypeConfig(GetEnvironmentTypeConfigRequest) returns (GetEnvironmentTypeConfigResponse);
}

message Environment {
  string id = 1;
  string name = 2;
  EnvironmentType type = 3;
  string config = 4; // JSON string for flexibility
  string owner_id = 5;
  string tenant_id = 6;
  EnvironmentStatus status = 7;
  google.protobuf.Timestamp created_at = 8;
  google.protobuf.Timestamp updated_at = 9;
  google.protobuf.Timestamp last_accessed = 10;
}

enum EnvironmentType {
  ENV_TYPE_UNSPECIFIED = 0;
  ENV_TYPE_DOCKER = 1;
  ENV_TYPE_ACCOUNT = 2;
  ENV_TYPE_EMAIL = 3;
}

enum EnvironmentStatus {
  ENV_STATUS_UNSPECIFIED = 0;
  ENV_STATUS_CREATING = 1;
  ENV_STATUS_RUNNING = 2;
  ENV_STATUS_STOPPED = 3;
  ENV_STATUS_ERROR = 4;
  ENV_STATUS_DELETED = 5;
}

// Request/Response messages would follow...
```

#### Step 2: Generate Code

For Python:
```bash
pip install grpcio grpcio-tools
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. user_service.proto
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. environment_service.proto
```

For Go:
```bash
go install google.golang.org/protobuf/cmd/protoc-gen-go@latest
go install google.golang.org/grpc/cmd/protoc-gen-go-grpc@latest
protoc --go_out=. --go_opt=paths=source_relative \
    --go-grpc_out=. --go-grpc_opt=paths=source_relative \
    user_service.proto environment_service.proto
```

#### Step 3: Implement gRPC Services

Python User Service Example:
```python
import grpc
from concurrent import futures
import user_service_pb2
import user_service_pb2_grpc

class UserServiceImpl(user_service_pb2_grpc.UserServiceServicer):
    def Register(self, request, context):
        # Implementation similar to JSON-RPC but with protobuf messages
        try:
            user = create_user(
                username=request.username,
                email=request.email,
                password=request.password,
                tenant_id=request.tenant_id
            )
            return user_service_pb2.RegisterResponse(
                user_id=user.id,
                username=user.username,
                email=user.email,
                tenant_id=user.tenant_id,
                role=user.role,
                created_at=user.created_at
            )
        except ValueError as e:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details(str(e))
            return user_service_pb2.RegisterResponse()
    
    # Implement other methods...

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_service_pb2_grpc.add_UserServiceServicer_to_server(
        UserServiceImpl(), server
    )
    server.add_insecure_port('[::]:5001')
    server.start()
    server.wait_for_termination()
```

Go Environment Service Example:
```go
package main

import (
    "context"
    "log"
    "net"
    
    "google.golang.org/grpc"
    pb "path/to/your/protobuf/package"
)

type environmentServer struct {
    pb.UnimplementedEnvironmentServiceServer
    // Your service dependencies
}

func (s *environmentServer) CreateEnvironment(ctx context.Context, req *pb.CreateEnvironmentRequest) (*pb.EnvironmentResponse, error) {
    // Implementation similar to JSON-RPC but with protobuf messages
    env, err := createEnvironment(req.Name, req.Type, req.Config, req.Token)
    if err != nil {
        return nil, err // gRPC will handle error codes
    }
    
    return &pb.EnvironmentResponse{
        Environment: &pb.Environment{
            Id:        env.ID,
            Name:      env.Name,
            Type:      env.Type,
            Config:    env.Config,
            OwnerId:   env.OwnerID,
            TenantId:  env.TenantID,
            Status:    env.Status,
            CreatedAt: timestamppb.New(env.CreatedAt),
        },
    }, nil
}

// Implement other methods...

func main() {
    lis, err := net.Listen("tcp", ":5002")
    if err != nil {
        log.Fatalf("failed to listen: %v", err)
    }
    
    s := grpc.NewServer()
    pb.RegisterEnvironmentServiceServer(s, &environmentServer{})
    
    log.Printf("server listening at %v", lis.Addr())
    if err := s.Serve(lis); err != nil {
        log.Fatalf("failed to serve: %v", err)
    }
}
```

#### Step 4: Update Clients

Python Client Example:
```python
import grpc
import user_service_pb2
import user_service_pb2_grpc

def run():
    with grpc.insecure_channel('localhost:5001') as channel:
        stub = user_service_pb2_grpc.UserServiceStub(channel)
        
        # Register user
        response = stub.Register(user_service_pb2.RegisterRequest(
            username="testuser",
            email="test@example.com",
            password="password123",
            tenant_id=""
        ))
        print(f"Registered user: {response.user_id}")
        
        # Login
        login_response = stub.Login(user_service_pb2.LoginRequest(
            username="testuser",
            password="password123"
        ))
        print(f"Login token: {login_response.token}")
```

Go Client Example:
```go
package main

import (
    "context"
    "log"
    
    "google.golang.org/grpc"
    pb "path/to/your/protobuf/package"
)

func main() {
    conn, err := grpc.Dial("localhost:5001", grpc.WithInsecure())
    if err != nil {
        log.Fatalf("did not connect: %v", err)
    }
    defer conn.Close()
    
    c := pb.NewUserServiceClient(conn)
    
    // Register user
    resp, err := c.Register(context.Background(), &pb.RegisterRequest{
        Username: "testuser",
        Email:    "test@example.com",
        Password: "password123",
    })
    if err != nil {
        log.Fatalf("could not register: %v", err)
    }
    log.Printf("Registered user: %s", resp.UserId)
}
```

### 3. Migration Benefits

- **Performance**: 5-10x improvement in latency and throughput
- **Type Safety**: Compile-time type checking
- **Code Generation**: Automatic client/server stubs
- **Streaming**: Support for bidirectional streaming
- **Tooling**: Excellent debugging and monitoring tools

### 4. Migration Challenges

- **Learning Curve**: Protocol Buffers syntax
- **Build Complexity**: Additional build step for code generation
- **Debugging**: Binary protocol harder to debug than JSON
- **Browser Support**: Requires gRPC-Web for browser clients

## JSON-RPC to Cap'n Proto Migration

### 1. Understanding the Differences

| Aspect | JSON-RPC | Cap'n Proto |
|--------|----------|-------------|
| Protocol | HTTP/1.1 or HTTP/2 | Custom binary over TCP/Unix |
| Serialization | JSON | Cap'n Proto binary |
| Code Generation | Manual | Automatic from .capnp files |
| Typing | Dynamic | Strong typing |
| Performance | Lower | Highest (zero-copy) |
| Streaming | Not supported | Promise-based async |
| Memory Usage | High | Very low (zero-copy) |

### 2. Migration Steps

#### Step 1: Define Cap'n Proto Schemas

Create `.capnp` files:

```capnp
# user_service.capnp
@0x8513d1f4211b0d1f;

using Cxx = import "/capnp/c++.capnp";
$Cxx.namespace("userservice");

interface UserService {
  # Authentication
  register @0 (request : RegisterRequest) -> (response : RegisterResponse);
  login @1 (request : LoginRequest) -> (response : LoginResponse);
  logout @2 (request : LogoutRequest) -> (response : Empty);
  validateSession @3 (request : ValidateSessionRequest) -> (response : ValidateSessionResponse);
  
  # User Management
  createUser @4 (request : CreateUserRequest) -> (response : UserResponse);
  getUser @5 (request : GetUserRequest) -> (response : UserResponse);
  updateUser @6 (request : UpdateUserRequest) -> (response : UserResponse);
  deleteUser @7 (request : DeleteUserRequest) -> (response : DeleteResponse);
  listUsers @8 (request : ListUsersRequest) -> (response : ListUsersResponse);
  
  # Tenant Management
  createTenant @9 (request : CreateTenantRequest) -> (response : TenantResponse);
  getTenant @10 (request : GetTenantRequest) -> (response : TenantResponse);
  updateTenant @11 (request : UpdateTenantRequest) -> (response : TenantResponse);
  deleteTenant @12 (request : DeleteTenantRequest) -> (response : DeleteResponse);
  listTenants @13 (request : ListTenantsRequest) -> (response : ListTenantsResponse);
}

struct User {
  id @0 :Text;
  username @1 :Text;
  email @2 :Text;
  tenantId @3 :Text;
  role @4 :Role;
  createdAt @5 :Float64;
  updatedAt @6 :Float64;
  isActive @7 :Bool;
}

struct Tenant {
  id @0 :Text;
  name @1 :Text;
  description @2 :Text;
  createdBy @3 :Text;
  createdAt @4 :Float64;
  updatedAt @5 :Float64;
  isActive @6 :Bool;
}

enum Role {
  user @0;
  admin @1;
}

# Request/Response structures would follow...
```

#### Step 2: Generate Code

For Python:
```bash
pip install pycapnp
capnp compile -opython user_service.capnp
```

For Go:
```bash
go get capnproto.org/go/capnp/v3
capnp compile -ogo user_service.capnp
```

#### Step 3: Implement Cap'n Proto Services

Python Example:
```python
import asyncio
import user_service_capnp

class UserServiceImpl(user_service_capnp.UserService.Server):
    async def register(self, request, **kwargs):
        try:
            user = create_user(
                username=request.username,
                email=request.email,
                password=request.password,
                tenant_id=request.tenantId
            )
            
            response = user_service_capnp.RegisterResponse.new_message()
            response.userId = user.id
            response.username = user.username
            response.email = user.email
            response.tenantId = user.tenant_id
            response.role = user.role
            response.createdAt = user.created_at.timestamp()
            
            return response
        except ValueError as e:
            raise Exception(f"Registration failed: {str(e)}")

async def main():
    server = capnp.TwoPartyServer('0.0.0.0:5001', bootstrap=UserServiceImpl())
    await server.run_forever()
```

Go Example:
```go
package main

import (
    "context"
    "log"
    "net"
    
    "capnproto.org/go/capnp/v3"
    "capnproto.org/go/capnp/v3/rpc"
    "capnproto.org/go/capnp/v3/server"
    "path/to/your/capnp/package"
)

type userServer struct{}

func (s *userServer) Register(ctx context.Context, call userservice.UserService_register) error {
    req, err := call.Args().Request()
    if err != nil {
        return err
    }
    
    user, err := createUser(req.Username(), req.Email(), req.Password(), req.TenantId())
    if err != nil {
        return err
    }
    
    resp, err := call.AllocResults()
    if err != nil {
        return err
    }
    
    resp.SetUserId(user.ID)
    resp.SetUsername(user.Username)
    resp.SetEmail(user.Email)
    resp.SetTenantId(user.TenantID)
    resp.SetRole(user.Role)
    resp.SetCreatedAt(user.CreatedAt.Unix())
    
    return nil
}

// Implement other methods...

func main() {
    listener, err := net.Listen("tcp", ":5001")
    if err != nil {
        log.Fatal(err)
    }
    
    server := server.New(userServer{})
    rpcConn := rpc.NewConn(rpc.NewStreamTransport(listener), &rpc.Options{
        BootstrapClient: capnp.Client(server),
    })
    defer rpcConn.Close()
    
    log.Println("Cap'n Proto server listening on :5001")
    select {}
}
```

### 3. Migration Benefits

- **Maximum Performance**: Zero-copy serialization, lowest latency
- **Memory Efficiency**: No allocation during serialization/deserialization
- **Modern Design**: Promise-based async API
- **Security**: Capability-based security model
- **Schema Evolution**: Forward and backward compatibility

### 4. Migration Challenges

- **Ecosystem**: Smaller community and fewer libraries
- **Learning Curve**: Different programming model (promises/capabilities)
- **Tooling**: Less mature tooling compared to gRPC
- **Debugging**: Binary protocol with limited tooling

## Performance Comparison

### Expected Performance Improvements

| Framework | Latency Improvement | Throughput Improvement | Memory Usage |
|-----------|-------------------|------------------------|--------------|
| JSON-RPC | Baseline | Baseline | High |
| gRPC | 5-10x better | 5-10x better | Medium |
| Cap'n Proto | 10-20x better | 10-20x better | Very Low |

### Benchmark Recommendations

1. **Micro-benchmarks**: Test individual RPC calls
2. **Load testing**: Test concurrent requests
3. **Memory profiling**: Monitor memory usage
4. **Network latency**: Test over different network conditions

## Migration Timeline

### Phase 1: Foundation (2-3 weeks)
- Implement JSON-RPC services
- Create comprehensive tests
- Document current performance

### Phase 2: gRPC Migration (3-4 weeks)
- Define Protocol Buffer schemas
- Implement gRPC services
- Update clients
- Performance testing

### Phase 3: Cap'n Proto Exploration (2-3 weeks)
- Define Cap'n Proto schemas
- Implement Cap'n Proto services
- Performance comparison
- Final recommendations

## Decision Matrix

| Factor | JSON-RPC | gRPC | Cap'n Proto |
|--------|----------|------|-------------|
| Development Speed | Fastest | Medium | Medium |
| Performance | Lowest | High | Highest |
| Ecosystem | Universal | Excellent | Growing |
| Learning Curve | Easiest | Medium | Medium-High |
| Production Ready | Yes | Yes | Yes |
| Browser Support | Native | With gRPC-Web | Limited |

## Recommendations

### For Learning Projects
1. **Start with JSON-RPC**: Easiest to understand and implement
2. **Move to gRPC**: Best balance of performance and ecosystem
3. **Try Cap'n Proto**: For understanding cutting-edge performance

### For Production Systems
1. **Use gRPC**: Industry standard with excellent tooling
2. **Consider Cap'n Proto**: For performance-critical components
3. **Avoid JSON-RPC**: Except for simple internal tools

### Migration Strategy
1. **Parallel Implementation**: Run both systems during migration
2. **Feature Flags**: Switch between implementations
3. **Gradual Rollout**: Migrate service by service
4. **Performance Monitoring**: Compare metrics throughout

This migration guide provides a comprehensive path from simple JSON-RPC to high-performance RPC frameworks while maintaining functionality and learning value.