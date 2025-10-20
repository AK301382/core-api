# Snapp Taxi API - Backend

سیستم تاکسی آنلاین **اسنپ** - Backend API

## 📋 فهرست مطالب

- [معرفی](#معرفی)
- [ویژگی‌ها](#ویژگی‌ها)
- [فناوری‌ها](#فناوری‌ها)
- [نصب و راه‌اندازی](#نصب-و-راه‌اندازی)
- [مستندات API](#مستندات-api)
- [احراز هویت](#احراز-هویت)

## 🚀 معرفی

این پروژه Backend API یک پلتفرم تاکسی آنلاین است که با استفاده از FastAPI و MongoDB ساخته شده است.

## ✨ ویژگی‌ها

### 🔐 احراز هویت (Authentication)
- ثبت‌نام با شماره موبایل
- تأیید دو مرحله‌ای با SMS
- JWT Token Authentication
- Refresh Token برای تمدید خودکار
- نقش‌های مختلف: مسافر، راننده، ادمین

### 👥 مدیریت کاربران
- پروفایل کاربری
- کیف پول
- تاریخچه تراکنش‌ها

### 🚗 مدیریت رانندگان
- ثبت‌نام راننده
- تأیید توسط ادمین
- وضعیت آنلاین/آفلاین
- پیگیری موقعیت جغرافیایی
- تاریخچه سفرها

### 🧭 مدیریت سفرها
- درخواست سفر با مبدا و مقصد
- محاسبه خودکار کرایه بر اساس مسافت
- اعمال کد تخفیف
- تخصیص خودکار راننده
- پیگیری real-time
- امتیازدهی به سفر

### 👨‍💼 پنل ادمین
- داشبورد آماری
- مدیریت کاربران و رانندگان
- تأیید/رد رانندگان
- مدیریت تعرفه‌ها
- مدیریت کدهای تخفیف
- گزارش‌گیری

## 🛠️ فناوری‌ها

- **Framework**: FastAPI 0.104+
- **Database**: MongoDB (Motor - Async Driver)
- **Authentication**: JWT (python-jose)
- **Password Hashing**: bcrypt (passlib)
- **Validation**: Pydantic V2
- **Server**: Uvicorn
- **Process Manager**: Supervisor

## 📦 نصب و راه‌اندازی

### پیش‌نیازها
```bash
- Python 3.11+
- MongoDB
- pip
```

### نصب Dependencies
```bash
cd /app/backend
pip install -r requirements.txt
```

### تنظیم Environment Variables
فایل `.env` را ویرایش کنید:
```env
MONGO_URL=mongodb://localhost:27017
JWT_SECRET_KEY=your-secret-key-min-32-characters
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=30
```

### اجرای سرور
```bash
# Development
python3 server.py

# با Supervisor (Production)
sudo supervisorctl restart backend
```

## 📚 مستندات API

### 🔗 دسترسی به مستندات
پس از اجرای سرور، به آدرس زیر مراجعه کنید:
- **Swagger UI**: http://localhost:8001/docs
- **ReDoc**: http://localhost:8001/redoc

### Endpoints اصلی

#### 🔐 Authentication (`/api/auth`)
```
POST /api/auth/register/passenger  - ثبت‌نام مسافر
POST /api/auth/register/driver     - ثبت‌نام راننده
POST /api/auth/verify               - تأیید کد SMS
POST /api/auth/refresh              - تجدید توکن
```

#### 👤 Passenger (`/api/passenger`)
```
GET  /api/passenger/profile           - پروفایل مسافر
PUT  /api/passenger/profile/update    - بروزرسانی پروفایل
POST /api/passenger/transact/create   - درخواست سفر
GET  /api/passenger/transact/history  - تاریخچه سفرها
POST /api/passenger/transact/rate     - امتیازدهی
```

#### 🚗 Driver (`/api/driver`)
```
GET  /api/driver/profile                  - پروفایل راننده
PUT  /api/driver/profile/update           - بروزرسانی پروفایل
GET  /api/driver/transacts/available      - سفرهای در انتظار
POST /api/driver/transact/accept          - پذیرش سفر
POST /api/driver/transact/complete        - تکمیل سفر
GET  /api/driver/transact/history         - تاریخچه سفرها
POST /api/driver/location/update          - بروزرسانی موقعیت
POST /api/driver/status/online            - تغییر وضعیت
```

#### 👨‍💼 Admin (`/api/admin`)
```
GET  /api/admin/dashboard/stats        - آمار داشبورد
GET  /api/admin/users/list             - لیست کاربران
POST /api/admin/users/update-status    - تغییر وضعیت کاربر
GET  /api/admin/drivers/list           - لیست رانندگان
POST /api/admin/drivers/confirm        - تأیید راننده
GET  /api/admin/transacts/list         - لیست سفرها
GET  /api/admin/price-types/list       - لیست تعرفه‌ها
POST /api/admin/price-types/create     - ایجاد تعرفه
GET  /api/admin/discounts/list         - لیست تخفیف‌ها
POST /api/admin/discounts/create       - ایجاد تخفیف
```

## 🔐 احراز هویت

### ثبت‌نام و ورود

1. **ثبت‌نام**:
```bash
curl -X POST http://localhost:8001/api/auth/register/passenger \
  -H "Content-Type: application/json" \
  -d '{"username":"09123456789"}'
```

2. **تأیید کد**:
```bash
curl -X POST http://localhost:8001/api/auth/verify \
  -H "Content-Type: application/json" \
  -d '{"username":"09123456789","code":"1234"}'
```

3. **استفاده از Token**:
```bash
curl -X GET http://localhost:8001/api/passenger/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### تجدید Token
```bash
curl -X POST http://localhost:8001/api/auth/refresh \
  -H "Content-Type: application/json" \
  -d '{"refresh_token":"YOUR_REFRESH_TOKEN"}'
```

## 🗂️ ساختار پروژه

```
backend/
├── server.py                    # Main application
├── requirements.txt             # Dependencies
├── .env                         # Environment variables
├── Models/                      # Pydantic models
│   ├── user.py
│   ├── driver.py
│   ├── transact.py
│   └── ...
├── DTOs/                        # Data Transfer Objects
│   ├── auth_dto.py
│   ├── driver_dto.py
│   ├── passenger_dto.py
│   └── admin_dto.py
├── Services/                    # Business logic
│   ├── auth_service.py
│   └── transact_service.py
├── Controllers/                 # API endpoints
│   ├── auth_controller.py
│   ├── Admin/
│   ├── Driver/
│   └── Passenger/
├── Configuration/               # Configuration
│   └── security.py
└── Middleware/                  # Middleware
    └── auth_middleware.py
```

## 🔧 توسعه

### لاگ‌ها
```bash
# Backend logs
tail -f /var/log/supervisor/backend.out.log
tail -f /var/log/supervisor/backend.err.log
```

### دیباگ
برای enable کردن debug mode:
```python
# در server.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=True, log_level="debug")
```

## 📝 نکات مهم

1. **JWT Secret**: حتماً در production یک کلید قوی استفاده کنید
2. **SMS Gateway**: در production باید یک سرویس SMS واقعی متصل کنید
3. **MongoDB**: از Replica Set برای production استفاده کنید
4. **CORS**: Origins را محدود کنید
5. **Rate Limiting**: برای جلوگیری از abuse اضافه کنید

## 📞 پشتیبانی

در صورت بروز مشکل، لاگ‌ها را بررسی کنید یا issue ایجاد کنید.

---

**نسخه**: 1.0.0  
**توسعه‌دهنده**: Snapp Team  
**تاریخ**: 2025
