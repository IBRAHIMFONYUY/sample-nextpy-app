"""Import every model here so init_db() can create its table."""

from models.User import AppUser, User

__all__ = ["AppUser", "User"]
