from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import  get_db
from app.models import Project,User
from app.schemas import ProjectCreate,ProjectResponse
from app.security import get_current_user
from typing import List

router=APIRouter(prefix="/projects",tags=["projects"])

@router.post("/",response_model=ProjectResponse)
def create_project(project:ProjectCreate,current_user :User=Depends(get_current_user),db: Session=Depends(get_db)):
    db_project=Project(title=project.title,
                       description=project.description,
                       github_url=project.github_url,
                       user_id=current_user.id,
                       leetcode_url=project.leetcode_url)
    db.add(db_project)
    db.commit()

    db.refresh(db_project)
    return db_project

@router.get("/",response_model=List[ProjectResponse])
def get_projects(current_user :User=Depends(get_current_user),db :Session=Depends(get_db)):
    projects=db.query(Project).filter(Project.user_id==current_user.id).all()
    return projects


@router.get("/{id}")
def get_projectById(id:int,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    project=db.query(Project).filter(Project.id==id).first()
    if project is None:
        raise HTTPException(
            status_code=404,
            detail="project not found"
        )
    
    if project.user_id!=current_user.id:
        raise HTTPException(
            status_code=403,
            detail="not authorized"
        )
    
    return project

@router.put("/{id}",response_model=ProjectResponse)
def update_project(id:int,project:ProjectCreate,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    db_project=db.query(Project).filter(Project.id==id).first()


    if db_project is None:
        raise HTTPException(status_code=404,
                            detail="no such project available")
    
    if db_project.user_id!=current_user.id:
        raise HTTPException(
            status_code=403,
            detail="not authorized"
        )
    db_project.title=project.title
    db_project.description=project.description
    db_project.github_url=project.github_url
    db_project.leetcode_url=project.leetcode_url

    db.commit()
    db.refresh(db_project)

    return db_project


@router.delete("/{id}")
def delete_project(id:int,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    db_project=db.query(Project).filter(Project.id==id).first()
    if db_project is None:
        raise HTTPException(status_code=404,
                            detail="project not found")
    
    if db_project.user_id!=current_user.id:
        raise HTTPException(
            status_code=403,
            detail="not authorized"
        )
    db.delete(db_project)
    db.commit()
    return {
        "message":"Project Successfully Deleted"
    }