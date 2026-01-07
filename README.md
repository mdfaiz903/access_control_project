## Quick Reference

### Start Development Server
```bash
python manage.py runserver
```

### Start with Docker
```bash
docker-compose up
```

### Run Tests
```bash
python manage.py test
```

### Create Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Access Admin Panel
```bash
# Create superuser first
python manage.py createsuperuser

# Then visit: http://localhost:8000/admin/
```

---
## Features

- RESTful API endpoints for access log management
- Automatic timestamp logging for all entries
- Signal-based system event logging using subprocess
- Filter logs by card_id, door_name, or access status
- unit tests 
- Docker containerization for easy deployment
- Class-based views 

## Technology Stack

- **Backend Framework:** Django 6.0
- **API Framework:** Django REST Framework 3.16.1
- **Database:** SQLite3 (default)
- **Filtering:** django-filter 25.2
- **Containerization:** Docker & Docker Compose
---

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd access_control_project
   ```

2. **Create and activate virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the API:**
   - API Base URL: http://localhost:8000/api/logs/
   - Admin Panel: http://localhost:8000/admin/

---

## Docker Setup

### Prerequisites

- Docker Desktop installed and running

### Quick Start with Docker

1. **Build and run the container:**
   ```bash
   docker-compose up --build
   ```

2. **Access the API:**
   - Base URL: http://localhost:8000/api/logs/
   - Admin Panel: http://localhost:8000/admin/

3. **Test the API:**
   ```bash
   # List all logs
   curl http://localhost:8000/api/logs/

   # Create a new log
   curl -X POST http://localhost:8000/api/logs/ \
     -H "Content-Type: application/json" \
     -d '{"card_id": "C1001", "door_name": "Main Entrance", "access_granted": true}'
   ```

4. **Stop the container:**
   ```bash
   docker-compose down
   ```

### Alternative: Using Docker Commands

```bash
# Build the image
docker build -t access-control-api .

# Run the container
docker run -p 8000:8000 access-control-api

# Stop the container
docker ps  # Get container ID
docker stop <container_id>
```


## API Endpoints

### Base URL
```
http://localhost:8000/api/
```

### Endpoints Overview

| Method | Endpoint | Description | Status Code |
|--------|----------|-------------|-------------|
| POST | `/api/logs/` | Create new access log | 201 Created |
| GET | `/api/logs/` | List all access logs | 200 OK |
| GET | `/api/logs/<id>/` | Retrieve specific log | 200 OK |
| PUT | `/api/logs/<id>/` | Update access log | 200 OK |
| DELETE | `/api/logs/<id>/` | Delete access log | 204 No Content |


---

## Running Tests

The project includes unit tests for all API endpoints.

### Run All Tests

```bash
python manage.py test
```

### Run Specific Test

```bash
python manage.py test access_control.tests.AccessLogAPITestCase.test_create_access_log
```


**Expected Output:**
```
Found 6 test(s).
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
......
----------------------------------------------------------------------
Ran 6 tests in 0.749s

OK
Destroying test database for alias 'default'...
```
---

## Git Workflow

This project follows a branching workflow with separate development and main branches.
---

## System Event Logging

The application uses Django signals with Python's `subprocess` module to log system events to `system_events.log`.

---

## Environment Variables (Optional)

For production deployment, consider using environment variables:

```bash
# Create .env file
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1
```
---
**Last Updated:** January 7, 2026