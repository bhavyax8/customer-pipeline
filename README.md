# Customer Data Pipeline

A 3-service data pipeline built with Flask, FastAPI, and PostgreSQL.

## Services
- **mock-server** (port 5000) — Flask API serving customer data from JSON
- **pipeline-service** (port 8000) — FastAPI ingestion pipeline using SQLAlchemy
- **postgres** (port 5432) — PostgreSQL database

## How to Run

### Prerequisites
- Docker Desktop (running)

### Start all services
docker-compose up -d

### Test Flask mock server
curl http://localhost:5000/api/health
curl http://localhost:5000/api/customers?page=1&limit=5

### Ingest data into PostgreSQL
curl -X POST http://localhost:8000/api/ingest

### Query customers from database
curl http://localhost:8000/api/customers?page=1&limit=5
curl http://localhost:8000/api/customers/C001

## Project Structure
customer-pipeline/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── data/customers.json
└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── Dockerfile
    ├── requirements.txt
    ├── models/customer.py
    └── services/ingestion.py