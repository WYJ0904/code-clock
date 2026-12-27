from datetime import datetime
import time
import os

while True:
    now = datetime.now()
    progress = (
        (now.hour * 3600 + now.minute * 60 + now.second)
        / 86400 * 100
    )

    os.system("cls" if os.name == "nt" else "clear")

    print(f"""const currentTime = {{
    year: {now.year},
    month: {now.month:02d},
    day: {now.day:02d},
    dayOfWeek: "{now.strftime('%A')}",
    hour: {now.hour:02d},
    minute: {now.minute:02d},
    second: {now.second:02d},
    dayProgress: {progress:.2f}%
}};""")

    time.sleep(1)