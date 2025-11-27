from passlib.context import CryptContext
from typing_extensions import deprecated
from schemas import UserCreate,UserLogin
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

#Takes plaintext → hashes it using bcrypt → stores in database.
def hash_password(password:str) -> str:
    return pwd_context.hash(password)

#Checks if user entered password matches the hashed one.
def varify_password(plain_password:str, hashed_password:str) ->bool:
    return pwd_context.verify(plain_password,hashed_password)

