# Afucent Assignment 13 - FastAPI

## Overview

This project was developed as part of the Afucent Python Internship Assignment 13. It demonstrates the fundamentals of FastAPI by building RESTful APIs using different HTTP methods, path parameters, query parameters, request body validation, and a Book Management API.

---

## Technologies Used

- Python 3.x
- FastAPI
- Uvicorn
- Pydantic

---

## Project Structure

```
Assignment 13/
│
├── app/
│   └── main.py
│
├── screenshots/
│
├── mini_project/
│   └── main.py
│
├── requirements.txt
├── README.md
└── .venv/
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/aariz-404/Afucent_Assignment_13.git
```

### Navigate to the project directory

```bash
cd Afucent_Assignment_13
```

### Create a virtual environment (Optional)

```bash
python -m venv .venv
```

### Activate the virtual environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI development server using:

```bash
python -m uvicorn app.main:app --reload
```

The application will be available at:

```
http://127.0.0.1:8000
```

---

## API Documentation

### Swagger UI

```
http://127.0.0.1:8000/docs
```

### ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Features

### Basic APIs

- Welcome API
- About API
- Contact API
- Services API

### Student APIs

- Get All Students
- Get Student by ID
- Filter Students using Query Parameters
- Add Student
- Update Student
- Delete Student

### Employee APIs

- Get Employee by ID
- Filter Employees by Department

### Product APIs

- Get Product by ID
- Filter Products by Category

### Health Check API

- Check API Status

### Book Management API

- Get All Books
- Get Book by ID
- Add a New Book
- Update Book Details
- Delete a Book

---

## HTTP Methods Used

| Method | Description |
|---------|-------------|
| GET | Retrieve data |
| POST | Create new data |
| PUT | Update existing data |
| DELETE | Remove data |

---

## HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 | OK |
| 201 | Created |
| 400 | Bad Request |
| 404 | Not Found |

---

## Testing

The APIs can be tested using:

- Swagger UI
- ReDoc
- Postman

---

## Dependencies

```
fastapi
uvicorn
```

---

## Author

**Mohammed Aariz**

GitHub: https://github.com/aariz-404
