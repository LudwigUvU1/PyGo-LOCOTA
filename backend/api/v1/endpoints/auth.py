from fastapi import APIRouter, Depends, HTTPException
from schemes.users import UserCreate, UserLogin
from services.auth import AuthService

router = APIRouter()

service = AuthService()


@router.post("/register")
async def register(user: UserCreate):
    try:
        return service.register(user)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login")
async def login(user: UserLogin):
    try:
        return service.login(user.tag, user.password)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
