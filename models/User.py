"""User model example."""

from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Integer, String

from nextpy.db import Base


class AppUser(Base):
    # The framework already owns the "users" table, so app models need a
    # distinct table name and class name to avoid SQLAlchemy registry
    # collisions with nextpy.db.User.
    __tablename__ = "app_users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)

    def __repr__(self):
        return f"<AppUser(id={self.id}, name='{self.name}', email='{self.email}')>"


User = AppUser
