import time
from datetime import datetime, timedelta

timestamp = "2026-02-26T23:00:00Z"
dt = datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ")
now = datetime.utcnow()

# countdown in days, hours, minutes:
delta = dt - now
print(
    f"Countdown: {delta.days} days, {delta.seconds // 3600} hours, {(delta.seconds // 60) % 60} minutes"
)
