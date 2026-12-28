from app.schemas.token import TokenSubject
from app.core.errors import InvalidToken
from pwdlib import PasswordHash
from datetime import datetime, UTC, timedelta
from jwt import encode, decode
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError

password_hash = PasswordHash.recommended()

def verify_password(plain_password: str, hashed_password: str) -> bool: 
    return password_hash.verify(plain_password, hashed_password)

def hash_password(password: str) -> str:
    return password_hash.hash(password)

ALGORITHM = "HS256"
SECRET_KEY = "потом сделаю нормально"

def create_access_token(sub: str, secret_key: str, expires_delta: timedelta) -> str:
    exp = datetime.now(UTC) + expires_delta
    to_encode = {"exp": exp, "sub": sub}
    return encode(to_encode, secret_key, algorithm=ALGORITHM)

def get_current_user_id(token: str, secret_key: str):
    try:
        payload = decode(token, secret_key, algorithms=[ALGORITHM])
        return TokenSubject(user_id=payload.get("sub")).user_id
    except (InvalidTokenError, ValidationError):
        raise InvalidToken 