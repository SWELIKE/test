# Community Backend API

A scalable and modular FastAPI backend application for a community platform with PostgreSQL database.

## Features

- **Authentication Module** (To be developed by your friend)
- **Stripe Integration** (To be developed by your friend)
- **User Badge System** (Your module)
- **Text Articles** (Your module)
- **Media Articles** (Your module)

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Migrations**: Alembic
- **Authentication**: JWT (python-jose)
- **Validation**: Pydantic

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Application configuration
│   ├── database.py             # Database session and engine
│   ├── dependencies.py         # Common dependencies
│   ├── core/                   # Core utilities
│   │   ├── security.py         # Security utilities (hashing, JWT)
│   │   └── exceptions.py       # Custom exceptions
│   ├── models/                 # SQLAlchemy models
│   │   ├── user.py
│   │   ├── badge.py
│   │   ├── article.py
│   │   └── media_article.py
│   ├── schemas/                # Pydantic schemas
│   │   └── common.py
│   └── api/
│       ├── deps.py             # API dependencies (auth, etc.)
│       └── v1/
│           ├── api.py          # Main API router
│           ├── auth/           # Authentication module (friend's part)
│           ├── stripe/         # Stripe module (friend's part)
│           ├── badges/         # Badge module (your part)
│           ├── articles/       # Article module (your part)
│           └── media_articles/ # Media article module (your part)
├── alembic/                    # Database migrations
├── tests/                      # Test files
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Prerequisites

- Python 3.11+
- PostgreSQL 12+
- pip

### 2. Clone and Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Setup

1. Create a PostgreSQL database:
```sql
CREATE DATABASE community_db;
```

2. Copy environment file:
```bash
cp .env.example .env
```

3. Update `.env` with your database credentials and other settings.

### 4. Run Migrations

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### 5. Run the Application

```bash
# Development server
uvicorn app.main:app --reload

# Production server
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Development Guidelines

### Modular Architecture

Each feature module follows this structure:
```
module_name/
├── __init__.py      # Exports router
├── routes.py        # API endpoints
├── schemas.py       # Pydantic models
└── service.py       # Business logic
```

### Adding a New Feature

1. Create a new module in `app/api/v1/`
2. Define models in `app/models/`
3. Create schemas in `app/api/v1/your_module/schemas.py`
4. Implement service logic in `app/api/v1/your_module/service.py`
5. Define routes in `app/api/v1/your_module/routes.py`
6. Register router in `app/api/v1/api.py`

### Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1
```

### Code Style

- Follow PEP 8
- Use type hints
- Write docstrings for functions and classes
- Keep functions focused and small

## API Endpoints

### Authentication (To be implemented)
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/auth/me` - Get current user

### Badges (Your module)
- `GET /api/v1/badges/` - Get all badges
- `GET /api/v1/badges/{id}` - Get badge by ID
- `POST /api/v1/badges/` - Create badge (admin)
- `GET /api/v1/badges/user/me` - Get my badges
- `POST /api/v1/badges/user/{badge_id}/award` - Award badge (admin)

### Articles (Your module)
- `GET /api/v1/articles/` - Get all articles
- `GET /api/v1/articles/{id}` - Get article by ID
- `POST /api/v1/articles/` - Create article
- `PUT /api/v1/articles/{id}` - Update article
- `DELETE /api/v1/articles/{id}` - Delete article
- `GET /api/v1/articles/user/me` - Get my articles

### Media Articles (Your module)
- `GET /api/v1/media-articles/` - Get all media articles
- `GET /api/v1/media-articles/{id}` - Get media article by ID
- `POST /api/v1/media-articles/` - Create media article
- `PUT /api/v1/media-articles/{id}` - Update media article
- `DELETE /api/v1/media-articles/{id}` - Delete media article
- `GET /api/v1/media-articles/user/me` - Get my media articles

### Stripe (To be implemented)
- Endpoints to be added by your friend

## Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=app
```

## Contributing

This project is developed by two team members:
- **Friend**: Authentication & Stripe integration
- **You**: User Badges, Text Articles, Media Articles

Please follow the modular structure and keep your code in the respective modules.

## License

[Your License Here]
