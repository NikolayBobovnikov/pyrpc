"""
Tenant repository for User Service.
"""
from typing import List, Optional, Dict, Any
from app.models.tenant import Tenant
from app.database.connection import DatabaseConnection
from app.config.settings import settings
import sqlite3

class TenantRepository:
    """Repository for managing tenant data in the database."""
    
    def __init__(self):
        self.db = DatabaseConnection()
    
    def create(self, tenant: Tenant) -> Tenant:
        """Create a new tenant."""
        query = """
        INSERT INTO tenants (id, name, description, created_by, created_at, updated_at, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            tenant.id,
            tenant.name,
            tenant.description,
            tenant.created_by,
            tenant.created_at.isoformat(),
            tenant.updated_at.isoformat(),
            tenant.is_active
        )
        
        cursor = self.db.execute_query(query, params)
        tenant.id = cursor.lastrowid
        return tenant
    
    def get_by_id(self, tenant_id: str) -> Optional[Tenant]:
        """Get a tenant by ID."""
        query = "SELECT * FROM tenants WHERE id = ? AND is_active = 1"
        cursor = self.db.execute_query(query, (tenant_id,))
        row = cursor.fetchone()
        
        if row:
            return Tenant(
                id=row["id"],
                name=row["name"],
                description=row["description"],
                created_by=row["created_by"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"]),
                is_active=bool(row["is_active"])
            )
        return None
    
    def update(self, tenant: Tenant) -> bool:
        """Update a tenant."""
        query = """
        UPDATE tenants 
        SET name = ?, description = ?, updated_at = ?, is_active = ?
        WHERE id = ?
        """
        params = (
            tenant.name,
            tenant.description,
            tenant.updated_at.isoformat(),
            tenant.is_active,
            tenant.id
        )
        
        cursor = self.db.execute_query(query, params)
        return cursor.rowcount > 0
    
    def delete(self, tenant_id: str) -> bool:
        """Soft delete a tenant."""
        query = "UPDATE tenants SET is_active = 0 WHERE id = ?"
        cursor = self.db.execute_query(query, (tenant_id,))
        return cursor.rowcount > 0
    
    def list(self, is_active: Optional[bool] = None, page: int = 1, limit: int = 20) -> List[Tenant]:
        """List tenants with filtering and pagination."""
        base_query = "SELECT * FROM tenants WHERE is_active = 1"
        params = []
        
        if is_active is not None:
            base_query += " AND is_active = ?"
            params.append(is_active)
        
        base_query += " ORDER BY created_at DESC LIMIT ? OFFSET ?"
        params.extend([limit, (page - 1) * limit])
        
        cursor = self.db.execute_query(base_query, params)
        rows = cursor.fetchall()
        
        tenants = []
        for row in rows:
            tenants.append(Tenant(
                id=row["id"],
                name=row["name"],
                description=row["description"],
                created_by=row["created_by"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"]),
                is_active=bool(row["is_active"])
            ))
        
        return tenants
    
    def count(self, is_active: Optional[bool] = None) -> int:
        """Count tenants with filtering."""
        base_query = "SELECT COUNT(*) FROM tenants WHERE is_active = 1"
        params = []
        
        if is_active is not None:
            base_query += " AND is_active = ?"
            params.append(is_active)
        
        cursor = self.db.execute_query(base_query, params)
        return cursor.fetchone()[0]