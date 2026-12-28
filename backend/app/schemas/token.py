from pydantic import BaseModel, Field

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenSubject(BaseModel):
    sub: int = Field(gt=0)