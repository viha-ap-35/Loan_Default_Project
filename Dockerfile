
FROM python:3.11-slim

WORKDIR /app

COPY app.py .
COPY ui.py .
COPY models/ models/

RUN pip install --no-cache-dir fastapi uvicorn streamlit requests pydantic joblib scikit-learn pandas numpy

EXPOSE 8000
EXPOSE 8501

CMD ["sh", "-c", "uvicorn app:app --host 0.0.0.0 --port 8000 & streamlit run ui.py --server.address 0.0.0.0 --server.port 8501"]
