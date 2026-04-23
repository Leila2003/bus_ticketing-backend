from pydantic import BaseModel, EmailStr

# What the user sends when registering
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

# What we send back (never send password back!)
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool

    class Config:
        from_attributes = True

# What the user sends when updating their profile
class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None

# What the user sends when logging in
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# What we send back after a successful login
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"