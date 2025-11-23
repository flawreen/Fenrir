FROM python:3.13-slim

WORKDIR /app

COPY ucenic.py .
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000 8080

CMD ["python", "ucenic.py"]
