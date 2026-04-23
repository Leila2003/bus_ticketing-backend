# app/auth/auth.py

from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
from app.config import settings

# This is the tool that scrambles passwords
# bcrypt is the scrambling method — very secure
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """
    Takes a plain password like "mypassword123"
    and turns it into a scrambled version like "$2b$12$abc..."
    We save the scrambled version, never the real one.
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    When a user tries to log in, we check:
    does this plain password match the scrambled one we saved?
    Returns True or False.
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict) -> str:
    """
    After login, we give the user a 'badge' (JWT token).
    This badge proves who they are for future requests.
    It expires after 30 minutes (or whatever is in settings).
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )