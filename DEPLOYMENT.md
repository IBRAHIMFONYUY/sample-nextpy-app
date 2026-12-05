# Deploying a NextPy app

## Vercel (serverless, full-stack)

1. Push the project to GitHub and import it in Vercel.
2. Framework preset: **Other**. Build command: `npm install && npm run build:tailwind`.
   Install command: leave empty (Python deps come from `requirements.txt`).
3. Set environment variables:
   - `DATABASE_URL` — hosted Postgres, e.g. `postgresql://user:pass@host/db`
   - `NEXTPY_SECRET_KEY` — random secret for JWT/CSRF
   - `NEXTPY_SECURE_COOKIES=true`
4. Deploy. `vercel.json` routes every request to `api/index.py`, which serves
   the FastAPI app (pages, API routes, server actions, uploads, SSE).

Caveats: SQLite and local disk are ephemeral on serverless — use Postgres and
external blob storage (Vercel Blob / S3) for uploads in production.

### Installing the framework on Vercel

Vercel runs `pip install -r requirements.txt`, and `nextpy-framework` is on
PyPI — it installs automatically. To use a newer unreleased version, either
publish it or vendor `.nextpy_framework/` into the project root (`main.py`
auto-detects it via `sys.path`).

## Static export (SSG only)

```bash
nextpy build        # or: nextpy export
```

Deploy the `out/` directory to Vercel (static), Netlify, GitHub Pages, or any
CDN. Dynamic routes, API routes and server actions are not included.

## Docker / containers (Railway, Render, Fly.io, ECS)

```bash
docker build -t myapp .
docker run -p 8000:8000 -e DATABASE_URL=... myapp
```

The Dockerfile installs Python deps, builds Tailwind, and runs `main.py`.
