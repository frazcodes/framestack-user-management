from beanie import Document
from pydantic import EmailStr, Field
from datetime import datetime
from typing import Optional

class User(Document):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr = Field(..., unique=True)
    phone: str = Field(..., min_length=10, max_length=15)
    age: int = Field(..., ge=1, le=120)
    address: str = Field(..., min_length=5, max_length=200)
    password: str = Field(..., min_length=6)
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Settings:
        name = "users"

    class Config:
        json_schema_extra = {
            "example": {
                "name": "John Doe",
                "email": "john@example.com",
                "phone": "+1234567890",
                "age": 25,
                "address": "123 Main St, City",
                "password": "password123"
            }
        }
