from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.user import UserModel
from schemas.user_schema import UserCreate, UserLogin

class AuthService:
    @staticmethod
    def register_user(db: Session, user_data: UserCreate):
        existing = db.query(UserModel).filter(UserModel.username == user_data.username).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="اسم المستخدم مسجل مسبقاً."
            )
        db_user = UserModel(
            username=user_data.username,
            password=user_data.password,
            role=user_data.role
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def login_user(db: Session, credentials: UserLogin):
        user = db.query(UserModel).filter(UserModel.username == credentials.username).first()
        if not user or user.password != credentials.password:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="اسم المستخدم أو كلمة المرور غير صحيحة."
            )
        return {
            "message": "تم تسجيل الدخول بنجاح.",
            "username": user.username,
            "role": user.role
        }

    @staticmethod
    def check_role(user_role: str, allowed_roles: list[str]):
        if user_role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="ليس لديك الصلاحية لتنفيذ هذه العملية."
            )
