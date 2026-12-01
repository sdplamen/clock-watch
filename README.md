# Analog Watch (Django + DTL)

Run it:

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

Open http://127.0.0.1:8000/

- `/` shows a live watch that ticks every second.
- `/?h=3&m=30` shows a fixed time, with the hand angles and the angle between the hands.
- `/?h=10&m=15&to_h=2&to_m=45` also shows how many hours it takes to get from the first time to the second, going clockwise.

The angle maths lives in `clock/dial.py`, the view in `clock/views.py`, and the SVG dial template in `clock/templates/clock/watch.html`.
