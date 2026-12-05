# Project Documentation

## Overview
This is a NextPy application with True PSX, Tailwind CSS, and comprehensive API support.

## Features
- ✅ True PSX components
- ✅ Tailwind CSS integration
- ✅ File-based routing
- ✅ API routes with FastAPI
- ✅ Database models with SQLAlchemy
- ✅ Authentication hooks
- ✅ CORS middleware
- ✅ Comprehensive testing

## Project Structure
```
|-- pages/           # File-based routing
|   |-- api/        # API routes
|   `-- *.py        # Page components
|-- components/      # Reusable components
|-- templates/       # HTML templates
|-- models/         # Database models
|-- utils/          # Utility functions
|-- hooks/          # Custom hooks
|-- middleware/     # Custom middleware
|-- tests/          # Test files
|-- public/         # Static assets
|-- styles/         # CSS files
`-- docs/           # Documentation
```

## Getting Started
1. Install dependencies: `pip install -r requirements.txt`
2. Install Node.js deps: `npm install`
3. Run development server: `nextpy dev`
4. Open http://localhost:8000

The framework now adds a set of security headers by default (CSP, X-Frame-Options, etc.) for safer deployments.
* You can request automatic Tailwind CSS compilation on startup by setting the
  `NEXTPY_AUTO_BUILD_TAILWIND=true` environment variable. This requires `npm`
  to be installed and will run `npm ci` followed by `npm run build:tailwind`.
* SQLAlchemy imports have been updated to avoid 2.0 deprecation warnings.
  If you see such warnings upgrade your dependencies or pin the versions as
  needed.

## API Endpoints
- `GET /api/hello` - Hello message
- `GET /api/users` - List users
- `POST /api/users` - Create user
- `GET /api/users/{id}` - Get user by ID
- `PUT /api/users/{id}` - Update user
- `DELETE /api/users/{id}` - Delete user
