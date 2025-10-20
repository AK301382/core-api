from pydantic import BaseModel, Field, validator
from typing import Optional
from uuid import UUID
import re

class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=11, max_length=11, description="شماره موبایل (09xxxxxxxxx)")
    
    @validator('username')
    def validate_mobile(cls, v):
        if not re.match(r'^09\d{9}$', v):
            raise ValueError('فرمت شماره موبایل نامعتبر است')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "09123456789"
            }
        }

class VerifyCodeRequest(BaseModel):
    username: str = Field(..., min_length=11, max_length=11)
    code: str = Field(..., min_length=4, max_length=6, description="کد تأیید")
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "09123456789",
                "code": "1234"
            }
        }

class LoginRequest(BaseModel):
    username: str = Field(..., description="شماره موبایل")
    password: str = Field(..., description="رمز عبور / کد تأیید")

class TokenResponse(BaseModel):
    access_token: str = Field(..., description="Access Token")
    refresh_token: str = Field(..., description="Refresh Token")
    token_type: str = Field(default="bearer")
    user_id: UUID
    role: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "user_id": "123e4567-e89b-12d3-a456-426614174000",
                "role": "driver"
            }
        }

class RefreshTokenRequest(BaseModel):
    refresh_token: str = Field(..., description="Refresh Token")

class UserResponse(BaseModel):
    id: UUID
    username: str
    role_id: UUID
    is_active: bool
    wallet: int
    full_name: Optional[str] = None
    
    class Config:
        from_attributes = True
