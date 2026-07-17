from fastapi import APIRouter,HTTPException,Depends
from app.schemas import SkillCreate,SkillResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.security import get_current_user
from app.models import Skill,User

router=APIRouter(prefix="/skills",tags=["skills"])




@router.post("/", response_model=SkillResponse)
def create_skill(
    skill: SkillCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing_skill = db.query(Skill).filter(
        Skill.name == skill.name
    ).first()

    if existing_skill:
        raise HTTPException(
            status_code=400,
            detail="Skill already exists"
        )

    db_skill = Skill(name=skill.name)

    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)

    return db_skill

@router.get("/",response_model=list[SkillResponse])
def get_skill(current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    skill=db.query(Skill).all()
    return skill


    
