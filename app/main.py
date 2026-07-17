from fastapi import FastAPI
from app.database import Base,engine
from app import models
from fastapi.staticfiles import  StaticFiles
from app.routers import auth,users,project,profile,skill

app=FastAPI()

app.mount("/uploads",StaticFiles(directory="uploads"),name="uploads")
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(project.router)
app.include_router(profile.router)
app.include_router(skill.router)
Base.metadata.create_all(bind=engine)




