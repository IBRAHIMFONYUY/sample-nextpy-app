"""API example - Users index"""

from fastapi import Request

async def get(request: Request):
    """GET /api/users - List all users"""
    users = [
        {"id": 1, "name": "John Doe", "email": "john@example.com"},
        {"id": 2, "name": "Jane Smith", "email": "jane@example.com"},
    ]
    return {"users": users, "total": len(users)}

async def post(request: Request):
    """POST /api/users - Create new user"""
    data = await request.json()
    # In a real app, you'd save to database
    new_user = {
        "id": 3,
        "name": data.get("name"),
        "email": data.get("email")
    }
    return {"user": new_user, "message": "User created successfully"}
