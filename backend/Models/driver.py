from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID, uuid4

class Driver(BaseModel):
    user_id: UUID = Field(..., description="شناسه کاربر")
    car_id: Optional[UUID] = Field(None, description="شناسه خودرو")
    color_id: Optional[UUID] = Field(None, description="شناسه رنگ")
    national_code: Optional[str] = Field(None, max_length=10, description="کد ملی")
    tel: Optional[str] = Field(None, max_length=30, description="شماره ثابت")
    address: Optional[str] = Field(None, description="آدرس")
    car_code: Optional[str] = Field(None, max_length=30, description="شماره پلاک")
    img: Optional[str] = Field(None, description="تصویر گواهینامه")
    avatar: Optional[str] = Field(None, description="تصویر راننده")
    is_confirm: bool = Field(default=False, description="تأیید شده")
    is_online: bool = Field(default=False, description="آنلاین")
    current_lat: Optional[str] = Field(None, description="موقعیت فعلی - طول")
    current_lng: Optional[str] = Field(None, description="موقعیت فعلی - عرض")
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "user_id": "123e4567-e89b-12d3-a456-426614174000",
                "car_id": "123e4567-e89b-12d3-a456-426614174001",
                "national_code": "1234567890",
                "tel": "02112345678",
                "car_code": "12ب34567",
                "is_confirm": True,
                "is_online": True
            }
        }

class Car(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str = Field(..., max_length=100, description="نام خودرو")
    
    class Config:
        from_attributes = True

class Color(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str = Field(..., max_length=50, description="نام رنگ")
    
    class Config:
        from_attributes = True
