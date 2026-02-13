# Beginner Finance Tracker API 💰

A simple Finance Tracker REST API built with **Python + Flask** and **SQLAlchemy** for PostgreSQL. Designed for learning and small projects — includes user registration/login (JWT), categories, and transactions.

---

## Key features ✅

- User authentication with JWT (`/api/auth`) — register & login
- Category management (`/api/categories`) scoped to each user
- Transaction CRUD (`/api/transactions`) with `income` / `expense` types
- SQLAlchemy models for `User`, `Category`, and `Transaction`
- Small development seed in `run.py` to create sample data

---

## Tech stack & libs 🔧

- Python 3.10+ (recommended)
- Flask
- Flask-SQLAlchemy
- PostgreSQL (psycopg2)
- PyJWT

See `requirements.txt` for full dependency list.

---

## Project layout (important files)

- `run.py` — app entrypoint & simple development seeder (drops/creates tables)
- `config.py` — configuration (DB URL, JWT secret, etc.)
- `app/__init__.py` — application factory + blueprint registration
- `app/models/` — SQLAlchemy models (`User`, `Category`, `Transaction`)
- `app/routes/` — API blueprints (`auth`, `categories`, `transactions`)
- `app/utils/` — helpers (`auth_utils.py`, `response_obj.py`)
- `requirements.txt` — pinned dependencies

---

## Environment variables

- `SECRET_KEY` — Flask secret key (overrides default dev key)
- `DATABASE_URL` — SQLAlchemy DB URL (e.g. `postgresql://user:pass@host:port/dbname`)
- `JWT_SECRET_KEY` — optional, used for JWT signing (falls back to `SECRET_KEY` values in config)

PowerShell (temporary for session):

```powershell
$env:SECRET_KEY = 'change-me'
$env:DATABASE_URL = 'postgresql://postgres:root@localhost:5432/postgres'
$env:JWT_SECRET_KEY = 'jwt-secret-key'
```

---

## Quick start (development) ⚡

1. Create & activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install deps

```powershell
pip install -r requirements.txt
```

3. Make sure PostgreSQL is running and `DATABASE_URL` points to a valid DB.

4. Run the app (development seed in `run.py` will recreate DB tables)

```powershell
python run.py
```

The API will be available at http://127.0.0.1:5000/ by default.

> ⚠️ `run.py` calls `db.drop_all()` and `db.create_all()` inside `app.app_context()` — this is intended for local development only.

---

## API Reference (most-used endpoints) 📚

Authentication
- POST `/api/auth/register` — body: `{ "email": "...", "password": "..." }`  (201)
- POST `/api/auth/login` — body: `{ "email": "...", "password": "..." }`  → returns JWT token

Categories (require Authorization header `Bearer <token>`)
- GET `/api/categories/` — list user categories
- POST `/api/categories/` — create category `{ "name": "Groceries" }`

Transactions (require Authorization header `Bearer <token>`)
- GET `/api/transactions/` — list user's transactions
- POST `/api/transactions/` — create transaction
  - body: `{ "amount": 10.50, "description": "Lunch", "type": "expense", "category_id": 2 }`
- GET / PUT / DELETE `/api/transactions/<transaction_id>` — retrieve, update, or delete a transaction

Example: log in and use token with curl

```bash
# login
curl -X POST http://127.0.0.1:5000/api/auth/login -H "Content-Type: application/json" -d '{"email":"test1@testing.com","password":"1234"}'

# use token
curl -H "Authorization: Bearer <TOKEN>" http://127.0.0.1:5000/api/transactions/
```

---

## Database models (short)

- User: `id`, `email`, `password_hash`
- Category: `id`, `name`, `user_id` (FK -> users.id)
- Transaction: `id`, `amount`, `description`, `type` (`income`/`expense`), `date`, `user_id`, `category_id`

---

## Notes & next steps 💡

- Add pagination, filtering and aggregation (monthly totals) for transactions
- Add request validation (marshmallow / pydantic)
- Add automated tests and CI
- Consider using Flask-Migrate (Alembic) instead of `create_all` in `run.py`

---

## Contributing & license

- Feel free to open issues / PRs. This repo is a small learning project — keep changes focused and well-documented.

---
