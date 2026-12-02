"""Smart Campus Room Availability Checker (fictional data only)."""
from dataclasses import dataclass
from datetime import datetime, timedelta

MAX_DURATION = 120


@dataclass(frozen=True)
class Booking:
    room: str
    start: datetime
    end: datetime


@dataclass(frozen=True)
class Result:
    available: bool
    message: str


BOOKINGS = (
    Booking("A-101", datetime(2030, 1, 10, 10, 0), datetime(2030, 1, 10, 11, 0)),
    Booking("A-101", datetime(2030, 1, 10, 13, 0), datetime(2030, 1, 10, 14, 0)),
)
BLOCKED_ROOMS = frozenset({"B-204"})


def check_availability(room, start, duration, now,
                       bookings=BOOKINGS, blocked_rooms=BLOCKED_ROOMS):
    """Return a Result for a room request. Never modifies bookings."""
    if start <= now:
        return Result(False, "Start time must be in the future.")
    if duration <= 0 or duration > MAX_DURATION:
        return Result(
            False,
            f"Duration must be between 1 and {MAX_DURATION} minutes "
            f"(you entered {duration}).",
        )
    if room in blocked_rooms:
        return Result(False, "Room is blocked.")
    end = start + timedelta(minutes=duration)
    for b in bookings:
        if b.room == room and start < b.end and end > b.start:
            return Result(False, "Room is already booked for that time.")
    return Result(True, "Room is available.")
