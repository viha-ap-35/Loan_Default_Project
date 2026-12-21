# Deployment Notes

## Project
Loan Default Prediction API

## Deployment Method
The application is containerized using Docker.

## Services
- FastAPI backend runs on port 8000.
- Streamlit user interface runs on port 8501.

## Build Docker Image
```bash
docker build -t loan-default-api .
```

## Run Docker Container
```bash
docker run -d --name loan-api -p 8000:8000 -p 8501:8501 loan-default-api
```

## Access Application
- API Documentation: http://localhost:8000/docs
- Streamlit UI: http://localhost:8501

## Health Check
The `/health` endpoint checks whether the API is running.

## Status
The application was tested successfully using Docker.
