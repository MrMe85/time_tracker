from datetime import datetime
import pytz

def time_since(target_date, timezone_str='Asia/Hong_Kong'):
    # Set timezone
    local_tz = pytz.timezone(timezone_str)

    # Define the target datetime
    target_dt = local_tz.localize(datetime(2025, 4, 24, 14, 30))

    # Get current local time
    now = datetime.now(local_tz)

    # Calculate time difference
    delta = now - target_dt

    # Extract days, hours, and minutes
    total_seconds = int(delta.total_seconds())
    days = total_seconds // (24 * 3600)
    hours = (total_seconds % (24 * 3600)) // 3600
    minutes = (total_seconds % 3600) // 60

    return days, hours, minutes

if __name__ == "__main__":
    days, hours, minutes = time_since(datetime(2025, 4, 24, 14, 30))
    print(f"It has been this long since my Command Interview (April 24, 2025, and 14:30):")
    print(f"{days} days, {hours} hours, {minutes} minutes")

