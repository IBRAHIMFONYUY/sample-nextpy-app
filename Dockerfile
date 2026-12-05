# NextPy production image — works on Railway, Render, Fly.io, ECS, etc.
FROM python:3.12-slim

WORKDIR /app

# System deps for Pillow (image pipeline) and common wheels
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libjpeg62-turbo zlib1g \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Build Tailwind CSS at image build time (requires Node)
RUN apt-get update && apt-get install -y --no-install-recommends nodejs npm \
    && npm install --omit=dev \
    && npm run build:tailwind \
    && apt-get purge -y nodejs npm && apt-get autoremove -y

EXPOSE 8000

# DATABASE_URL, NEXTPY_SECRET_KEY etc. come from the platform's env vars.
CMD ["python", "main.py"]
