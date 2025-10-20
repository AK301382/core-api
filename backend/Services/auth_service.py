from motor.motor_asyncio import AsyncIOMotorDatabase
from uuid import UUID, uuid4
from typing import Optional, Dict
from datetime import datetime
from Configuration.security import SecurityService
from DTOs.auth_dto import RegisterRequest, VerifyCodeRequest, TokenResponse
import asyncio

class AuthService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.users = db["users"]
        self.user_details = db["user_details"]
        self.drivers = db["drivers"]
        self.roles = db["roles"]
        self.verification_codes_collection = db["verification_codes"]
    
    async def register_user(self, request: RegisterRequest, role_name: str = "user") -> dict:
        """
        Register new user or resend verification code
        """
        # Check if user exists
        existing_user = await self.users.find_one({"username": request.username})
        
        # Generate verification code
        code = SecurityService.generate_verification_code()
        
        # Store verification code in database with expiry
        await self.verification_codes_collection.update_one(
            {"username": request.username},
            {
                "$set": {
                    "code": code,
                    "created_at": datetime.utcnow()
                }
            },
            upsert=True
        )
        
        if existing_user:
            # User exists, just resend code
            # TODO: Send SMS
            print(f"Verification code for {request.username}: {code}")
            return {
                "message": "کد تأیید مجدداً ارسال شد",
                "username": request.username,
                "code": code  # Remove in production
            }
        
        # Get role
        role = await self.roles.find_one({"name": role_name})
        if not role:
            # Create default roles if not exist
            await self.create_default_roles()
            role = await self.roles.find_one({"name": role_name})
        
        # Create new user
        user_id = str(uuid4())
        user_data = {
            "_id": user_id,
            "id": user_id,
            "username": request.username,
            "role_id": role["id"],
            "is_active": False,
            "wallet": 0,
            "password": None,
            "token": None,
            "refresh_token": None,
            "created_at": datetime.utcnow().isoformat()
        }
        
        await self.users.insert_one(user_data)
        
        # Create user details
        user_detail = {
            "_id": user_id,
            "user_id": user_id,
            "date": datetime.now().strftime("%Y/%m/%d"),
            "time": datetime.now().strftime("%H:%M"),
            "full_name": None,
            "birth_date": None
        }
        await self.user_details.insert_one(user_detail)
        
        # If driver, create driver record
        if role_name == "driver":
            driver_data = {
                "_id": user_id,
                "user_id": user_id,
                "car_id": None,
                "color_id": None,
                "national_code": None,
                "tel": None,
                "address": None,
                "car_code": None,
                "img": None,
                "avatar": None,
                "is_confirm": False,
                "is_online": False,
                "current_lat": None,
                "current_lng": None
            }
            await self.drivers.insert_one(driver_data)
        
        # TODO: Send SMS with verification code
        print(f"Verification code for {request.username}: {code}")
        
        return {
            "message": "کد تأیید ارسال شد",
            "username": request.username,
            "code": code  # Remove in production
        }
    
    async def verify_code(self, request: VerifyCodeRequest) -> TokenResponse:
        """
        Verify code and activate user, return tokens
        """
        # Check verification code from database
        stored_code = await self.verification_codes_collection.find_one({"username": request.username})
        
        if not stored_code:
            raise ValueError("کد تأیید نامعتبر است")
        
        if stored_code["code"] != request.code:
            raise ValueError("کد تأیید اشتباه است")
        
        # Get user
        user = await self.users.find_one({"username": request.username})
        if not user:
            raise ValueError("کاربر یافت نشد")
        
        # Get role
        role = await self.roles.find_one({"id": user["role_id"]})
        
        # Activate user
        await self.users.update_one(
            {"_id": user["_id"]},
            {"$set": {"is_active": True}}
        )
        
        # Remove used code
        await self.verification_codes_collection.delete_one({"username": request.username})
        
        # Generate tokens
        access_token = SecurityService.create_access_token(
            data={"sub": user["id"], "username": user["username"], "role": role["name"]}
        )
        refresh_token = SecurityService.create_refresh_token(
            data={"sub": user["id"], "username": user["username"], "role": role["name"]}
        )
        
        # Save refresh token
        await self.users.update_one(
            {"_id": user["_id"]},
            {"$set": {"refresh_token": refresh_token}}
        )
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            user_id=UUID(user["id"]),
            role=role["name"]
        )
    
    async def refresh_access_token(self, refresh_token: str) -> TokenResponse:
        """
        Generate new access token from refresh token
        """
        try:
            payload = SecurityService.decode_token(refresh_token)
            
            if payload.get("type") != "refresh":
                raise ValueError("Invalid token type")
            
            user_id = payload.get("sub")
            username = payload.get("username")
            role = payload.get("role")
            
            # Verify refresh token in database
            user = await self.users.find_one({"id": user_id, "refresh_token": refresh_token})
            if not user:
                raise ValueError("Invalid refresh token")
            
            # Generate new access token
            access_token = SecurityService.create_access_token(
                data={"sub": user_id, "username": username, "role": role}
            )
            
            return TokenResponse(
                access_token=access_token,
                refresh_token=refresh_token,
                user_id=UUID(user_id),
                role=role
            )
        except Exception as e:
            raise ValueError(f"Token refresh failed: {str(e)}")
    
    async def create_default_roles(self):
        """
        Create default roles
        """
        roles = [
            {"_id": str(uuid4()), "id": str(uuid4()), "name": "admin", "title": "مدیر"},
            {"_id": str(uuid4()), "id": str(uuid4()), "name": "driver", "title": "راننده"},
            {"_id": str(uuid4()), "id": str(uuid4()), "name": "user", "title": "مسافر"}
        ]
        
        for role in roles:
            existing = await self.roles.find_one({"name": role["name"]})
            if not existing:
                await self.roles.insert_one(role)
