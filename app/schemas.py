from pydantic import BaseModel, ConfigDict,EmailStr,Field


class ProjectCreate(BaseModel):
    title: str
    description: str
    github_url: str
    leetcode_url: str


class ProjectResponse(BaseModel):
    id: int
    title: str
    description: str
    github_url: str
    leetcode_url: str

    model_config = ConfigDict(from_attributes=True)


class ProfileCreate(BaseModel):
    bio: str
    location: str


class ProfileResponse(BaseModel):
    id: int
    bio: str
    location: str

    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    username: str=Field(min_length=3,max_length=20,pattern=r"^[a-zA-z0-9_]+$")
    email: EmailStr
    password: str=Field(min_length=8,max_length=50)



class SkillCreate(BaseModel):
        name:str
      
class SkillResponse(BaseModel):
     id :int
     name:str
     model_config = ConfigDict(from_attributes=True)

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role:str
    profile: ProfileResponse | None = None
    projects: list[ProjectResponse] = []
    skills: list[SkillResponse]
    model_config = ConfigDict(from_attributes=True)


class UserLogin(BaseModel):
    email: str
    password: str





