from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from uuid import UUID
from DTOs.transact_dto import (
    AcceptTransactRequest, CompleteTransactRequest,
    UpdateLocationRequest
)
from DTOs.driver_dto import UpdateDriverProfileRequest, UpdateOnlineStatusRequest
from Services.transact_service import TransactService
from Middleware.auth_middleware import get_driver_user

router = APIRouter(prefix="/api/driver", tags=["Driver"])

async def get_database():
    from server import db
    return db

@router.get("/transacts/available", summary="سفرهای در انتظار")
async def get_available_transacts(
    current_user: dict = Depends(get_driver_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get available ride requests for drivers
    """
    try:
        service = TransactService(db)
        transacts = await service.get_available_transacts()
        return {"transacts": transacts}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/transact/accept", summary="پذیرش سفر")
async def accept_transact(
    request: AcceptTransactRequest,
    current_user: dict = Depends(get_driver_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Accept a ride request
    """
    try:
        service = TransactService(db)
        result = await service.accept_transact(current_user["user_id"], request.transact_id)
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

@router.post("/transact/complete", summary="تکمیل سفر")
async def complete_transact(
    request: CompleteTransactRequest,
    current_user: dict = Depends(get_driver_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Complete a ride
    """
    try:
        service = TransactService(db)
        result = await service.complete_transact(current_user["user_id"], request.transact_id)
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

@router.get("/transact/history", summary="تاریخچه سفرها")
async def get_transact_history(
    current_user: dict = Depends(get_driver_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get driver's ride history
    """
    try:
        service = TransactService(db)
        transacts = await service.get_driver_transacts(current_user["user_id"])
        return {"transacts": transacts}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/location/update", summary="بروزرسانی موقعیت")
async def update_location(
    request: UpdateLocationRequest,
    current_user: dict = Depends(get_driver_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Update driver's current location
    """
    try:
        await db["drivers"].update_one(
            {"user_id": str(current_user["user_id"])},
            {
                "$set": {
                    "current_lat": request.lat,
                    "current_lng": request.lng
                }
            }
        )
        return {"message": "موقعیت بروزرسانی شد"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/status/online", summary="تغییر وضعیت آنلاین")
async def update_online_status(
    request: UpdateOnlineStatusRequest,
    current_user: dict = Depends(get_driver_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Update driver's online status
    """
    try:
        await db["drivers"].update_one(
            {"user_id": str(current_user["user_id"])},
            {"$set": {"is_online": request.is_online}}
        )
        return {"message": "وضعیت بروزرسانی شد", "is_online": request.is_online}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/profile", summary="پروفایل راننده")
async def get_profile(
    current_user: dict = Depends(get_driver_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get driver profile
    """
    try:
        driver = await db["drivers"].find_one({"user_id": str(current_user["user_id"])})
        user = await db["users"].find_one({"id": str(current_user["user_id"])})
        user_detail = await db["user_details"].find_one({"user_id": str(current_user["user_id"])})
        
        if not driver or not user:
            raise HTTPException(status_code=404, detail="راننده یافت نشد")
        
        # Get car and color info
        car = None
        color = None
        if driver.get("car_id"):
            car = await db["cars"].find_one({"id": driver["car_id"]})
        if driver.get("color_id"):
            color = await db["colors"].find_one({"id": driver["color_id"]})
        
        return {
            "user_id": driver["user_id"],
            "username": user["username"],
            "full_name": user_detail.get("full_name") if user_detail else None,
            "national_code": driver.get("national_code"),
            "tel": driver.get("tel"),
            "address": driver.get("address"),
            "car_code": driver.get("car_code"),
            "is_confirm": driver.get("is_confirm", False),
            "is_online": driver.get("is_online", False),
            "car_name": car["name"] if car else None,
            "color_name": color["name"] if color else None,
            "wallet": user.get("wallet", 0)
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
    request: UpdateDriverProfileRequest,
    current_user: dict = Depends(get_driver_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Update driver profile
    """
    try:
        update_data = {}
        if request.national_code:
            update_data["national_code"] = request.national_code
        if request.tel:
            update_data["tel"] = request.tel
        if request.address:
            update_data["address"] = request.address
        if request.car_id:
            update_data["car_id"] = str(request.car_id)
        if request.color_id:
            update_data["color_id"] = str(request.color_id)
        if request.car_code:
            update_data["car_code"] = request.car_code
        
        if update_data:
            await db["drivers"].update_one(
                {"user_id": str(current_user["user_id"])},
                {"$set": update_data}
            )
        
        return {"message": "پروفایل بروزرسانی شد"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
