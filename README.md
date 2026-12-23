# Expense Tracker API

A RESTful backend application built with **Python and FastAPI** to manage personal expenses. The application provides CRUD operations and stores expense records in a PostgreSQL database using SQLAlchemy.

This project was developed as a hands-on learning project to understand backend development, REST APIs, database integration, and application structure using Python.

## Project Features

- Add new expenses.
- View all recorded expenses.
- Retrieve an expense using its ID.
- Update existing expense details.
- Delete an expense.
- Store data permanently using PostgreSQL.
- Validate request and response data using Pydantic.
- Manage database connections using FastAPI dependency injection.
- Explore and test endpoints through Swagger UI.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | Building REST APIs |
| PostgreSQL | Relational database for storing expenses |
| SQLAlchemy | ORM for database operations |
| Pydantic | Request and response validation |
| Psycopg | PostgreSQL database driver |
| Uvicorn | Running the FastAPI application |
| Python-dotenv | Managing environment variables |
| Git and GitHub | Version control and project hosting |
| VS Code | Development environment |

## Project Structure

```text
expense-tracker/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   │
│   └── routers/
│       ├── __init__.py
│       └── expenses.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd expense-tracker
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the PostgreSQL Database

Open PostgreSQL and execute:

```sql
CREATE DATABASE expense_tracker;
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/expense_tracker
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

Keep your actual `.env` file private. Do not upload database credentials to GitHub.

### 6. Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/expenses` | Create a new expense |
| GET | `/expenses` | Retrieve all expenses |
| GET | `/expenses/{expense_id}` | Retrieve an expense by ID |
| PUT | `/expenses/{expense_id}` | Update an expense |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

## Sample API Request

**Create Expense**

`POST /expenses`

Request body:

```json
{
    "title": "Lunch",
    "amount": 250,
    "category": "Food"
}
```

Sample response:

```json
{
    "message": "Expense added successfully",
    "data": {
        "id": 1,
        "title": "Lunch",
        "amount": 250.0,
        "category": "Food"
    }
}
```

## API Documentation

FastAPI provides interactive API documentation through Swagger UI.

After starting the application, open:

```text
http://127.0.0.1:8000/docs
```

You can explore, execute, and test all available API endpoints directly from the browser.

## What I Learned

I built this project step by step while learning Python backend development.

Through this project, I gained practical experience in:

- **Python:** Applying Python concepts to build backend functionality.
- **FastAPI:** Creating REST API endpoints and organizing application routes.
- **CRUD Operations:** Implementing create, read, update, and delete operations.
- **Pydantic:** Validating incoming data and structuring API responses.
- **SQLAlchemy ORM:** Connecting Python models with database tables and performing database operations.
- **PostgreSQL:** Creating a database and storing application data persistently.
- **Dependency Injection:** Managing database sessions and sharing dependencies across endpoints.
- **Environment Variables:** Keeping database configuration separate from application code.
- **Project Structure:** Organizing code into models, schemas, database configuration, CRUD functions, and routers.

This project helped me understand how a backend application connects API requests, application logic, and database operations.

## Future Improvements

- Filter expenses by category and amount.
- Generate monthly expense reports.
- Add category-wise spending summaries.
- Implement pagination and sorting.
- Add user authentication and authorization.
- Write automated tests using Pytest.
- Containerize the application using Docker.
- Deploy the application to a cloud platform.

## Author

**Alagu Nandini**

Computer Science and Engineering Student

Interested in Backend Development, Full Stack Development, and AI Engineering.