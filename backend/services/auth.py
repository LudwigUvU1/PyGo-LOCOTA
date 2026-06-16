from repositories.users import UserRepository
from core.security import hash_password, verify_password, create_token
from schemes.users import UserBase
from services.life_service import LifeService


class AuthService:
    def __init__(self):
        self.user_repo = UserRepository()

    @staticmethod
    def _user_public(row) -> dict:
        return {
        "id": row["id"],
        "name": row["name"],
        "middle_name": row["middle_name"],  
        "last_name": row["last_name"],
        "tag": row["tag"],
        "experience": row["experience"],
        "levels_completed": row["levels_completed"],
        "lives": row["lives"],
        }

    def register(self, user_data: UserBase):
        existing_user = self.user_repo.get_by_tag(user_data.tag)
        if existing_user:
            raise ValueError("User already registered")

        hashed_pwd = hash_password(user_data.password)
        user_data.password = hashed_pwd
        new_user = self.user_repo.create(user_data)
        return {"message": "User registered successfully"}

    def login(self, tag: str, password: str):
        user = self.user_repo.get_by_tag(tag)
        if not user or not verify_password(password, user["password"]):
            raise ValueError("Credenciales inválidas")
        
        new_lives = LifeService.recover_lives(user)
        if new_lives != user["lives"]:
            self.user_repo.update_lives(
                user["id"],
                new_lives
            )

            user = self.user_repo.get_by(
                user["id"]
            )
        

        token = create_token(user["id"])
        return {
            "access_token": token,
            "token_type": "bearer",
            "user": self._user_public(user),
        }
