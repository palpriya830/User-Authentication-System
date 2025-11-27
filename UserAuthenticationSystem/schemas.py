from typing import Optional

from pydantic import BaseModel, EmailStr
#This adds data validation for register and login.
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token=str
    token_type=str

class TokenData(BaseModel):
    sub:Optional[str]=None #?


