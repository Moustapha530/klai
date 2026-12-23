FROM python:3.14-slim

WORKDIR /app
COPY requirements.txt .
RUN python -m pip install -r requirements.txt --no-cache-dir

COPY . .

EXPOSE 8000

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]