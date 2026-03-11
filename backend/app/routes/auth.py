# Authentication routes
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.schemas import UserCreate, UserLogin, Token, UserResponse
from app.services.auth_service import AuthService
from app.utils.security import verify_token

router = APIRouter(prefix="/api", tags=["auth"])

@router.post("/register", response_model=UserResponse, status_code=201)
def register(user: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user
    
    Args:
        user: User registration data
        db: Database session
        
    Returns:
        Created user information
    """
    try:
        created_user = AuthService.create_user(db, user)
        return created_user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login", response_model=Token)
def login(login_data: UserLogin, db: Session = Depends(get_db)):
    """
    Login user and get access token
    
    Args:
        login_data: User credentials
        db: Database session
        
    Returns:
        Access token and user information
    """
    try:
        token = AuthService.login(db, login_data)
        return token
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))

@router.get("/me", response_model=UserResponse)
def get_current_user(token: str = None, db: Session = Depends(get_db)):
    """
    Get current logged-in user
    
    Args:
        token: JWT token from Authorization header
        db: Database session
        
    Returns:
        Current user information
    """
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    username = payload.get("sub")
    user = AuthService.get_user_by_username(db, username)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user
