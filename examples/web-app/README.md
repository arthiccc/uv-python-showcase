# Web App Example

A FastAPI web application managed with UV.

## Quick Start

```bash
# Navigate to this directory
cd examples/web-app

# Sync dependencies
uv sync

# Run the server
uv run python main.py

# Or with auto-reload
uv run uvicorn main:app --reload
```

## API Endpoints

- `GET /` - Welcome page
- `GET /docs` - Interactive API documentation
- `GET /items` - List all items
- `GET /items/{id}` - Get item by ID
- `POST /items` - Create new item
- `DELETE /items/{id}` - Delete item

## UV Commands Used

```bash
# Initialize project
uv init

# Add dependencies
uv add fastapi uvicorn httpx pydantic

# Add dev dependencies
uv add --dev pytest pytest-asyncio

# Run server
uv run python main.py
```
