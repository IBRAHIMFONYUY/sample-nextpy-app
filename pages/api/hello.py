
"""API example - Hello endpoint"""

from fastapi import Request

async def get(request: Request):
    """GET /api/hello"""
    return {"message": "Hello from NextPy API!", "status": "success"}

async def post(request: Request):
    """POST /api/hello"""
    data = await request.json()
    return {"message": "POST request received", "data": data, "status": "success"}
