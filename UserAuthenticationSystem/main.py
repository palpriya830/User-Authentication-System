from fastapi import FastAPI, HTTPException
from starlette import status

from UserAuthenticationSystem.schemas import UserLogin
from database import user_creation, user_login
from jwt_token import access_token, decoded_access_token
from schemas import UserCreate,UserLogin
app = FastAPI()

@app.get("/")
def index():
    return {"message": "Hello World"}

@app.post("/home/login")
def login(user: UserLogin):
    return {"email": user.username, "password": user.password}

#USER REGISTRATION
@app.post("/register")
def register_user(data:UserCreate):
    result = user_creation(data)
    return result

#USER LOGIN
@app.post("/login")
def login(data: UserLogin):
    result = user_login(data)

    if "error" in result:
        raise  HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    # Create JWT token
    token_to_access = access_token({"sub": data.username})
    return {"access_token": access_token, "token_type": "bearer"}