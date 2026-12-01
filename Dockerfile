FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_DEBUG=0 \
    PORT=8000

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# collectstatic doesn't need the real key; it's only set at build time here.
RUN DJANGO_SECRET_KEY=build-only python manage.py collectstatic --noinput \
    && useradd --create-home app && chown -R app /app
USER app

EXPOSE 8000

# Render passes PORT; the SQLite db only backs the admin and is rebuilt on each start.
CMD ["sh", "-c", "python manage.py migrate --noinput && exec gunicorn watch.wsgi:application --bind 0.0.0.0:${PORT} --workers 2"]
