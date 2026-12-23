# HireLens – AI-Powered Resume Analyzer

Django REST Framework edition of HireLens. The React frontend and Django backend live in this repository.

## Current status

- Stage 1: project setup complete
- Stage 2: Django REST API fundamentals complete
- Stage 3: PostgreSQL and Django ORM in progress

## Local development

### Backend

```bash
cd backend
source .venv/bin/activate
python manage.py runserver
```

Health check:

```text
GET http://127.0.0.1:8000/api/v1/health/
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The Vite dev server is configured for LAN access on port `5174`.

## Local PostgreSQL

HireLens uses PostgreSQL, not SQLite.

Local database names used on this machine:

| Setting | Value |
|---|---|
| Database | `hirelens_db1` |
| User | `hirelens_user1` |
| Host | `127.0.0.1` |
| Port | `5432` |

The database password is stored only in `backend/.env`. Do not commit `.env`.

If you need to recreate the local database:

```bash
sudo -u postgres psql
```

```sql
CREATE USER hirelens_user1 WITH PASSWORD 'choose-a-local-password';
CREATE DATABASE hirelens_db1 OWNER hirelens_user1;
GRANT ALL PRIVILEGES ON DATABASE hirelens_db1 TO hirelens_user1;
```

`hirelens_user` and `hirelens_db` already existed from an earlier local setup, so this Django project uses `hirelens_user1` and `hirelens_db1`.

## Environment variables

Copy the example file and fill in local values:

```bash
cd backend
cp .env.example .env
```

Never commit `backend/.env`, API keys, or database passwords.
