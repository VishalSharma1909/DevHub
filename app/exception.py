from fastapi import HTTPException
 
class UserNotFoundException(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=404,
            detail="User Not Found"
        )

class SkillNotFoundException(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=404,
            detail="Skill Not Found"
        )

class ProjectNotFoundException(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=404,
            detail="Project Not Found"
        )