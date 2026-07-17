from fastapi import APIRouter, Depends, HTTPException,Query,Path,File,UploadFile,Path
from sqlalchemy.orm import Session
from app.logger import logger
from app.database import get_db
from app.models import User, Skill
from app.schemas import UserCreate, UserResponse
from app.utils import hash_password
from app.security import get_current_user,admin_only
from app.exception import UserNotFoundException,SkillNotFoundException,ProjectNotFoundException
import shutil
import os
import uuid



router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# -------------------- CREATE --------------------

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )
    db.add(db_user)
    db.commit()
    logger.info(f"User created with id {db_user.id}")
    db.refresh(db_user)
    return db_user


# -------------------- GET ALL --------------------

@router.get("/", response_model=list[UserResponse])
def get_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_only)
):
    users = db.query(User).all()
    return users
    


# -------------------- CURRENT USER --------------------

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


# -------------------- ASSIGN SKILL --------------------

@router.post("/me/skills/{skill_id}")
def assign_skills(
    skill_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    skill = db.query(Skill).filter(Skill.id == skill_id).first()

    if skill is None:
        raise SkillNotFoundException()

    if skill in current_user.skills:
        raise HTTPException(400, "Skill already assigned")

    current_user.skills.append(skill)
    db.commit()

    return {"message": "Skill assigned successfully"}


# -------------------- DELETE SKILL --------------------

@router.delete("/me/skills/{skill_id}")
def delete_skill(
    skill_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    skill = db.query(Skill).filter(Skill.id == skill_id).first()

    if skill is None:
        raise SkillNotFoundException()

    if skill not in current_user.skills:
        raise HTTPException(400, "Skill not assigned")

    current_user.skills.remove(skill)
    db.commit()

    return {"message": "Skill deleted successfully"}


# -------------------- PUBLIC PROFILE --------------------

@router.get("/profile/{username}", response_model=UserResponse)
def get_profile(username: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()

    if user is None:
        raise UserNotFoundException()

    return user


# -------------------- SEARCH --------------------

@router.get("/search", response_model=list[UserResponse])
def search_users(
    username: str,
    page: int = Query(1,ge=1),
    limit: int = Query(10,ge=1,le=100),
    db: Session = Depends(get_db)
):
    users = (
        db.query(User)
        .filter(User.username.ilike(f"%{username}%"))
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return users


# -------------------- GET BY ID --------------------


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int=Path(...,ge=1),current_user:User=Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role!="admin" and current_user.id!=user_id:
        raise HTTPException(
            status_code=403,
            detail="access denied"
        )
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise UserNotFoundException()

    return user


# -------------------- UPDATE --------------------

@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user: UserCreate,
    db: Session = Depends(get_db)
):
    db_user = db.query(User).filter(User.id == user_id).first()

    if db_user is None:
        raise UserNotFoundException()

    db_user.username = user.username
    db_user.email = user.email
    db_user.password = hash_password(user.password)

    db.commit()
    db.refresh(db_user)

    return db_user


# -------------------- DELETE USER --------------------

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()

    if db_user is None:
        raise UserNotFoundException()

    db.delete(db_user)
    db.commit()

    return {"message": "User deleted successfully"}

@router.post("/upload")
def upload_file(file: UploadFile = File(...)):
    upload_dir = "uploads"
    ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}

    extension = file.filename.split(".")[-1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, JPEG and PNG files are allowed."
        )

    # Folder agar nahi hai to bana do
    os.makedirs(upload_dir, exist_ok=True)

    unique_filename = f"{uuid.uuid4()}.{extension}"

    file_path = os.path.join(upload_dir, unique_filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "File uploaded successfully",
        "filename": unique_filename
    }

