# Local AI-Powered CRUD API

A REST API built with **FastAPI, Python, SQLAlchemy, SQLite, Alembic, and Ollama**. It provides CRUD operations and integrates a locally running Llama model to answer questions and save AI conversations.

## Features

- RESTful CRUD operations for records.
- Local AI integration using Ollama.
- Llama 3.2 (3B) language model.
- Persistent AI conversation history.
- SQLite database with SQLAlchemy ORM.
- Database schema migrations using Alembic.
- Request validation using Pydantic.
- Automated tests using pytest.
- Background application service using systemd.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| FastAPI | REST API framework |
| SQLAlchemy | Database ORM |
| SQLite | Database |
| Alembic | Database migrations |
| Ollama | Local AI runtime |
| Llama 3.2:3b | Language model |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Uvicorn | ASGI server |
| systemd | Background service management |

## Project Structure

```text
local-ai-crud-api/
├── app/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── migrations/
│   └── versions/
├── tests/
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd local-ai-crud-api
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Update `.env` if necessary:

```env
APP_NAME=Local AI CRUD API
ENVIRONMENT=development
DATABASE_URL=sqlite:///./local_ai_crud.db
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
```

### 5. Set up Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.2:3b
```

Ensure Ollama is running and accessible at:

```text
http://localhost:11434
```

### 6. Apply database migrations

```bash
alembic upgrade head
```

### 7. Start the application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

Interactive Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Alternative API documentation:

```text
http://127.0.0.1:8000/redoc
```

## API Endpoints

### Health

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Health check |

### Records CRUD

| Method | Endpoint | Description |
|---|---|---|
| POST | `/records/` | Create a record |
| GET | `/records/` | Get all records |
| GET | `/records/{record_id}` | Get one record |
| PUT | `/records/{record_id}` | Update a record |
| DELETE | `/records/{record_id}` | Delete a record |

### AI Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/ai/ask` | Ask the local AI model |
| GET | `/ai/history` | Get conversation history |
| GET | `/ai/history/{conversation_id}` | Get one conversation |
| DELETE | `/ai/history/{conversation_id}` | Delete a conversation |

## Example AI Request

**POST** `/ai/ask`

Request:

```json
{
  "question": "Explain artificial intelligence in simple words."
}
```

The API sends the question to Ollama, receives the generated answer, and saves the conversation in SQLite.

## Database Migrations

Create a new migration:

```bash
alembic revision --autogenerate -m "describe your changes"
```

Apply migrations:

```bash
alembic upgrade head
```

Check the current migration:

```bash
alembic current
```

## Running Tests

Run all automated tests:

```bash
python -m pytest -v
```

The project currently has **9 passing automated tests** covering record CRUD operations and AI conversation endpoints.

## Background Service (Linux / WSL)

The application can run as a systemd service.

Check service status:

```bash
sudo systemctl status local-ai-crud-api
```

Start the service:

```bash
sudo systemctl start local-ai-crud-api
```

Stop the service:

```bash
sudo systemctl stop local-ai-crud-api
```

View application logs:

```bash
sudo journalctl -u local-ai-crud-api -f
```

The service is configured to restart automatically after an unexpected application crash.

## Configuration and Security

- Keep `.env` out of version control.
- Use `.env.example` as the configuration template.
- SQLite database files are excluded from Git.
- Ollama runs locally, so AI requests do not require a paid cloud AI API key.
- The example systemd configuration binds the API to localhost.

## Future Improvements

- Authentication and authorization.
- Pagination and filtering.
- PostgreSQL support.
- Docker deployment.
- API rate limiting.
- Improved AI error handling and monitoring.
- Frontend integration.

## Author

**Vaibhav Garad**

GitHub: [@vaibhavgarad95-creator](https://github.com/vaibhavgarad95-creator)

Developed as a hands-on backend engineering project to demonstrate REST API development, database management, local AI integration, automated testing, and Linux deployment.
