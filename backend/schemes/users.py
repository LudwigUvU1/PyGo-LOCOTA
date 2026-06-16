from pydantic import BaseModel


class UserBase(BaseModel):
    name: str
    middle_name: str
    last_name: str
    tag: str
    password: str
    experience: int
    levels_completed: int


class UserCreate(UserBase):
    pass


class UserUpdate(UserBase):
    pass


class UserLogin(BaseModel):
    tag: str
    password: str


class User(UserBase):
    id: int

    class Config:
        from_attributes = True
