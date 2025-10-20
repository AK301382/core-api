from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime

class DashboardStatsResponse(BaseModel):
    total_users: int
    total_drivers: int
    total_transacts: int
    active_transacts: int
    total_revenue: int
    today_revenue: int

class UserListResponse(BaseModel):
    id: UUID
    username: str
    full_name: Optional[str]
    role: str
    is_active: bool
    wallet: int
    created_at: Optional[str]
    
    class Config:
        from_attributes = True

class UpdateUserStatusRequest(BaseModel):
    user_id: UUID
    is_active: bool

class ConfirmDriverRequest(BaseModel):
    driver_id: UUID
    is_confirm: bool

class CreatePriceTypeRequest(BaseModel):
    name: str = Field(..., max_length=100)
    start: int = Field(..., ge=0)
    end: int = Field(..., ge=0)
    price: int = Field(..., ge=0)

class CreateDiscountRequest(BaseModel):
    name: str = Field(..., max_length=100)
    code: str = Field(..., max_length=10)
    price: int = Field(default=0, ge=0)
    percent: int = Field(default=0, ge=0, le=100)
    desc: Optional[str] = None
    start: Optional[str] = None
    expire: Optional[str] = None
