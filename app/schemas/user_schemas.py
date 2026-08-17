from pydantic import BaseModel


class RegisterSchema(BaseModel):
    full_name: str
    password: str

class LoginSchema(RegisterSchema):
    pass
    
class UserResponse(BaseModel):
    id: int
    full_name: str