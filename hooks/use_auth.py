"""Authentication hook example"""

def use_auth(request):
    """Example authentication hook"""
    # In a real app, you'd check tokens, sessions, etc.
    auth_header = request.headers.get("authorization")
    
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]
        # Validate token here
        return {"user": {"id": 1, "name": "Authenticated User"}, "token": token}
    
    return {"user": None, "error": "No authentication provided"}
