# Analog Watch (Django + DTL)

- `/` shows a live watch that ticks every second.
- `/?h=3&m=30` shows a fixed time, with the hand angles and the angle between the hands.
- `/?h=10&m=15&to_h=2&to_m=45` also shows how many hours it takes to get from the first time to the second, going clockwise.

The angle maths lives in `clock/dial.py`, the view in `clock/views.py`, and the SVG dial template in `clock/templates/clock/watch.html`.

## Docker

Build for Render's platform (amd64) and push a new version:

    docker build --platform linux/amd64 -t sdplamen/clock-watch:1.0 .
    docker push sdplamen/clock-watch:1.0

Run it locally:

    docker run -p 8080:8000 -e DJANGO_SECRET_KEY=change-me -e DJANGO_ALLOWED_HOSTS=localhost sdplamen/clock-watch:1.0

## Deploy on Render

1. In Render: **New → Web Service → Existing image**, image URL `docker.io/sdplamen/clock-watch:1.0`.
2. Instance type **Free** is enough.
3. Environment variables:
   - `DJANGO_SECRET_KEY`: a new random value, e.g. from
     `python -c "import secrets; print(secrets.token_urlsafe(50))"`
   - `DJANGO_ALLOWED_HOSTS`: only needed for a custom domain (the `onrender.com` host is added automatically).
4. **Deploy**. Render sets `PORT`; the container listens on it.

To release a new version, push a new tag (e.g. `1.1`), then change the image tag under the service's **Settings → Image** and redeploy.
