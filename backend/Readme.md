# FastAPI Project

A production-ready FastAPI application with SQLAlchemy ORM and Alembic database migrations.

---

## 🚀 Tech Stack

- **FastAPI** – Modern, fast web framework for building APIs
- **SQLAlchemy** – SQL toolkit and ORM
- **Alembic** – Database migration tool
- **Python 3.10+**

---

## 📁 Project Structure

```
project/
├── alembic/
│   ├── versions/          # Auto-generated migration files
│   ├── env.py             # Alembic environment config
│   └── script.py.mako     # Migration template
├── src/
│   ├── models/            # SQLAlchemy models
│   ├── routers/            # API route handlers
│   ├── services/           # Services
│   ├── repositories/           # Db repositories
│   └── main.py            # FastAPI app entry point
├── alembic.ini            # Alembic configuration
├── requirements.txt       # Project dependencies
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Create and Activate Virtual Environment

```bash
python -m venv as-venv
source ./as-venv/bin/activate      # Linux/macOS
# valume-env\Scripts\activate         # Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Save Dependencies

After installing new packages, always update `requirements.txt`:

```bash
pip freeze > requirements.txt
```

---

## 🗄️ Database Migrations with Alembic

### Install Alembic

```bash
pip install alembic
pip freeze > requirements.txt
```

### Initialize Alembic

```bash
alembic init alembic
```

This creates the `alembic/` directory and `alembic.ini` config file.

### Configure Alembic

Update the `sqlalchemy.url` in `alembic.ini`:

```ini
sqlalchemy.url = postgresql://accounting_system_user:accounting_system_password_123@localhost:5444/accounting_system_db
# or for SQLite:
# sqlalchemy.url = sqlite:///./app.db
```

Also update `alembic/env.py` to import your models:

```python
from app.models import Base  # import your models
target_metadata = Base.metadata
```

### Create a Migration

Auto-generate a migration from your SQLAlchemy models:

```bash
alembic revision --autogenerate -m "create user table"
```

This creates a new file under `alembic/versions/`.

### Apply Migrations

Run all pending migrations:

```bash
alembic upgrade head
```

### Other Useful Alembic Commands

```bash
# Downgrade one step
alembic downgrade -1

# View migration history
alembic history

# Check current revision
alembic current

# Create an empty migration manually
alembic revision -m "description"
```

---

## 🏃 Running the App

```bash
uvicorn app.main:app --reload
```

The API will be available at: `http://127.0.0.1:8000`

### Interactive API Docs

| Tool     | URL                              |
|----------|----------------------------------|
| Swagger  | http://127.0.0.1:8000/docs       |
| ReDoc    | http://127.0.0.1:8000/redoc      |

---

## 👤 User Model Example

```python
from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
```

---

## 📦 Common Dependencies

```txt
fastapi
uvicorn[standard]
sqlalchemy
alembic
psycopg2-binary    # for PostgreSQL
python-dotenv
pydantic
```

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.
