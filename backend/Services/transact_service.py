from motor.motor_asyncio import AsyncIOMotorDatabase
from uuid import UUID, uuid4
from typing import Optional, List
from datetime import datetime
from DTOs.transact_dto import CreateTransactRequest, TransactResponse
import math

class TransactService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.transacts = db["transacts"]
        self.users = db["users"]
        self.drivers = db["drivers"]
        self.price_types = db["price_types"]
        self.discounts = db["discounts"]
        self.settings = db["settings"]
    
    async def create_transact(self, user_id: UUID, request: CreateTransactRequest) -> dict:
        """
        Create new ride request
        """
        # Calculate distance (simplified - in production use proper geo calculation)
        distance = self._calculate_distance(
            float(request.start_lat), float(request.start_lng),
            float(request.end_lat), float(request.end_lng)
        )
        
        # Calculate fee based on distance
        fee = await self._calculate_fee(distance)
        
        # Apply discount if provided
        discount_amount = 0
        if request.discount_code:
            discount_amount = await self._apply_discount(request.discount_code, fee)
        
        total = fee - discount_amount
        
        # Create transact
        transact_id = str(uuid4())
        transact_data = {
            "_id": transact_id,
            "id": transact_id,
            "date": datetime.now().strftime("%Y/%m/%d"),
            "start_time": None,
            "end_time": None,
            "driver_id": None,
            "user_id": str(user_id),
            "fee": fee,
            "discount": discount_amount,
            "total": total,
            "is_cash": request.is_cash,
            "start_address": request.start_address,
            "start_lat": request.start_lat,
            "start_lng": request.start_lng,
            "end_address": request.end_address,
            "end_lat": request.end_lat,
            "end_lng": request.end_lng,
            "rate": 0,
            "driver_rate": False,
            "status": 0,  # CREATE
            "created_at": datetime.utcnow().isoformat()
        }
        
        await self.transacts.insert_one(transact_data)
        
        return {
            "id": transact_id,
            "fee": fee,
            "discount": discount_amount,
            "total": total,
            "distance": distance,
            "status": 0,
            "message": "درخواست سفر شما ثبت شد. در انتظار تخصیص راننده..."
        }
    
    async def get_available_transacts(self) -> List[dict]:
        """
        Get available transacts for drivers (status = 0)
        """
        cursor = self.transacts.find({"status": 0})
        transacts = await cursor.to_list(length=100)
        return transacts
    
    async def accept_transact(self, driver_id: UUID, transact_id: UUID) -> dict:
        """
        Driver accepts a ride request
        """
        transact = await self.transacts.find_one({"id": str(transact_id)})
        if not transact:
            raise ValueError("سفر یافت نشد")
        
        if transact["status"] != 0:
            raise ValueError("این سفر قبلاً پذیرفته شده است")
        
        # Update transact
        await self.transacts.update_one(
            {"_id": transact["_id"]},
            {
                "$set": {
                    "driver_id": str(driver_id),
                    "status": 1,  # DRIVER_ASSIGNED
                    "start_time": datetime.now().strftime("%H:%M")
                }
            }
        )
        
        return {
            "message": "سفر با موفقیت پذیرفته شد",
            "transact_id": str(transact_id)
        }
    
    async def complete_transact(self, driver_id: UUID, transact_id: UUID) -> dict:
        """
        Complete a ride
        """
        transact = await self.transacts.find_one({
            "id": str(transact_id),
            "driver_id": str(driver_id)
        })
        
        if not transact:
            raise ValueError("سفر یافت نشد")
        
        if transact["status"] != 1:
            raise ValueError("وضعیت سفر نامعتبر است")
        
        # Update transact
        await self.transacts.update_one(
            {"_id": transact["_id"]},
            {
                "$set": {
                    "status": 2,  # COMPLETED
                    "end_time": datetime.now().strftime("%H:%M")
                }
            }
        )
        
        # Update driver wallet (add fee)
        driver_user = await self.users.find_one({"id": str(driver_id)})
        if driver_user:
            new_wallet = driver_user.get("wallet", 0) + transact["total"]
            await self.users.update_one(
                {"_id": driver_user["_id"]},
                {"$set": {"wallet": new_wallet}}
            )
        
        # Update passenger wallet if not cash
        if not transact["is_cash"]:
            passenger = await self.users.find_one({"id": transact["user_id"]})
            if passenger:
                new_wallet = passenger.get("wallet", 0) - transact["total"]
                await self.users.update_one(
                    {"_id": passenger["_id"]},
                    {"$set": {"wallet": new_wallet}}
                )
        
        return {
            "message": "سفر با موفقیت تکمیل شد",
            "transact_id": str(transact_id)
        }
    
    async def rate_transact(self, user_id: UUID, transact_id: UUID, rate: int, driver_rate: bool) -> dict:
        """
        Rate a completed ride
        """
        transact = await self.transacts.find_one({
            "id": str(transact_id),
            "user_id": str(user_id),
            "status": 2
        })
        
        if not transact:
            raise ValueError("سفر یافت نشد یا هنوز تکمیل نشده است")
        
        await self.transacts.update_one(
            {"_id": transact["_id"]},
            {
                "$set": {
                    "rate": rate,
                    "driver_rate": driver_rate
                }
            }
        )
        
        return {"message": "امتیاز شما ثبت شد"}
    
    async def get_user_transacts(self, user_id: UUID) -> List[dict]:
        """
        Get user's ride history
        """
        cursor = self.transacts.find({"user_id": str(user_id)}).sort("created_at", -1)
        transacts = await cursor.to_list(length=100)
        return transacts
    
    async def get_driver_transacts(self, driver_id: UUID) -> List[dict]:
        """
        Get driver's ride history
        """
        cursor = self.transacts.find({"driver_id": str(driver_id)}).sort("created_at", -1)
        transacts = await cursor.to_list(length=100)
        return transacts
    
    def _calculate_distance(self, lat1: float, lng1: float, lat2: float, lng2: float) -> float:
        """
        Calculate distance between two points in kilometers (Haversine formula)
        """
        R = 6371  # Earth radius in kilometers
        
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lng = math.radians(lng2 - lng1)
        
        a = math.sin(delta_lat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lng/2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        
        distance = R * c
        return round(distance, 2)
    
    async def _calculate_fee(self, distance_km: float) -> int:
        """
        Calculate fee based on distance
        """
        # Convert to meters
        distance_m = int(distance_km * 1000)
        
        # Find applicable price type
        price_type = await self.price_types.find_one({
            "start": {"$lte": distance_m},
            "end": {"$gte": distance_m}
        })
        
        if price_type:
            return price_type["price"]
        
        # Default pricing: 5000 base + 2000 per km
        base_fare = 5000
        per_km = 2000
        return int(base_fare + (distance_km * per_km))
    
    async def _apply_discount(self, code: str, fee: int) -> int:
        """
        Apply discount code
        """
        discount = await self.discounts.find_one({"code": code})
        
        if not discount:
            return 0
        
        # Check expiry
        today = datetime.now().strftime("%Y/%m/%d")
        if discount.get("expire") and discount["expire"] < today:
            return 0
        
        # Calculate discount
        if discount["percent"] > 0:
            return int(fee * discount["percent"] / 100)
        else:
            return min(discount["price"], fee)
