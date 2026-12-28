# Local AI-Powered CRUD API

A REST API built with **FastAPI, Python, SQLAlchemy, SQLite, Alembic, and Ollama**. It provides secure CRUD operations and integrates a locally running Llama model to answer questions and save AI conversations.

## Features

- RESTful CRUD operations for records.
- API key authentication using the `X-API-Key` header.
- Local AI integration using Ollama.
- Llama 3.2 (3B) language model.
- Persistent AI conversation history.
- SQLite database with SQLAlchemy ORM.
- Database schema migrations using Alembic.
- Request validation using Pydantic.
- Automated tests using pytest.
- Background application service using systemd.
- Cloud deployment using Render.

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
| Render | Cloud deployment |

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
├── alembic/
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
git clone https://github.com/vaibhavgarad95-creator/local-ai-crud-api.git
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

Create your environment file:

```bash
cp .env.example .env
```

Configure the required settings in `.env`:

```env
APP_NAME=Local AI CRUD API
ENVIRONMENT=development
DATABASE_URL=sqlite:///./local_ai_crud.db
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
API_KEY=your_generated_secret_key
```

Generate a secure API key:

```bash
openssl rand -hex 32
```

Replace `your_generated_secret_key` with the generated key.

**Important:** Never commit your `.env` file or expose your actual API key publicly.

### 5. Set up Ollama

Install Ollama and download the required model:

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

Use the Swagger **Authorize** button to enter your API key before accessing protected endpoints.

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

All record and AI endpoints require API key authentication through the `X-API-Key` request header.

## Example API Requests

### Create a record

```bash
curl -X POST http://127.0.0.1:8000/records/ \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "title": "My first record",
    "description": "Testing the CRUD API"
  }'
```

### Ask the AI model

```bash
curl -X POST http://127.0.0.1:8000/ai/ask \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $API_KEY" \
  -d '{
    "question": "Explain artificial intelligence in simple words."
  }'
```

The API sends the question to Ollama, receives the generated answer, and saves the conversation in SQLite.

### Retrieve AI conversation history

```bash
curl -H "X-API-Key: $API_KEY" \
http://127.0.0.1:8000/ai/history
```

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

## Cloud Deployment (Render)

The API is deployed on Render.

**Base URL:**

https://local-ai-crud-api.onrender.com

**Swagger Documentation:**

https://local-ai-crud-api.onrender.com/docs

**Health Check:**

https://local-ai-crud-api.onrender.com/health

The Render service uses the GitHub repository and applies Alembic database migrations during startup.

Configure the `API_KEY` environment variable in the Render dashboard. Do not publish the secret key.

**AI deployment limitation:** Ollama currently runs locally on the developer's machine. The Render deployment cannot access that local Ollama instance, so AI generation requires the local application and a running Ollama server. The cloud deployment's AI endpoint may return an error until an accessible inference service is configured.

**Database note:** The current Render deployment uses SQLite. Render's free service does not provide persistent local filesystem storage by default, so database data may not survive service restarts or redeployments.

## Configuration and Security

- Keep `.env` out of version control.
- Use `.env.example` as the configuration template.
- SQLite database files are excluded from Git.
- API key authentication protects record and AI endpoints.
- Use the `X-API-Key` header for authenticated requests.
- Never expose API keys in public repositories or screenshots.
- Ollama runs locally, so local AI requests do not require a paid cloud AI API key.
- The example systemd configuration binds the API to localhost.

## Future Improvements

- Role-based access control.
- Pagination and filtering.
- PostgreSQL support.
- Docker deployment.
- API rate limiting.
- Improved AI error handling and monitoring.
- Integration with a hosted AI inference service.
- Frontend integration.

## Author

**Vaibhav Garad**

GitHub: [@vaibhavgarad95-creator](https://github.com/vaibhavgarad95-creator)

Repository: [Local AI-Powered CRUD API](https://github.com/vaibhavgarad95-creator/local-ai-crud-api)

Developed as a hands-on backend engineering project to demonstrate REST API development, database management, local AI integration, automated testing, API security, and Linux deployment.
