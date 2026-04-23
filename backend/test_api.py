import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def run_tests():
    print("--- Starting API Tests ---\n")
    
    # 1. Register User 1 (Admin)
    print("1. Registering Admin User...")
    admin_data = {
        "name": "Admin User",
        "email": "admin@example.com",
        "password": "password123",
        "department": "CS",
        "year": 4
    }
    r = requests.post(f"{BASE_URL}/auth/register", json=admin_data)
    print(f"Status: {r.status_code}, Response: {r.json()}")
    
    # 2. Register User 2 (Normal User)
    print("\n2. Registering Normal User...")
    user_data = {
        "name": "Test User",
        "email": "user@example.com",
        "password": "password123",
        "department": "IT",
        "year": 2
    }
    r = requests.post(f"{BASE_URL}/auth/register", json=user_data)
    print(f"Status: {r.status_code}, Response: {r.json()}")
    
    # Update Admin user role in DB directly for test
    import sqlite3
    conn = sqlite3.connect("events.db")
    c = conn.cursor()
    c.execute("UPDATE users SET role='admin' WHERE email='admin@example.com'")
    conn.commit()
    conn.close()

    # 3. Login Admin
    print("\n3. Logging in Admin...")
    r = requests.post(f"{BASE_URL}/auth/login", json={"email": "admin@example.com", "password": "password123"})
    print(f"Status: {r.status_code}")
    admin_token = r.json().get("access_token")
    admin_headers = {"Authorization": f"Bearer {admin_token}"}
    
    # 4. Login Normal User
    print("\n4. Logging in Normal User...")
    r = requests.post(f"{BASE_URL}/auth/login", json={"email": "user@example.com", "password": "password123"})
    print(f"Status: {r.status_code}")
    user_token = r.json().get("access_token")
    user_headers = {"Authorization": f"Bearer {user_token}"}
    
    # 5. Create Event (Admin)
    print("\n5. Creating Event (Admin)...")
    event_data = {
        "title": "Tech Symposium 2026",
        "description": "Annual tech gathering",
        "date_time": "2026-10-15T09:00:00",
        "location": "Main Auditorium",
        "capacity": 100,
        "eligible_departments": json.dumps(["CS", "IT"]),
        "eligible_years": json.dumps([2, 3, 4]),
        "deadline": "2026-10-10T23:59:59"
    }
    r = requests.post(f"{BASE_URL}/events", headers=admin_headers, data=event_data)
    print(f"Status: {r.status_code}, Response: {r.json()}")
    event_id = r.json().get("id")
    
    # 6. Create Uneligible Event
    print("\n6. Creating Event (CS only, user is IT)...")
    event_data2 = {
        "title": "CS Exclusive Workshop",
        "description": "Workshop for CS only",
        "date_time": "2026-11-01T10:00:00",
        "location": "Lab 1",
        "capacity": 50,
        "eligible_departments": json.dumps(["CS"]),
        "eligible_years": json.dumps([2]),
        "deadline": "2026-10-25T23:59:59"
    }
    r = requests.post(f"{BASE_URL}/events", headers=admin_headers, data=event_data2)
    print(f"Status: {r.status_code}")
    uneligible_event_id = r.json().get("id")

    # 7. Get All Events (As User)
    print("\n7. Fetching All Events...")
    r = requests.get(f"{BASE_URL}/events", headers=user_headers)
    print(f"Status: {r.status_code}")
    events = r.json()
    for e in events:
        print(f" - {e['title']} (Eligible: {e['is_eligible']})")
        
    # 8. Register for Event (User)
    print("\n8. Registering for Eligible Event...")
    r = requests.post(f"{BASE_URL}/events/{event_id}/register", headers=user_headers)
    print(f"Status: {r.status_code}, Response: {r.json()}")
    
    # 9. Try Register for Uneligible Event
    print("\n9. Registering for Uneligible Event...")
    r = requests.post(f"{BASE_URL}/events/{uneligible_event_id}/register", headers=user_headers)
    print(f"Status: {r.status_code}, Response: {r.json()}")
    
    # 10. Record Attendance (Admin scanning User's QR)
    print("\n10. Recording Attendance...")
    # User is ID 2, Event is ID 1
    qr_data = f"2:{event_id}"
    r = requests.post(f"{BASE_URL}/attendance/scan", headers=admin_headers, json={"qr_data": qr_data})
    print(f"Status: {r.status_code}, Response: {r.json()}")
    
    # 11. User Dashboard
    print("\n11. Fetching User Dashboard...")
    r = requests.get(f"{BASE_URL}/users/dashboard", headers=user_headers)
    print(f"Status: {r.status_code}, Response: {r.json()}")
    
    # 12. Admin Dashboard
    print("\n12. Fetching Admin Dashboard...")
    r = requests.get(f"{BASE_URL}/admin/dashboard", headers=admin_headers)
    print(f"Status: {r.status_code}, Response: {r.json()}")
    
    print("\n--- Tests Completed ---")

if __name__ == "__main__":
    run_tests()
