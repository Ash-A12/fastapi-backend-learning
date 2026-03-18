# FastAPI Backend Learning Project

## Overview

This repository contains my work while learning backend development using FastAPI.
The project focuses on building and understanding RESTful APIs using modern Python tools.

---

## About FastAPI

FastAPI is a high-performance web framework for building APIs with Python. It provides:

* Fast execution speed
* Automatic request validation using Pydantic
* Interactive API documentation
* Clean and intuitive syntax

---

## Project Structure

```
fastapi-backend-learning/
│
├── app/                # Main application code
├── __pycache__/        # Auto-generated Python cache
├── .gitignore          # Ignored files
├── python              # Environment / config file
```

---

## Features Implemented

* Basic FastAPI application setup
* Route creation (GET, POST)
* Request handling and response formatting
* API structure organization

---

## How to Run

### Install dependencies

```bash
pip install fastapi uvicorn
```

### Run the server

```bash
uvicorn app.main:app --reload
```

### Access the application

* API: http://127.0.0.1:8000
* Documentation: http://127.0.0.1:8000/docs

---

## Learning Outcomes

* Understanding backend API development
* Structuring a FastAPI project
* Handling HTTP requests and responses
* Using Uvicorn for serving applications

---

## Future Improvements

* Database integration (SQLite or PostgreSQL)
* Authentication and authorization
* Full CRUD operations
* Deployment to cloud platforms

---

## Author

Ashvitha
