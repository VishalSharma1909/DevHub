from sqlalchemy import String, ForeignKey,Table,Column
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

user_skills = Table(
    "user_skills",
    Base.metadata,

    Column("user_id", ForeignKey("users.id"), primary_key=True),
    Column("skill_id", ForeignKey("skills.id"), primary_key=True)
)

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)
    password: Mapped[str] = mapped_column(String)
    phone=Column(String,nullable=True)
    role=Column(String,default="user")
    profile = relationship(
        "Profile",
        back_populates="user",
        uselist=False
    )

    projects = relationship(
        "Project",
        back_populates="user"
    )

    skills=relationship(
        "Skill",
        secondary=user_skills,
        back_populates="users"
    )


class Profile(Base):
    __tablename__ = "profiles"

    id: Mapped[int] = mapped_column(primary_key=True)
    bio: Mapped[str] = mapped_column(String)
    location: Mapped[str] = mapped_column(String)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True
    )

    user = relationship(
        "User",
        back_populates="profile"
    )


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(String)
    github_url: Mapped[str] = mapped_column(String)
    leetcode_url: Mapped[str] = mapped_column(String)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    user = relationship(
        "User",
        back_populates="projects"
    )

class Skill(Base):
    __tablename__="skills"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String)
    users=relationship("User",
                       secondary=user_skills,
                       back_populates="skills")
    

