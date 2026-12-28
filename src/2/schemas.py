from pydantic import BaseModel, EmailStr, Field

class Person(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    company: str = Field(min_length=2, max_length=100)
    location: str = Field(min_length=2, max_length=100)