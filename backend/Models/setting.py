from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID, uuid4

class Setting(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: Optional[str] = Field(None, max_length=100, description="نام")
    desc: Optional[str] = Field(None, description="توضیحات")
    about: Optional[str] = Field(None, description="درباره ما")
    terms: Optional[str] = Field(None, description="شرایط و قوانین")
    tel: Optional[str] = Field(None, max_length=40, description="شماره تماس")
    fax: Optional[str] = Field(None, max_length=40, description="شماره فکس")
    is_weather_price: bool = Field(default=False, description="آب و هوا در قیمت")
    is_distance: bool = Field(default=True, description="مسافت در قیمت")
    
    class Config:
        from_attributes = True

class PriceType(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: Optional[str] = Field(None, max_length=100, description="عنوان تعرفه")
    start: int = Field(default=0, description="از مسافت (متر)")
    end: int = Field(default=0, description="تا مسافت (متر)")
    price: int = Field(default=0, description="نرخ ثابت")
    
    class Config:
        from_attributes = True

class Discount(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str = Field(..., max_length=100, description="عنوان")
    code: str = Field(..., max_length=10, description="کد تخفیف")
    price: int = Field(default=0, description="مبلغ تخفیف")
    percent: int = Field(default=0, description="درصد تخفیف")
    desc: Optional[str] = Field(None, description="توضیحات")
    start: Optional[str] = Field(None, max_length=10, description="تاریخ شروع")
    expire: Optional[str] = Field(None, max_length=10, description="تاریخ پایان")
    
    class Config:
        from_attributes = True
