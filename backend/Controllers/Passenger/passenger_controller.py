from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from uuid import UUID
from DTOs.transact_dto import (
    CreateTransactRequest, TransactResponse,
    RateTransactRequest
)
from Services.transact_service import TransactService
from Middleware.auth_middleware import get_passenger_user

router = APIRouter(prefix="/api/passenger", tags=["Passenger"])

async def get_database():
    from server import db
    return db

@router.post("/transact/create", summary="درخواست سفر")
async def create_transact(
    request: CreateTransactRequest,
    current_user: dict = Depends(get_passenger_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Create a new ride request
    """
    try:
        service = TransactService(db)
        result = await service.create_transact(current_user["user_id"], request)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.get("/transact/history", summary="تاریخچه سفرها")
async def get_transact_history(
    current_user: dict = Depends(get_passenger_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get passenger's ride history
    """
    try:
        service = TransactService(db)
        transacts = await service.get_user_transacts(current_user["user_id"])
        return {"transacts": transacts}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/transact/rate", summary="امتیازدهی به سفر")
async def rate_transact(
    request: RateTransactRequest,
    current_user: dict = Depends(get_passenger_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Rate a completed ride
    """
    try:
        service = TransactService(db)
        result = await service.rate_transact(
            current_user["user_id"],
            request.transact_id,
            request.rate,
            request.driver_rate
        )
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/profile", summary="پروفایل مسافر")
async def get_profile(
    current_user: dict = Depends(get_passenger_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get passenger profile
    """
    try:
        user = await db["users"].find_one({"id": str(current_user["user_id"])})
        user_detail = await db["user_details"].find_one({"user_id": str(current_user["user_id"])})
        
        if not user:
            raise HTTPException(status_code=404, detail="کاربر یافت نشد")
        
        return {
            "id": user["id"],
            "username": user["username"],
            "is_active": user["is_active"],
            "wallet": user["wallet"],
            "full_name": user_detail.get("full_name") if user_detail else None,
            "birth_date": user_detail.get("birth_date") if user_detail else None
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.put("/profile/update", summary="بروزرسانی پروفایل")
async def update_profile(
    full_name: str = None,
    birth_date: str = None,
    current_user: dict = Depends(get_passenger_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Update passenger profile
    """
    try:
        update_data = {}
        if full_name:
            update_data["full_name"] = full_name
        if birth_date:
            update_data["birth_date"] = birth_date
        
        if update_data:
            await db["user_details"].update_one(
                {"user_id": str(current_user["user_id"])},
                {"$set": update_data}
            )
        
        return {"message": "پروفایل بروزرسانی شد"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
