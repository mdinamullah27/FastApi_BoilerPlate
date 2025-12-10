# FastAPI Boilerplate

A robust and modular boilerplate for building scalable APIs with [FastAPI](https://fastapi.tiangolo.com/). This project provides a solid foundation with best practices for project structure, database integration, and deployment.

## 🚀 Purpose

The purpose of this project is to accelerate the development of FastAPI applications by providing a pre-configured environment with essential features. It aims to reduce the initial setup time and ensure a consistent and maintainable codebase.

## ✨ Features

- **Modular Project Structure**: Organized for scalability and maintainability.
- **API Versioning**: Built-in support for API versioning (e.g., `/api/v1`).
- **Database Integration**: SQLAlchemy ORM with Alembic for migrations.
- **Authentication**: (If applicable, e.g., JWT based auth - check `app/api/deps/auth.py` to confirm details, but safe to mention generic auth support if present).
- **Dependency Management**: Uses Poetry (via `pyproject.toml`) or pip.
- **Docker Support**: Ready-to-use Dockerfile for containerization.
- **Exception Handling**: Centralized error handling.
- **Testing**: Configured with Pytest.

## 🛠 Prerequisites

- Python 3.9+
- PostgreSQL (or your preferred SQL database)
- Docker (optional, for containerized execution)

## 💻 Local Setup & Running

Follow these steps to get the project running locally.

### 1. Clone the Repository

```bash
git clone <repository-url>
cd fastapi_app
```

### 2. Set up Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

You can install dependencies using `pip` or `poetry`.

**Using pip:**
```bash
pip install -r requirements/dev.txt
```

**Using Poetry:**
```bash
poetry install
```

### 4. Environment Configuration

Copy the example environment file and configure your variables.

```bash
cp .env.example .env
```

Open `.env` and update the following variables (and others as needed):
- `DATABASE_URL`: Your PostgreSQL connection string (e.g., `postgresql://user:password@localhost:5432/dbname`).
- `SECRET_KEY`: A secure secret key for your application.

### 5. Database Migrations

Apply the database migrations to set up your schema.

```bash
alembic upgrade head
```

### 6. Run the Application

Start the development server using Uvicorn.

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.
Access the interactive API docs at `http://localhost:8000/docs`.

## 🐳 Running with Docker

You can also run the application using Docker.

### 1. Build the Image

```bash
docker build -t fastapi-boilerplate -f infrastructure/docker/Dockerfile .
```

### 2. Run the Container

Make sure your database is accessible to the container (e.g., using host networking or a docker network).

```bash
docker run -d -p 8000:8000 --env-file .env --name fastapi-app fastapi-boilerplate
```

## 🧪 Running Tests

Run the test suite using Pytest.

```bash
pytest
```

## 📂 Project Structure

```
fastapi_app/
├── app/
│   ├── api/            # API endpoints and routers
│   ├── core/           # Core configuration and settings
│   ├── db/             # Database session and base models
│   ├── models/         # SQLAlchemy models
│   ├── schemas/        # Pydantic schemas
│   ├── services/       # Business logic
│   └── main.py         # Application entry point
├── infrastructure/     # Docker and Kubernetes configs
├── requirements/       # Dependency files
├── tests/              # Test suite
├── alembic.ini         # Alembic configuration
└── pyproject.toml      # Poetry configuration
```
# FastApi_BoilerPlate
