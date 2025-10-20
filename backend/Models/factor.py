from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID, uuid4

class Factor(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID = Field(..., description="شناسه کاربر")
    date: Optional[str] = Field(None, max_length=10, description="تاریخ")
    time: Optional[str] = Field(None, max_length=10, description="ساعت")
    order_number: Optional[str] = Field(None, max_length=8, description="شماره سفارش")
    price: int = Field(default=0, description="مبلغ")
    desc: Optional[str] = Field(None, description="شرح")
    bank_name: Optional[str] = Field(None, description="نام بانک")
    ref_number: Optional[str] = Field(None, max_length=50, description="شماره پیگیری")
    trace_number: Optional[str] = Field(None, max_length=50, description="شماره مرجع")
    
    class Config:
        from_attributes = True
