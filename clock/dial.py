"""Clock dial logic: convert between watch hands (angles) and time.

Angles are measured clockwise from 12 o'clock, in degrees (0-360).
"""


def time_to_angles(hour: int, minute: int = 0, second: int = 0):
    """Return (hour_angle, minute_angle, second_angle) for a given time."""
    hour %= 12
    second_angle = second * 6                          # 360 / 60
    minute_angle = minute * 6 + second * 0.1           # moves a little each second
    hour_angle = hour * 30 + minute * 0.5 + second * (0.5 / 60)  # 360 / 12 = 30
    return hour_angle, minute_angle, second_angle


def angles_to_time(hour_angle: float, minute_angle: float):
    """Read a time (h, m) from the hand angles. The minute hand gives the minutes;
    the hour hand gives the hour (snapped so it agrees with the minutes)."""
    minute = round((minute_angle % 360) / 6) % 60
    # Remove the minute-driven drift from the hour hand, then snap to the hour.
    hour = round(((hour_angle % 360) - minute * 0.5) / 30) % 12
    return (12 if hour == 0 else hour), minute


def angle_between_hands(hour: int, minute: int):
    """Smallest angle between the hour and minute hands."""
    h, m, _ = time_to_angles(hour, minute)
    diff = abs(h - m) % 360
    return min(diff, 360 - diff)


def hours_between(start: tuple, end: tuple):
    """Hours elapsed going clockwise around the dial from start to end (h, m)."""
    start_min = (start[0] % 12) * 60 + start[1]
    end_min = (end[0] % 12) * 60 + end[1]
    return ((end_min - start_min) % 720) / 60


def dial_position(angle: float, radius: float = 1.0):
    """(x, y) of a hand's tip, with the dial centre at (0, 0) and 12 o'clock pointing up.
    Handy for drawing the dial."""
    import math
    rad = math.radians(angle)
    return round(radius * math.sin(rad), 4), round(radius * math.cos(rad), 4)


if __name__ == "__main__":
    print("3:30 ->", time_to_angles(3, 30))            # (105.0, 180.0, 0)
    print("Angles 105, 180 ->", angles_to_time(105, 180))  # (3, 30)
    print("Hands angle at 3:30:", angle_between_hands(3, 30))  # 75.0
    print("10:15 -> 2:45 =", hours_between((10, 15), (2, 45)), "h")  # 4.5
    print("Tip of minute hand at 180°:", dial_position(180))  # (0.0, -1.0)
