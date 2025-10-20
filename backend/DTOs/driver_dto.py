from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID

class UpdateDriverProfileRequest(BaseModel):
    national_code: Optional[str] = Field(None, max_length=10)
    tel: Optional[str] = Field(None, max_length=30)
    address: Optional[str] = Field(None)
    car_id: Optional[UUID] = None
    color_id: Optional[UUID] = None
    car_code: Optional[str] = Field(None, max_length=30)

class DriverResponse(BaseModel):
    user_id: UUID
    car_id: Optional[UUID] = None
    color_id: Optional[UUID] = None
    national_code: Optional[str] = None
    tel: Optional[str] = None
    address: Optional[str] = None
    car_code: Optional[str] = None
    is_confirm: bool
    is_online: bool
    car_name: Optional[str] = None
    color_name: Optional[str] = None
    
    class Config:
        from_attributes = True

class UpdateOnlineStatusRequest(BaseModel):
    is_online: bool = Field(..., description="وضعیت آنلاین")
