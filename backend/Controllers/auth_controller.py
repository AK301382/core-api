from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from DTOs.auth_dto import (
    RegisterRequest, VerifyCodeRequest, TokenResponse,
    RefreshTokenRequest, UserResponse
)
from Services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

async def get_database():
    from server import db
    return db

@router.post("/register/passenger", response_model=dict, summary="ثبت‌نام مسافر")
async def register_passenger(
    request: RegisterRequest,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Register a new passenger with mobile number
    Sends verification code via SMS
    """
    try:
        auth_service = AuthService(db)
        result = await auth_service.register_user(request, role_name="user")
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/register/driver", response_model=dict, summary="ثبت‌نام راننده")
async def register_driver(
    request: RegisterRequest,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Register a new driver with mobile number
    Sends verification code via SMS
    """
    try:
        auth_service = AuthService(db)
        result = await auth_service.register_user(request, role_name="driver")
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/verify", response_model=TokenResponse, summary="تأیید کد")
async def verify_code(
    request: VerifyCodeRequest,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Verify the code sent via SMS and return JWT tokens
    """
    try:
        auth_service = AuthService(db)
        tokens = await auth_service.verify_code(request)
        return tokens
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="خطا در تأیید کد"
        )

@router.post("/refresh", response_model=TokenResponse, summary="تجدید توکن")
async def refresh_token(
    request: RefreshTokenRequest,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Refresh access token using refresh token
    """
    try:
        auth_service = AuthService(db)
        tokens = await auth_service.refresh_access_token(request.refresh_token)
        return tokens
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="خطا در تجدید توکن"
        )
