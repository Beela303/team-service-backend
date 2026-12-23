# TEAM SERVICE BACKEND
A Python service for collecting structured feedback, storing it in PostgreSQL, 
exposing a REST API, and generating operational analytics reports.

Live: 
https://team-service-backend.onrender.com/docs
https://team-service-backend.onrender.com/redoc

## TECHNOLOGIES
| TECHNOLOGY | PURPOSE |
|---|---|
| Python | Main Programming Language |
| FastAPI | RESTAPI |
| PostgreSQL | Database |
| SQLAlchemy | Database operations and ORM |
| Alembic | Database migrations |
| Pydantic | Data validation |
| Pytest | Automated testing |

## FEATURES
- FastAPI routes separated from business logic and persistence.
- SQLAlchemy 2 models and repository-style database access.
- PostgreSQL for deployment and SQLite for fast local tests.
- Pydantic request/response validation.
- API-key protection for data endpoints.
- A repeatable analytics job with logging and CSV/JSON outputs.
- Pytest unit/API tests, coverage, GitHub Actions CI.
- Alembic migration workflow.

## SCREENSHOTS
Docs:
![Docs](./screenshots/docs_tsb.jpg)

Create Feedback:
![Create Feedback](./screenshots/docs_createfb1_tsb.jpg)
![Create Feedback](./screenshots/docs_createfb2_tsb.jpg)

List Feedbacks:
![List Feedbacks](./screenshots/docs_listfb1_tsb.jpg)
![List Feedbacks](./screenshots/docs_listfb2_tsb.jpg)

Analytics Summary:
![Analytics Summary](./screenshots/docs_analysum1_tsb.jpg)
![Analytics Summary](./screenshots/docs_analysum2_tsb.jpg)

Health:
![Health](./screenshots/docs_health_tsb.jpg)

PostgreSQL:
![PostgreSQL](./screenshots/pgs1_tsb.jpg)
![PostgreSQL](./screenshots/pgs2_tsb.jpg)

Starting the API:
![Starting the API](./screenshots/start_tsb.jpg)

Tests:
![Tests](./screenshots/tests_tsb.jpg)

Coverage Report:
![Coverage Report](./screenshots/cov_report_tsb.jpg)

Generate Report:
![Generate Report](./screenshots/gen_rep_tsb.jpg)

Database:
![Database](./screenshots/db_tsb.jpg)

CMD:

Create Feedback:
![CMD Create Feedback](./screenshots/cmd_cfb_tsb.jpg)

List Feedbacks:
![CMD List Feedbacks](./screenshots/cmd_list_tsb.jpg)

Analytics summary:
![CMD Analytics summary](./screenshots/cmd_analysum_tsb.jpg)

## PROJECT STRUCTURE

```text
team_service_backend/
├── app/
│   ├── api/
│   |   └── routes.py
├── core/
│   |  ├── config.py
│   |  ├── database.py
│   |  └── security.py
├── models/
│   |  └── feedback.py
├── schemas/
│   |  └── feedback.py
├── repositories/
│   |  └── feedback_repository.py
├── services/
│   |  └── feedback_service.py
├── jobs/
│   |  └── generate_report.py
|   |
│   └── main.py
├── outputs/
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   ├── test_config.py
│   ├── test_generate_report.py
│   └── test_security.py
├── .github/
│   └── workflows/
│      └── ci.yml
├── alembic.ini
├── requirements.txt
├── env.example
├── render.yaml
├── .gitignore
└── README.md
```

## Architecture and data flow

```text
Client / internal tool
       |
       | HTTP + X-API-Key
       v
FastAPI router (app/api/routes.py)
       |
       v
Service layer (app/services/)
       | validates business rules / coordinates work
       v
Repository layer (app/repositories/)
       |
       v
SQLAlchemy models (app/models/)
       |
       v
PostgreSQL
       |
       +---- analytics job (python -m app.jobs.generate_report)
                    |
                    v
              CSV + JSON report files
```

- The API does not contain SQL queries or analytics calculations. 
- The service layer owns use-case logic.
- Repositories own persistence.
- Schemas define the public contract.

## Requirements

- Python 3.11+
- PostgreSQL

## Windows CMD setup

```cmd
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

#### For PostgreSQL, using pgAdmin:

- Connect to PostgreSQL server
- Create database

Database: team_service

#### Migrations:

```cmd
alembic upgrade head
```

#### Configure .env
replace ```postgres:YOUR_PASSWORD ``` in ```postgresql+psycopg://app_user:local_password@localhost:5432/team_service``` with actual password and username (If not using postgres)

#### Start the API:

```cmd
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`. The health endpoint is `http://127.0.0.1:8000/health`.

### API key

The `.env` contains a local development key. 
Send it as `X-API-Key` for all `/api` endpoints.

Example CMD request:

```cmd
curl -X POST http://127.0.0.1:8000/api/feedback -H "Content-Type: application/json" -H "X-API-Key: local-dev-key-change-me" -d "{\"source\":\"web\",\"rating\":4,\"comment\":\"The onboarding process was clear and quick.\"}"
```

List records:

```cmd
curl http://127.0.0.1:8000/api/feedback -H "X-API-Key: local-dev-key-change-me"
```

Get summary analytics:

```cmd
curl http://127.0.0.1:8000/api/analytics/summary -H "X-API-Key: randomstringofcharacters123895645"
```

## Tests

Tests use an isolated SQLite database and a test API key. 

```cmd
python -m pytest -v
```

Coverage Report:

```cmd
pytest --cov=app --cov-report=term-missing
```

## Analytics automation

Generate an aggregate report from the configured database:

```cmd
python -m app.jobs.generate_report
```

The job writes `outputs/feedback_summary.json` and `outputs/feedback_by_source.csv`. 
It is safe to run repeatedly: it reads records and replaces the generated report files and 
it does not mutate source records. 
It can be scheduled using using Windows Task Scheduler, cron, or a managed job runner. 
Do not schedule it until the database URL and credentials are configured.

### Migrations

After changing a SQLAlchemy model:

```cmd
alembic revision --autogenerate -m "describe schema change"
alembic upgrade head
```

## API Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Liveness check; no API key |
| POST | `/api/feedback` | Create a feedback record |
| GET | `/api/feedback` | List feedback, newest first |
| GET | `/api/analytics/summary` | Aggregate count and average rating |

Feedback payload:

```json
{
  "source": "web",
  "rating": 4,
  "comment": "The onboarding process was clear."
}
```

- `source` is 1–40 characters
- `rating` is an integer from 1 to 5
- `comment` is optional with a maximum of 2000 characters. 
