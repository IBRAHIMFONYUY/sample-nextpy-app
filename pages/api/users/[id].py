
"""API example - Dynamic user route"""

from fastapi import Request

async def get(request: Request, id: int):
    """GET /api/users/{id} - Get user by ID"""
    users = {
        1: {"id": 1, "name": "John Doe", "email": "john@example.com"},
        2: {"id": 2, "name": "Jane Smith", "email": "jane@example.com"},
    }
    
    if id in users:
        return {"user": users[id]}
    else:
        return {"error": "User not found"}, 404

async def put(request: Request, id: int):
    """PUT /api/users/{id} - Update user"""
    data = await request.json()
    return {"message": f"User {id} updated", "data": data}

async def delete(request: Request, id: int):
    """DELETE /api/users/{id} - Delete user"""
    return {"message": f"User {id} deleted successfully"}
