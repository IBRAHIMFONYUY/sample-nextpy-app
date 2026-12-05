

"""NextPy application entry point."""

import sys
import os
from pathlib import Path

# Support running from a source checkout that vendors the framework.
_framework_dir = Path(__file__).parent / ".nextpy_framework"
if _framework_dir.exists():
    sys.path.insert(0, str(_framework_dir))

# Anchor the working directory to the project root. Serverless platforms
# (Vercel, etc.) may run the function from a different cwd, and the router,
# uploads, static files and SQLite all resolve relative paths from cwd.
_PROJECT_ROOT = Path(__file__).resolve().parent
os.chdir(_PROJECT_ROOT)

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
    pages_dir=str(_PROJECT_ROOT / "pages"),
    templates_dir=str(_PROJECT_ROOT / "templates"),
    public_dir=str(_PROJECT_ROOT / "public"),
    out_dir=str(_PROJECT_ROOT / "out"),
    debug=settings["debug"],
    admin_site=admin_site,
)

# Initialize the database at import time so it also runs inside uvicorn's
# reload worker (which imports ``main:app`` rather than executing __main__).
# nextpy.db normalizes SQLite URLs itself — pass the configured URL through.
init_db(settings["database_url"])

# --- Temporary deployment diagnostic (remove after debugging) ---
def _nextpy_debug():
    import json
    pages = _PROJECT_ROOT / "pages"
    info = {
        "cwd": os.getcwd(),
        "project_root": str(_PROJECT_ROOT),
        "pages_exists": pages.exists(),
        "pages_py_files": len(list(pages.rglob("*.py"))) if pages.exists() else -1,
        "framework_file": str(Path(nx.__file__).resolve()) if hasattr(nx, "__file__") else "?",
    }
    try:
        from nextpy.core.component_router import ComponentRouter
        r = ComponentRouter(str(pages), str(_PROJECT_ROOT / "templates"))
        r.scan_pages()
        info["scanned_routes"] = len(getattr(r, "routes", []))
        info["scanned_paths"] = [getattr(rt, "path", "?") for rt in getattr(r, "routes", [])][:25]
    except Exception as e:
        info["scan_error"] = f"{type(e).__name__}: {e}"
    return info

from fastapi.routing import APIRoute
app.router.routes.insert(0, APIRoute("/__nextpy_debug", _nextpy_debug, methods=["GET"]))
# --- end diagnostic ---

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings["host"],
        port=settings["port"],
        reload=settings["development"],
    )

