
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install fastapi uvicorn pandas numpy
CMD ["uvicorn","backend.app:app","--host","0.0.0.0","--port","8000"]
