# tm-account-service

System of record for Ticketmaster fan accounts.

| | |
|---|---|
| Stack | Python 3.12, FastAPI, SQLAlchemy 2.0, Alembic, Postgres |
| Owns (sole writer) | `accounts` table |
| HTTP | `GET /v1/accounts/{account_id}`, `POST /v1/accounts` |
| Emits | Kafka topic `account.updated` |
| Known consumers | `tm-ticketing-service` (checkout calls `GET /v1/accounts/{account_id}`) |

## Run

```bash
pip install -r requirements.txt
pytest -q                                   # uses in-memory SQLite + in-memory publisher
DATABASE_URL=postgresql+psycopg://accounts:accounts@localhost:5432/accounts alembic upgrade head
uvicorn app.main:app --port 8000
```

Set `KAFKA_BOOTSTRAP_SERVERS` to publish `account.updated` to Kafka; otherwise events are kept in memory.
