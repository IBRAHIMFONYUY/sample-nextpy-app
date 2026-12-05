"""Vercel serverless entry point.

Vercel's Python runtime serves ASGI apps (FastAPI/Starlette) directly.
This module simply re-exports the app built in ``main.py`` so every route —
pages, API routes, server actions, uploads, SSE — works on Vercel.

Notes for serverless deployments:
  * Set DATABASE_URL to a hosted Postgres (SQLite does not persist).
  * File uploads land on ephemeral disk — use Vercel Blob / S3 in production.
  * Build Tailwind before deploying: ``npm install && npm run build:tailwind``.
"""

import sys
from pathlib import Path

# Make the project root importable regardless of the function's cwd.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from main import app  # noqa: F401,E402
