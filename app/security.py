import jwt 
from datetime import datetime,timedelta
from jwt.exceptions import InvalidTokenError
from fastapi import HTTPException,Depends
from app.models import User
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from app.database import get_db
import os
from dotenv import load_dotenv

load_dotenv()

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))


def create_Acess_token(data : dict):
    to_encode=data.copy()
    expire=datetime.utcnow()+ timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    encoded_jwt=jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return encoded_jwt

def verify_access_token(token :str):
    try:
        payload=jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        user_id=payload.get("sub")
        role=payload.get("role")
        if user_id is None:
            raise HTTPException(status_code=401,detail="invalid token")
        
        return {
            "id":user_id,
            "role":role
        }

    except InvalidTokenError:
      raise HTTPException(status_code=401,detail="invalid token")


def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    token_data=verify_access_token(token)
    db_user=db.query(User).filter(User.id==token_data["id"]).first()
    if db_user is None:
        raise HTTPException(status_code=401,detail="user not found")
    
    return db_user

def admin_only(current_user:User=Depends(get_current_user)):
    if current_user.role!="admin":
        raise HTTPException(
            status_code=403,
            detail="only admin can access this resource"
        )
    return current_user