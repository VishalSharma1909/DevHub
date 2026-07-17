from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import UserLogin
from app.utils import verify_password
from app.security import create_Acess_token,get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from app.logger import logger

router=APIRouter(prefix="/auth",tags=["authentication"])

@router.post("/login")
def login(user_credentials: OAuth2PasswordRequestForm=Depends(),db :Session=Depends(get_db)):
    db_user=db.query(User).filter(User.email==user_credentials.username).first()
    print("DB User",db_user)
    if db_user:
        print("stored hash:",db_user.password)
        print("password match",verify_password(user_credentials.password,db_user.password))
    if db_user is None:
        raise HTTPException(status_code=401,detail="invalid credentials")
    
    if not verify_password(user_credentials.password,db_user.password):
        raise HTTPException(status_code=401,detail="invalid credentials")
    
    access_token=create_Acess_token(
        data={"sub":str(db_user.id),
              "role":db_user.role}
    )
    logger.info(f"User {db_user.email} logged in successfully")
    return{
        "access_token":access_token,
        "token_type":"bearer"
    }



@router.get("/me")
def me(current_user:User=Depends(get_current_user)):
    return current_user