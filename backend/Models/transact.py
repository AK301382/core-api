from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID, uuid4
from datetime import datetime

class TransactStatus:
    CREATE = 0  # ایجاد شده
    DRIVER_ASSIGNED = 1  # راننده تخصیص داده شده
    COMPLETED = 2  # تکمیل شده
    CANCELLED = 3  # لغو شده

class Transact(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    date: Optional[str] = Field(None, max_length=10, description="تاریخ")
    start_time: Optional[str] = Field(None, max_length=10, description="زمان شروع")
    end_time: Optional[str] = Field(None, max_length=10, description="زمان پایان")
    driver_id: Optional[UUID] = Field(None, description="شناسه راننده")
    user_id: UUID = Field(..., description="شناسه مسافر")
    fee: int = Field(default=0, description="کرایه")
    discount: int = Field(default=0, description="تخفیف")
    total: int = Field(default=0, description="جمع کل")
    is_cash: bool = Field(default=False, description="پرداخت نقدی")
    start_address: Optional[str] = Field(None, description="آدرس مبدا")
    start_lat: Optional[str] = Field(None, max_length=20, description="طول جغرافیایی مبدا")
    start_lng: Optional[str] = Field(None, max_length=20, description="عرض جغرافیایی مبدا")
    end_address: Optional[str] = Field(None, description="آدرس مقصد")
    end_lat: Optional[str] = Field(None, max_length=20, description="طول جغرافیایی مقصد")
    end_lng: Optional[str] = Field(None, max_length=20, description="عرض جغرافیایی مقصد")
    rate: int = Field(default=0, description="امتیاز")
    driver_rate: bool = Field(default=False, description="رضایت از سفر")
    status: int = Field(default=TransactStatus.CREATE, description="وضعیت سفر")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "user_id": "123e4567-e89b-12d3-a456-426614174001",
                "start_address": "تهران، خیابان ولیعصر",
                "end_address": "تهران، میدان آزادی",
                "fee": 50000,
                "total": 50000,
                "status": 0
            }
        }

class TransactRate(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    transact_id: UUID = Field(..., description="شناسه سفر")
    rate_type_id: UUID = Field(..., description="نوع امتیاز")
    
    class Config:
        from_attributes = True
