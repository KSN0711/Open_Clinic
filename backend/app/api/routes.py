from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.api.dependencies import current_user
from app.core.security import create_access_token, hash_password, verify_password
from app.core.config import settings
from app.db.session import get_db
from app.models.entities import Clinic, User
from app.schemas.auth import LoginRequest, RegisterClinic, TokenResponse, UserResponse

router = APIRouter(prefix="/api/v1")


@router.post("/auth/register-clinic", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_clinic(data: RegisterClinic, db: Session = Depends(get_db)):
    email = str(data.email).lower()
    if db.scalar(select(User).where(User.email == email)):
        raise HTTPException(status_code=409, detail="An account with this email already exists")
    clinic = Clinic(name=data.clinic_name.strip(), phone=data.phone)
    db.add(clinic)
    db.flush()
    user = User(clinic_id=clinic.id, full_name=data.full_name.strip(), email=email,
                password_hash=hash_password(data.password), role="clinic_admin")
    db.add(user)
    db.commit()
    db.refresh(user)
    return UserResponse(id=user.id, clinic_id=clinic.id, clinic_name=clinic.name,
                        full_name=user.full_name, email=user.email, role=user.role)


@router.post("/auth/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == str(data.email).lower()))
    if user is None or not user.is_active or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token(user.id, user.clinic_id, user.role)
    return TokenResponse(access_token=token, expires_in=settings.access_token_minutes * 60)


@router.get("/auth/me", response_model=UserResponse)
def me(user: User = Depends(current_user), db: Session = Depends(get_db)):
    clinic = db.get(Clinic, user.clinic_id)
    return UserResponse(id=user.id, clinic_id=user.clinic_id, clinic_name=clinic.name,
                        full_name=user.full_name, email=user.email, role=user.role)


@router.get("/health")
def health():
    return {"status": "ok", "service": "openclinic-api"}
