# TeamBoard — B2B Knowledge Base API

A Django REST Framework backend powering a B2B AI Knowledge Base service. Companies register, receive an API key, and query a curated Q&A database. An admin dashboard exposes usage analytics.

---

## Tech Stack

- Python 3.11
- Django 5.2 + Django REST Framework
- SimpleJWT for authentication
- PostgreSQL (via Docker)
- psycopg2-binary

---

## Project Structure

```
B2B_knowledge_base/
├── api/
│   ├── management/commands/seed_kb.py   # Seeds 12 KB entries
│   ├── migrations/
│   ├── apps.py          # Connects signals via AppConfig.ready()
│   ├── models.py        # Company, KBEntry, QueryLog
│   ├── permissions.py   # Custom IsAdminUser permission
│   ├── signals.py       # Auto-creates Company + api_key on User creation
│   ├── urls.py
│   └── views.py         # All 4 endpoints
├── teamboard/
│   ├── settings.py
│   └── urls.py
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/sudhan7/Teamboard.git
cd Teamboard
```

### 2. Create and activate a conda environment

```bash
conda create -p ./env python=3.11 -y
conda activate ./env
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example env file and fill in your values:

```bash
cp .env.example .env
```

`.env` contents:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=teamboard_db
DB_USER=teamboard_user
DB_PASSWORD=teamboard_pass
DB_HOST=localhost
DB_PORT=5499
```

---

## Database Setup (PostgreSQL via Docker)

### 5. Start PostgreSQL

```bash
docker compose up -d
```

This starts a PostgreSQL 15 container on port **5499**.

> If port 5499 conflicts with an existing service, change the port in `docker-compose.yml` and update `DB_PORT` in `.env`.

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Seed the Knowledge Base

```bash
python manage.py seed_kb
```

This inserts 12 Q&A entries across categories: `api`, `database`, `cloud`, `framework`.

---

## Run the Server

```bash
python manage.py runserver
```

Server runs at `http://localhost:8000`

---

## API Endpoints

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| POST | `/api/auth/register/` | None | Register a company, receive JWT + api_key |
| POST | `/api/auth/login/` | None | Login, receive JWT + api_key |
| POST | `/api/kb/query/` | JWT | Search the knowledge base |
| GET | `/api/admin/usage-summary/` | JWT (admin role) | Platform usage statistics |

---

## Creating an Admin User

Register a company normally via `/api/auth/register/`, then update the role directly in the database (via PGAdmin or psql):

```sql
UPDATE api_company SET role = 'admin' WHERE id = <company_id>;
```

Or via Django shell:

```bash
python manage.py shell -c "
from django.contrib.auth.models import User
u = User.objects.get(username='yourusername')
u.company.role = 'admin'
u.company.save()
"
```

---

## Postman Collection

Import `TeamBoard.postman_collection.json` into Postman. It includes all 11 test scenarios with automated assertions.

Set the `base_url` collection variable to `http://localhost:8000/api` before running.

---

## Running Tests

All endpoints can be verified by importing the Postman collection and running the requests in order (Register → Login → KB Query → Admin).

For the admin endpoint test, update a company's role to `admin` and use the `admin_token` variable in the collection.
