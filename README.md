# Job Feed API

A Python-based job feed application that processes 325 fictional job postings, filters fresher-friendly opportunities, and exposes the results through a REST API.

## Features

- Case-insensitive city normalization and city aliases.
- Minimum experience parsing.
- Duplicate job detection.
- Search jobs by city and job title.
- Filter fresher-friendly opportunities.
- Sort results by posting date (newest first).
- REST API built using FastAPI.

## Tech Stack

- Python 3
- FastAPI
- Uvicorn
- Pytest

## Installation

Clone the repository and navigate to the project directory.

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

Start the development server:

```bash
uvicorn main:app --reload
```

API base URL:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/jobs` | Retrieve fresher-friendly jobs |
| GET | `/jobs?city=Pune` | Filter jobs by city |
| GET | `/jobs?q=analyst` | Search by job title |
| GET | `/jobs?city=Pune&q=analyst` | Combine city and title filters |
| GET | `/jobs?fresher_only=false` | Include non-fresher jobs |

## Run Tests

Run the complete test suite:

```bash
pytest -v
```

## Project Notes

See [NOTES.md](NOTES.md) for details about the original issues, fixes, and implementation decisions.

**Note:** All job listings in this repository are fictional and intended for assessment purposes.