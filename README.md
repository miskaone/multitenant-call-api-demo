# Multi-tenant Call API Demo

A minimal FastAPI service demonstrating tenant-scoped call management.

## Requirements

- Python 3.11+
- uv (Python package manager)

## Setup

```bash
# Install dependencies
uv sync

# Run the server
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## API Usage

All endpoints require the `X-Tenant-Key` header.

### Health Check
```bash
curl http://localhost:8000/
```

### Create a Call
```bash
curl -X POST http://localhost:8000/calls \
  -H "X-Tenant-Key: demo-tenant-key" \
  -H "Content-Type: application/json" \
  -d '{"from_number": "+1234567890", "to_number": "+0987654321"}'
```

### List Calls
```bash
# All calls
curl http://localhost:8000/calls -H "X-Tenant-Key: demo-tenant-key"

# Filter by status
curl "http://localhost:8000/calls?status=pending" -H "X-Tenant-Key: demo-tenant-key"
```

### Get Single Call
```bash
curl http://localhost:8000/calls/{call_id} -H "X-Tenant-Key: demo-tenant-key"
```

### Attach Event to Call
```bash
curl -X POST http://localhost:8000/calls/{call_id}/events \
  -H "X-Tenant-Key: demo-tenant-key" \
  -H "Content-Type: application/json" \
  -d '{"event_type": "ringing", "payload": {"ring_count": 1}}'
```

## Running Tests

```bash
uv run pytest tests/ -v
```

## Docker

```bash
# Build
docker build -t multitenant-call-api .

# Run
docker run -p 8000:8000 multitenant-call-api
```
