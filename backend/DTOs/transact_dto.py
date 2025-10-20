from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime

class CreateTransactRequest(BaseModel):
    start_address: str = Field(..., description="آدرس مبدا")
    start_lat: str = Field(..., description="طول جغرافیایی مبدا")
    start_lng: str = Field(..., description="عرض جغرافیایی مبدا")
    end_address: str = Field(..., description="آدرس مقصد")
    end_lat: str = Field(..., description="طول جغرافیایی مقصد")
    end_lng: str = Field(..., description="عرض جغرافیایی مقصد")
    discount_code: Optional[str] = Field(None, description="کد تخفیف")
    is_cash: bool = Field(default=False, description="پرداخت نقدی")
    
    class Config:
        json_schema_extra = {
            "example": {
                "start_address": "تهران، خیابان ولیعصر",
                "start_lat": "35.6892",
                "start_lng": "51.3890",
                "end_address": "تهران، میدان آزادی",
                "end_lat": "35.6997",
                "end_lng": "51.3381",
                "is_cash": False
            }
        }

class TransactResponse(BaseModel):
    id: UUID
    status: int
    user_id: UUID
    driver_id: Optional[UUID] = None
    start_address: str
    end_address: str
    fee: int
    discount: int
    total: int
    is_cash: bool
    created_at: datetime
    driver_info: Optional[dict] = None
    
    class Config:
        from_attributes = True

class AcceptTransactRequest(BaseModel):
    transact_id: UUID = Field(..., description="شناسه سفر")

class UpdateLocationRequest(BaseModel):
    lat: str = Field(..., description="طول جغرافیایی")
    lng: str = Field(..., description="عرض جغرافیایی")

class CompleteTransactRequest(BaseModel):
    transact_id: UUID = Field(..., description="شناسه سفر")

class RateTransactRequest(BaseModel):
    transact_id: UUID = Field(..., description="شناسه سفر")
    rate: int = Field(..., ge=1, le=5, description="امتیاز (1-5)")
    driver_rate: bool = Field(..., description="رضایت از سفر")
