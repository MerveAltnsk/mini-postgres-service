# Mini PostgreSQL Service (FastAPI)

## 🔬 Performance Experiment(Indexing)
I analyzed query performance on a PostgreSQL table containing approximately 5,000 user records.
Initially, querying by email resulted in a sequential scan
After adding a B-tree index on the email column, PostgreSQL switched to an index scan
This change significantly reduced query execution time and improved lookup efficiency
This experiment helped me understand how PostgreSQL’s query planner chooses execution strategies and how proper indexing directly impacts performance.



## 🔁 Transaction Experiment (Atomicity)
I implemented a transaction test endpoint to observe atomicity guarantees in PostgreSQL.
Multiple insert operations were executed within a single transaction
When a constraint violation occurred (duplicate email), an error was triggered
PostgreSQL rolled back the entire transaction, ensuring no partial data was persisted
This experiment demonstrated how PostgreSQL enforces ACID properties and maintains data consistency under failure scenarios.

---

A minimal, production-ready REST API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Docker**. 
This project demonstrates clean API design, database integration, validation, and transaction safety.

## 🚀 Features

* **FastAPI REST API**: High-performance modern web framework.
* **PostgreSQL database**: Reliable data storage (Dockerized).
* **SQLAlchemy ORM**: Pythonic way of interacting with the database.
* **Email uniqueness validation**: Prevents duplicate records.
* **Proper HTTP status codes**: Accurate responses (201 Created, 409 Conflict, etc.).
* **Transaction rollback example**: Ensures data integrity.
* **Health check endpoint**: Monitoring API status.
* **Interactive Swagger UI**: Auto-generated documentation at `/docs`.

## 🧱 Tech Stack

* **Python**: 3.10+
* **FastAPI**
* **SQLAlchemy**
* **PostgreSQL**: 15
* **Docker & Docker Compose**
* **Uvicorn**

---

## 📁 Project Structure

```text
mini-postgres-service/
│
├── app/
│   ├── main.py          # FastAPI app & routes
│   ├── database.py      # DB connection & session
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│
├── docker-compose.yml
├── requirements.txt
└── README.md
```
🐳 Running with Docker (PostgreSQL)
Start the PostgreSQL container using Docker Compose:
```
Bash
docker compose up -d
```
Database Details:

DB Name: testdb

User: admin

Password: admin

Port: 5432

🧪 Running the API Locally

1 Create and activate a virtual environment:
```
Bash
python -m venv venv
```
# Windows için:
```
.\venv\Scripts\activate
```
# Linux/Mac için:
```
source venv/bin/activate
```

2 Install dependencies:
```
Bash
pip install -r requirements.txt
```

3 Start the FastAPI server:
```
Bash
uvicorn app.main:app --reload
```

Server will run at: http://127.0.0.1:8000

📘 API Documentation
Access the auto-generated Swagger UI to test endpoints: 👉 http://127.0.0.1:8000/docs

🔗 Endpoints
```
Method	Endpoint	Description
GET	/health	Health Check (Returns {"status": "ok"})
POST	/users	Create a new user (Validates unique email)
GET	/users	List all users
POST	/transaction-test	Tests transaction rollback on failure
```

🛠 Database Verification (Optional)
To connect directly to the PostgreSQL container and inspect data:
```
Bash
docker exec -it postgres_db psql -U admin -d testdb
```

Common commands:

"\dt : List tables"

"SELECT * FROM users; : View all users"


🎯 Purpose
This project was built to demonstrate:

Backend fundamentals

Database modeling

API correctness & Real-world error handling

Dockerized development workflow
