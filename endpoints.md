# Smart Event Management System - API Test Results

The backend FastAPI server was successfully run and the following API endpoints were thoroughly tested. Below are the execution steps and responses returned by the system.

## 1. Authentication & Registration

### `POST /auth/register`
**Action:** Registering an Admin User
**Request Body:**
```json
{
    "name": "Admin User",
    "email": "admin@example.com",
    "password": "password123",
    "department": "CS",
    "year": 4
}
```
**Response:** `201 Created`
```json
{
    "message": "User registered successfully", 
    "user_id": 1
}
```

**Action:** Registering a Normal User
**Request Body:**
```json
{
    "name": "Test User",
    "email": "user@example.com",
    "password": "password123",
    "department": "IT",
    "year": 2
}
```
**Response:** `201 Created`
```json
{
    "message": "User registered successfully", 
    "user_id": 2
}
```

### `POST /auth/login`
**Action:** Logging in Admin & Normal User to retrieve JWT access tokens
**Request Body:**
```json
{
    "email": "admin@example.com", 
    "password": "password123"
}
```
**Response:** `200 OK` (Access token successfully issued)

---

## 2. Event Management

### `POST /events` (Admin Only)
**Action:** Creating a new event eligible for CS & IT departments.
**Request Body:**
```json
{
    "title": "Tech Symposium 2026",
    "description": "Annual tech gathering",
    "date_time": "2026-10-15T09:00:00",
    "location": "Main Auditorium",
    "capacity": 100,
    "eligible_departments": "[\"CS\", \"IT\"]",
    "eligible_years": "[2, 3, 4]",
    "deadline": "2026-10-10T23:59:59"
}
```
**Response:** `201 Created`
```json
{
    "title": "Tech Symposium 2026", 
    "description": "Annual tech gathering", 
    "date_time": "2026-10-15T09:00:00", 
    "location": "Main Auditorium", 
    "capacity": 100, 
    "eligible_departments": ["CS", "IT"], 
    "eligible_years": [2, 3, 4], 
    "deadline": "2026-10-10T23:59:59", 
    "id": 1, 
    "poster_url": null, 
    "is_eligible": null
}
```

### `GET /events`
**Action:** Fetching all events as a Normal User (IT Department, 2nd Year)
**Response:** `200 OK`
The system successfully evaluated eligibility based on the user's profile.
- **Tech Symposium 2026:** `Eligible: True`
- **CS Exclusive Workshop:** `Eligible: False`

---

## 3. Registrations & QR System

### `POST /events/{event_id}/register`
**Action:** User registers for an *Eligible* Event (Tech Symposium)
**Response:** `200 OK`
```json
{
    "message": "Successfully registered for the event", 
    "qr_code_url": "/uploads/qr_codes/qr_2_1.png"
}
```

**Action:** User attempts to register for an *Uneligible* Event (CS Workshop)
**Response:** `403 Forbidden`
```json
{
    "detail": "You are not eligible to register for this event"
}
```

---

## 4. Attendance Tracking

### `POST /attendance/scan`
**Action:** Admin scans the QR code (containing `user_id:event_id` payload `2:1`) to record attendance for the user.
**Request Body:**
```json
{
    "qr_data": "2:1"
}
```
**Response:** `200 OK`
```json
{
    "message": "Attendance successfully recorded"
}
```

---

## 5. Dashboards

### `GET /users/dashboard`
**Action:** Fetching user dashboard data including registered events and AI recommended events.
**Response:** `200 OK`
```json
{
    "registered_events": [
        {
            "title": "Tech Symposium 2026", 
            "date_time": "2026-10-15T09:00:00", 
            "capacity": 100, 
            "description": "Annual tech gathering", 
            "id": 1, 
            "location": "Main Auditorium", 
            "deadline": "2026-10-10T23:59:59"
        }
    ], 
    "recommended_events": []
}
```

### `GET /admin/dashboard`
**Action:** Fetching admin dashboard metrics.
**Response:** `200 OK`
```json
{
    "total_events": 2, 
    "total_registrations": 1, 
    "total_attendance": 1
}
```
