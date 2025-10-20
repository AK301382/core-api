from pydantic import BaseModel, Field
from uuid import UUID, uuid4

class Role(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str = Field(..., max_length=30, description="نقش سیستمی (admin, driver, user)")
    title: str = Field(..., max_length=30, description="عنوان نمایشی")
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "name": "driver",
                "title": "راننده"
            }
        }
