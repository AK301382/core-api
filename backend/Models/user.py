from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID, uuid4

class UserBase(BaseModel):
    username: str = Field(..., min_length=10, max_length=11, description="شماره موبایل")
    role_id: UUID = Field(..., description="نقش کاربر")
    is_active: bool = Field(default=False, description="فعال/غیرفعال")
    wallet: int = Field(default=0, description="کیف پول")

class User(UserBase):
    id: UUID = Field(default_factory=uuid4)
    password: Optional[str] = Field(None, description="رمز عبور هش شده")
    token: Optional[str] = Field(None, description="توکن احراز هویت")
    refresh_token: Optional[str] = Field(None, description="Refresh Token")
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "username": "09123456789",
                "role_id": "123e4567-e89b-12d3-a456-426614174001",
                "is_active": True,
                "wallet": 50000
            }
        }

class UserDetail(BaseModel):
    user_id: UUID = Field(..., description="شناسه کاربر")
    date: Optional[str] = Field(None, max_length=10, description="تاریخ عضویت")
    time: Optional[str] = Field(None, max_length=10, description="ساعت عضویت")
    full_name: Optional[str] = Field(None, max_length=100, description="نام و نام خانوادگی")
    birth_date: Optional[str] = Field(None, max_length=10, description="تاریخ تولد")
    
    class Config:
        from_attributes = True

class UserAddress(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID = Field(..., description="شناسه کاربر")
    title: str = Field(..., max_length=40, description="نام یا عنوان")
    lat: str = Field(..., max_length=20, description="طول جغرافیایی")
    lng: str = Field(..., max_length=20, description="عرض جغرافیایی")
    desc: str = Field(..., description="آدرس کامل")
    
    class Config:
        from_attributes = True
