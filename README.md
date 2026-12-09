# Personal Expense Tracker API

A REST API for managing personal expenses, built using Python and FastAPI.

## Features

- Create, retrieve, modify and delete expenses.
- Filter expenses by category.
- Calculate total and category-wise expenditure.
- Request validation and HTTP error handling.

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX

## Installation

```bash
git clone https://github.com/dharmendrasaini-tech/expense-tracker-api.git
cd expense-tracker-api

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn app.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/expenses` | Create expense |
| GET | `/expenses` | Retrieve expenses |
| GET | `/expenses/{expense_id}` | Retrieve expense by ID |
| PATCH | `/expenses/{expense_id}` | Modify expense |
| DELETE | `/expenses/{expense_id}` | Delete expense |
| GET | `/expenses?category=Food` | Filter expenses |
| GET | `/expenses/summary` | Total expenditure |
| GET | `/expenses/summary?category=Food` | Category-wise expenditure |

## Testing

```bash
python -m pytest -v
```

92 passing automated tests covering schema validation, repository operations, health checks and API integration.

## Limitations

- Uses in-memory storage; data is lost on application restart.
- No authentication or authorization.
- Concurrent modifications are not explicitly handled.
- Summary responses may lose numeric precision during JSON serialization.
