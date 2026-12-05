

"""NextPy application entry point."""

import sys
import os
from pathlib import Path

# Support running from a source checkout that vendors the framework.
_framework_dir = Path(__file__).parent / ".nextpy_framework"
if _framework_dir.exists():
    sys.path.insert(0, str(_framework_dir))

import nextpy as nx
from nextpy.admin import AdminSite
from nextpy.config import settings
from nextpy.db import User, init_db

# Importing models registers them on nextpy.db.Base.
import models  # noqa: F401

# Import server actions to register them
try:
    from pages.actions import *  # noqa: F401
except ImportError:
    pass  # No server actions yet

admin_site = AdminSite()
admin_site.register(User)

# Define the app instance cleanly so Uvicorn can import it
app = nx.create_app(
    pages_dir="pages",
    templates_dir="templates",
    public_dir="public",
    out_dir="out",
    debug=settings["debug"],
    admin_site=admin_site,
)

# Initialize the database at import time so it also runs inside uvicorn's
# reload worker (which imports ``main:app`` rather than executing __main__).
# nextpy.db normalizes SQLite URLs itself — pass the configured URL through.
init_db(settings["database_url"])

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings["host"],
        port=settings["port"],
        reload=settings["development"],
    )

