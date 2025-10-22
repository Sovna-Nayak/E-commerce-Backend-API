# auth/schemas.py
from pydantic import BaseModel, EmailStr

# Input for signup
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

# Output after signup / fetching user
class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True  # Pydantic v2: allows ORM models to be serialized
        #  orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

