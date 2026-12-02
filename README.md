# Smart Campus Room Availability Checker

Small Python project that checks whether a campus room can be booked.
All data is fictional.

## Setup
Requires Python 3.9+. No external packages.

## Run tests
    python3 -m unittest discover -v

## Acceptance criteria
- AC1: start time is in the future
- AC2: duration is > 0 and <= 120 minutes
- AC3: overlapping bookings are unavailable
- AC4: blocked room is unavailable
- AC5: result is clear; bookings remain unchanged
- AC6: invalid inputs show understandable feedback
