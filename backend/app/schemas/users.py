from pydantic import BaseModel, EmailStr, Field, StringConstraints, field_validator, model_validator
from typing import Annotated
from app.schemas.token import Token

class UserBase(BaseModel):
    email: EmailStr

    @field_validator("email", mode="before")
    @classmethod
    def validate_email(cls, value: str):
        if isinstance(value, str):
            return value.strip().lower()
        return value

class UserLogin(UserBase):
    password: str = Field(min_length=1, max_length=64)

class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=64)
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=30)]
    fullname: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=30)]
    grade: int = Field(ge=1, le=5)
    letter: str = Field(min_length=1, max_length=1)

    @field_validator("letter", mode="before")
    @classmethod
    def validate_letter(cls, value: str):
        if isinstance(value, str):
            return value.strip().upper()    
        return value

    @field_validator("password", mode="after")
    @classmethod
    def check_password_for_invalid_characters(cls, value: str):
        if value.isascii() and value.isprintable():
            return value
        raise ValueError("The password contains an invalid character.")

    @model_validator(mode="after")
    def check_password_for_security(self):
        pass

class UserResponse(BaseModel):
    token: Token
    user: UserBase