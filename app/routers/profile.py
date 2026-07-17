from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Profile,User
from app.schemas import ProjectCreate,ProjectResponse,ProfileCreate,ProfileResponse
from app.security import get_current_user

router=APIRouter(prefix="/profile",tags=["profile"])

@router.post("/",response_model=ProfileResponse)
def create_profile(profile:ProfileCreate,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    existing_profile=db.query(Profile).filter(Profile.user_id==current_user.id).first()
    if existing_profile:
        raise HTTPException(
            status_code=404,
            detail="Profile already exists"
        )
    db_profile=Profile(bio=profile.bio,
                       location=profile.location,
                       user_id=current_user.id)
    
    db.add(db_profile)
    db.commit()
    db.refresh(db_profile)
    return db_profile

@router.get("/", response_model=ProfileResponse)
def get_profile(current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    user_profile=db.query(Profile).filter(Profile.user_id==current_user.id).first()
    if user_profile is None:
        raise HTTPException(
            status_code=404,
            detail="NO such profile"
        )
    return user_profile


@router.put("/",response_model=ProfileResponse)
def update_profile(profile:ProfileCreate,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    db_profile=db.query(Profile).filter(Profile.user_id==current_user.id).first()


    if db_profile is None:
        raise HTTPException(status_code=404,
                            detail="no such profile available")
    
    if db_profile.user_id!=current_user.id:
        raise HTTPException(
            status_code=403,
            detail="not authorized"
        )
    db_profile.bio=profile.bio
    db_profile.location=profile.location
    

    db.commit()
    db.refresh(db_profile)

    return db_profile