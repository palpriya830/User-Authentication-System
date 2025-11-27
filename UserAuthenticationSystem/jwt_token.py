from datetime import datetime,timedelta
from jose import jwt,JWTError #?
from typing import Optional

# IMPORTANT: replace with a secure random secret in production and load from env vars
SECRET_KEY = "replace_this_with_a_random_secret_key_very_long"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def access_token(subject:str,expire_delta_minutes:Optional[int]=None) -> str:
    expire=datetime.utcnow() +timedelta(minutes=(expire_delta_minutes or ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode={"sub":subject,"exp":expire}
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt

def decoded_access_token(token:str)->dict:
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise