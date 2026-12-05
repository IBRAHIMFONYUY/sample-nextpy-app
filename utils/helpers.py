"""Utility helper functions"""

import hashlib
import secrets
from datetime import datetime

def generate_secret_key(length: int = 32) -> str:
    """Generate a secure secret key"""
    return secrets.token_urlsafe(length)

def hash_password(password: str) -> str:
    """Hash a password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def format_date(date: datetime) -> str:
    """Format datetime for display"""
    return date.strftime("%B %d, %Y at %I:%M %p")

def slugify(text: str) -> str:
    """Convert text to URL-friendly slug"""
    return text.lower().replace(" ", "-").replace("_", "-")
