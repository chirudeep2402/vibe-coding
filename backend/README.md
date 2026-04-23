# Smart Event Management System Backend

This is a complete, production-ready FastAPI backend for a Smart Event Management System.

## Features

- **JWT Authentication** with role-based access control (Admin/User).
- **Event Management**: Create events, upload posters, set eligibility, capacity, and deadlines.
- **Registration**: Enforces capacity, deadline, duplicate, and eligibility checks.
- **QR Code System**: Dynamic QR code generation for registrations.
- **Attendance**: Scan QR to record attendance with validations.
- **AI Recommendation Engine**: Recommends top 5 popular events matching user's department.
- **Admin & User Dashboards**: Key metrics and event tracking.

## Technology Stack

- **Python 3.10+**
- **FastAPI**
- **SQLite** + **SQLAlchemy ORM**
- **Pydantic**
- **python-jose** (JWT)
- **passlib/bcrypt** (Password Hashing)
- **qrcode/pillow** (QR Codes)

## Setup & Run Instructions

### 1. Create a Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

Start the FastAPI application using Uvicorn:

```bash
uvicorn app.main:app --reload
```

### 4. Access the API Documentation

Once the server is running, you can access the automatic interactive API documentation:

- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Testing the Application

1. Open the **Swagger UI** (`/docs`).
2. Register a new user at `POST /auth/register` (e.g., set `role` as `"admin"` directly in DB for admin operations, or use the default `"user"`).
3. Login at `POST /auth/login` to get an `access_token`.
4. Click the **"Authorize"** button at the top of Swagger UI and enter your token (just the token string).
5. As an admin, create an event at `POST /events` (upload a poster and set lists like `["CS", "IT"]` for `eligible_departments` as JSON strings).
6. As a user, register for the event at `POST /events/{event_id}/register`. This will return a QR code URL.
7. As an admin, simulate an attendance scan at `POST /attendance/scan` using the `user_id:event_id` string from the QR code.
8. View dashboards and recommendations.
