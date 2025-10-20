from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from uuid import UUID, uuid4
from typing import List
from DTOs.admin_dto import (
    DashboardStatsResponse, UpdateUserStatusRequest,
    ConfirmDriverRequest, CreatePriceTypeRequest, CreateDiscountRequest
)
from Middleware.auth_middleware import get_admin_user

router = APIRouter(prefix="/api/admin", tags=["Admin"])

async def get_database():
    from server import db
    return db

@router.get("/dashboard/stats", response_model=DashboardStatsResponse, summary="آمار داشبورد")
async def get_dashboard_stats(
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get dashboard statistics
    """
    try:
        from datetime import datetime
        
        # Count users by role
        total_users = await db["users"].count_documents({"role_id": {"$exists": True}})
        
        # Count drivers
        total_drivers = await db["drivers"].count_documents({})
        
        # Count transacts
        total_transacts = await db["transacts"].count_documents({})
        active_transacts = await db["transacts"].count_documents({"status": {"$in": [0, 1]}})
        
        # Calculate revenue
        completed_transacts = db["transacts"].find({"status": 2})
        total_revenue = 0
        today_revenue = 0
        today = datetime.now().strftime("%Y/%m/%d")
        
        async for transact in completed_transacts:
            total_revenue += transact.get("total", 0)
            if transact.get("date") == today:
                today_revenue += transact.get("total", 0)
        
        return DashboardStatsResponse(
            total_users=total_users,
            total_drivers=total_drivers,
            total_transacts=total_transacts,
            active_transacts=active_transacts,
            total_revenue=total_revenue,
            today_revenue=today_revenue
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/users/list", summary="لیست کاربران")
async def get_users_list(
    skip: int = 0,
    limit: int = 50,
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get list of all users
    """
    try:
        cursor = db["users"].find({}).skip(skip).limit(limit)
        users = await cursor.to_list(length=limit)
        
        # Get roles and details for each user
        result = []
        for user in users:
            role = await db["roles"].find_one({"id": user["role_id"]})
            user_detail = await db["user_details"].find_one({"user_id": user["id"]})
            
            result.append({
                "id": user["id"],
                "username": user["username"],
                "role": role["title"] if role else "نامشخص",
                "is_active": user["is_active"],
                "wallet": user.get("wallet", 0),
                "full_name": user_detail.get("full_name") if user_detail else None,
                "created_at": user_detail.get("date") if user_detail else None
            })
        
        return {"users": result}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/users/update-status", summary="تغییر وضعیت کاربر")
async def update_user_status(
    request: UpdateUserStatusRequest,
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Enable/disable user account
    """
    try:
        result = await db["users"].update_one(
            {"id": str(request.user_id)},
            {"$set": {"is_active": request.is_active}}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="کاربر یافت نشد")
        
        return {"message": "وضعیت کاربر بروزرسانی شد"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/drivers/list", summary="لیست رانندگان")
async def get_drivers_list(
    skip: int = 0,
    limit: int = 50,
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get list of all drivers
    """
    try:
        cursor = db["drivers"].find({}).skip(skip).limit(limit)
        drivers = await cursor.to_list(length=limit)
        
        # Get user info for each driver
        result = []
        for driver in drivers:
            user = await db["users"].find_one({"id": driver["user_id"]})
            user_detail = await db["user_details"].find_one({"user_id": driver["user_id"]})
            car = await db["cars"].find_one({"id": driver["car_id"]}) if driver.get("car_id") else None
            
            result.append({
                "user_id": driver["user_id"],
                "username": user["username"] if user else None,
                "full_name": user_detail.get("full_name") if user_detail else None,
                "national_code": driver.get("national_code"),
                "tel": driver.get("tel"),
                "car_name": car["name"] if car else None,
                "car_code": driver.get("car_code"),
                "is_confirm": driver.get("is_confirm", False),
                "is_online": driver.get("is_online", False)
            })
        
        return {"drivers": result}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/drivers/confirm", summary="تأیید راننده")
async def confirm_driver(
    request: ConfirmDriverRequest,
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Confirm or reject driver
    """
    try:
        result = await db["drivers"].update_one(
            {"user_id": str(request.driver_id)},
            {"$set": {"is_confirm": request.is_confirm}}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="راننده یافت نشد")
        
        return {"message": "وضعیت راننده بروزرسانی شد"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/transacts/list", summary="لیست سفرها")
async def get_transacts_list(
    skip: int = 0,
    limit: int = 50,
    status_filter: int = None,
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get list of all transacts
    """
    try:
        query = {}
        if status_filter is not None:
            query["status"] = status_filter
        
        cursor = db["transacts"].find(query).sort("created_at", -1).skip(skip).limit(limit)
        transacts = await cursor.to_list(length=limit)
        
        # Get user info
        result = []
        for transact in transacts:
            user = await db["users"].find_one({"id": transact["user_id"]})
            driver = None
            if transact.get("driver_id"):
                driver_user = await db["users"].find_one({"id": transact["driver_id"]})
                driver = driver_user["username"] if driver_user else None
            
            result.append({
                "id": transact["id"],
                "date": transact.get("date"),
                "passenger": user["username"] if user else None,
                "driver": driver,
                "start_address": transact.get("start_address"),
                "end_address": transact.get("end_address"),
                "fee": transact.get("fee"),
                "total": transact.get("total"),
                "status": transact.get("status"),
                "rate": transact.get("rate")
            })
        
        return {"transacts": result}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/price-types/list", summary="لیست تعرفه‌ها")
async def get_price_types(
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get list of price types
    """
    try:
        cursor = db["price_types"].find({})
        price_types = await cursor.to_list(length=100)
        return {"price_types": price_types}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/price-types/create", summary="ایجاد تعرفه")
async def create_price_type(
    request: CreatePriceTypeRequest,
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Create new price type
    """
    try:
        price_type_id = str(uuid4())
        price_type_data = {
            "_id": price_type_id,
            "id": price_type_id,
            "name": request.name,
            "start": request.start,
            "end": request.end,
            "price": request.price
        }
        
        await db["price_types"].insert_one(price_type_data)
        return {"message": "تعرفه ایجاد شد", "id": price_type_id}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/discounts/list", summary="لیست تخفیف‌ها")
async def get_discounts(
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Get list of discounts
    """
    try:
        cursor = db["discounts"].find({})
        discounts = await cursor.to_list(length=100)
        return {"discounts": discounts}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/discounts/create", summary="ایجاد تخفیف")
async def create_discount(
    request: CreateDiscountRequest,
    current_user: dict = Depends(get_admin_user),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Create new discount code
    """
    try:
        discount_id = str(uuid4())
        discount_data = {
            "_id": discount_id,
            "id": discount_id,
            "name": request.name,
            "code": request.code,
            "price": request.price,
            "percent": request.percent,
            "desc": request.desc,
            "start": request.start,
            "expire": request.expire
        }
        
        await db["discounts"].insert_one(discount_data)
        return {"message": "تخفیف ایجاد شد", "id": discount_id}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
