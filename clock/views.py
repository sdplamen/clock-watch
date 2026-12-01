from django.shortcuts import render
from django.utils import timezone

from .dial import angle_between_hands, hours_between, time_to_angles


def watch(request):
    """Show an analog watch. Uses the server time, or ?h=&m=&s= to set a time."""
    now = timezone.localtime()
    try:
        hour = int(request.GET.get("h", now.hour))
        minute = int(request.GET.get("m", now.minute))
        second = int(request.GET.get("s", now.second if "h" not in request.GET else 0))
    except ValueError:
        hour, minute, second = now.hour, now.minute, now.second

    hour_angle, minute_angle, second_angle = time_to_angles(hour, minute, second)

    # Optional: hours between the shown time and a target time (?to_h=&to_m=)
    elapsed = None
    if "to_h" in request.GET:
        try:
            target = (int(request.GET["to_h"]), int(request.GET.get("to_m", 0)))
            elapsed = hours_between((hour, minute), target)
        except ValueError:
            pass

    context = {
        "hour": hour,
        "minute": minute,
        "second": second,
        "hour_angle": hour_angle,
        "minute_angle": minute_angle,
        "second_angle": second_angle,
        "hands_angle": angle_between_hands(hour, minute),
        "elapsed": elapsed,
        "live": not request.GET,             # tick in real time only on the plain page
        "numbers": [(n, n * 30) for n in range(1, 13)],
        "ticks": [i * 6 for i in range(60)],
    }
    return render(request, "clock/watch.html", context)
